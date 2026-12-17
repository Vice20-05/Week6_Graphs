#include "../headers/kruskal.h"
#include "../headers/union_find.h"
#include <algorithm>

bool cheaperFirst(const Edge& a, const Edge& b) {
    return a.weight < b.weight;
}

Result kruskal(const Graph& graph) {
    Result result;

    // 1. Sort all edges, cheapest first (a copy, so the graph stays untouched)
    std::vector<Edge> sorted = graph.edges;
    std::sort(sorted.begin(), sorted.end(), cheaperFirst);

    // 2. Every node starts in its own group
    UnionFind groups(graph.n);

    for (const Edge& e : sorted) {
        // 3. unite() is false if both ends are already connected -> cycle, skip
        if (groups.unite(e.u, e.v)) {
            result.edges.push_back(e);
            result.cost += e.weight;
            if ((int)result.edges.size() == graph.n - 1) break;  // tree is complete
        }
    }
    return result;
}
