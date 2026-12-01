#!/usr/bin/env python3
"""Create downloadable role files for every piece that has role pages.

For each `docs/[piece]/roles/` folder, this script creates:

- `docs/[piece]/roles/[role].docx`: one file per role,
  to send to the actor playing that role
- `docs/[piece]/roles.docx`: all roles in one file, one role per page,
  to print
- `docs/[piece]/roles.zip`: all the separate role files in one download

These files are generated (and ignored by git), so run this script
before building the website. Requires `pandoc`.

Usage, from the project root:

    python3 scripts/create_role_downloads.py
"""
import subprocess
import zipfile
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
        texts = []
        for role_file in role_files:
            text = role_file.read_text(encoding="utf-8")
            texts.append(text)
            pandoc(text, role_file.with_suffix(".docx"), roles_dir)
        pandoc(PAGE_BREAK.join(texts), piece_dir / "roles.docx", roles_dir)
        with zipfile.ZipFile(piece_dir / "roles.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for role_file in role_files:
                docx = role_file.with_suffix(".docx")
                z.write(docx, arcname=f"{piece_dir.name}/{docx.name}")
        print(f"{piece_dir.name}: {len(role_files)} roles")


if __name__ == "__main__":
    main()
