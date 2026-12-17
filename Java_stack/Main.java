import java.io.IOException;
import java.util.Locale;
import java.util.function.Function;

public class Main {
    // Runs one algorithm several times and prints the fastest run
    static void measure(String name, Function<Graph, Result> algorithm, Graph graph, int runs) {
        Result result = null;
        double best = 0;

        for (int i = 0; i < runs; i++) {
            long start = System.nanoTime();
            result = algorithm.apply(graph);
            long end = System.nanoTime();

            double ms = (end - start) / 1_000_000.0;
            if (i == 0 || ms < best) best = ms;
        }

        if (result.edges.size() < graph.n - 1) {
            System.out.println(name + ": the graph is not connected, no spanning tree");
            return;
        }
        if (graph.n <= 10) { // small graph: show the steps
            System.out.println(name + ", edges in the order they were chosen:");
            for (Edge e : result.edges) System.out.printf("  %d - %d  (%d)%n", e.u, e.v, e.weight);
        }
        // benchmark.py reads this line (Locale.US = decimal point, not comma)
        System.out.printf(Locale.US, "RESULT %s %d %.4f%n", name, result.cost, best);
    }

    public static void main(String[] args) {
        if (args.length < 1) {
            System.out.println("Usage: java Main graph.txt [runs]");
            System.exit(1);
        }
        int runs = args.length > 1 ? Integer.parseInt(args[1]) : 1;

        try {
            Graph graph = new Graph(args[0]);
            measure("Prim", Prim::run, graph, runs);
            measure("Kruskal", Kruskal::run, graph, runs);
        } catch (IOException e) {
            System.out.println("Can't open " + args[0]);
            System.exit(1);
        }
    }
}
