# Bytellia — Brand Guidelines

**Direction 2: Signal Ink**, chosen by Abdul on 2026-12-18.
Tagline: **Byte by byte, building big.**
Handle everywhere: **@bytelliahq** · Domain: **bytellia.com** · Email: **hello@bytellia.com**

---

## 1. The idea

Bytellia is a small team in Bhakkar building small, useful software tools.
The identity says exactly that and nothing more:

- **Ink and paper first.** Near-black on warm off-white (and the reverse in
  dark mode). No gradients, no decoration for its own sake. It reads as
  engineering, not marketing.
- **One signal.** A single lime accent — the "lit bit" — used sparingly to
  mark what's live, active, or important. If everything is lime, nothing is
  a signal.
- **The mark is a `b` made of bytes.** A stem plus two stacked blocks; the
  top block is offset and lit lime. Small pieces, assembled properly — the
  same way the products are built.

Signal Ink is deliberately quiet. The work is the loud part.

## 2. Logo

### Construction

The icon lives on a 48 × 48 grid:

| Part | Geometry (x, y, w, h, radius) | Colour |
|---|---|---|
| Stem | 8, 7, 7, 34, r2 | ink |
| Top byte-block (offset, lit) | 19, 7, 17, 13, r3 | signal lime |
| Bottom byte-block | 17, 24, 20, 17, r3 | ink |

The wordmark is lowercase **bytellia** in Geist SemiBold (600), tight
tracking (−0.03em), sitting to the right of the icon. In the supplied SVGs
the wordmark is a live `<text>` element — **outline it** (convert to paths)
before print or any production handoff where Geist may not be installed.

### Variants

| File | Use |
|---|---|
| `logo/logo-primary-light.svg` | Default lockup on light backgrounds |
| `logo/logo-primary-dark.svg` | Default lockup on dark backgrounds |
| `logo/icon.svg` / `logo/icon-dark.svg` | Icon alone (app icons, favicons, tight spaces) |
| `logo/logo-mono-black.svg` / `logo/logo-mono-white.svg` | Single-colour: print, stamps, watermarks, partner pages |
| `logo/favicon.svg` + `icon-16/32/48.png` | Browser favicon (dark rounded square) |
| `logo/icon-180/192/512.png` | Apple touch icon / PWA (full-bleed; platform masks it) |
| `logo/avatar.svg` + `avatar-512.png` | Social profile picture (dark square, circular-crop safe) |
| `logo/og-image.png` | Default link-preview image, 1200 × 630 |

### Clear space

Keep clear space of **x** on all sides, where **x = the stem width**
(7 units on the 48 grid, i.e. about 15% of icon height). Nothing — text,
edges, other logos — enters that zone.

### Minimum sizes

- Lockup: **88 px** wide on screen, **24 mm** in print. Below that, use the icon.
- Icon: **16 px** on screen (favicon artwork is padded for this), **6 mm** in print.
- Never scale the lockup non-proportionally to fit a slot; crop the layout instead.

### Do / Don't

**Do**

- Use the light lockup on light, dark lockup on dark; mono when colour isn't possible.
- Give it the clear space above; let it sit quietly in a corner.
- Use the avatar artwork as-is for every profile picture, so the mark is identical everywhere.

**Don't**

- Don't recolour the blocks, swap which block is lime, or add outlines, shadows, or gradients.
- Don't rotate, stretch, condense, or re-space the icon and wordmark.
- Don't set the wordmark in another font, capitalise it ("Bytellia" in prose is fine; the logo is lowercase), or add ".com" to the lockup.
- Don't place the light lockup on a photo or busy background — use a solid ink/paper panel or the mono white version on a darkened image.
- Don't use the lime block alone as a logo; it's part of the mark, not a separate symbol.

## 3. Colour

Semantic tokens live in `tokens.css` (`--bg`, `--surface`, `--text`,
`--muted`, `--primary`, `--on-primary`, `--signal`, `--signal-text`,
`--on-signal`, `--border`).
Always use the token, never a raw hex, in product code.

### Light

| Token | Hex | Contrast on `--bg` | Use |
|---|---|---|---|
| `--bg` | `#FAFAF9` | — | Page background |
| `--surface` | `#FFFFFF` | — | Cards, panels |
| `--text` | `#0A0A0A` | 19:1 | Body text, headings |
| `--muted` | `#525252` | 7.5:1 | Secondary text |
| `--primary` | `#0A0A0A` | — | Primary buttons, key UI |
| `--on-primary` | `#FAFAF9` | 19:1 on `--primary` | **Text on primary buttons — always this token** |
| `--on-signal` | `#0A0A0A` | 6.4:1 on `--signal` | Text on a lime fill (ink; white is 3.1:1, never) |
| `--signal` | `#65A30D` | 3.0:1 | **Large text / UI graphics / decoration only** |
| `--signal-text` | `#3F6212` | 6.8:1 | Lime-family **text** on light (links, labels) |
| `--border` | `#E7E5E4` | — | Hairlines, dividers |

