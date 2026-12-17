#pragma once
#include <vector>

// Keeps track of which nodes are already connected to each other.
// Every group has one "leader". Same leader = same group.
class UnionFind {
private:
    std::vector<int> parent;
    std::vector<int> size;

public:
    UnionFind(int n);
    int find(int x);          // returns the leader of x's group
    bool unite(int a, int b); // joins two groups, false if they were already one
};
