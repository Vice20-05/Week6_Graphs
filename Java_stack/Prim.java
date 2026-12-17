import java.util.PriorityQueue;

public class Prim {
    static Result run(Graph graph) {
        Result result = new Result();
        boolean[] inTree = new boolean[graph.n + 1];
        // keeps the cheapest edge on top
        PriorityQueue<Edge> queue = new PriorityQueue<>((a, b) -> Integer.compare(a.weight, b.weight));

        // 1. Start from node 1: all its edges are candidates
        inTree[1] = true;
        for (Edge e : graph.neighbours.get(1)) queue.add(e);

        // 2. Until every node is in (a tree has n-1 edges)
        while (!queue.isEmpty() && result.edges.size() < graph.n - 1) {
            Edge e = queue.poll(); // cheapest edge leaving the tree

            if (inTree[e.v]) continue; // leads to a node we already have -> skip

            // 3. Take the edge, add the new node
            inTree[e.v] = true;
            result.add(e);

            // 4. The new node's edges become candidates too
            for (Edge next : graph.neighbours.get(e.v)) {
                if (!inTree[next.v]) queue.add(next);
            }
        }
        return result;
    }
}
