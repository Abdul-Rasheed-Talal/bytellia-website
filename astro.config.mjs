import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";

export default defineConfig({
  site: "https://bytellia.com",
  output: "static",
  trailingSlash: "always",
  build: { format: "directory" },
  integrations: [
    sitemap({
      // Thank-you page is a post-submit landing page, not indexable content.
      filter: (page) => !page.includes("/thank-you/"),
    }),
  ],
});
