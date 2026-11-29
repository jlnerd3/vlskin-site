// Open times for one facial (plus any add-ons), straight from Vanessa's Square calendar.
// GET ?service=<id>&start=YYYY-MM-DD&end=YYYY-MM-DD[&addons=led,hf][&extra=<add-on minutes>]
// Add-ons are their own short services in Square, booked right after the facial, so Square
// only offers times where the facial and every add-on fit back to back.
import { json, sq, variation, addons, LOCATION_ID } from "./lib/square.mjs";

const ID = /^[A-Z0-9]{10,40}$/;
const DAY = /^\d{4}-\d{2}-\d{2}$/;
const KEYS = new Set(["led", "nano", "hf", "micro", "oxy"]);

async function search(from, to, filters) {
  const r = await sq("/v2/bookings/availability/search", {
    method: "POST",
    body: {
      query: {
        filter: {
          start_at_range: { start_at: from.toISOString(), end_at: to.toISOString() },
          location_id: LOCATION_ID,
          segment_filters: filters,
        },
      },
    },
  });
  return r.availabilities || [];
}

export default async (req) => {
  const u = new URL(req.url);
  const service = u.searchParams.get("service");
  const start = u.searchParams.get("start");
  const end = u.searchParams.get("end");
  if (!ID.test(service || "") || !DAY.test(start || "") || !DAY.test(end || "")) return json({ error: "bad request" }, 400);
  const wanted = [...new Set((u.searchParams.get("addons") || "").split(",").filter((k) => KEYS.has(k)))];
  try {
    const v = await variation(service);
    // Square takes at most 32 days per search and only future times.
    let from = new Date(start + "T00:00:00-08:00");
    const soonest = new Date(Date.now() + 5 * 60e3);
    if (from < soonest) from = soonest;
    let to = new Date(end + "T23:59:59-08:00");
    if (to - from > 31 * 864e5) to = new Date(from.getTime() + 31 * 864e5);
    if (to <= from) return json({ slots: [] });

    let list = null, via = "facial";
    if (wanted.length) {
      try {
        const A = await addons();
        if (wanted.every((k) => A[k])) {
          list = await search(from, to, [{ service_variation_id: v.id }, ...wanted.map((k) => ({ service_variation_id: A[k].id }))]);
          via = "addons";
        } else via = "missing:" + wanted.filter((k) => !A[k]).join(",") + " have:" + Object.keys(A).join(",");
      } catch (e) { list = null; via = "error:" + String(e.message).slice(0, 160); }
    }
    if (!list) {
      // Fallback: facial alone, keeping only starts where the add-on minutes also fit
      // (Square lists starts every 30 minutes, so the following starts must be open too).
      const all = await search(from, to, [{ service_variation_id: v.id }]);
      const extra = Math.min(120, Math.max(0, parseInt(u.searchParams.get("extra") || "0", 10) || 0));
      const open = new Set(all.map((a) => Date.parse(a.start_at)));
      const steps = Math.ceil(extra / 30);
      list = all.filter((a) => {
        const t = Date.parse(a.start_at);
        for (let i = 1; i <= steps; i++) if (!open.has(t + i * 30 * 60e3)) return false;
        return true;
      });
    }
    const slots = list.map((a) => ({
      start_at: a.start_at,
      team_member_id: a.appointment_segments?.[0]?.team_member_id,
      service_variation_version: a.appointment_segments?.[0]?.service_variation_version,
      segments: (a.appointment_segments || []).map((g) => ({
        service_variation_id: g.service_variation_id,
        service_variation_version: g.service_variation_version,
        team_member_id: g.team_member_id,
        duration_minutes: g.duration_minutes,
      })),
    }));
    return new Response(JSON.stringify({ slots, via }), {
      headers: { "content-type": "application/json", "cache-control": "public, max-age=60" },
    });
  } catch (e) {
    if (e.message === "NOT_CONNECTED") return json({ error: "not connected" }, 503);
    return json({ error: "availability unavailable" }, 502);
  }
};
