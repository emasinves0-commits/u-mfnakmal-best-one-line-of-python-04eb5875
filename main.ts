// calmoon2 — the month you are standing in, lit by the actual moon.
// Epoch: new moon 2000-01-06; synodic month 29.53 days; today reverse-video.
import { writeFileSync, chmodSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const almanacLine: string = "import calendar as c,datetime as dt,re,math as m;d=dt.date.today();a=(d-dt.date(2000,1,6)).days%29.53;print(re.sub(rf'\\b{d.day}\\b',f'\\033[7m{d.day}\\033[0m',c.month(d.year,d.month)),'🌑🌒🌓🌔🌕🌖🌗🌘'[round(a/29.53*8)%8],f'{50*(1-m.cos(2*m.pi*a/29.53)):.0f}% lit, full moon {(d+dt.timedelta((14.77-a)%29.53)).isoformat()}')";

const outDir: string = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const entryPath: string = join(outDir, "entry.txt");
writeFileSync(entryPath, almanacLine, "utf8");
chmodSync(entryPath, 0o644);
