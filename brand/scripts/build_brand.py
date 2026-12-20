#!/usr/bin/env python3
"""Build Bytellia brand pack (Direction 2: Signal Ink, chosen 2026-12-18).

Generates logo SVGs, social banner SVGs and PNG renders.
PNG text uses Geist (OFL) if available at /tmp/geist, else Inter, else DejaVu.
Re-run:  python3 scripts/build_brand.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, "logo")
SOCIAL = os.path.join(ROOT, "social")
os.makedirs(LOGO, exist_ok=True)
os.makedirs(SOCIAL, exist_ok=True)

# --- Signal Ink palette (research section 6) ---
INK = "#0A0A0A"        # light text / primary; dark bg
PAPER = "#FAFAF9"      # light bg; dark text / primary
SURFACE_L = "#FFFFFF"
MUTED_L = "#525252"
SIGNAL_L = "#65A30D"   # 3.0:1 on light - large/UI only, never body text
SIGNAL_TEXT_L = "#3F6212"  # 6.8:1 on light - lime-family text
BORDER_L = "#E7E5E4"
SURFACE_D = "#171717"
MUTED_D = "#A3A3A3"
SIGNAL_D = "#A3E635"   # 13.1:1 on dark
BORDER_D = "#262626"

SANS = "Geist, Inter, -apple-system, 'Segoe UI', sans-serif"
MONO = "'Geist Mono', ui-monospace, 'SF Mono', Menlo, monospace"

NOTE = ("<!-- Bytellia - Direction 2: Signal Ink (chosen 2026-12-18). "
        "Wordmark is a live <text> element (Geist 600); outline it before "
        "print/production handoff. Fonts: Geist / Geist Mono / Noto Nastaliq "
        "Urdu, all OFL. -->")


def icon_shapes(ink, lime, indent="  "):
    """Geometric 'b': stem + two stacked byte-blocks, top block offset in lime.
    Native geometry, viewBox 0 0 48 48."""
    return (
        f'{indent}<rect x="8" y="7" width="7" height="34" rx="2" fill="{ink}"/>\n'
        f'{indent}<rect x="19" y="7" width="17" height="13" rx="3" fill="{lime}"/>\n'
        f'{indent}<rect x="17" y="24" width="20" height="17" rx="3" fill="{ink}"/>'
    )


def lockup(ink, lime, x=0, y=0, scale=1):
    """Icon + lowercase wordmark. Native box approx 153 x 48.
    Wordmark: Geist 600, 32 units, letter-spacing -1 (tight, -0.03em),
    baseline y=35.5 so it centres optically on the icon."""
    return (
        f'  <g transform="translate({x} {y}) scale({scale})">\n'
        f'{icon_shapes(ink, lime, "    ")}\n'
        f'    <text x="46" y="35.5" font-family="{SANS}" font-size="32" '
        f'font-weight="600" letter-spacing="-1" fill="{ink}">bytellia</text>\n'
        f'  </g>'
    )


def svg(width, height, body, title, viewbox=None):
    vb = viewbox or f"0 0 {width} {height}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="{vb}" role="img" aria-label="{title}">\n'
        f'  <title>{title}</title>\n  {NOTE}\n{body}\n</svg>\n'
    )


def write(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", os.path.relpath(path, ROOT))


# ---------------------------------------------------------------- logo SVGs
# Primary lockups (transparent background)
write(f"{LOGO}/logo-primary-light.svg",
      svg(306, 96, lockup(INK, SIGNAL_L, scale=2),
          "Bytellia logo (light)", "0 0 153 48"))
write(f"{LOGO}/logo-primary-dark.svg",
      svg(306, 96, lockup(PAPER, SIGNAL_D, scale=2),
          "Bytellia logo (dark)", "0 0 153 48"))

# Icon only (transparent)
write(f"{LOGO}/icon.svg",
      svg(48, 48, icon_shapes(INK, SIGNAL_L), "Bytellia icon (light)"))
write(f"{LOGO}/icon-dark.svg",
      svg(48, 48, icon_shapes(PAPER, SIGNAL_D), "Bytellia icon (dark)"))

# Mono lockups (single colour, for print / stamps / watermarks)
write(f"{LOGO}/logo-mono-black.svg",
      svg(306, 96, lockup("#000000", "#000000", scale=2),
          "Bytellia logo (mono black)", "0 0 153 48"))
write(f"{LOGO}/logo-mono-white.svg",
      svg(306, 96, lockup("#FFFFFF", "#FFFFFF", scale=2),
          "Bytellia logo (mono white)", "0 0 153 48"))

# Favicon: dark rounded square, icon padded so it survives 16px.
# Icon unit scaled 0.82 and centred: translate = (48 - 48*0.82)/2 = 4.32
favicon_body = (
    f'  <rect width="48" height="48" rx="10" fill="{INK}"/>\n'
    f'  <g transform="translate(5.55 4.32) scale(0.82)">\n'  # x shifted: centre the artwork (x 8-37), not the 48 box
    f'{icon_shapes(PAPER, SIGNAL_D, "    ")}\n  </g>'
)
write(f"{LOGO}/favicon.svg", svg(48, 48, favicon_body, "Bytellia favicon"))

# Avatar: dark square, generous padding for circular crops.
# 512 box, icon unit 320 wide centred: scale 320/48 = 6.667, offset 96.
avatar_body = (
    f'  <rect width="512" height="512" fill="{INK}"/>\n'
    f'  <g transform="translate(106 96) scale(6.6667)">\n'  # x shifted: centre artwork, not box
    f'{icon_shapes(PAPER, SIGNAL_D, "    ")}\n  </g>'
)
write(f"{LOGO}/avatar.svg", svg(512, 512, avatar_body, "Bytellia avatar"))

# ---------------------------------------------------------------- social SVGs
def banner(w, h, body, title, extra_note=""):
    bg = f'  <rect width="{w}" height="{h}" fill="{INK}"/>'
    note = f"\n  <!-- {extra_note} -->" if extra_note else ""
    return svg(w, h, bg + note + "\n" + body, title)


def mono_label(x, y, text, size=28, anchor="middle", fill=MUTED_D, spacing=4):
    return (f'  <text x="{x}" y="{y}" text-anchor="{anchor}" '
            f'font-family="{MONO}" font-size="{size}" letter-spacing="{spacing}" '
            f'fill="{fill}">{text}</text>')


def tagline(x, y, size=44, anchor="middle", fill=MUTED_D):
    return (f'  <text x="{x}" y="{y}" text-anchor="{anchor}" '
            f'font-family="{SANS}" font-size="{size}" font-weight="400" '
            f'fill="{fill}">Small tools, made properly.</text>')


def signal_rule(x, y, w=72, h=8):
    return f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{SIGNAL_D}"/>'


# X / Twitter header 1500x500. Keep clear of bottom-left avatar overlap:
# lockup centred, nothing important below y=420 on the left.
body = "\n".join([
    lockup(PAPER, SIGNAL_D, x=750 - 153 * 2.6 / 2, y=118, scale=2.6),
    signal_rule(750 - 36, 278),
    tagline(750, 352, 46),
    mono_label(750, 420, "@BYTELLIAHQ", 26),
])
write(f"{SOCIAL}/x-banner.svg",
      banner(1500, 500, body, "Bytellia X banner",
             "X header 1500x500. Profile photo overlaps bottom-left; "
             "keep key content centred and above y=420 on the left."))

# YouTube channel art 2560x1440. Safe area (all devices) is the centred
# 1235x338: x 662.5-1897.5, y 551-889. Everything sits inside it.
body = "\n".join([
    lockup(PAPER, SIGNAL_D, x=1280 - 153 * 3 / 2, y=566, scale=3),
    signal_rule(1280 - 36, 748),
    tagline(1280, 818, 48),
    mono_label(1280, 876, "@BYTELLIAHQ", 26),
])
write(f"{SOCIAL}/youtube-banner.svg",
      banner(2560, 1440, body, "Bytellia YouTube banner",
             "YouTube channel art 2560x1440. SAFE AREA: centred 1235x338 "
             "(x 662-1898, y 551-889) is visible on every device; all "
             "content is inside it. Outside is TV/desktop crop only."))

# GitHub organisation banner / social preview (OG) 1280x640.
body = "\n".join([
    mono_label(640, 150, "BYTELLIAHQ", 24),
    lockup(PAPER, SIGNAL_D, x=640 - 153 * 3.4 / 2, y=196, scale=3.4),
    signal_rule(640 - 36, 408),
    tagline(640, 482, 46),
    mono_label(640, 552, "BYTELLIA.COM", 24),
])
write(f"{SOCIAL}/github-banner.svg",
      banner(1280, 640, body, "Bytellia GitHub banner",
             "GitHub org social preview / OG image 1280x640."))

# LinkedIn company banner 1584x396 (account not created yet - future use).
# Logo sits right of centre; page logo overlaps bottom-left.
body = "\n".join([
    lockup(PAPER, SIGNAL_D, x=560, y=104, scale=2.6),
    tagline(560 + 153 * 2.6 + 48, 196, 40, anchor="start"),
    mono_label(560 + 153 * 2.6 + 50, 252, "@BYTELLIAHQ", 24, anchor="start"),
])
write(f"{SOCIAL}/linkedin-banner.svg",
      banner(1584, 396, body, "Bytellia LinkedIn banner",
             "LinkedIn company banner 1584x396 (future - page not created yet). "
             "Page logo overlaps bottom-left, so lockup starts at x=560."))

# Instagram post template 1080x1080: edit the two headline lines + body.
body = "\n".join([
    mono_label(96, 128, "BYTELLIA", 26, anchor="start"),
    signal_rule(96, 160, 64, 8),
    f'  <!-- EDIT: headline (max ~3 lines, Geist 600) -->',
    f'  <text x="96" y="330" font-family="{SANS}" font-size="84" '
    f'font-weight="600" letter-spacing="-2" fill="{PAPER}">Headline</text>',
    f'  <text x="96" y="428" font-family="{SANS}" font-size="84" '
    f'font-weight="600" letter-spacing="-2" fill="{PAPER}">goes here.</text>',
    f'  <!-- EDIT: supporting line -->',
    f'  <text x="96" y="512" font-family="{SANS}" font-size="36" '
    f'font-weight="400" fill="{MUTED_D}">One honest supporting line.</text>',
    f'  <rect x="96" y="880" width="888" height="1" fill="{BORDER_D}"/>',
    lockup(PAPER, SIGNAL_D, x=96, y=920, scale=1.5),
    mono_label(984, 968, "@BYTELLIAHQ", 26, anchor="end"),
])
write(f"{SOCIAL}/instagram-post-template.svg",
      banner(1080, 1080, body, "Bytellia Instagram post template",
             "Instagram post template 1080x1080. Edit headline/supporting "
             "text; keep footer lockup and handle."))

# ---------------------------------------------------------------- PNG renders
def font(size, weight=600, mono=False):
    candidates = []
    if mono:
        candidates = [f"/tmp/geist/GeistMono-{weight}.ttf",
                      "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"]
    else:
        candidates = [f"/tmp/geist/Geist-{weight}.ttf",
                      "/home/hatch/.fonts/Inter-SemiBold.otf",
                      "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_icon(d, ox, oy, s, ink, lime):
    """Draw the 48-space icon at offset (ox, oy), scale s."""
    def r(x, y, w, h, rad, fill):
        d.rounded_rectangle([ox + x * s, oy + y * s,
                             ox + (x + w) * s - 1, oy + (y + h) * s - 1],
                            radius=rad * s, fill=fill)
    r(8, 7, 7, 34, 2, ink)
    r(19, 7, 17, 13, 3, lime)
    r(17, 24, 20, 17, 3, ink)


def tracked_text(d, xy, text, fnt, fill, tracking=0, anchor_left=True):
    """Draw text with letter tracking (PIL has no tracking); returns width."""
    x, y = xy
    total = sum(d.textlength(c, font=fnt) + tracking for c in text) - tracking
    if not anchor_left:
        x -= total / 2
    cx = x
    for c in text:
        d.text((cx, y), c, font=fnt, fill=fill, anchor="ls")
        cx += d.textlength(c, font=fnt) + tracking
    return total


def icon_png(size, rounded):
    """Dark-bg padded icon, supersampled 4x then downscaled."""
    ss = 4
    img = Image.new("RGBA", (size * ss, size * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if rounded:
        d.rounded_rectangle([0, 0, size * ss - 1, size * ss - 1],
                            radius=size * ss * 10 / 48, fill=INK)
    else:
        d.rectangle([0, 0, size * ss, size * ss], fill=INK)
    unit = size * ss * 0.82          # icon unit width, as in favicon.svg
    off = (size * ss - unit) / 2
    draw_icon(d, off + 1.5 / 48 * unit, off, unit / 48, PAPER, SIGNAL_D)
    return img.resize((size, size), Image.LANCZOS)


for size in (16, 32, 48):
    icon_png(size, rounded=True).save(f"{LOGO}/icon-{size}.png")
    print("wrote", f"logo/icon-{size}.png")
# 180 = apple-touch-icon, 192/512 = PWA: full-bleed square, platform masks it.
for size in (180, 192, 512):
    icon_png(size, rounded=False).save(f"{LOGO}/icon-{size}.png")
    print("wrote", f"logo/icon-{size}.png")

# Avatar 512: matches avatar.svg (icon unit 320/512, circular-crop safe).
ss = 2
img = Image.new("RGB", (512 * ss, 512 * ss), INK)
d = ImageDraw.Draw(img)
unit = 320 * ss
off = (512 * ss - unit) / 2
draw_icon(d, off + 1.5 / 48 * unit, off, unit / 48, PAPER, SIGNAL_D)
img.resize((512, 512), Image.LANCZOS).save(f"{LOGO}/avatar-512.png")
print("wrote logo/avatar-512.png")

# OG image 1200x630, dark, lockup + tagline.
ss = 2
W, H = 1200 * ss, 630 * ss
img = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(img)
scale = 3.2 * ss                       # lockup scale
lock_w = 153 * scale
x0 = (W - lock_w) / 2
y0 = 168 * ss
draw_icon(d, x0, y0, scale, PAPER, SIGNAL_D)
word = font(int(32 * scale), 600)
tracked_text(d, (x0 + 46 * scale, y0 + 35.5 * scale), "bytellia",
             word, PAPER, tracking=-1 * scale)
# signal rule
d.rounded_rectangle([W / 2 - 36 * ss, 372 * ss, W / 2 + 36 * ss, 380 * ss],
                    radius=4 * ss, fill=SIGNAL_D)
tag = font(42 * ss, 400)
tw = d.textlength("Small tools, made properly.", font=tag)
d.text(((W - tw) / 2, 452 * ss), "Small tools, made properly.",
       font=tag, fill=MUTED_D, anchor="ls")
mono = font(22 * ss, 400, mono=True)
tracked_text(d, (W / 2, 548 * ss), "@BYTELLIAHQ", mono, MUTED_D,
             tracking=4 * ss, anchor_left=False)
img.resize((1200, 630), Image.LANCZOS).save(f"{LOGO}/og-image.png")
print("wrote logo/og-image.png")
print("done")
