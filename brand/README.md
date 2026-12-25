# Bytellia Brand Pack

**Direction 2: Signal Ink** — chosen 2026-12-18.
Ink + paper, one lime signal. *Byte by byte, building big.*

## Quick start

- **Logo on light:** `logo/logo-primary-light.svg`
- **Logo on dark:** `logo/logo-primary-dark.svg`
- **Profile picture (every platform):** `logo/avatar-512.png`
- **Favicon:** `logo/favicon.svg` (+ `icon-16/32/48.png` fallbacks)
- **Link preview:** `logo/og-image.png` (1200 × 630)
- **Website colours/type:** import `tokens.css`, use the semantic variables
  (`--bg`, `--text`, `--signal`, …). Dark mode: `data-theme="dark"` on
  `<html>`, or it follows the OS via `prefers-color-scheme`.
- **Social banners:** `social/` — X, YouTube, GitHub, LinkedIn (future),
  Instagram post template.
- **Email signature:** paste `email-signature.html` into your mail client.
- **Rules:** `brand-guidelines.md` — read §3 before using lime anywhere.

## The one rule to remember

Lime `#65A30D` on light is 3.0:1 — decoration / large text only, **never
body text**. Lime words on light use `#3F6212` (`--signal-text`).
On dark, lime `#A3E635` is 13.1:1 and safe for text.

## Fonts (all OFL, free to embed)

Geist Sans (headings + body, Inter fallback) · Geist Mono (labels/numbers) ·
Noto Nastaliq Urdu (Urdu). SVG wordmarks are live text — outline before
print/production handoff, and install Geist before exporting banner PNGs.

## Regenerating

```sh
python3 scripts/build_brand.py
```

Rebuilds every SVG and PNG from the geometry/palette defined at the top of
the script. PNG text uses Geist if present at `/tmp/geist`, else Inter.

## Identity facts

- Handle: **@bytelliahq** (Instagram, Threads, X, GitHub, YouTube)
- Domain: **bytellia.com** · Email: **hello@bytellia.com**
- Team: Abdul, Ali Raza, Muhammad Imran — Bhakkar, Pakistan
- Products: **[Name] by Bytellia** on subdomains (e.g. QuickCards)
