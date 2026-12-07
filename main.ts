import { mkdirSync, writeFileSync, chmodSync } from "node:fs";
import { join } from "node:path";

const ENTRY = "import os,sys,time,subprocess as sp;c=sys.argv[1:];m=lambda:{f:os.stat(f).st_mtime for f in os.listdir()};p=[m()];sp.run(c);[(print('\\033[2J\\033[H↻ changed',time.strftime('%H:%M:%S')),sp.run(c),p.__setitem__(0,m()))for _ in iter(int,1)if time.sleep(.5)or m()!=p[0]]";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, "entry.txt");
writeFileSync(outPath, ENTRY + "\n", "utf-8");
chmodSync(outPath, 0o644);
