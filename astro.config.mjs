import { readdirSync, readFileSync } from "node:fs";
import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";

// Honest sitemap lastmod: blog posts carry their real pubDate/updatedDate
// from frontmatter; the blog index carries the newest post date; static
// pages get no lastmod instead of a fake build-date freshness signal.
function blogLastmods() {
  const dir = new URL("./src/content/blog/", import.meta.url);
  const bySlug = new Map();
  let latest = null;
  for (const file of readdirSync(dir)) {
    if (!file.endsWith(".md")) continue;
    const frontmatter = readFileSync(new URL(file, dir), "utf8").split("---")[1] ?? "";
    const date =
      frontmatter.match(/^updatedDate:\s*(\d{4}-\d{2}-\d{2})/m)?.[1] ??
      frontmatter.match(/^pubDate:\s*(\d{4}-\d{2}-\d{2})/m)?.[1];
    if (!date) continue;
    bySlug.set(file.replace(/\.md$/, ""), date);
    if (!latest || date > latest) latest = date;
  }
  return { bySlug, latest };
}

const { bySlug: blogDates, latest: latestPostDate } = blogLastmods();

export default defineConfig({
  site: "https://bytellia.com",
  output: "static",
  trailingSlash: "always",
  build: { format: "directory" },
  integrations: [
    sitemap({
      // Exclude post-submit confirmation and error routes from the XML sitemap.
      filter: (page) => !page.includes("/thank-you/") && !page.includes("/404"),
      serialize(item) {
        const path = new URL(item.url).pathname;
        const slug = path.match(/^\/blog\/([^/]+)\/$/)?.[1];
        if (slug && blogDates.has(slug)) {
          item.lastmod = new Date(`${blogDates.get(slug)}T00:00:00Z`).toISOString();
        } else if (path === "/blog/" && latestPostDate) {
          item.lastmod = new Date(`${latestPostDate}T00:00:00Z`).toISOString();
        } else {
          delete item.lastmod;
        }
        return item;
      },
    }),
  ],
});
