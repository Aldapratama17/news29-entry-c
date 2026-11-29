// NIGHT FINAL - Sunday 29 November 2026.
// Artwork source: render.py (Pillow). Runtime uses only Node standard library.
import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(outputDir, { recursive: true });
copyFileSync(join(dirname(fileURLToPath(import.meta.url)), 'assets', 'candidateC.png'),
             join(outputDir, 'entry.png'));
