"""Render peta rute evakuasi tsunami."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from graph_loader import load_graph, load_shelters, nearest_node
from dijkstra_astar import route_to_nearest_shelter

ROOT = Path(__file__).resolve().parents[1]


def render(G, route, shelters, out=ROOT / "output/evacuation_route.png"):
    out.parent.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 7))
    for u, v in G.edges():
        ax.plot([G.nodes[u]["lon"], G.nodes[v]["lon"]], [G.nodes[u]["lat"], G.nodes[v]["lat"]],
                color="#c9ced6", lw=0.8, zorder=1)
    xs = [G.nodes[n]["lon"] for n in G.nodes]
    ys = [G.nodes[n]["lat"] for n in G.nodes]
    rs = [G.nodes[n]["risk"] for n in G.nodes]
    sc = ax.scatter(xs, ys, c=rs, cmap="YlOrRd", s=28, zorder=2)
    plt.colorbar(sc, ax=ax, label="tingkat risiko bahaya")
    path = route["path"]
    ax.plot([G.nodes[n]["lon"] for n in path], [G.nodes[n]["lat"] for n in path],
            color="#1565c0", lw=3, marker="o", ms=4, label="rute evakuasi", zorder=3)
    for s in shelters:
        ax.scatter(s["lon"], s["lat"], marker="^", s=140, color="green", edgecolor="black", zorder=4)
        ax.annotate(s["name"], (s["lon"], s["lat"]), textcoords="offset points", xytext=(6, 4), fontsize=8)
    ax.scatter(G.nodes[path[0]]["lon"], G.nodes[path[0]]["lat"], marker="*", s=220, color="blue", zorder=5)
    ax.set_title(f"Rute evakuasi terpendek ke {route['shelter']} ({route['cost']} km-terboboti)")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(out, dpi=120)
    plt.close(fig)
    return out


if __name__ == "__main__":
    G = load_graph()
    shelters = load_shelters()
    start = min(G.nodes, key=lambda n: G.nodes[n]["lon"])  # node paling pesisir (barat)
    route = route_to_nearest_shelter(G, start, shelters)
    print("start:", start, "-> shelter:", route["shelter"], "biaya:", route["cost"])
    print("rute:", " -> ".join(route["path"]))
    print("gambar disimpan di:", render(G, route, shelters))
