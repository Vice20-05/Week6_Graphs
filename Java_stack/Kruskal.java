import java.util.ArrayList;
import java.util.List;

public class Kruskal {
    static Result run(Graph graph) {
        Result result = new Result();

        // 1. Sort all edges, cheapest first (a copy, so the graph stays untouched)
        List<Edge> sorted = new ArrayList<>(graph.edges);
        sorted.sort((a, b) -> Integer.compare(a.weight, b.weight));

        // 2. Every node starts in its own group
        UnionFind groups = new UnionFind(graph.n);

        for (Edge e : sorted) {
            // 3. unite() is false if both ends are already connected -> cycle, skip
            if (groups.unite(e.u, e.v)) {
                result.add(e);
                if (result.edges.size() == graph.n - 1) break; // tree is complete
            }
        }
        return result;
    }
}
