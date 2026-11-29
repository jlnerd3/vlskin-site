// Open times for one facial, straight from Vanessa's Square calendar.
// GET ?service=<id>&start=YYYY-MM-DD&end=YYYY-MM-DD[&extra=<add-on minutes>]
// With add-ons, a start time is only offered when the facial plus the add-on minutes fit:
// Square lists times every 30 minutes, so the following 30-minute starts must be open too.
import { json, sq, variation, LOCATION_ID } from "./lib/square.mjs";

const ID = /^[A-Z0-9]{10,40}$/;
const DAY = /^\d{4}-\d{2}-\d{2}$/;

export default async (req) => {
  const u = new URL(req.url);
  const service = u.searchParams.get("service");
  const start = u.searchParams.get("start");
  const end = u.searchParams.get("end");
  if (!ID.test(service || "") || !DAY.test(start || "") || !DAY.test(end || "")) return json({ error: "bad request" }, 400);
  try {
    const v = await variation(service);
    // Square takes at most 32 days per search and only future times.
    let from = new Date(start + "T00:00:00-08:00");
    const soonest = new Date(Date.now() + 5 * 60e3);
    if (from < soonest) from = soonest;
    let to = new Date(end + "T23:59:59-08:00");
    if (to - from > 31 * 864e5) to = new Date(from.getTime() + 31 * 864e5);
    if (to <= from) return json({ slots: [] });
    const r = await sq("/v2/bookings/availability/search", {
      method: "POST",
      body: {
        query: {
          filter: {
            start_at_range: { start_at: from.toISOString(), end_at: to.toISOString() },
            location_id: LOCATION_ID,
            segment_filters: [{ service_variation_id: v.id }],
          },
        },
      },
    });
    const extra = Math.min(120, Math.max(0, parseInt(u.searchParams.get("extra") || "0", 10) || 0));
    const all = r.availabilities || [];
    const open = new Set(all.map((a) => Date.parse(a.start_at)));
    const steps = Math.ceil(extra / 30);
    const fits = (a) => {
      const t = Date.parse(a.start_at);
      for (let i = 1; i <= steps; i++) if (!open.has(t + i * 30 * 60e3)) return false;
      return true;
    };
    const slots = all.filter(fits).map((a) => ({
      start_at: a.start_at,
      team_member_id: a.appointment_segments?.[0]?.team_member_id,
      service_variation_version: a.appointment_segments?.[0]?.service_variation_version,
    }));
    return new Response(JSON.stringify({ slots }), {
      headers: { "content-type": "application/json", "cache-control": "public, max-age=60" },
    });
  } catch (e) {
    if (e.message === "NOT_CONNECTED") return json({ error: "not connected" }, 503);
    return json({ error: "availability unavailable" }, 502);
  }
};
