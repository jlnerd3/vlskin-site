// Create the booking: find or create the client, take the $25 deposit, book the facial.
// If the booking fails after the deposit went through, the deposit is refunded.
import { json, sq, variation, addons as addonServices, idem, overLimit, LOCATION_ID } from "./lib/square.mjs";

const ID = /^[A-Z0-9]{10,40}$/;
const DEPOSIT = 2500; // cents
// Deposit switched off for now (Nov 28): bookings go through with no card. Set to true to require it again.
const DEPOSIT_ON = false;
const clean = (s, n = 200) => String(s || "").replace(/[\u0000-\u001f]/g, " ").trim().slice(0, n);

function phoneE164(p) {
  const d = String(p || "").replace(/\D/g, "");
  if (d.length === 10) return "+1" + d;
  if (d.length === 11 && d[0] === "1") return "+" + d;
  return d.length >= 8 ? "+" + d : null;
}

export default async (req, context) => {
  if (req.method !== "POST") return json({ error: "method" }, 405);
  let b;
  try { b = await req.json(); } catch { return json({ error: "Please try again." }, 400); }
  // Spam guard: a hidden field people never fill.
  if (b.website) return json({ error: "Please try again." }, 400);

  const c = b.customer || {};
  const email = clean(c.email, 120).toLowerCase();
  const phone = phoneE164(c.phone);
  if (!ID.test(b.service || "") || !b.start_at || isNaN(Date.parse(b.start_at)) || (DEPOSIT_ON && !b.card_token))
    return json({ error: "Something was missing. Please go back and try again." }, 400);
  if (!clean(c.given_name) || !clean(c.family_name) || !/^\S+@\S+\.\S+$/.test(email) || !phone)
    return json({ error: "Please check your name, email and phone number." }, 400);
  if (Date.parse(b.start_at) < Date.now()) return json({ error: "That time has passed. Please pick another." }, 400);

  // At most 8 booking attempts per connection per hour (only well-formed requests count).
  const ip = context?.ip || req.headers.get("x-nf-client-connection-ip") || "unknown";
  if (await overLimit("book:" + ip, 8, 3600e3))
    return json({ error: "Too many booking attempts. Please text Vanessa at (323) 791-2141." }, 429);

  let payment = null;
  try {
    const v = await variation(b.service);

    // 1. Client: reuse an existing Square customer with this email, otherwise create one.
    let customerId;
    const found = await sq("/v2/customers/search", {
      method: "POST",
      body: { query: { filter: { email_address: { exact: email } } }, limit: 1 },
    });
    if (found.customers?.length) customerId = found.customers[0].id;
    else {
      const made = await sq("/v2/customers", {
        method: "POST",
        body: {
          idempotency_key: idem(),
          given_name: clean(c.given_name, 60),
          family_name: clean(c.family_name, 60),
          email_address: email,
          phone_number: phone,
          note: "Booked online at vlskin.la",
        },
      });
      customerId = made.customer.id;
    }

    // 2. Deposit.
    const when = new Date(b.start_at).toLocaleString("en-US", { timeZone: "America/Los_Angeles", dateStyle: "medium", timeStyle: "short" });
    if (DEPOSIT_ON) {
    const p = await sq("/v2/payments", {
      method: "POST",
      body: {
        idempotency_key: idem(),
        source_id: b.card_token,
        amount_money: { amount: DEPOSIT, currency: "USD" },
        customer_id: customerId,
        location_id: LOCATION_ID,
        autocomplete: true,
        note: clean(`Deposit · vlskin.la booking · ${when}`, 200),
      },
    });
    payment = p.payment;
    }

    // 3. Booking.
    const addons = Array.isArray(b.addons) ? b.addons.map((x) => clean(x, 40)).filter(Boolean).slice(0, 5) : [];
    const note = [
      addons.length ? "Add-ons: " + addons.join(", ") : "",
      payment ? "$25 deposit paid online (payment " + payment.id + ")" : "Booked online at vlskin.la (no deposit)",
      clean(c.note, 400) ? "Client note: " + clean(c.note, 400) : "",
    ].filter(Boolean).join("\n");
    const seg = { service_variation_id: v.id, service_variation_version: b.version || v.version };
    if (b.team_member_id) seg.team_member_id = clean(b.team_member_id, 40);
    // Add-ons are booked as their own short services right after the facial, so their time is held.
    // Only Vanessa's own add-on services are accepted, in the order Square offered them.
    let segments = [seg], segInfo = "facial only";
    if (Array.isArray(b.segments) && b.segments.length > 1 && b.segments.length <= 6 && b.segments[0]?.service_variation_id === v.id) {
      try {
        const A = await addonServices();
        const ok = new Set(Object.values(A).map((a) => a.id));
        const rest = b.segments.slice(1);
        segInfo = rest.every((g) => ok.has(g.service_variation_id)) ? "addons" : "unknown add-on ids";
        if (segInfo === "addons")
          segments = [seg, ...rest.map((g) => {
            const a = Object.values(A).find((x) => x.id === g.service_variation_id);
            const out = { service_variation_id: a.id, service_variation_version: Number(g.service_variation_version) || a.version };
            if (g.team_member_id || b.team_member_id) out.team_member_id = clean(g.team_member_id || b.team_member_id, 40);
            return out;
          })];
      } catch (e) { segInfo = "lookup failed: " + String(e.message).slice(0, 120); }
    }
    const create = () => sq("/v2/bookings", {
      method: "POST",
      body: {
        idempotency_key: idem(),
        booking: {
          start_at: b.start_at,
          location_id: LOCATION_ID,
          customer_id: customerId,
          customer_note: note.slice(0, 1500),
          appointment_segments: segments,
        },
      },
    });
    let r;
    try { r = await create(); }
    catch (err) {
      // If Square won't take the add-on services, book the facial on its own (add-ons stay in the note).
      if (segments.length === 1 || /availab|conflict/i.test(err.message)) throw err;
      segInfo = "square refused add-ons: " + String(err.message).slice(0, 160);
      segments = [seg];
      r = await create();
    }
    return json({ booking_id: r.booking.id, status: r.booking.status, minutes: (r.booking.appointment_segments || []).reduce((t, g) => t + (g.duration_minutes || 0), 0) });
  } catch (e) {
    if (payment) {
      try {
        await sq("/v2/refunds", {
          method: "POST",
          body: { idempotency_key: idem(), payment_id: payment.id, amount_money: { amount: DEPOSIT, currency: "USD" }, reason: "Online booking could not be completed" },
        });
      } catch {}
    }
    if (e.message === "NOT_CONNECTED") return json({ error: "Online booking is being set up. Please text Vanessa at (323) 791-2141." }, 503);
    const card = (e.errors || []).find((x) => x.category === "PAYMENT_METHOD_ERROR");
    if (card) return json({ error: "Your card was declined. Please try another card." }, 402);
    const taken = /availab|conflict|not available/i.test(e.message);
    if (taken) return json({ error: "Sorry, that time was just taken. Please pick another." + (payment ? " Your deposit was refunded." : "") }, 409);
    return json({ error: "We couldn't complete your booking." + (payment ? " Your deposit was refunded." : "") + " Please try again or text Vanessa at (323) 791-2141." }, 502);
  }
};
