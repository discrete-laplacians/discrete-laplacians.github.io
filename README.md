# DELTA/Δ 2027: website

Website for **Discrete Laplacians: Theory and Applications (DELTA/Δ)**, a half-day satellite of NetSci 2027 in Dresden.

```
docs/          the website (plain HTML + CSS, no build step), served by GitHub Pages
  index.html   all the content
  style.css
  assets/      logo, network background, favicon
logo-2027/     scripts that generate the logo and background
```

## Editing

All content is in `docs/index.html`. Everything still to be decided is marked with a `TODO` comment and/or a `<span class="tbc">` badge:

```bash
grep -n "TODO\|tbc" docs/index.html
```

Preview locally:

```bash
python3 -m http.server 8027 --directory docs
```

then open http://localhost:8027.

## Regenerating the logo / background

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv numpy scipy matplotlib networkx shapely triangle
.venv/bin/python logo-2027/make_logo.py DL27      # writes logo-2027/dl27-eigen.{svg,png} and candidates/
.venv/bin/python logo-2027/make_background.py     # writes docs/assets/network.svg
cp logo-2027/dl27-eigen.svg docs/assets/logo.svg
cp logo-2027/dl27-eigen.png docs/assets/logo.png
```

## Deploying (GitHub Pages)

1. Create a GitHub organisation (e.g. `delta-laplacians`) and make at least two organisers owners.
2. Create a **public** repo in it and push this folder.
3. *Settings → Pages → Build and deployment*: source "Deploy from a branch", branch `main`, folder `/docs`.

The site appears at `https://<org>.github.io/<repo>/`. If the repo is named `<org>.github.io`, it's served at `https://<org>.github.io/` instead.

Every push or merge to `main` updates the live site. Work on drafts in another branch, and merge when ready. Draft branches are visible in the public repo, but not on the site.

## Notes

- The repo is public: don't commit private material. `.gitignore` keeps `DELTA.pdf` (the application, with organisers' emails) and the old 2026 logo folder out of git.
- HTML comments (`TODO`s) are visible in the page source.
- There are no external fonts, scripts or trackers, so no cookie banner is needed. Keep it that way (e.g. don't add Google Fonts) to avoid GDPR issues.
