import java.util.ArrayList;
import java.util.List;

// What both algorithms give back
public class Result {
    List<Edge> edges = new ArrayList<>(); // the chosen edges, in the order they were chosen
    long cost = 0;                        // the sum of their weights

    void add(Edge e) {
        edges.add(e);
        cost += e.weight;
    }
}
