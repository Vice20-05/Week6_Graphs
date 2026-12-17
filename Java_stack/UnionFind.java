// Keeps track of which nodes are already connected to each other.
// Every group has one "leader". Same leader = same group.
public class UnionFind {
    private final int[] parent;
    private final int[] size;

    UnionFind(int n) {
        parent = new int[n + 1];
        size = new int[n + 1];
        for (int i = 0; i <= n; i++) { // everyone starts alone
            parent[i] = i;
            size[i] = 1;
        }
    }

    // returns the leader of x's group
    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]]; // shortcut, so the next search is faster
            x = parent[x];
        }
        return x;
    }

    // joins two groups, false if they were already one
    boolean unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;

        if (size[a] < size[b]) {
            int temp = a;
            a = b;
            b = temp;
        }
        parent[b] = a; // hang the smaller group under the bigger one
        size[a] += size[b];
        return true;
    }
}
