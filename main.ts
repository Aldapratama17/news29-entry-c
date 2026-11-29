import { copyFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

// Resolve the artwork beside this entrypoint, independently of the working directory.
const artworkPath = fileURLToPath(new URL('./assets/candidateC.png', import.meta.url));
const destinationDirectory = process.env.MAKEFUN_OUTPUT_DIR || '/output';

mkdirSync(destinationDirectory, { recursive: true });
copyFileSync(artworkPath, join(destinationDirectory, 'entry.png'));
