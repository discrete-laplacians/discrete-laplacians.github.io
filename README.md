# DELTA/Δ 2027

Website for **Discrete Laplacians: Theory and Applications (DELTA/Δ)**, a satellite workshop of NetSci 2027 in Dresden.

Live at **https://discrete-laplacians.github.io/**

## Structure

```
docs/        the website (HTML + CSS), served by GitHub Pages from main/docs
logo-2027/   scripts that generate the logo and background
```

## Local preview

```bash
python3 -m http.server 8027 --directory docs
```

## Logo

The logo is the word "DL27", triangulated, with each triangle coloured by a combination of eigenvectors of the Laplacian of the triangles' adjacency graph.

```bash
pip install numpy scipy matplotlib networkx shapely triangle
python logo-2027/make_logo.py DL27
python logo-2027/make_background.py
```
