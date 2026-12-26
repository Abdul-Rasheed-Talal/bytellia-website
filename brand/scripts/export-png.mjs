// Bytellia brand PNG/JPG exports — run from repo root: node brand/scripts/export-png.mjs
// Renders brand/logo + brand/social SVGs into brand/exports/ with sharp.
// Wordmark is live text (Geist 600, Inter fallback) — same as source SVGs.
import sharp from 'sharp';
import { mkdirSync, readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const brand = join(dirname(fileURLToPath(import.meta.url)), '..');
const out = join(brand, 'exports');
mkdirSync(out, { recursive: true });
const INK = '#0A0A0A', PAPER = '#FAFAF9', LIME = '#A3E635', SIGNAL_L = '#65A30D';
const read = (p) => readFileSync(join(brand, p));
const done = [];
async function save(pipe, name) { await pipe.toFile(join(out, name)); done.push(name); }

// Avatar variants (mark centred, ~44% of canvas height — circular-crop safe)
const avatarSvg = (bg, bar, block) => Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<rect width="512" height="512" fill="${bg}"/>
<g transform="translate(106 96) scale(6.6667)">
<rect x="8" y="7" width="7" height="34" rx="2" fill="${bar}"/>
<rect x="19" y="7" width="17" height="13" rx="3" fill="${block}"/>
<rect x="17" y="24" width="20" height="17" rx="3" fill="${bar}"/>
</g></svg>`);
const avatars = {
  ink: avatarSvg(INK, PAPER, LIME),
  lime: avatarSvg(LIME, INK, PAPER),
  paper: avatarSvg(PAPER, INK, SIGNAL_L),
};
for (const [name, svg] of Object.entries(avatars))
  for (const s of [1024, 512, 400, 256, 180])
    await save(sharp(svg, { density: 300 }).resize(s, s).png(), `avatar-${name}-${s}.png`);
await save(sharp(avatars.ink, { density: 300 }).resize(1024, 1024).jpeg({ quality: 92 }), 'avatar-ink-1024.jpg');

// Logo lockups (transparent PNG + JPG on brand backgrounds)
const lockups = [
  ['logo-on-dark', 'logo/logo-primary-dark.svg', INK],
  ['logo-on-light', 'logo/logo-primary-light.svg', PAPER],
  ['logo-mono-white', 'logo/logo-mono-white.svg', INK],
  ['logo-mono-black', 'logo/logo-mono-black.svg', PAPER],
];
for (const [name, src, bg] of lockups) {
  for (const w of [2048, 1024])
    await save(sharp(read(src), { density: 400 }).resize({ width: w }).png(), `${name}-${w}.png`);
  await save(sharp(read(src), { density: 400 }).resize({ width: 2048 })
    .flatten({ background: bg }).jpeg({ quality: 92 }), `${name}-2048.jpg`);
}

// Mark only, transparent
for (const [name, src] of [['mark-on-dark', 'logo/icon-dark.svg'], ['mark-on-light', 'logo/icon.svg']])
  for (const s of [1024, 512])
    await save(sharp(read(src), { density: 400 }).resize(s, s).png(), `${name}-${s}.png`);

// Favicons
for (const s of [512, 192, 32])
  await save(sharp(read('logo/favicon.svg'), { density: 400 }).resize(s, s).png(), `favicon-${s}.png`);

// Social banners at native size
for (const [name, w, h] of [['github-banner', 1280, 640], ['linkedin-banner', 1584, 396],
  ['x-banner', 1500, 500], ['youtube-banner', 2560, 1440], ['instagram-post-template', 1080, 1080]])
  await save(sharp(read(`social/${name}.svg`), { density: 200 }).resize(w, h).png(), `${name}.png`);

console.log(done.length + ' files:\n' + done.join('\n'));
