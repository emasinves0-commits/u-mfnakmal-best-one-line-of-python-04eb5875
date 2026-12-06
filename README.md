[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/emasinves0-commits/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/emasinves0-commits/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python — share this folder with your phone

Entry for the make.fun bounty `u-mfnakmal-best-one-line-of-python-04eb5875`.

One line of Python, 199 characters, turns the current folder into a LAN
file server. It binds port `0` so the operating system assigns a free
port, prints `Phone: http://<lan-address>:<port>`, and serves until
stopped — open that URL on a phone on the same network to browse or
download the folder's files. Standard library only, no hardcoded data.

```python
import http.server as h,socket as s;(v:=h.ThreadingHTTPServer(('',0),h.SimpleHTTPRequestHandler));print('Phone: http://%s:%d'%(s.gethostbyname(s.gethostname()),v.server_address[1]));v.serve_forever()
```

## Run the entry program

`main.py` writes the one-liner above to `entry.txt` in the output
directory, exactly as the judge reads it. The output directory comes
from the `MAKEFUN_OUTPUT_DIR` environment variable (falling back to
`/output`), so the program also works when the repository is mounted
read-only and the working directory is elsewhere:

```bash
python3 main.py
cat entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
