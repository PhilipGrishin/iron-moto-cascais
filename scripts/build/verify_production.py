"""Compare the public site to a clean checkout of the exact Pages revision."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.parse import quote

from build_sitemap import DOMAIN, LANGS, SITE_ROOT, relative_url_path
from pages_artifact import git, public_files


def decode_email(value: bytes) -> bytes:
    data = bytes.fromhex(value.decode("ascii"))
    return bytes(byte ^ data[0] for byte in data[1:])


def normalize_edge(data: bytes) -> bytes:
    """Undo only the observed Cloudflare contact-email substitutions."""
    data = re.sub(
        rb'<(span|a)\b[^>]*class="__cf_email__" data-cfemail="([a-f0-9]+)">[^<]*</\1>',
        lambda match: decode_email(match[2]), data,
    )
    data = re.sub(
        rb'/cdn-cgi/l/email-protection#([a-f0-9]+)',
        lambda match: b"mailto:" + decode_email(match[1]), data,
    )
    return re.sub(
        rb'<script data-cfasync="false" src="/cdn-cgi/scripts/[a-f0-9]+/'
        rb'cloudflare-static/email-decode\.min\.js"></script>', b"", data,
    )


def compare(path: Path) -> str | None:
    route = ("/" + path.as_posix()).removesuffix("/index.html") + (
        "/" if path.name == "index.html" else ""
    )
    url = DOMAIN + quote(route) + "?icm-check=" + str(time.time_ns())
    response = subprocess.run(
        ["curl", "-q", "--silent", "--show-error", "--compressed", "--connect-timeout", "6",
         "--max-time", "25", "-A", "Mozilla/5.0 (ICM release verification)",
         "-H", "Cache-Control: no-cache", "--write-out", "%{http_code}", url],
        capture_output=True,
    )
    if response.returncode:
        return f"curl error {response.returncode}"
    status = response.stdout[-3:]
    if status != b"200":
        return f"HTTP {status.decode('ascii')}"
    body = response.stdout[:-3]
    if path.suffix == ".html":
        body = normalize_edge(body)
    if body != (SITE_ROOT / path).read_bytes():
        return "content mismatch"
    return None


def check_revision(sha: str) -> None:
    if git("rev-parse", "HEAD") != sha or git("status", "--porcelain", "--untracked-files=no"):
        raise SystemExit("Use a clean checkout at the exact published SHA")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sha", required=True, help="Full deployed Git commit SHA")
    parser.add_argument("--base", help="Previous revision, to include changed media")
    parser.add_argument("--smoke", action="store_true", help="Homes, discovery and runtime only")
    parser.add_argument("--all-files", action="store_true", help="Also check every image and PDF")
    args = parser.parse_args()
    check_revision(args.sha)
    public = public_files() - {Path("CNAME")}
    paths = {Path(relative_url_path(lang, "")) / "index.html" for lang in LANGS}
    paths.update(p for p in public if p.suffix in {".xml", ".txt", ".css", ".js", ".json"})
    if not args.smoke:
        paths.update(p for p in public if p.suffix in {".html", ".pdf"})
    if args.all_files:
        paths = public
    if args.base:
        base = git("rev-parse", "--verify", "--end-of-options", args.base + "^{commit}")
        changed = git("diff", "--name-only", "-z", base, args.sha, "--")
        paths.update(public.intersection(Path(p) for p in changed.split("\0") if p))
    failures = {}
    pending = sorted(paths)
    for delay in (0, 4, 12, 24):
        if delay:
            print(f"Retrying {len(pending)} URLs after {delay}s", flush=True)
            time.sleep(delay)
        with ThreadPoolExecutor(max_workers=4) as pool:
            failures = {p: error for p, error in zip(pending, pool.map(compare, pending)) if error}
        if not failures:
            break
        pending = sorted(failures)
    check_revision(args.sha)
    for path, error in failures.items():
        print(f"{path}: {error}", file=sys.stderr)
    print(f"{args.sha}: {len(paths) - len(failures)}/{len(paths)} production matches, "
          f"{sum(p.suffix == '.html' for p in paths)} HTML checked")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
