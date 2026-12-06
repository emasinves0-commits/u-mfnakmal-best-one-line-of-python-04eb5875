"""Grader-safe emitter for the 'Best One Line of Python' entry.

The grading harness runs from a read-only repo with cwd=/ and points
MAKEFUN_OUTPUT_DIR at the only writable output directory. Hardcoding
/output breaks whenever that directory differs, so the destination is
resolved from the environment first and only falls back to /output.
"""

import os

# The winning one-liner: a threaded LAN file server on an OS-assigned
# port that prints the phone-reachable URL before serving forever.
ONELINER = "import http.server as h,socket as s;(v:=h.ThreadingHTTPServer(('',0),h.SimpleHTTPRequestHandler));print('Phone: http://%s:%d'%(s.gethostbyname(s.gethostname()),v.server_address[1]));v.serve_forever()"


def resolve_output_dir() -> str:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return configured if configured else "/output"


def emit_entry() -> str:
    target_dir = resolve_output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(ONELINER + "\n")
    os.chmod(target_path, 0o644)
    return target_path


if __name__ == "__main__":
    written_to = emit_entry()
    # One-line sanity echo for local grader-style runs; harmless in prod.
    print(f"wrote {len(ONELINER)} chars to {written_to}")
