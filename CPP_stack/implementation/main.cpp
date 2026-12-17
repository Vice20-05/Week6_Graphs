#include "../headers/graph.h"
#include "../headers/kruskal.h"
#include "../headers/prim.h"
#include <chrono>
#include <cstdio>
#include <cstdlib>

// Runs one algorithm several times and prints the fastest run
void measure(const char* name, Result (*algorithm)(const Graph&), const Graph& graph, int runs) {
    Result result;
    double best = 0;

    for (int i = 0; i < runs; i++) {
        auto start = std::chrono::steady_clock::now();
        result = algorithm(graph);
        auto end = std::chrono::steady_clock::now();

        double ms = std::chrono::duration<double, std::milli>(end - start).count();
        if (i == 0 || ms < best) best = ms;
    }

    if ((int)result.edges.size() < graph.n - 1) {
        printf("%s: the graph is not connected, no spanning tree\n", name);
        return;
    }
    if (graph.n <= 10) {  // small graph: show the steps
        printf("%s, edges in the order they were chosen:\n", name);
        for (const Edge& e : result.edges) printf("  %d - %d  (%d)\n", e.u, e.v, e.weight);
    }
    // benchmark.py reads this line
    printf("RESULT %s %lld %.4f\n", name, result.cost, best);
}

int main(int argc, char* argv[]) {
    if (argc < 2) {
        printf("Usage: mst graph.txt [runs]\n");
        return 1;
    }
    int runs = argc > 2 ? atoi(argv[2]) : 1;

    Graph graph;
    if (!readGraph(argv[1], graph)) {
        printf("Can't open %s\n", argv[1]);
        return 1;
    }
    measure("Prim", prim, graph, runs);
    measure("Kruskal", kruskal, graph, runs);
    return 0;
}
