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
  // Square shows the note as one paragraph (it drops line breaks), so use short labels,
  // a "REVIEW" line first, and clear separators.
  const qa = b.answers.slice(0, 40)
    .map(([q, a]) => [clean(q, 200).replace(/\s*\(required[^)]*\)\s*$/i, ""), clean(a).replace(/\s*\n+\s*/g, " / ")])
    .filter(([q, a]) => q && a);
  const NONE = /^(no|none|n\/?a|nope|nothing|not that i know( of)?|-|—)\.?$/i;
  const LABELS = [
    [/first name/i, null], [/last name/i, null], [/^email/i, null],
    [/^phone/i, "Phone"], [/describe your skin|skin type/i, "Skin type"],
    [/concerns|help with/i, "Wants help with"], [/routine/i, "Routine"],
    [/recent.*treatment/i, "Recent treatments", "nonempty", "Recent treatments"],
    [/retinoid/i, "Retinoid (7 days)", /^(yes|not sure)/i, "Retinoid in last 7 days"],
    [/accutane/i, "Accutane (6 months)", /^yes/i, "Accutane"],
    [/allerg/i, "Allergies", "nonempty", "Allergies"],
    [/medication|supplement|prescription/i, "Medications"],
    [/pregnan/i, "Pregnant/TTC/breastfeeding", /^yes/i, "Pregnant/TTC/breastfeeding"],
    [/heart|pacemaker|implant/i, "Heart/implant/device", "nonempty", "Heart/implant/device"],
    [/medical condition/i, "Medical conditions", "nonempty", "Medical conditions"],
    [/sun|tanning/i, "Sun/tanning"], [/photo|video/i, "Photo permission"],
    [/signature/i, "Signed"], [/consent/i, "Consent"],
  ];
  const review = [], parts = [];
  for (const [q, a] of qa) {
    const m = LABELS.find(([re]) => re.test(q));
    if (m && m[1] === null) continue;
    parts.push((m ? m[1] : q.replace(/\?$/, "")) + ": " + a);
    if (m && m[2] && (m[2] === "nonempty" ? !NONE.test(a) : m[2].test(a)))
      review.push(m[3] + (m[2] === "nonempty" ? " (" + a.slice(0, 80) + ")" : ""));
  }
  const block = `INTAKE FORM (${when}, vlskin.la) ` +
    (review.length ? "⚠ REVIEW BEFORE TREATMENT: " + review.join("; ") + ". " : "Nothing flagged for review. ") +
    "ANSWERS ▸ " + parts.join(" ▸ ") + " ▸ Full form: Google Drive, VL Skin — Client Intake Forms.";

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
