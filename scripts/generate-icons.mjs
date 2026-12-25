// Generate PNG icons + per-page OG images from SVG at build time (binaries not in git).
// Blog OG cards are generated from each post's frontmatter title, so new posts
// from the daily blog flow get their own preview image with no extra step.
import sharp from 'sharp';
import { readFileSync, readdirSync, mkdirSync } from 'node:fs';

const favicon = readFileSync('public/favicon.svg');
for (const size of [180, 192, 512]) {
  await sharp(favicon).resize(size, size).png().toFile(`public/icon-${size}.png`);
}

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function wrap(text, maxChars, maxLines) {
  const words = text.split(/\s+/);
  const lines = [];
  let line = '';
  for (const w of words) {
    if ((line + ' ' + w).trim().length > maxChars && line) { lines.push(line); line = w; }
    else line = (line + ' ' + w).trim();
    if (lines.length === maxLines) break;
  }
  if (lines.length < maxLines && line) lines.push(line);
  if (lines.length === maxLines && words.join(' ').length > lines.join(' ').length) {
    lines[maxLines - 1] = lines[maxLines - 1].replace(/\s+\S*$/, '') + '…';
  }
  return lines;
}

function ogSvg({ kicker, title, subtitle }) {
  const size = title.length > 70 ? 54 : title.length > 42 ? 64 : 78;
  const maxChars = size === 54 ? 30 : size === 64 ? 26 : 21;
  const lines = wrap(title, maxChars, 3);
  const startY = 238 + size * 0.85 + (lines.length === 1 ? 40 : lines.length === 2 ? 20 : 0);
  const tspans = lines.map((l, i) =>
    `<tspan x="90" dy="${i === 0 ? 0 : size * 1.12}">${esc(l)}</tspan>`).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">
<rect width="1200" height="630" fill="#0A0A0A"/>
<rect x="0" y="622" width="1200" height="8" fill="#A3E635"/>
<g transform="translate(90,64) scale(1.15)"><rect x="8" y="7" width="7" height="34" rx="2" fill="#FAFAF9"/><rect x="19" y="7" width="17" height="13" rx="3" fill="#A3E635"/><rect x="17" y="24" width="20" height="17" rx="3" fill="#FAFAF9"/></g>
<text x="152" y="103" font-family="Geist, Inter, sans-serif" font-size="34" font-weight="600" letter-spacing="-1" fill="#FAFAF9">bytellia</text>
<text x="90" y="188" font-family="Geist Mono, monospace" font-size="24" letter-spacing="4" fill="#A3E635">${esc(kicker.toUpperCase())}</text>
<text y="${startY}" font-family="Geist, Inter, sans-serif" font-size="${size}" font-weight="700" letter-spacing="-1.5" fill="#FAFAF9">${tspans}</text>
<text x="90" y="520" font-family="Geist, Inter, sans-serif" font-size="30" fill="#A3A3A3">${esc(subtitle)}</text>
<text x="90" y="578" font-family="Geist Mono, monospace" font-size="24" fill="#737373">bytellia.com</text>
</svg>`;
}

mkdirSync('public/og', { recursive: true });

const pages = {
  home: { kicker: 'Byte by byte, building big', title: 'Websites, apps and AI products', subtitle: 'A four-person software team in Bhakkar, Pakistan.' },
  services: { kicker: 'Services & pricing', title: 'What we build, and what it costs', subtitle: 'Starting prices in USD. Fixed quote before work begins.' },
  team: { kicker: 'Team', title: 'The four co-founders of Bytellia', subtitle: 'Named people, no invented headcount.' },
  about: { kicker: 'About', title: 'A four-person software team in Bhakkar', subtitle: 'Web, mobile and AI products, built properly.' },
  contact: { kicker: 'Contact', title: 'Talk to the people who build it', subtitle: 'Free 45-minute video consultation. hello@bytellia.com' },
  products: { kicker: 'Products', title: 'QuickCards, Bytpaper and MediCore', subtitle: 'Live products you can open today.' },
  blog: { kicker: 'Blog', title: 'Notes on building software', subtitle: 'AI, design, SEO and small-team lessons.' },
};
for (const [name, card] of Object.entries(pages)) {
  await sharp(Buffer.from(ogSvg(card))).png().toFile(`public/og/${name}.png`);
}
// Default fallback (also Organization logo reference target stays valid)
await sharp(Buffer.from(ogSvg(pages.home))).png().toFile('public/og-image.png');

// Per-blog-post cards from frontmatter
for (const file of readdirSync('src/content/blog')) {
  if (!file.endsWith('.md')) continue;
  const slug = file.replace(/\.md$/, '');
  const raw = readFileSync(`src/content/blog/${file}`, 'utf8');
  const m = raw.match(/^---\n[\s\S]*?^title:\s*"?([^"\n]+)"?\s*$/m);
  const title = m ? m[1].trim() : slug.replace(/-/g, ' ');
  await sharp(Buffer.from(ogSvg({ kicker: 'Bytellia blog', title, subtitle: 'Notes on AI and building software.' })))
    .png().toFile(`public/og/blog-${slug}.png`);
}
console.log('icons + OG images generated');