### Dark

| Token | Hex | Contrast on `--bg` | Use |
|---|---|---|---|
| `--bg` | `#0A0A0A` | — | Page background |
| `--surface` | `#171717` | — | Cards, panels |
| `--text` | `#FAFAF9` | 19:1 | Body text, headings |
| `--muted` | `#A3A3A3` | 7.9:1 | Secondary text |
| `--primary` | `#FAFAF9` | — | Primary buttons, key UI |
| `--on-primary` | `#0A0A0A` | 19:1 on `--primary` | **Text on primary buttons — always this token** |
| `--on-signal` | `#0A0A0A` | 13.1:1 on `--signal` | Text on a lime fill |
| `--signal` | `#A3E635` | 13.1:1 | Signal accent — text-safe on dark |
| `--signal-text` | `#A3E635` | 13.1:1 | Same as `--signal` on dark |
| `--border` | `#262626` | — | Hairlines, dividers |

### Usage rules

1. **Lime is never body text on light.** `#65A30D` at 3.0:1 fails for small
   text. For lime-coloured words on light, use `--signal-text` `#3F6212`.
   On dark, `#A3E635` is 13.1:1 and fine for text.
2. **One signal per view.** A lime rule, a live dot, one highlighted number —
   pick the thing that matters. Primary actions stay ink/paper; lime is not
   the default button colour.
3. **Ink on lime, paper on ink.** Text on a lime fill is always ink
   (`--on-signal` `#0A0A0A`, 6.4:1 on light lime, 13.1:1 on dark lime);
   white on `#65A30D` is 3.1:1 and is never used. Primary-button text is
   always `--on-primary` (19:1 both themes) — never `--muted` or `--text`,
   and nav-link styles must not override button text colour (scope them
   `:not(.btn)`; this exact bug shipped once, 2026-12-18).
4. No new colours without a reason. Status colours (error/success) in
   products are functional, kept muted, and never used as brand decoration.

## 4. Typography

All fonts are open-licensed (OFL) — no licence cost, safe to embed.

| Role | Font | Weights |
|---|---|---|
| Headings + body | **Geist Sans** (fallback: Inter, then system sans) | 400 body, 500 UI, 600 headings/wordmark |
| Labels, numbers, code | **Geist Mono** | 400, 500 |
| Urdu | **Noto Nastaliq Urdu** | 400, 700 |

Scale (from `tokens.css`, 1.25 ratio on a 16 px base):
12 / 14 / 16 / 18 / 20 / 24 / 30 / 36 / 48 / 60 px
(`--text-xs` … `--text-6xl`).

Rules:

- Headings: Geist 600, tight tracking (−0.03em at display sizes), sentence case.
- Body: Geist 400, 16 px minimum, line-height 1.6.
- Labels/eyebrows: Geist Mono, uppercase, letter-spacing 0.12em, 12 px —
  e.g. `BYTELLIA — BHAKKAR, PAKISTAN`. Numbers in tables/data: Geist Mono.
- Urdu text: Noto Nastaliq Urdu with line-height ≈ 2.2 (Nastaliq is tall;
  cramped leading clips it). Never fake Urdu with a Latin font.
- Bold (700) is sparing. If everything is bold, nothing is.

## 5. Voice

**Byte by byte, building big.** That sentence is the voice: plain, specific,
no inflation.

- **Honest about size.** Bytellia is a four-person team — **Abdul Rasheed
  Talal, Ali Raza, Muhammad Imran, and Abdul Saboor** (all four are
  co-founders; there is no solo founder) — building in **Bhakkar, Pakistan**,
  for users everywhere. Say "we're a small team" proudly; never imply a big
  company, fake offices, or invented headcount.
