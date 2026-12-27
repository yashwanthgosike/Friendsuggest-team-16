from random import Random

def generate_graph(user_count=1200, edge_count=3600, seed=42):
    if user_count < 1:
        return {}
    rng = Random(seed)
    graph = {u: set() for u in range(1, user_count + 1)}
    edges = set()
    communities = max(1, min(20, user_count // 50 or 1))

    def add(a, b):
        if a == b:
            return
        edge = (min(a, b), max(a, b))
        if edge not in edges:
            edges.add(edge)
            graph[a].add(b)
            graph[b].add(a)

    # Local community backbone; communities are mostly disconnected.
    for c in range(communities):
        lo = c * user_count // communities + 1
        hi = (c + 1) * user_count // communities
        for u in range(lo, hi):
            add(u, u + 1)
        # A few hubs per community.
        hub_count = max(1, (hi - lo + 1) // 100)
        for hub in range(lo, min(hi + 1, lo + hub_count)):
            for _ in range(min(30, hi - lo)):
                add(hub, rng.randint(lo, hi))

    target = max(edge_count, len(edges))
    attempts = 0
    while len(edges) < target and attempts < target * 12 + 100:
        attempts += 1
        u = rng.randint(1, user_count)
        c = (u - 1) * communities // user_count
        lo = c * user_count // communities + 1
        hi = (c + 1) * user_count // communities
        # Sparse cross-community links, otherwise stay within community.
        v = rng.randint(1, user_count) if communities > 1 and rng.random() < 0.06 else rng.randint(lo, hi)
        add(u, v)
    return graph

def graph_stats(graph):
    degrees = [len(x) for x in graph.values()]
    return {
        "users": len(graph),
        "friendships": sum(degrees) // 2,
        "average_degree": round(sum(degrees) / len(degrees), 2) if degrees else 0,
        "max_degree": max(degrees, default=0),
        "isolated_users": sum(d == 0 for d in degrees)
    }

DEMO_GRAPH = {
    1:{2,3}, 2:{1,4,5}, 3:{1,5,6}, 4:{2,7},
    5:{2,3,7}, 6:{3,8}, 7:{4,5}, 8:{6}, 9:set()
}
_GRAPH = DEMO_GRAPH

def get_graph():
    return _GRAPH

def set_graph(graph):
    global _GRAPH
    _GRAPH = graph
