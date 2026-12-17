#include "../headers/union_find.h"
#include <utility>

UnionFind::UnionFind(int n) : parent(n + 1), size(n + 1, 1) {
    for (int i = 0; i <= n; i++) parent[i] = i;  // everyone starts alone
}

int UnionFind::find(int x) {
    while (parent[x] != x) {
        parent[x] = parent[parent[x]];  // shortcut, so the next search is faster
        x = parent[x];
    }
    return x;
}

bool UnionFind::unite(int a, int b) {
    a = find(a);
    b = find(b);
    if (a == b) return false;  // same group already

    if (size[a] < size[b]) std::swap(a, b);
    parent[b] = a;  // hang the smaller group under the bigger one
    size[a] += size[b];
    return true;
}
