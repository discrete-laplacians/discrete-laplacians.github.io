import numpy as np, networkx as nx
rng = np.random.default_rng(27)
W, H, N, R = 1600, 560, 420, 60
pts = rng.random((N, 2)) * [W, H]
G = nx.random_geometric_graph(N, R, pos={i: p for i, p in enumerate(pts)}, dim=2, p=2)
# random_geometric_graph with pos in pixel units: radius in same units
edges = [(u, v) for u, v in G.edges if np.linalg.norm(pts[u]-pts[v]) < R]
d = "".join(f"M{pts[u][0]:.0f} {pts[u][1]:.0f}L{pts[v][0]:.0f} {pts[v][1]:.0f}" for u, v in edges)
circles = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.6"/>' for x, y in pts)
open(__import__("pathlib").Path(__file__).parents[1] / "docs/assets/network.svg", "w").write(
 f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">'
 f'<path d="{d}" stroke="#a9a2a3" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
 f'<g fill="#8f8889">{circles}</g></svg>\n')
print(len(edges), "edges")
