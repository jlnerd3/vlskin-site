// Called by Vanessa's Google Apps Script right after it builds a client's intake Doc.
// Puts two fields on the client's Square profile: "Intake form" (link to the Doc) and
// "Review before treatment" (the warnings). Protected by a shared key (env INTAKE_KEY).
// POST { email, given_name, family_name, phone, doc_url, answers: [[question, answer], ...] }   header: x-intake-key
import crypto from "node:crypto";
import { json, sq, idem } from "./lib/square.mjs";
import { formatIntake } from "./lib/intakefmt.mjs";

const STR = "https://developer-production-s.squarecdn.com/schemas/v1/common.json#squareup.common.String";
// One field (Square's dashboard shows only one custom field here): warnings first, then a short link.
const FIELDS = [
  { key: "intake_form", name: "Intake form", description: "Warnings + link to the client's full intake form (Google Doc)" },
];
const clean = (s, n) => String(s || "").replace(/[\u0000-\u001f]/g, " ").trim().slice(0, n);
function phoneE164(p) {
  const d = String(p || "").replace(/\D/g, "");
  if (d.length === 10) return "+1" + d;
  if (d.length === 11 && d[0] === "1") return "+" + d;
  return null;
}
function keyOk(given) {
  const want = process.env.INTAKE_KEY || "";
  if (want.length < 20 || !given) return false;
  const a = Buffer.from(String(given)), b = Buffer.from(want);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

let defsReady = false;
async function ensureDefinitions() {
  if (defsReady) return;
  for (const f of FIELDS) {
    try {
      await sq("/v2/customers/custom-attribute-definitions/" + f.key);
    } catch (e) {
      if (e.status !== 404) throw e;
      await sq("/v2/customers/custom-attribute-definitions", {
        method: "POST",
        body: {
          idempotency_key: idem(),
          custom_attribute_definition: { ...f, schema: { $ref: STR }, visibility: "VISIBILITY_READ_WRITE_VALUES" },
        },
      });
    }
  }
  defsReady = true;
}

export default async (req) => {
  if (req.method !== "POST") return json({ error: "method" }, 405);
  if (!keyOk(req.headers.get("x-intake-key"))) return json({ error: "forbidden" }, 403);
  let b;
  try { b = await req.json(); } catch { return json({ error: "bad request" }, 400); }
  const email = clean(b.email, 120).toLowerCase();
  const doc = clean(b.doc_url, 300);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !/^https:\/\/docs\.google\.com\//.test(doc))
    return json({ error: "bad request" }, 400);
  const qa = (Array.isArray(b.answers) ? b.answers : []).slice(0, 40)
    .map(([q, a]) => [clean(q, 200), clean(a, 300).replace(/\s*\n+\s*/g, " / ")]);
  const { review, parts } = formatIntake(qa);
  const m = doc.match(/(?:\/d\/|[?&]id=)([\w-]{20,})/);
  const link = m ? "vlskin.la/f/" + m[1] : doc;
  const when = new Date().toLocaleDateString("en-US", { timeZone: "America/Los_Angeles", month: "short", day: "numeric", year: "numeric" });
  const head = review.length ? "⚠ REVIEW BEFORE TREATMENT: " + review.join("; ") : "✓ Nothing flagged for review";
  let value = [head, "", ...parts.map(([l, a]) => l + ": " + a), "", "Submitted " + when + " · Full form: " + link].join("\n");
  if (value.length > 1000) value = value.slice(0, 990) + "…";

  try {
    await ensureDefinitions();
    const found = await sq("/v2/customers/search", {
      method: "POST",
      body: { query: { filter: { email_address: { exact: email } } }, limit: 1 },
    });
    let id = found.customers?.[0]?.id;
    if (!id) {
      const made = await sq("/v2/customers", {
        method: "POST",
        body: {
          idempotency_key: idem(),
          given_name: clean(b.given_name, 60) || undefined,
          family_name: clean(b.family_name, 60) || undefined,
          email_address: email,
          phone_number: phoneE164(b.phone) || undefined,
        },
      });
      id = made.customer.id;
    }
    await sq(`/v2/customers/${id}/custom-attributes/intake_form`, {
      method: "POST",
      body: { custom_attribute: { value }, idempotency_key: idem() },
    });
    return json({ ok: true, customer: id });
  } catch (e) {
    if (e.message === "NOT_CONNECTED") return json({ error: "not connected" }, 503);
    return json({ error: "could not save", detail: String(e.message).slice(0, 200) }, 502);
  }
};
