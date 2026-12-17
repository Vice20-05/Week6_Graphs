"""Builds the three versions, runs them on the same graphs and writes the measurements table.

Run it with:  python benchmark.py
"""
import csv
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = 10  # each algorithm runs this many times, the fastest one counts

# (nodes, edges). Sparse = 3 edges per node, dense = half of all possible edges
SIZES = [(n, m) for n in (100, 500, 1000, 2000) for m in (3 * n, n * (n - 1) // 4)]

# To add a language: one entry here, and print the same "RESULT ..." line from it
LANGUAGES = {
    "C++": {
        "build": ["g++", "-O2", "-Wall", "-o", "CPP_stack/build/mst",
                  *sorted(str(f) for f in (HERE / "CPP_stack/implementation").glob("*.cpp"))],
        "run": ["CPP_stack/build/mst"],
    },
    "Java": {
        "build": ["javac", "-d", "Java_stack/build",
                  *sorted(str(f) for f in (HERE / "Java_stack").glob("*.java"))],
        "run": ["java", "-cp", "Java_stack/build", "Main"],
    },
    "Python": {
        "build": None,
        "run": [sys.executable, "Python_stack/main.py"],
    },
}


def make_graph(n, m):
    """Writes a random connected graph to a file. Same seed = same graph every time."""
    rng = random.Random(n * m)
    edges = set()
    for v in range(2, n + 1):  # connect each node to an earlier one -> surely connected
        edges.add((rng.randint(1, v - 1), v))
    while len(edges) < m:      # then add random edges until there are m
        u, v = rng.sample(range(1, n + 1), 2)
        edges.add((min(u, v), max(u, v)))

    edges = sorted(edges)
    rng.shuffle(edges)
    path = HERE / "graphs" / f"test_{n}_{m}.txt"
    with open(path, "w") as file:
        file.write(f"{n} {m}\n")
        for u, v in edges:
            file.write(f"{u} {v} {rng.randint(1, 1000)}\n")
    return path


def run(language, graph_file):
    """Runs one program, returns {"Prim": (cost, ms), "Kruskal": (cost, ms)}."""
    command = LANGUAGES[language]["run"] + [str(graph_file), str(RUNS)]
    output = subprocess.run(command, cwd=HERE, check=True, stdout=subprocess.PIPE, text=True).stdout
    results = {}
    for line in output.splitlines():
        if line.startswith("RESULT"):
            _, algorithm, cost, ms = line.split()
            results[algorithm] = (int(cost), float(ms))
    return results


def write_readme_table(rows):
    """Puts the fresh measurements into README.md, between the two markers."""
    start, end = "<!-- TABLE START -->", "<!-- TABLE END -->"
    table = "| Nodes | Edges | Graph | Total cost | Language | Prim (ms) | Kruskal (ms) | Faster |\n"
    table += "|---:|---:|---|---:|---|---:|---:|---|\n"
    for prim, kruskal in zip(rows[::2], rows[1::2]):  # rows come in Prim, Kruskal pairs
        faster = "Prim" if prim["time_ms"] < kruskal["time_ms"] else "Kruskal"
        table += (f"| {prim['nodes']} | {prim['edges']} | {prim['graph']} | {prim['cost']} | {prim['language']} "
                  f"| {prim['time_ms']:.3f} | {kruskal['time_ms']:.3f} | {faster} |\n")

    readme = HERE / "README.md"
    text = readme.read_text(encoding="utf-8")
    before, after = text.split(start)[0], text.split(end)[1]
    readme.write_text(f"{before}{start}\n{table}{end}{after}", encoding="utf-8")


def main():
    (HERE / "CPP_stack/build").mkdir(exist_ok=True)  # g++ doesn't create folders itself
    for language, info in LANGUAGES.items():
        if info["build"]:
            print(f"Building {language}...")
            subprocess.run(info["build"], cwd=HERE, check=True)

    rows = []
    print(f"\n{'nodes':>6} {'edges':>8} {'graph':<7} {'language':<9} {'algorithm':<9} {'cost':>7} {'ms':>11}")
    for n, m in SIZES:
        graph_file = make_graph(n, m)
        kind = "sparse" if m == 3 * n else "dense"
        costs = set()
        for language in LANGUAGES:
            results = run(language, graph_file)
            for algorithm in ("Prim", "Kruskal"):
                cost, ms = results[algorithm]
                costs.add(cost)
                rows.append({"nodes": n, "edges": m, "graph": kind, "language": language,
                             "algorithm": algorithm, "cost": cost, "time_ms": ms})
                print(f"{n:>6} {m:>8} {kind:<7} {language:<9} {algorithm:<9} {cost:>7} {ms:>11.3f}")
        if len(costs) != 1:
            sys.exit(f"ERROR: different total costs for the same graph: {costs}")

    with open(HERE / "benchmark_results.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    write_readme_table(rows)
    print("\nAll costs match. Saved to benchmark_results.csv and README.md")


main()
