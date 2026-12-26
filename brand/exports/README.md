# Bytellia logo exports (PNG/JPG)

Raster exports of the SVG brand pack, for platforms that reject SVG
(profile pictures, banners, documents). Regenerate any time from the
repo root: `node brand/scripts/export-png.mjs`

Signal Ink: ink `#0A0A0A`, paper `#FAFAF9`, lime `#A3E635`.
Ink-on-lime always; never white text on lime.

## Which file where

| Use | File |
|---|---|
| Instagram / Threads profile | `avatar-ink-1024.png` (or `-512`) |
| LinkedIn company logo | `avatar-ink-512.png` (min 300×300) |
| X profile | `avatar-ink-400.png` |
| YouTube channel picture | `avatar-ink-1024.png` (min 800×800) |
| WhatsApp Business profile | `avatar-ink-512.png` or `avatar-ink-1024.jpg` |
| GitHub org avatar | `avatar-ink-512.png` |
| Google Business Profile logo | `avatar-ink-512.png` |
| Bright avatar variant | `avatar-lime-*.png` (ink mark on lime) |
| Light avatar variant | `avatar-paper-*.png` (ink mark on paper) |
| Logo on dark background | `logo-on-dark-2048.png` (transparent) / `-2048.jpg` (ink bg) |
| Logo on light background | `logo-on-light-2048.png` (transparent) / `-2048.jpg` (paper bg) |
| Single-colour print/stamp | `logo-mono-black-*.png`, `logo-mono-white-*.png` |
| Mark only (transparent) | `mark-on-dark-1024.png`, `mark-on-light-1024.png` |
| Favicon / app icon | `favicon-512.png`, `favicon-192.png`, `favicon-32.png` |
| GitHub social preview | `github-banner.png` (1280×640) |
| LinkedIn cover | `linkedin-banner.png` (1584×396) |
| X header | `x-banner.png` (1500×500) |
| YouTube banner | `youtube-banner.png` (2560×1440) |
| Instagram post template | `instagram-post-template.png` (1080×1080) |

Avatar mark sits inside the centre ~58% of the canvas, so circular
crops on every platform keep it fully visible. Lockups are 2048/1024 px
wide, transparent PNG unless marked JPG. Wordmark renders in Geist 600
with Inter fallback, matching the source SVGs.
