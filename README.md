# Boulpik Token

Static site for boulpiktoken.com, deployed on Cloudflare Pages (project: boulpik-token). Every push to `main` deploys.

## Languages
English `/`, French `/fr/`, Kreyòl `/ht/`, Spanish `/es/`.

Edit `src/template.html` (English) and the translation lists in `src/build.py`, then run:

    python3 src/build.py

This regenerates `index.html`, `fr/index.html`, `ht/index.html` and `es/index.html`. Commit those generated files too.

Kreyòl copy reviewed and approved (Dec 2026).
