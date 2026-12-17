#pragma once
#include <string>
#include <vector>

// One edge: connects node u and node v, and costs "weight"
struct Edge {
    int u;
    int v;
    int weight;
};

// What both algorithms give back
struct Result {
    std::vector<Edge> edges;  // the chosen edges, in the order they were chosen
    long long cost = 0;       // the sum of their weights
};

// Undirected weighted graph. Nodes are numbered 1..n
struct Graph {
    int n = 0;
    std::vector<Edge> edges;                   // edge list      -> Kruskal uses this
    std::vector<std::vector<Edge>> neighbours; // adjacency list -> Prim uses this
};

// Returns false if the file can't be opened
bool readGraph(const std::string& fileName, Graph& graph);
