"""Build and verify the public Pages tree from tracked, registered files only."""
from __future__ import annotations

import argparse
import filecmp
import shutil
import subprocess
from pathlib import Path

from build_sitemap import LANGS, PAGES, SITE_ROOT, relative_url_path
from project_pages_data import REDIRECT_CONFIGS

ROOT_FILES = {"CNAME", "llms.txt", "robots.txt", "sitemap.xml"}
MEDIA = {".avif", ".webp", ".png", ".jpg", ".jpeg", ".ico", ".svg", ".webmanifest"}


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=SITE_ROOT).decode("utf-8").rstrip("\n")


def public_html() -> set[Path]:
    files = {Path(relative_url_path(lang, slug)) / "index.html"
             for slug, _, _ in PAGES for lang in LANGS}
    for lang in LANGS:
        prefix = Path() if lang == "en" else Path(lang)
        files.add(prefix / "thank-you/index.html")
        for slug, config in REDIRECT_CONFIGS.items():
            files.add(prefix / config.get("source_path", f"projects/{slug}") / "index.html")
    return files | {Path("404.html")}


def public_files() -> set[Path]:
    tracked = {Path(p) for p in git("ls-files", "-z").split("\0") if p}
    expected = public_html() | {Path(p) for p in ROOT_FILES}
    for path in tracked:
        if path.parts[0] in {"assets", "photos"}:
            if (path.suffix.lower() not in MEDIA | {".css", ".js", ".json"}
                    or "source" in path.parts or any(p.startswith(".") for p in path.parts)):
                raise ValueError(f"Unrecognized public asset: {path}")
            expected.add(path)
        elif path.parent == Path("pricing/files") and path.suffix == ".pdf":
            expected.add(path)
    for path in sorted(expected):
        source = SITE_ROOT / path
        if (path not in tracked or not source.is_file() or source.resolve() != source
                or not source.is_relative_to(SITE_ROOT) or ".." in path.parts):
            raise ValueError(f"Missing, unsafe or untracked public file: {path}")
    return expected


def verify(directory: Path, expected: set[Path]) -> None:
    actual = set()
    for item in directory.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"Symlink in public artifact: {item}")
        if not item.is_dir():
            actual.add(item.relative_to(directory))
    if actual != expected:
        raise ValueError(f"Unexpected or missing artifact paths: {sorted(actual ^ expected)[:10]}")
    for path in sorted(expected):
        if not filecmp.cmp(SITE_ROOT / path, directory / path, shallow=False):
            raise ValueError(f"Artifact content differs: {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New directory for the public copy")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    expected = public_files()
    if not args.check_only:
        args.directory.mkdir()
        for path in sorted(expected):
            target = args.directory / path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SITE_ROOT / path, target)
    verify(args.directory, expected)
    print(f"Verified {len(expected)} public files including {len(public_html())} HTML files.")


if __name__ == "__main__":
    main()
