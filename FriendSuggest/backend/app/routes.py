from flask import Blueprint, jsonify, request
from app.algorithms import run_recommendation
from app.graph_store import get_graph, graph_stats, generate_graph

api = Blueprint("api", __name__)

@api.get("/health")
def health():
    return jsonify({"status":"ok", "service":"FriendSuggest API"})

@api.get("/stats")
def stats():
    return jsonify(graph_stats(get_graph()))

@api.get("/users")
def users():
    graph = get_graph()
    query = request.args.get("search", "").strip().lower()
    limit = min(max(int(request.args.get("limit", 100)), 1), 500)
    return jsonify([{"user_id":u, "degree":len(graph[u])}
                    for u in graph if query in str(u).lower()][:limit])

@api.get("/recommendations/<int:user_id>")
def recommendations(user_id):
    try:
        result, metrics = run_recommendation(get_graph(), user_id, request.args.get("algorithm", "bfs"))
        return jsonify({"target_user":user_id, "recommendations":result, "metrics":metrics})
    except KeyError as exc:
        return jsonify({"error":str(exc)}), 404
    except ValueError as exc:
        return jsonify({"error":str(exc)}), 400

@api.get("/network/<int:user_id>")
def network(user_id):
    graph = get_graph()
    if user_id not in graph:
        return jsonify({"error":"Unknown user"}), 404
    direct = graph[user_id]
    nodes = {user_id} | set(direct)
    for friend in direct:
        nodes.update(graph[friend])
    ordered = sorted(nodes)
    edges = [{"source":u,"target":v} for u in ordered for v in graph[u] if v in nodes and u < v]
    return jsonify({"target_user":user_id,
        "nodes":[{"id":u,"degree":len(graph[u]),"level":0 if u==user_id else 1 if u in direct else 2} for u in ordered],
        "edges":edges})

@api.post("/benchmark")
def benchmark():
    # Small interactive benchmark only. Use the CLI for the required full suite.
    from app.benchmark import benchmark_graph
    body = request.get_json(silent=True) or {}
    users = min(max(int(body.get("users",1000)),100),10000)
    edges = min(max(int(body.get("friendships",users*3)),users),users*10)
    queries = min(max(int(body.get("queries",5)),1),20)
    repeats = min(max(int(body.get("repeats",1)),1),3)
    graph = generate_graph(users, edges, seed=42)
    result = benchmark_graph(graph, queries, repeats, seed=43)
    result["dataset"] = graph_stats(graph)
    return jsonify(result)
