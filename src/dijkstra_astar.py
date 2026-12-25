"""Implementasi Dijkstra dan A* dari nol + pencarian rute ke shelter terdekat."""
import heapq
import math
from graph_loader import haversine


def dijkstra(G, source, target=None, weight="cost", blocked=frozenset()):
    dist = {source: 0.0}
    prev = {}
    pq = [(0.0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, math.inf):
            continue
        if u == target:
            break
        for v in G.neighbors(u):
            if v in blocked or u in blocked:
                continue
            nd = d + G[u][v][weight]
            if nd < dist.get(v, math.inf):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    return dist, prev


def astar(G, source, target, weight="cost", blocked=frozenset()):
    def h(n):
        return haversine(G.nodes[n]["lat"], G.nodes[n]["lon"], G.nodes[target]["lat"], G.nodes[target]["lon"])
    g = {source: 0.0}
    prev = {}
    pq = [(h(source), 0.0, source)]
    while pq:
        _, du, u = heapq.heappop(pq)
        if u == target:
            break
        if du > g.get(u, math.inf):
            continue
        for v in G.neighbors(u):
            if v in blocked:
                continue
            nd = du + G[u][v][weight]
            if nd < g.get(v, math.inf):
                g[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd + h(v), nd, v))
    if target not in g:
        return math.inf, []
    path, cur = [], target
    while cur != source:
        path.append(cur)
        cur = prev[cur]
    path.append(source)
    return g[target], path[::-1]


def route_to_nearest_shelter(G, start, shelters, risk_limit=0.85):
    blocked = {n for n, d in G.nodes(data=True) if d["risk"] > risk_limit}
    blocked.discard(start)
    best = None
    for sh in shelters:
        node = min(G.nodes, key=lambda n: haversine(sh["lat"], sh["lon"], G.nodes[n]["lat"], G.nodes[n]["lon"]))
        if node in blocked:
            continue
        cost, path = astar(G, start, node, blocked=blocked)
        if best is None or cost < best["cost"]:
            best = {"shelter": sh["name"], "node": node, "cost": round(cost, 3), "path": path}
    return best
