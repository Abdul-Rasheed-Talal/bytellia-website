export const WEB3FORMS_ACCESS_KEY = "a2a17065-34ae-4902-912c-05a05543f33c";

export const SITE_URL = "https://bytellia.com";
export const CONTACT_EMAIL = "hello@bytellia.com";
export const WHATSAPP_URL = "https://wa.me/923338054030";

export const BOOK_CALL_MAILTO =
  "mailto:hello@bytellia.com?subject=Book%20a%20free%2045-minute%20video%20consultation&body=Hi%20Bytellia%20team%2C%0A%0AI%20would%20like%20to%20book%20a%20free%2045-minute%20video%20consultation.%0A%0AName%3A%0ABusiness%20%2F%20company%3A%0AWhat%20I%20need%20help%20with%3A%0APreferred%20times%20(please%20give%202-3%20options)%3A%0AMy%20timezone%3A%0A%0AThanks";

export const SOCIAL_LINKS = [
  { name: "Instagram", handle: "@bytelliahq", href: "https://www.instagram.com/bytelliahq" },
  { name: "Threads", handle: "@bytelliahq", href: "https://www.threads.net/@bytelliahq" },
  { name: "X", handle: "@bytelliahq", href: "https://x.com/bytelliahq" },
  { name: "GitHub", handle: "bytelliahq", href: "https://github.com/bytelliahq" },
  { name: "YouTube", handle: "@bytelliahq", href: "https://www.youtube.com/@bytelliahq" },
] as const;

export function contactHref(params?: { type?: string; plan?: string; call?: boolean }): string {
  const qs = new URLSearchParams();
  if (params?.type) qs.set("type", params.type);
  if (params?.plan) qs.set("plan", params.plan);
  if (params?.call) qs.set("call", "1");
  const query = qs.toString();
  return query ? `/contact/?${query}#enquiry` : "/contact/#enquiry";
}
