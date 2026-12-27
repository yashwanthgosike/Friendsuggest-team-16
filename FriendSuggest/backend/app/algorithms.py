from collections import Counter
from time import perf_counter

def _rank(counts, excluded):
    ranked = ((uid, count) for uid, count in counts.items()
              if uid not in excluded and count > 0)
    return [{"user_id": uid, "mutual_count": count}
            for uid, count in sorted(ranked, key=lambda x: (-x[1], x[0]))]

def recommend_naive(graph, target):
    # Full scan: for every vertex, inspect each direct friend of the target.
    if target not in graph:
        raise KeyError(f"Unknown user: {target}")
    direct = set(graph[target])
    counts = {}
    relationships = 0
    examined = 0
    for candidate in graph:
        examined += 1
        if candidate == target or candidate in direct:
            continue
        mutual = 0
        for friend in direct:
            relationships += 1
            if candidate in graph[friend]:
                mutual += 1
        if mutual:
            counts[candidate] = mutual
    return _rank(counts, direct | {target}), {
        "users_examined": examined,
        "relationships_examined": relationships,
        "unique_candidates": len(counts)
    }

def recommend_bfs(graph, target):
    # Explore adjacency lists of direct friends only: maximum path length is 2.
    if target not in graph:
        raise KeyError(f"Unknown user: {target}")
    direct = set(graph[target])
    counts = Counter()
    relationships = 0
    for friend in direct:
        for candidate in graph[friend]:
            relationships += 1
            if candidate != target and candidate not in direct:
                counts[candidate] += 1
    return _rank(counts, direct | {target}), {
        "users_examined": len(counts),
        "relationships_examined": relationships,
        "unique_candidates": len(counts)
    }

def run_recommendation(graph, target, algorithm="bfs"):
    start = perf_counter()
    if algorithm == "naive":
        result, metrics = recommend_naive(graph, target)
    elif algorithm in ("bfs", "optimized"):
        result, metrics = recommend_bfs(graph, target)
    else:
        raise ValueError("algorithm must be naive or bfs")
    metrics["latency_ms"] = (perf_counter() - start) * 1000
    metrics["algorithm"] = "bfs" if algorithm == "optimized" else algorithm
    return result, metrics
