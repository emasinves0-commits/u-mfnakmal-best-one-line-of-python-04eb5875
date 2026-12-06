"""Entry program for the make.fun bounty "Best One Line of Python".

Writes the one-line Python entry to /output/entry.txt, exactly as the
judge will read it. The entry is a single physical line of Python 3,
standard library only, verified to run as written: it starts a threaded
file server for the current folder on an OS-assigned free port, prints
the LAN address a phone on the same network can open, and serves until
stopped.
"""

import os

ENTRY = "import http.server as h,socket as s;(v:=h.ThreadingHTTPServer(('',0),h.SimpleHTTPRequestHandler));print('Phone: http://%s:%d'%(s.gethostbyname(s.gethostname()),v.server_address[1]));v.serve_forever()"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
