# Bytellia — root site (Astro)

Signal Ink brand, static Astro build for https://bytellia.com.
Repository: `Bytellia/bytellia-website` (Bytellia GitHub organization).
Astro chosen 2026-12-18 for SEO and content scale: pages and blog posts are files, shared layout/components,
near-zero JavaScript shipped.

## Develop

```bash
npm install
npm run dev      # local dev server
npm run build    # static output in dist/
npm run preview  # preview the production build
```

## Structure

- `src/layouts/BaseLayout.astro` — SEO head (canonical, OG/Twitter, JSON-LD
  Organization/WebSite/BlogPosting), theme-init script, Header/Footer, theme toggle.
- `src/components/Header.astro`, `Footer.astro` — nav, logo, socials (@bytelliahq).
- `src/pages/` — index, products, about, contact, privacy, terms, 404, blog, rss.xml.
- `src/content/blog/` — blog posts (Markdown). Schema in `src/content.config.ts`.
- `src/styles/global.css` — Signal Ink tokens + site styles.
- `public/` — favicon, icons, og-image, manifest, robots.txt, `_headers`.

## Add a blog post

Create `src/content/blog/my-post-slug.md`:

```markdown
---
title: "Post title"
description: "One or two sentences for search results and social cards."
pubDate: 2026-12-25
author: "Abdul Rasheed Talal"
tags: ["quickcards"]
draft: false
---

Post body in Markdown. Internal links like [products](/products/) and
external links are fine. Set `draft: true` to hide a post from the
index, RSS and sitemap.
```

The slug is the filename; the URL becomes `/blog/my-post-slug/`.
Sitemap and RSS update automatically on build.

## Add a page

Create `src/pages/new-page.astro`, wrap content in `BaseLayout` with a unique
`title` and `description`, and link it from Header/Footer if it belongs in nav.
URLs use trailing slashes (`/new-page/`).

## Deploy (Cloudflare Workers, root domain)

Option A — Git-connected (recommended): push this folder to a GitHub repo,
then Cloudflare dashboard → Workers & Pages → Create → connect the repo.
Build command: `npm run build`. Deploy command: `npx wrangler deploy`.
`wrangler.jsonc` already serves `./dist` with trailing-slash handling and the
404 page.

Option B — manual: `npm run build && npx wrangler deploy` (after
`wrangler login` with the bytellia@gmail.com Cloudflare account).

Then: Worker → Settings → Domains & Routes → add custom domains
`bytellia.com` and `www.bytellia.com` (add a www→apex 301 redirect rule).
Remove old parking/www DNS records if prompted. The `quickcards` subdomain
is a separate Worker and is unaffected.

After deploy: verify https://bytellia.com, /products/, /about/, /blog/,
/contact/, /privacy/, /terms/, favicon, dark toggle and mobile nav; submit
`https://bytellia.com/sitemap-index.xml` in Google Search Console.

## Contact form (cost-free, no backend)

`/contact/` has a project-enquiry form that posts to
[Web3Forms](https://web3forms.com) (free tier: 250 submissions/month),
which emails each submission to hello@bytellia.com. No backend, no
database, nothing stored on this site. Spam protection is a honeypot
field plus Web3Forms' built-in filter; Cloudflare Turnstile can be added
later once a Turnstile site key exists.

Activation (one time, ~2 minutes):

1. Go to web3forms.com and enter `hello@bytellia.com`.
2. Confirm via the verification email in Zoho webmail.
3. Copy the Access Key (public-by-design, safe to commit).
4. Set `WEB3FORMS_ACCESS_KEY` in `src/data/site.ts` to that key.

Until the key is set, the form falls back to opening a prefilled email to
hello@bytellia.com, so enquiries are never lost. On success it redirects
to `/thank-you/` (noindex, excluded from the sitemap). Note
`public/_headers` allows `https://api.web3forms.com` in CSP
`connect-src`/`form-action` for this.

## AdSense note

`public/_headers` sets a strict Content-Security-Policy that will block
Google AdSense scripts/frames. When AdSense is approved (guardian holder,
applied on the root domain), extend the CSP for Google ad domains
(`pagead2.googlesyndication.com`, `googleads.g.doubleclick.net`,
`tpc.googlesyndication.com`, etc.) and re-test. Do not add popunder/push
networks (Monetag/Adsterra) on this domain — they conflict with Google policy.
