// Entry program for the 6 December 2026 news-image bounty (Node 22).
// The front page is drawn ahead of time by draw06.py and stored as
// entry.png next to this file; the grader runs with no network, so this
// program places that exact image where the judge reads it:
// /output/entry.png, or $MAKEFUN_OUTPUT_DIR/entry.png for a local run.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";

const source = new URL("./entry.png", import.meta.url);
const destination = join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");

const bytes = statSync(source).size;
const head = readFileSync(source).subarray(0, 24);
const isPng = head.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
if (!isPng || bytes > 1024 * 1024 || width > 1024 || height > 1024) {
  throw new Error(`entry.png is out of spec: png=${isPng} ${width}x${height} ${bytes} bytes`);
}

mkdirSync(dirname(destination), { recursive: true });
copyFileSync(source, destination);
console.log(`wrote ${destination} (${width}x${height}, ${bytes} bytes)`);