- **No fake claims.** No made-up user counts, testimonials, awards,
  "trusted by" logos, or download numbers. If a number is on the site, it's
  real and checkable (e.g. QuickCards' actual template count).
- **Plain words.** Say what the tool does, who it's for, and what it costs
  (including "free"). Skip "revolutionary", "cutting-edge", "synergy",
  "AI-powered" unless AI is literally the feature.
- **Show the work.** Screenshots, changelogs, and specifics beat adjectives.
- **Urdu welcome.** Roman Urdu / Urdu where the audience is local; English
  for product UI and global pages. Match the reader, don't perform.

Good: *"QuickCards — free greeting cards, 600+ templates, no sign-up."*
Not: *"The world's most revolutionary AI card platform trusted by millions."*

## 6. Social kit

Handle: **@bytelliahq** on every platform. Avatar: `logo/avatar-512.png`
everywhere, unchanged. Banners in `social/` are all dark ink with the
lockup, tagline, and handle; lime appears once (the signal rule).

| Platform | File | Size | Notes |
|---|---|---|---|
| X | `social/x-banner.svg` | 1500 × 500 | Profile photo overlaps bottom-left — content is centred |
| YouTube | `social/youtube-banner.svg` | 2560 × 1440 | All content inside the centred 1235 × 338 safe area (visible on every device) |
| GitHub | `social/github-banner.svg` | 1280 × 640 | Org social preview / OG image |
| LinkedIn | `social/linkedin-banner.svg` | 1584 × 396 | **Future** — page not created yet; lockup offset for logo overlap |
| Instagram | `social/instagram-post-template.svg` | 1080 × 1080 | Template: edit headline + supporting line, keep footer |

Accounts that exist: Instagram, Threads, X, GitHub, YouTube.
Not yet: LinkedIn, Facebook, WhatsApp — don't link to them until they exist.

Bio line (adapt per platform, keep it true):
*"Byte by byte, building big. A four-person team in Bhakkar, Pakistan. bytellia.com"*

Exporting: SVGs contain live text in Geist — install Geist (or outline the
text) before exporting PNGs for upload, or the platform render will fall
back to a substitute font.

## 7. Product naming

- Products are **[Name] by Bytellia** — e.g. **QuickCards by Bytellia**.
- Product names are one or two plain words describing the tool; no "Bytellia"
  prefix inside the name itself, no fake sub-brands.
- Products live on subdomains: `quickcards.bytellia.com`. The root
  `bytellia.com` is the company site and carries the brand.
- In product UI, Bytellia appears as a quiet footer credit / "by Bytellia"
  line using the lockup at small size — the product leads, the company signs.
- Products inherit these tokens (colour, type, radius) so the family looks
  related without every tool looking identical.

## 8. Email

`email-signature.html` — table-based, inline styles, text wordmark (renders
with images blocked). Shared mailbox: **hello@bytellia.com**. Personal
signatures: swap the name line, keep the rest identical.

## 9. File inventory

```
bytellia-brand/
├── README.md                  index + quick start
├── brand-guidelines.md        this file
├── tokens.css                 design tokens (light/dark, type, spacing, radius, shadows)
├── email-signature.html       table-based signature
├── logo/
│   ├── logo-primary-light.svg   lockup for light backgrounds
│   ├── logo-primary-dark.svg    lockup for dark backgrounds
│   ├── icon.svg                 icon only (light)
│   ├── icon-dark.svg            icon only (dark)
│   ├── logo-mono-black.svg      single-colour lockup
│   ├── logo-mono-white.svg      single-colour lockup
│   ├── favicon.svg              dark rounded-square favicon
│   ├── avatar.svg               social avatar (dark square)
│   ├── icon-16.png  icon-32.png  icon-48.png      favicon sizes (rounded)
│   ├── icon-180.png icon-192.png icon-512.png     touch/PWA (full-bleed)
│   ├── avatar-512.png           profile picture upload
│   └── og-image.png             1200 × 630 link preview
├── social/
│   ├── x-banner.svg                 1500 × 500
│   ├── youtube-banner.svg           2560 × 1440 (safe area noted in file)
│   ├── github-banner.svg            1280 × 640
│   ├── linkedin-banner.svg          1584 × 396 (future)
│   └── instagram-post-template.svg  1080 × 1080
└── scripts/
    └── build_brand.py         regenerates all SVGs + PNGs
```

## 10. Trademark — next step

This pack is a working identity, not legal protection. Before spending on
ads or print at scale:

1. Search the name/mark for conflicts (Pakistan IPO trademark search;
   also check app stores and major social handles — `@bytelliahq` is held,
   `@bytellia` was not available on X).
2. If clear, file a trademark application in Pakistan (IPO Pakistan) for
   the wordmark + icon in the relevant class (software, Class 9 / 42).
3. Keep dated records of first use (domain purchase, site launches, posts).

This is a pointer, not legal advice — confirm classes and process with IPO
Pakistan or a local IP lawyer when filing.

## 11. Design system in code: DESIGN.md + antislop (mandatory)

Every Bytellia website/product repo carries, at its root:

- `DESIGN.md` — the Signal Ink direction in this document, written for
  coding agents (tokens, type, shape, voice, copy rules). Canonical copy is
  kept identical across repos except a short per-product note at the end.
- `.agents/skills/antislop*` — the antislop-ai skills (v4.1.1, installed via
  `npx antislop-ai` or manual copy): the filter that removes generic AI UI,
  copy, and code patterns. antislop prescribes no colours/fonts; DESIGN.md
  supplies the direction. Neither replaces the other.
- An `AGENTS.md` pointer section telling agents to load both before any UI
  or user-facing copy work.

New product checklist: copy `brand/tokens.css` + logo SVGs, add DESIGN.md,
install antislop skills, add the AGENTS.md pointer — before the first page
is designed, not after. Consistency across products is a brand requirement,
not a preference.
