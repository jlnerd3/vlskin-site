// Copy a client's intake answers into their Square customer profile, so Vanessa sees them
// when she opens the client or appointment in Square. The Google Form still keeps the full record.
// POST { email, phone, given_name, family_name, answers: [[question, answer], ...], website }
import { json, sq, idem, overLimit } from "./lib/square.mjs";

const clean = (s, n = 600) => String(s || "").replace(/[\u0000-\u0008\u000b-\u001f]/g, " ").trim().slice(0, n);
function phoneE164(p) {
  const d = String(p || "").replace(/\D/g, "");
  if (d.length === 10) return "+1" + d;
  if (d.length === 11 && d[0] === "1") return "+" + d;
  return d.length >= 8 ? "+" + d : null;
}

export default async (req, context) => {
  if (req.method !== "POST") return json({ error: "method" }, 405);
  let b;
  try { b = await req.json(); } catch { return json({ error: "bad request" }, 400); }
  if (b.website) return json({ ok: true });
  const email = clean(b.email, 120).toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !Array.isArray(b.answers)) return json({ error: "bad request" }, 400);
  const ip = context?.ip || req.headers.get("x-nf-client-connection-ip") || "unknown";
  if (await overLimit("intake:" + ip, 6, 3600e3)) return json({ error: "too many" }, 429);

  const when = new Date().toLocaleDateString("en-US", { timeZone: "America/Los_Angeles", month: "short", day: "numeric", year: "numeric" });
  const lines = b.answers.slice(0, 40)
    .map(([q, a]) => [clean(q, 140), clean(a).replace(/\s*\n+\s*/g, " / ")])
    .filter(([q, a]) => q && a)
    .map(([q, a]) => q.replace(/\s*\(required[^)]*\)\s*$/i, "") + ": " + a);
  const block = `INTAKE FORM (${when}, vlskin.la)\n` + lines.join("\n");

  try {
    const found = await sq("/v2/customers/search", {
      method: "POST",
      body: { query: { filter: { email_address: { exact: email } } }, limit: 1 },
    });
    let c = found.customers?.[0];
    if (!c) {
      const made = await sq("/v2/customers", {
        method: "POST",
        body: {
          idempotency_key: idem(),
          given_name: clean(b.given_name, 60),
          family_name: clean(b.family_name, 60),
          email_address: email,
          phone_number: phoneE164(b.phone) || undefined,
          note: block.slice(0, 4000),
        },
      });
      return json({ ok: true, created: !!made.customer });
    }
    // Newest intake first; keep whatever Vanessa already wrote below it.
    const old = (c.note || "").replace(/INTAKE FORM \([^)]*\)[\s\S]*?(?=\n\n|$)\n*/g, "").trim();
    const note = (block + (old ? "\n\n" + old : "")).slice(0, 4000);
    await sq("/v2/customers/" + c.id, { method: "PUT", body: { note, version: c.version } });
    return json({ ok: true });
  } catch (e) {
    if (e.message === "NOT_CONNECTED") return json({ error: "not connected" }, 503);
    return json({ error: "could not save" }, 502);
  }
};
