# DELTA/Δ 2027

Website for **Discrete Laplacians: Theory and Applications (DELTA/Δ)**, a satellite workshop of NetSci 2027 in Dresden.

Live at **https://discrete-laplacians.github.io/**

## Editing

All the text is in [`docs/index.md`](docs/index.md): the banner fields at the top, then the page in Markdown. Each `## Heading` becomes its own section. Edit it on GitHub (pencil icon → *Commit changes*) and the site updates within a minute or two.

```
docs/index.md            page content
docs/_layouts/default.html   page layout (banner, logo, footer)
docs/style.css           styles
logo-2027/               scripts that generate the logo and background
```

To preview locally (needs Ruby):

```bash
bundle install
bundle exec jekyll serve --source docs
```

## Logo

The logo is the word "DL27", triangulated, with each triangle coloured by a combination of eigenvectors of the Laplacian of the triangles' adjacency graph.

```bash
pip install numpy scipy matplotlib networkx shapely triangle
python logo-2027/make_logo.py DL27
python logo-2027/make_background.py
```
