// Connect Vanessa's Square account to the website (one time).
//   /.netlify/functions/square-oauth?start=1  -> sends her to Square to approve
//   Square redirects back here with ?code=...  -> tokens are saved to Netlify Blobs
// The tokens are never shown on screen.
import { API, SCOPES, exchangeCode, saveTokens, savedTokens, ownsLocation, sign, verify } from "./lib/square.mjs";

const esc = (s) => String(s || "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const page = (title, msg) =>
  new Response(
    `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${title}</title>
<body style="font-family:-apple-system,system-ui,sans-serif;background:#f6f1ec;color:#2b2220;display:grid;place-items:center;min-height:100vh;margin:0">
<div style="max-width:440px;padding:40px;background:#fff;border-radius:10px;text-align:center"><h1 style="font-weight:400">${title}</h1><p>${msg}</p><p><a href="/" style="color:#2b2220">Back to VL Skin</a></p></div>`,
    { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } }
  );

export default async (req) => {
  const u = new URL(req.url);
  if (!process.env.SQUARE_APP_ID || !process.env.SQUARE_APP_SECRET)
    return page("Not set up yet", "SQUARE_APP_ID and SQUARE_APP_SECRET still need to be added in Netlify.");
  if (u.searchParams.get("start")) {
    const q = new URLSearchParams({
      client_id: process.env.SQUARE_APP_ID,
      scope: SCOPES.join(" "),
      state: sign(String(Date.now())),
    });
    return Response.redirect(API + "/oauth2/authorize?" + q, 302);
  }
  if (u.searchParams.get("error")) return page("Not connected", "Square said: " + esc(u.searchParams.get("error_description")));
  if (!verify(u.searchParams.get("state"))) return page("Link expired", "Please start again from the connect link.");
  try {
    const t = await exchangeCode(u.searchParams.get("code"));
    // Only VL Skin's own Square account may connect: it must own the studio's location,
    // and once connected, no other merchant can replace it.
    const prev = await savedTokens();
    if (!(await ownsLocation(t.access_token)) || (prev?.merchant_id && prev.merchant_id !== t.merchant_id))
      return page("Wrong Square account", "This isn't VL Skin's Square account, so nothing was changed.");
    await saveTokens(t);
    return page("Square is connected", "Online booking on vlskin.la can now read Vanessa's calendar and take bookings.");
  } catch (e) {
    return page("Something went wrong", "Square didn't accept the connection. Please try again.");
  }
};
