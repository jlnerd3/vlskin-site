// Public settings the booking page needs for Square's card form (not secret).
import { json, LOCATION_ID } from "./lib/square.mjs";

export default async () => {
  if (!process.env.SQUARE_APP_ID) return json({ error: "not configured" }, 503);
  return json({ appId: process.env.SQUARE_APP_ID, locationId: LOCATION_ID });
};
