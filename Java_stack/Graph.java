import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

// Undirected weighted graph. Nodes are numbered 1..n
public class Graph {
    int n;
    List<Edge> edges = new ArrayList<>();            // edge list      -> Kruskal uses this
    List<List<Edge>> neighbours = new ArrayList<>(); // adjacency list -> Prim uses this

    Graph(String fileName) throws IOException {
        try (BufferedReader file = new BufferedReader(new FileReader(fileName))) {
            String[] parts = file.readLine().split(" ");
            n = Integer.parseInt(parts[0]);
            int m = Integer.parseInt(parts[1]);

            for (int i = 0; i <= n; i++) neighbours.add(new ArrayList<>()); // nodes start from 1

            for (int i = 0; i < m; i++) {
                parts = file.readLine().split(" ");
                int u = Integer.parseInt(parts[0]);
                int v = Integer.parseInt(parts[1]);
                int w = Integer.parseInt(parts[2]);
                edges.add(new Edge(u, v, w));
                // undirected: each end has to know about the other
                neighbours.get(u).add(new Edge(u, v, w));
                neighbours.get(v).add(new Edge(v, u, w));
            }
        }
    }
}
