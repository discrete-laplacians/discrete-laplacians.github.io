"""Make the DL27 logo: Laplacian eigenvector colouring of a triangulated "DL27" outline.

Same pipeline as last year's make-logo.ipynb, but the text outline is generated
directly from DejaVu Sans Bold (as in the Inkscape original: size 17.6389,
letter-spacing -3.97669) instead of being drawn by hand.

Usage: .venv/bin/python logo-2027/make_logo.py [TEXT]
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import shapely.geometry as geom
import triangle as tr
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextPath
from scipy.sparse.linalg import eigsh
from shapely.ops import unary_union

HERE = Path(__file__).parent
TEXT = sys.argv[1] if len(sys.argv) > 1 else "DL27"
SIZE = 17.6389
SPACING = -3.97669
FONT = FontProperties(family="DejaVu Sans", weight="bold")


def glyph_polygon(ch, x0):
    """Outline of one glyph as a shapely (Multi)Polygon, shifted by x0."""
    tp = TextPath((x0, 0), ch, size=SIZE, prop=FONT)
    rings = [geom.Polygon(p) for p in tp.to_polygons() if len(p) >= 3]
    rings.sort(key=lambda r: r.area, reverse=True)
    shape = geom.Polygon()
    for r in rings:  # even-odd: inner rings are holes
        shape = shape.symmetric_difference(r)
    return shape, tp.get_extents()


def text_polygon(text):
    x, shapes = 0.0, []
    for ch in text:
        shape, _ = glyph_polygon(ch, x)
        shapes.append(shape)
        adv = TextPath((0, 0), ch + "|", size=SIZE, prop=FONT).get_extents().width \
            - TextPath((0, 0), "|", size=SIZE, prop=FONT).get_extents().width
        x += adv + SPACING
    poly = unary_union(shapes)
    if poly.geom_type != "Polygon":
        raise ValueError(f"glyphs do not form one connected shape ({poly.geom_type})")
    return poly


def save_outline_svg(poly, path):
    minx, miny, maxx, maxy = poly.bounds
    def ring_d(r):
        pts = [(x - minx, maxy - y) for x, y in r.coords]
        return "M " + " L ".join(f"{x:.4f},{y:.4f}" for x, y in pts) + " Z"
    d = " ".join(ring_d(r) for r in [poly.exterior, *poly.interiors])
    w, h = maxx - minx, maxy - miny
    path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" '
        f'viewBox="0 0 {w:.4f} {h:.4f}"><path d="{d}" fill="none" stroke="#000" '
        f'stroke-width="0.373"/></svg>\n')


def constrained_triangulation(poly, max_area):
    verts = list(poly.exterior.coords)[:-1]
    segs = [(i, (i + 1) % len(verts)) for i in range(len(verts))]
    holes = []
    for interior in poly.interiors:
        h = list(interior.coords)[:-1]
        off = len(verts)
        segs += [(off + i, off + (i + 1) % len(h)) for i in range(len(h))]
        verts += h
        holes.append(geom.Polygon(h).representative_point().coords[0])
    A = {"vertices": verts, "segments": segs}
    if holes:
        A["holes"] = holes
    T = tr.triangulate(A, f"pq a{max_area}")
    return [geom.Polygon([T["vertices"][i] for i in t]) for t in T["triangles"]]


def dual_graph(triangles):
    G = nx.Graph()
    G.add_nodes_from(range(len(triangles)))
    for i, ti in enumerate(triangles):
        for j in range(i + 1, len(triangles)):
            if ti.touches(triangles[j]):
                G.add_edge(i, j)
    return G


def render(triangles, f, path, cmap=plt.cm.inferno):
    f = (f - f.min()) / (f.max() - f.min())
    fig, ax = plt.subplots(dpi=200)
    for t, v in zip(triangles, f):
        x, y = t.exterior.xy
        ax.fill(x, y, facecolor=cmap(v), edgecolor=cmap(v), linewidth=0.4)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.savefig(path, transparent=True, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


if __name__ == "__main__":
    poly = text_polygon(TEXT)
    tag = TEXT.lower()
    save_outline_svg(poly, HERE / f"{tag}-outline.svg")
    poly = poly.simplify(0.5, preserve_topology=True)
    triangles = constrained_triangulation(poly, max_area=10)
    G = dual_graph(triangles)
    print(len(triangles), "triangles; connected:", nx.is_connected(G))
    L = nx.laplacian_matrix(G).astype(float)
    vals, vecs = eigsh(L, k=12, which="SM")
    vecs = vecs[:, np.argsort(vals)]
    # Fix sign so the left end (the "D") is dark, as last year.
    cx = np.array([t.centroid.x for t in triangles])
    for k in range(vecs.shape[1]):
        if np.corrcoef(cx, vecs[:, k])[0, 1] < 0:
            vecs[:, k] *= -1

    out = HERE / "candidates"
    out.mkdir(exist_ok=True)
    for k in range(1, 8):
        render(triangles, vecs[:, 1] + 0.5 * vecs[:, k] if k > 1 else vecs[:, 1],
               out / f"{tag}-v1+0.5v{k}.png")


    # Final choice (closest to last year's look: dark D, bright top of the 2).
    f = vecs[:, 1] + 0.5 * vecs[:, 2]
    render(triangles, f, HERE / f"{tag}-eigen.svg")
    render(triangles, f, HERE / f"{tag}-eigen.png")
