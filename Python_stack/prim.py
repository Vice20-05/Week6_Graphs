import heapq


def prim(graph):
    chosen = []
    cost = 0
    in_tree = [False] * (graph.n + 1)
    queue = []  # heapq compares the first item, so the weight goes first

    # 1. Start from node 1: all its edges are candidates
    in_tree[1] = True
    for u, v, w in graph.neighbours[1]:
        heapq.heappush(queue, (w, u, v))

    # 2. Until every node is in (a tree has n-1 edges)
    while queue and len(chosen) < graph.n - 1:
        w, u, v = heapq.heappop(queue)  # cheapest edge leaving the tree

        if in_tree[v]:
            continue  # leads to a node we already have -> skip

        # 3. Take the edge, add the new node
        in_tree[v] = True
        chosen.append((u, v, w))
        cost += w

        # 4. The new node's edges become candidates too
        for a, b, weight in graph.neighbours[v]:
            if not in_tree[b]:
                heapq.heappush(queue, (weight, a, b))

    return chosen, cost
