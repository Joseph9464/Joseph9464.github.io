const { chromium } = require("@playwright/test");
const { readFile } = require("node:fs/promises");

const routes = [
  "/",
  "/projects/",
  "/cv/",
  "/contact/",
  "/projects/robust-resource-allocation/",
  "/projects/large-scale-optimization/",
  "/projects/smartroute-ai/",
];

async function main() {
  const base = new URL(process.env.PORTFOLIO_URL || "http://127.0.0.1:8080");
  const pagePath = process.env.PAGE_PATH;
  const paths = pagePath ? ["/" + pagePath.replace(/^\/+/, "")] : routes;
  const axe = await readFile(require.resolve("axe-core/axe.min.js"), "utf8");
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined });
  let failures = 0;
  try {
    const page = await browser.newPage();
    for (const route of paths) {
      const url = new URL(route, base);
      if (url.origin !== base.origin) throw new Error("Expected an on-site path");
      const response = await page.goto(url.href, { waitUntil: "domcontentloaded" });
      if (!response?.ok()) throw new Error(`Failed to open ${route}: HTTP ${response?.status()}`);
      await page.addScriptTag({ content: axe });
      const results = await page.evaluate(() => window.axe.run({ runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21aa"] } }));
      failures += results.violations.length;
      if (results.violations.length) {
        for (const violation of results.violations) {
          console.error(route, violation.id, violation.nodes.map((node) => node.target.join(" ")).join(", "));
        }
      } else {
        console.log(route, "passed");
      }
    }
  } finally {
    await browser.close();
  }
  if (failures) process.exitCode = 1;
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
