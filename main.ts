import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(here, "output");

// Never delete outDir itself: on the grader it is a mounted volume and
// removing it fails. Only make sure it exists.
mkdirSync(outDir, { recursive: true });

copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
console.log("wrote entry.png to", outDir);
