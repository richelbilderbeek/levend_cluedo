#!/usr/bin/env python3
"""Create a Word document with all roles for every piece that has role pages.

For each `docs/[piece]/roles/` folder, this script creates
`docs/[piece]/roles.docx`: all roles in one file, one role per page,
for the organisers to print.

These files are generated (and ignored by git), so run this script
before building the website. Requires `pandoc`.

Usage, from the project root:

    python3 scripts/create_role_downloads.py
"""
import subprocess
from pathlib import Path

PAGE_BREAK = '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'


def pandoc(markdown: str, target: Path, resource_path: Path) -> None:
    subprocess.run(
        ["pandoc", "--from", "gfm+raw_attribute", "--to", "docx",
         "--resource-path", str(resource_path), "--output", str(target)],
        input=markdown, text=True, check=True,
    )


def main() -> None:
    docs = Path(__file__).resolve().parent.parent / "docs"
    for roles_dir in sorted(docs.glob("*/roles")):
        piece_dir = roles_dir.parent
        role_files = sorted(roles_dir.glob("*.md"))
        texts = [f.read_text(encoding="utf-8") for f in role_files]
        pandoc(PAGE_BREAK.join(texts), piece_dir / "roles.docx", roles_dir)
        print(f"{piece_dir.name}: {len(role_files)} roles")


if __name__ == "__main__":
    main()
