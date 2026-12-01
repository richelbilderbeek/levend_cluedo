# Levend Cluedo

Levend Cluedo is an improvised theatre-play in which every actor gets
a personal script with his/her character's history and from then on improvises.

This repository contains multiple Levend Cluedo scripts.

**View the website at <https://richelbilderbeek.github.io/levend_cluedo/>**

## Repository layout

- `docs/`: the website content, one folder per script
  - `docs/[script]/README.md`: the page of a script
  - `docs/[script]/roles/`: one page per role (where available)
- `scripts/create_role_downloads.py`: creates the downloadable role files
- `Unprocessed/`: older versions of 'De Ontdekking Van De Hemel'

## Build the website locally

```bash
pip install zensical
./scripts/deploy_zensical_website_locally.sh
```

This requires `pandoc` to be installed.
