import argparse, csv, json, os
from app.graph_store import generate_graph, graph_stats
from app.benchmark import benchmark_graph

DEFAULT = [(1000,3000),(10000,30000),(50000,200000),(100000,500000),(500000,2000000)]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--sizes",nargs="*",type=int)
    parser.add_argument("--queries",type=int,default=100)
    parser.add_argument("--repeats",type=int,default=5)
    parser.add_argument("--output",default="../benchmark-results")
    args=parser.parse_args()
    sizes=[(n, int(n*(3 if n<50000 else 4))) for n in args.sizes] if args.sizes else DEFAULT
    os.makedirs(args.output,exist_ok=True)
    rows=[]
    for i,(users,edges) in enumerate(sizes):
        print(f"Generating {users:,} users / {edges:,} friendships",flush=True)
        graph=generate_graph(users,edges,seed=100+i)
        print("Actual:",graph_stats(graph),flush=True)
        metrics=benchmark_graph(graph,args.queries,args.repeats,seed=200+i)
        row={"requested_users":users,"requested_friendships":edges,"actual":graph_stats(graph),**metrics}
        rows.append(row)
        print(json.dumps(row,indent=2),flush=True)
    with open(os.path.join(args.output,"benchmark-results.json"),"w",encoding="utf-8") as f:
        json.dump(rows,f,indent=2)
    with open(os.path.join(args.output,"benchmark-summary.csv"),"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(["users","friendships","naive_avg_ms","bfs_avg_ms","naive_users_examined","bfs_users_examined","naive_relationships","bfs_relationships","unique_candidates","peak_memory_mb","rankings_identical"])
        for r in rows:
            w.writerow([r["actual"]["users"],r["actual"]["friendships"],r["average_latency_ms"]["naive"],r["average_latency_ms"]["bfs"],r["average_users_examined"]["naive"],r["average_users_examined"]["bfs"],r["average_relationships_traversed"]["naive"],r["average_relationships_traversed"]["bfs"],r["average_unique_candidates"],r["peak_traced_memory_mb"],r["rankings_identical"]])
    print("Saved benchmark outputs to",args.output)

if __name__=="__main__":
    main()
