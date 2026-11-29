// Short labels + review flags for intake answers (works for both the website's and the
// Google Form's question wording).
const NONE = /^(no|none|n\/?a|nope|nothing|not that i know( of)?|-|—)\.?$/i;
const LABELS = [
  [/first name/i, null], [/last name/i, null], [/^email/i, null], [/^phone/i, null],
  [/describe your skin|skin type/i, "Skin type"],
  [/concerns|help with/i, "Wants help with"], [/routine/i, "Routine"],
  [/recent.*treatment/i, "Recent treatments", "nonempty", "Recent treatments"],
  [/retinoid/i, "Retinoid (last 7 days)", /^(yes|not sure)/i, "Retinoid in last 7 days"],
  [/accutane/i, "Accutane (last 6 months)", /^yes/i, "Accutane"],
  [/allerg/i, "Allergies", "nonempty", "Allergies"],
  [/medication|supplement|prescription/i, "Medications"],
  [/pregnan/i, "Pregnant/TTC/breastfeeding", /^yes/i, "Pregnant/TTC/breastfeeding"],
  [/heart|pacemaker|implant/i, "Heart/implant/device", "nonempty", "Heart/implant/device"],
  [/medical condition/i, "Medical conditions", "nonempty", "Medical conditions"],
  [/sun|tanning/i, "Sun/tanning"], [/photo|video/i, "Photo permission"],
  [/signature/i, "Signed"], [/consent/i, null],
];
export function formatIntake(qa) {
  const review = [], parts = [];
  for (const [q, a] of qa) {
    if (!q || !a) continue;
    const m = LABELS.find(([re]) => re.test(q));
    if (m && m[1] === null) continue;
    parts.push([m ? m[1] : q.replace(/\?$/, ""), a]);
    if (m && m[2] && (m[2] === "nonempty" ? !NONE.test(a) : m[2].test(a)))
      review.push(m[3] + (m[2] === "nonempty" ? " (" + a.slice(0, 80) + ")" : ""));
  }
  return { review, parts };
}
