// World News front page, Saturday 5 December 2026 — a make.fun news-image entry.
//
// The picture itself is entry.png beside this file, drawn by tools/draw.py
// (pure Python + Pillow, no network). This program only delivers it: it copies
// entry.png to the output directory and reports whether it fits the gate's
// limits (at most 1 MiB, at most 1024 by 1024 pixels).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const DEST = join(OUT_DIR, 'entry.png');

copyFileSync(SRC, DEST);

const bytes = statSync(DEST).size;
const head = readFileSync(DEST).subarray(0, 24);
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = PNG_SIG.every((v, i) => head[i] === v)
  && String.fromCharCode(...head.subarray(12, 16)) === 'IHDR';
if (!isPng) {
  console.error('entry.png is not a PNG');
  process.exit(1);
}
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
console.log(`copied entry.png: ${bytes} bytes, ${width}x${height} pixels`);
const problems = [];
if (bytes > 1048576) problems.push(`over 1 MiB (${bytes} bytes)`);
if (width > 1024 || height > 1024) problems.push(`over 1024x1024 (${width}x${height})`);
if (problems.length > 0) {
  console.error('gate limits exceeded: ' + problems.join('; '));
  process.exit(1);
}
console.log('within gate limits');
