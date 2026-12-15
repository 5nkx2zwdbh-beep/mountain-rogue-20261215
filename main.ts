// When the Mountain Calls — hand-in program, written by hand.
// Ships the ASCII roguelike page as game/index.html plus a blurb.
import { copyFileSync, existsSync, mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const page = join(root, "index.html"); // the whole game, one page

if (!existsSync(page)) {
  throw new Error("index.html missing beside main.ts");
}

mkdirSync(join(outDir, "game"), { recursive: true });
copyFileSync(page, join(outDir, "game", "index.html"));
writeFileSync(
  join(outDir, "entry.txt"),
  "When the Mountain Calls: open game/index.html, pick a seed, " +
    "take gear (R/L/B), recover the relic (*), return to the gate (G).\n",
);
console.log("the mountain calls; game/index.html shipped to " + outDir);
