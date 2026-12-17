from union_find import UnionFind


def kruskal(graph):
    chosen = []
    cost = 0

    # 1. Sort all edges, cheapest first (sorted() makes a copy)
    edges = sorted(graph.edges, key=lambda edge: edge[2])

    # 2. Every node starts in its own group
    groups = UnionFind(graph.n)

    for u, v, w in edges:
        # 3. unite() is False if both ends are already connected -> cycle, skip
        if groups.unite(u, v):
            chosen.append((u, v, w))
            cost += w
            if len(chosen) == graph.n - 1:
                break  # tree is complete

    return chosen, cost
