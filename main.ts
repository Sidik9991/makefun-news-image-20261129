// main.ts — news-image-20261129 entrypoint (Node 22, stdlib only).
// The image is entry.png beside this file; the program validates it
// (PNG signature, IHDR size, IEND tail, 1 MiB / 1024x1024 caps, sha256)
// and copies it byte-for-byte to the output directory.
// Outside the grader: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const OUT = join(OUT_DIR, "entry.png");

const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const IEND = Buffer.from([0x49, 0x45, 0x4e, 0x44]);

const buf = readFileSync(SRC);
if (buf.length < 33 || !buf.subarray(0, 8).equals(PNG_SIG)) {
  throw new Error("entry.png is not a PNG");
}
if (buf.subarray(12, 16).toString("ascii") !== "IHDR") {
  throw new Error("entry.png has no IHDR chunk");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024 || width < 1 || height < 1) {
  throw new Error(`entry.png is ${width}x${height}, cap is 1024x1024`);
}
if (buf.length > 1048576) {
  throw new Error(`entry.png is ${buf.length} bytes, cap is 1048576`);
}
if (!buf.subarray(buf.length - 8, buf.length - 4).equals(IEND)) {
  throw new Error("entry.png has no IEND tail");
}
const sha = createHash("sha256").update(buf).digest("hex");

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, OUT);
const back = readFileSync(OUT);
if (!back.equals(buf)) throw new Error("copy mismatch");
console.log(`copied entry.png ${width}x${height} ${buf.length} bytes sha256 ${sha}`);
