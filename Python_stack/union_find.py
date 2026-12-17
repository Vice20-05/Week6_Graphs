class UnionFind:
    """Keeps track of which nodes are already connected to each other.
    Every group has one "leader". Same leader = same group."""

    def __init__(self, n):
        self.parent = list(range(n + 1))  # everyone starts alone
        self.size = [1] * (n + 1)

    def find(self, x):
        """Returns the leader of x's group."""
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # shortcut, so the next search is faster
            x = self.parent[x]
        return x

    def unite(self, a, b):
        """Joins two groups, False if they were already one."""
        a = self.find(a)
        b = self.find(b)
        if a == b:
            return False

        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a  # hang the smaller group under the bigger one
        self.size[a] += self.size[b]
        return True
