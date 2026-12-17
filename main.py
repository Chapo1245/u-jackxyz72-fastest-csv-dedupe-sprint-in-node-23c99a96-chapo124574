import os

ENTRY = '''// main.mjs — fastest CSV dedupe: one read, one pass, one write.
// Whole-line compare: no parsing/trimming; quoted commas, spacing kept.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
// node main.mjs <id>; bare run takes the sole /input/*.in.
const id = process.argv[2] ??
  readdirSync('/input').find(f => f.endsWith('.in'))?.slice(0, -3);
const text = readFileSync(`/input/${id}.in`, 'utf8');
if (!text) { writeFileSync(`/output/${id}.out`, ''); process.exit(0); }
const lines = text.split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore ONE trailing empty line
const [header, ...rows] = lines; // header once, unchanged, never deduped
const seen = new Set(), kept = [header];
for (const row of rows)
  if (!seen.has(row)) { seen.add(row); kept.push(row); }
// O(1) Set lookup: first wins, order kept, exact dupes drop; one join
// ends every output line with exactly one newline.
writeFileSync(`/output/${id}.out`, kept.join('\\n') + '\\n');
'''

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
