// One edge: connects node u and node v, and costs "weight"
public class Edge {
    final int u;
    final int v;
    final int weight;

    Edge(int u, int v, int weight) {
        this.u = u;
        this.v = v;
        this.weight = weight;
    }
}
