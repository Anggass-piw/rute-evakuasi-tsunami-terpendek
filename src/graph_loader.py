"""Muat jaringan jalan (GraphML) dan titik shelter (GeoJSON)."""
import json
import math
from pathlib import Path
import networkx as nx

ROOT = Path(__file__).resolve().parents[1]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def load_graph(path=ROOT / "data/road_network.graphml"):
    G = nx.read_graphml(path)
    for n, d in G.nodes(data=True):
        d["lat"], d["lon"], d["risk"] = float(d["lat"]), float(d["lon"]), float(d["risk"])
    for u, v, d in G.edges(data=True):
        dist = haversine(G.nodes[u]["lat"], G.nodes[u]["lon"], G.nodes[v]["lat"], G.nodes[v]["lon"])
        d["length_km"] = round(float(d.get("length_km", dist)), 4)
        risk = max(G.nodes[u]["risk"], G.nodes[v]["risk"])
        d["cost"] = round(d["length_km"] * (1 + 3 * risk), 4)
    return G


def load_shelters(path=ROOT / "data/shelter_points.geojson"):
    data = json.loads(Path(path).read_text())
    return [{"name": f["properties"]["name"],
             "lon": f["geometry"]["coordinates"][0],
             "lat": f["geometry"]["coordinates"][1],
             "capacity": f["properties"].get("capacity", 0)} for f in data["features"]]


def nearest_node(G, lat, lon):
    return min(G.nodes, key=lambda n: haversine(lat, lon, G.nodes[n]["lat"], G.nodes[n]["lon"]))


def blocked_set(G, risk_limit=0.85):
    return {n for n, d in G.nodes(data=True) if d["risk"] > risk_limit}


if __name__ == "__main__":
    G = load_graph()
    print("node:", G.number_of_nodes(), "edge:", G.number_of_edges())
    print("shelter:", [s["name"] for s in load_shelters()])
