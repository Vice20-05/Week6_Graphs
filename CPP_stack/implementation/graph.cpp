#include "../headers/graph.h"
#include <fstream>

bool readGraph(const std::string& fileName, Graph& graph) {
    std::ifstream file(fileName);
    if (!file) return false;

    int m;
    file >> graph.n >> m;
    graph.neighbours.resize(graph.n + 1);  // +1 because nodes start from 1

    for (int i = 0; i < m; i++) {
        int u, v, w;
        file >> u >> v >> w;
        graph.edges.push_back({u, v, w});
        // undirected: each end has to know about the other
        graph.neighbours[u].push_back({u, v, w});
        graph.neighbours[v].push_back({v, u, w});
    }
    return true;
}
