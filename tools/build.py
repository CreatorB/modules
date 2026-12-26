import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from builder.content import load_module
from builder.errors import ContentError
from builder.pdf import build_pdfs
from builder.site import build_site

ROOT = Path(__file__).resolve().parent.parent
REDIRECT = '<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>ICT Module for Santri</title><link rel="canonical" href="https://creatorbe.github.io/modules/ict/"><meta http-equiv="refresh" content="0; url=ict/"><a href="ict/">ICT Module</a></html>\n'


def main():
    parser = argparse.ArgumentParser(description="Build the module website and PDFs")
    parser.add_argument("--check", action="store_true", help="only validate the content")
    parser.add_argument("--no-pdf", action="store_true", help="build the website only")
    args = parser.parse_args()
    try:
        config, editions = load_module(ROOT / "ict")
        for edition in editions:
            print(f"{edition.language}: {len(edition.chapters)} chapters, {len(edition.front)} front pages")
        if args.check:
            return 0
        target, draft = ROOT / "dist", ROOT / "dist-new"
        if draft.exists():
            shutil.rmtree(draft)
        build_site(config, editions, ROOT / "ict", ROOT / "theme", draft / "ict", with_pdf=not args.no_pdf)
        (draft / "index.html").write_text(REDIRECT, encoding="utf-8", newline="\n")
        (draft / ".nojekyll").touch()
        pdfs = [] if args.no_pdf else build_pdfs(config, editions, ROOT / "ict", ROOT / "theme", draft / "ict")
        if target.exists():
            shutil.rmtree(target)
        draft.rename(target)
        print(f"web: {target / 'ict' / 'index.html'}")
        print(f"pdf: {len(pdfs)} files")
    except (ContentError, RuntimeError, OSError, subprocess.SubprocessError) as error:
        print(f"FAILED: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
