import sys
import time

from graph import Graph
from kruskal import kruskal
from prim import prim


def measure(name, algorithm, graph, runs):
    """Runs one algorithm several times and prints the fastest run."""
    times = []
    for _ in range(runs):
        start = time.perf_counter()
        chosen, cost = algorithm(graph)
        times.append((time.perf_counter() - start) * 1000)

    if len(chosen) < graph.n - 1:
        print(f"{name}: the graph is not connected, no spanning tree")
        return
    if graph.n <= 10:  # small graph: show the steps
        print(f"{name}, edges in the order they were chosen:")
        for u, v, w in chosen:
            print(f"  {u} - {v}  ({w})")
    # benchmark.py reads this line
    print(f"RESULT {name} {cost} {min(times):.4f}")


if len(sys.argv) < 2:
    sys.exit("Usage: python main.py graph.txt [runs]")
runs = int(sys.argv[2]) if len(sys.argv) > 2 else 1

try:
    graph = Graph(sys.argv[1])
except FileNotFoundError:
    sys.exit(f"Can't open {sys.argv[1]}")

measure("Prim", prim, graph, runs)
measure("Kruskal", kruskal, graph, runs)
