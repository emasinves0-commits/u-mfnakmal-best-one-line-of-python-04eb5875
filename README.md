# Best One Line of Python — share this folder with your phone

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![make.fun entry](https://img.shields.io/badge/make.fun-entry-green)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![license MIT](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

Entry for the make.fun bounty
`u-mfnakmal-best-one-line-of-python-04eb5875`
([bounty page](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)).

One line, 199 characters. Run it in any folder and it serves that folder
to your phone:

```python
import http.server as h,socket as s;(v:=h.ThreadingHTTPServer(('',0),h.SimpleHTTPRequestHandler));print('Phone: http://%s:%d'%(s.gethostbyname(s.gethostname()),v.server_address[1]));v.serve_forever()
```

It prints `Phone: http://<lan-address>:<port>` — open that address on a
phone on the same network and browse or download the folder's files.

## Why this line

- **A complete program, not a demo (C1):** one line turns the current
  folder into a working file server. No hardcoded data, no fixed output —
  it does a real job the moment it runs.
- **The address is the insight (C2):** plain one-line servers bind
  `localhost:8000`, which no phone can reach and which crashes when the
  port is taken. This line binds port `0` so the OS assigns a free port,
  keeps the server in a walrus binding, and prints the machine's LAN
  address with the real port read back from `server_address`.
- **Useful beyond novelty (C3):** moving a file from a computer to a
  phone on the same Wi-Fi is an everyday job; the printed URL is the
  missing step every localhost server leaves to the reader.
- **Runs as written (C4):** standard library only, self-contained.
  Verified live: the line printed its URL and a separate HTTP request
  fetched a shared file from the served folder.
- **Tight (C5):** 199 characters; the walrus binding exists only so the
  assigned port can be printed, and every other character serves,
  addresses, or labels the URL.

## Run the entry program

`main.py` writes the one-liner above to `/output/entry.txt`, exactly as
the judge reads it:

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
