#include "../headers/prim.h"
#include <queue>

// Tells the priority queue to keep the CHEAPEST edge on top
struct Cheaper {
    bool operator()(const Edge& a, const Edge& b) const {
        return a.weight > b.weight;
    }
};

Result prim(const Graph& graph) {
    Result result;
    std::vector<bool> inTree(graph.n + 1, false);
    std::priority_queue<Edge, std::vector<Edge>, Cheaper> queue;

    // 1. Start from node 1: all its edges are candidates
    inTree[1] = true;
    for (const Edge& e : graph.neighbours[1]) queue.push(e);

    // 2. Until every node is in (a tree has n-1 edges)
    while (!queue.empty() && (int)result.edges.size() < graph.n - 1) {
        Edge e = queue.top();  // cheapest edge leaving the tree
        queue.pop();

        if (inTree[e.v]) continue;  // leads to a node we already have -> skip

        // 3. Take the edge, add the new node
        inTree[e.v] = true;
        result.edges.push_back(e);
        result.cost += e.weight;

        // 4. The new node's edges become candidates too
        for (const Edge& next : graph.neighbours[e.v]) {
            if (!inTree[next.v]) queue.push(next);
        }
    }
    return result;
}
