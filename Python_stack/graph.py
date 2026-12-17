class Graph:
    """Undirected weighted graph. Nodes are numbered 1..n, an edge is (u, v, weight)."""

    def __init__(self, file_name):
        with open(file_name) as file:
            self.n, m = map(int, file.readline().split())
            self.edges = []                                     # edge list      -> Kruskal uses this
            self.neighbours = [[] for _ in range(self.n + 1)]   # adjacency list -> Prim uses this

            for _ in range(m):
                u, v, w = map(int, file.readline().split())
                self.edges.append((u, v, w))
                # undirected: each end has to know about the other
                self.neighbours[u].append((u, v, w))
                self.neighbours[v].append((v, u, w))
