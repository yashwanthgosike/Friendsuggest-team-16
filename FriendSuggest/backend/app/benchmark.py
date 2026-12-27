import random
import statistics
import tracemalloc
from time import perf_counter
from app.algorithms import recommend_naive, recommend_bfs

def benchmark_graph(graph, queries=100, repeats=5, seed=7):
    targets = random.Random(seed).sample(list(graph), min(queries, len(graph)))
    naive_ms, bfs_ms, naive_users, bfs_users = [], [], [], []
    naive_edges, bfs_edges, candidates = [], [], []
    tracemalloc.start()
    for _ in range(repeats):
        for target in targets:
            t = perf_counter()
            nr, nm = recommend_naive(graph, target)
            naive_ms.append((perf_counter() - t) * 1000)
            t = perf_counter()
            br, bm = recommend_bfs(graph, target)
            bfs_ms.append((perf_counter() - t) * 1000)
            if nr != br:
                tracemalloc.stop()
                raise AssertionError(f"Algorithms disagree for user {target}")
            naive_users.append(nm["users_examined"])
            bfs_users.append(bm["users_examined"])
            naive_edges.append(nm["relationships_examined"])
            bfs_edges.append(bm["relationships_examined"])
            candidates.append(bm["unique_candidates"])
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    mean = lambda xs: round(statistics.mean(xs), 4) if xs else 0
    return {
        "queries_per_repeat": len(targets), "repeats": repeats,
        "total_queries": len(targets) * repeats,
        "average_latency_ms": {"naive": mean(naive_ms), "bfs": mean(bfs_ms)},
        "average_users_examined": {"naive": mean(naive_users), "bfs": mean(bfs_users)},
        "average_relationships_traversed": {"naive": mean(naive_edges), "bfs": mean(bfs_edges)},
        "average_unique_candidates": mean(candidates),
        "peak_traced_memory_mb": round(peak / (1024 * 1024), 3),
        "rankings_identical": True
    }
