/**
 * Site-wide config constants.
 *
 * Contact form delivery (cost-free, no backend/database):
 * The form on /contact/ posts to Web3Forms (free tier, 250 submissions/mo),
 * which emails each submission to hello@bytellia.com. The access key is
 * public-by-design — it only routes mail to the verified inbox, it is not
 * a secret and is safe to commit / share in chat.
 *
 * TO ACTIVATE (Abdul, ~2 minutes):
 *   1. Go to https://web3forms.com and enter hello@bytellia.com.
 *   2. Open the verification email in Zoho webmail and confirm.
 *   3. Copy the Access Key Web3Forms shows you.
 *   4. Replace the placeholder below with that key (one-line change).
 *
 * Until the key is inserted, the form gracefully falls back to opening a
 * prefilled email to hello@bytellia.com instead of failing.
 *
 * Spam protection: honeypot field + Web3Forms' built-in spam filter.
 * Cloudflare Turnstile can be added later once a Turnstile site key exists
 * (Web3Forms supports it) — it is intentionally not faked here.
 */
export const WEB3FORMS_ACCESS_KEY = "a2a17065-34ae-4902-912c-05a05543f33c";

export const CONTACT_EMAIL = "hello@bytellia.com";
export const WHATSAPP_URL = "https://wa.me/923338054030";
