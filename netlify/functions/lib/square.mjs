// Shared Square helpers for the VL Skin booking functions.
// Secrets live in Netlify environment variables, never in this repo:
//   SQUARE_APP_ID, SQUARE_APP_SECRET
// The OAuth refresh/access token is stored in Netlify Blobs (store "square", key "oauth")
// by the square-oauth function after Vanessa connects her Square account.
import { getStore } from "@netlify/blobs";
import crypto from "node:crypto";

export const LOCATION_ID = "LF4TMKNX3GC0X";
export const API = "https://connect.squareup.com";
export const VERSION = "2025-01-23";
export const SCOPES = [
  "APPOINTMENTS_READ", "APPOINTMENTS_WRITE", "APPOINTMENTS_BUSINESS_SETTINGS_READ",
  "CUSTOMERS_READ", "CUSTOMERS_WRITE", "PAYMENTS_READ", "PAYMENTS_WRITE",
  "ITEMS_READ", "MERCHANT_PROFILE_READ",
];

export const json = (body, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { "content-type": "application/json", "cache-control": "no-store" },
  });

const store = () => getStore("square");

// Tokens currently saved, or null.
export async function savedTokens() {
  return await store().get("oauth", { type: "json" });
}

// Does this access token belong to the account that owns VL Skin's location?
export async function ownsLocation(token) {
  const r = await fetch(API + "/v2/locations/" + LOCATION_ID, {
    headers: { authorization: "Bearer " + token, "square-version": VERSION },
  });
  return r.ok;
}

// Simple per-visitor limit, stored in Blobs. Returns true when over the limit.
export async function overLimit(key, max, windowMs) {
  const s = getStore("ratelimit");
  const k = crypto.createHash("sha256").update(key).digest("hex").slice(0, 32);
  const now = Date.now();
  const hits = ((await s.get(k, { type: "json" })) || []).filter((t) => now - t < windowMs);
  hits.push(now);
  await s.setJSON(k, hits);
  return hits.length > max;
}

export async function saveTokens(t) {
  await store().setJSON("oauth", {
    access_token: t.access_token,
    refresh_token: t.refresh_token,
    expires_at: t.expires_at,
    merchant_id: t.merchant_id,
  });
}

async function oauthToken(body) {
  const r = await fetch(API + "/oauth2/token", {
    method: "POST",
    headers: { "content-type": "application/json", "Square-Version": VERSION },
    body: JSON.stringify({
      client_id: process.env.SQUARE_APP_ID,
      client_secret: process.env.SQUARE_APP_SECRET,
      ...body,
    }),
  });
  const j = await r.json();
  if (!r.ok) throw new Error("Square OAuth error: " + JSON.stringify(j.errors || j));
  return j;
}

export const exchangeCode = (code) => oauthToken({ code, grant_type: "authorization_code" });

let cached = null;
export async function accessToken() {
  if (cached && Date.parse(cached.expires_at) - Date.now() > 3600e3) return cached.access_token;
  const t = await store().get("oauth", { type: "json" });
  if (!t) throw new Error("NOT_CONNECTED");
  if (Date.parse(t.expires_at) - Date.now() > 24 * 3600e3) { cached = t; return t.access_token; }
  const n = await oauthToken({ refresh_token: t.refresh_token, grant_type: "refresh_token" });
  const merged = { ...t, ...n, refresh_token: n.refresh_token || t.refresh_token };
  await saveTokens(merged);
  cached = merged;
  return merged.access_token;
}

export async function sq(path, { method = "GET", body } = {}) {
  const r = await fetch(API + path, {
    method,
    headers: {
      authorization: "Bearer " + (await accessToken()),
      "content-type": "application/json",
      "Square-Version": VERSION,
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) {
    const e = new Error((j.errors && j.errors.map((x) => x.detail || x.code).join("; ")) || "Square error " + r.status);
    e.status = r.status; e.errors = j.errors;
    throw e;
  }
  return j;
}

// The IDs on vlskin.la are the ones in Square's booking-site URLs. Resolve each to a
// bookable service variation (id + version), whether it is an item or a variation id.
const varCache = new Map();
export async function variation(id) {
  if (varCache.has(id)) return varCache.get(id);
  const { object } = await sq("/v2/catalog/object/" + encodeURIComponent(id));
  let v = object;
  if (object.type === "ITEM") v = object.item_data.variations[0];
  const out = { id: v.id, version: v.version, minutes: Math.round((v.item_variation_data?.service_duration || 0) / 60000) };
  varCache.set(id, out);
  return out;
}

// Vanessa's add-on services in Square, keyed the way the booking page names them.
const ADDON_KEYS = [["led", /led/i], ["nano", /nano/i], ["hf", /high\s*freq/i], ["micro", /microderm/i], ["oxy", /oxygen/i]];
let addonCache = null;
export async function addons() {
  if (addonCache) return addonCache;
  const r = await sq("/v2/catalog/search-catalog-items", {
    method: "POST",
    body: { text_filter: "Add-on", product_types: ["APPOINTMENTS_SERVICE"], limit: 50 },
  });
  const out = {};
  for (const it of r.items || []) {
    const name = it.item_data?.name || "";
    if (!/add-?on/i.test(name)) continue;
    const key = ADDON_KEYS.find(([, re]) => re.test(name))?.[0];
    const v = it.item_data?.variations?.[0];
    if (key && v && !out[key])
      out[key] = { id: v.id, version: v.version, minutes: Math.round((v.item_variation_data?.service_duration || 0) / 60000) };
  }
  addonCache = out;
  return out;
}

// Signed, expiring "state" for the OAuth connect link, so only a link we issued can finish it.
export function sign(payload) {
  const h = crypto.createHmac("sha256", process.env.SQUARE_APP_SECRET || "x").update(payload).digest("hex").slice(0, 32);
  return payload + "." + h;
}
export function verify(state) {
  const i = (state || "").lastIndexOf(".");
  if (i < 0) return false;
  const payload = state.slice(0, i);
  if (sign(payload) !== state) return false;
  return Date.now() - Number(payload) < 15 * 60e3;
}

export const idem = () => crypto.randomUUID();

// Find a client by email, then by phone (E.164), so a different email on the intake or a
// repeat booking still lands on the same Square profile. Returns the customer or null.
export async function findCustomer(email, phoneE164) {
  const tries = [];
  if (email) tries.push({ email_address: { exact: email } });
  if (phoneE164) tries.push({ phone_number: { exact: phoneE164 } });
  for (const filter of tries) {
    const r = await sq("/v2/customers/search", { method: "POST", body: { query: { filter }, limit: 1 } });
    if (r.customers?.length) return r.customers[0];
  }
  return null;
}
