// One Egg, One Legendary Breakfast — entry program.
//
// Ships a pre-rendered 1024x1024 PNG of "The Sunrise Nest" (one egg stretched
// by a crispy nest of potato threads) and copies it byte-for-byte to the
// output directory after validating it against the competition gate:
// a whole PNG or JPEG, at most 1 MiB, exactly 1024 by 1024 pixels.
// Node 22 stdlib only. No network at runtime.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const WANT_W = 1024;
const WANT_H = 1024;

const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const JPEG_SIG = Buffer.from([0xff, 0xd8, 0xff]);

function fail(msg: string): never {
  throw new Error(`entry.png gate check failed: ${msg}`);
}

function pngDims(buf: Buffer): { w: number; h: number } {
  if (buf.length < 33 || !buf.subarray(0, 8).equals(PNG_SIG)) {
    fail("not a PNG (bad signature)");
  }
  if (buf.toString("ascii", 12, 16) !== "IHDR") {
    fail("PNG missing IHDR chunk");
  }
  return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
}

function jpegDims(buf: Buffer): { w: number; h: number } {
  if (buf.length < 4 || !buf.subarray(0, 3).equals(JPEG_SIG)) {
    fail("not a JPEG (bad signature)");
  }
  let off = 2;
  while (off + 9 <= buf.length) {
    if (buf[off] !== 0xff) fail("JPEG marker stream corrupt");
    const marker = buf[off + 1];
    if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { h: buf.readUInt16BE(off + 5), w: buf.readUInt16BE(off + 7) };
    }
    const len = buf.readUInt16BE(off + 2);
    if (len < 2) fail("JPEG segment length corrupt");
    off += 2 + len;
  }
  fail("JPEG has no SOF frame");
}

function validate(buf: Buffer): void {
  if (buf.length === 0) fail("empty file");
  if (buf.length > MAX_BYTES) {
    fail(`size ${buf.length} bytes exceeds ${MAX_BYTES}`);
  }
  const dims = buf.subarray(0, 8).equals(PNG_SIG) ? pngDims(buf) : jpegDims(buf);
  if (dims.w !== WANT_W || dims.h !== WANT_H) {
    fail(`dimensions ${dims.w}x${dims.h}, expected ${WANT_W}x${WANT_H}`);
  }
}

function main(): void {
  const here = dirname(fileURLToPath(import.meta.url));
  const src = join(here, "entry.png");
  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
  const dst = join(outDir, "entry.png");

  const buf = readFileSync(src);
  validate(buf);

  mkdirSync(outDir, { recursive: true });
  copyFileSync(src, dst);

  // Confirm the copy is byte-identical to the validated source.
  const written = readFileSync(dst);
  if (!written.equals(buf)) fail("output differs from validated source");
  const { size } = statSync(dst);
  console.log(`wrote ${dst} (${size} bytes, 1024x1024 PNG, valid)`);
}

main();
