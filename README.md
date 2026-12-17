# Week 6: Prim + Kruskal

Both algorithms solve the same problem, the **minimum spanning tree (MST)**: connect all the nodes of a weighted undirected graph, with no cycles, for the smallest total cost. A graph with `n` nodes always ends up with `n - 1` chosen edges.

Both are **greedy**: they take the cheapest allowed edge at every step and never change their mind.

## How to run

```bash
python benchmark.py                                # builds everything, measures, fills in the table below

# one version by itself, on the small example (after the benchmark has built it)
./CPP_stack/build/mst graphs/example.txt
java -cp Java_stack/build Main graphs/example.txt
python Python_stack/main.py graphs/example.txt
```

Needs `g++`, a JDK and Python 3. Nothing to install with pip.

## Files

Every language has the same parts, so you can compare them side by side.

| Part | What it does |
|---|---|
| graph | reads the graph from a file |
| prim | Prim's algorithm |
| union_find | remembers which nodes are already connected (only Kruskal needs it) |
| kruskal | Kruskal's algorithm |
| main | runs both and measures the time |

Graph file format: the first line is `nodes edges`, then one `u v weight` line per edge. Nodes start from 1.

## The idea, on the small example

```
edges:  1-2 (4)   1-3 (3)   2-3 (1)   2-4 (2)   3-4 (5)
        3-5 (7)   4-5 (6)   4-6 (8)   5-6 (9)
```

**Prim grows one tree.** Start from node 1 and always take the cheapest edge that leads to a *new* node.

| Step | Edge | Nodes in the tree |
|---:|---|---|
| 1 | 1-3 (3) | 1, 3 |
| 2 | 3-2 (1) | 1, 2, 3 |
| 3 | 2-4 (2) | 1, 2, 3, 4 |
| 4 | 4-5 (6) | 1, 2, 3, 4, 5 |
| 5 | 4-6 (8) | all |

**Kruskal joins many small trees.** Sort all the edges, go from cheapest to most expensive, and skip an edge if its two ends are already connected, because it would close a cycle.

| Edge | Decision | Groups after it |
|---|---|---|
| 2-3 (1) | take | {2,3} {1} {4} {5} {6} |
| 2-4 (2) | take | {2,3,4} {1} {5} {6} |
| 1-3 (3) | take | {1,2,3,4} {5} {6} |
| 1-2 (4) | skip, cycle | |
| 3-4 (5) | skip, cycle | |
| 4-5 (6) | take | {1,2,3,4,5} {6} |
| 3-5 (7) | skip, cycle | |
| 4-6 (8) | take | all together |

Same five edges, different order, total cost **20**.

## Measurements

Fastest of 10 runs. Only the algorithm is timed, not reading the file or starting the program. Each algorithm gets the graph in the form it needs: an adjacency list for Prim, an edge list for Kruskal. `benchmark.py` rewrites this table every time it runs, and stops with an error if the total costs don't match.

Sparse = 3 edges per node. Dense = half of all possible edges.

<!-- TABLE START -->
| Nodes | Edges | Graph | Total cost | Language | Prim (ms) | Kruskal (ms) | Faster |
|---:|---:|---|---:|---|---:|---:|---|
| 100 | 300 | sparse | 18334 | C++ | 0.005 | 0.005 | Kruskal |
| 100 | 300 | sparse | 18334 | Java | 0.209 | 0.150 | Kruskal |
| 100 | 300 | sparse | 18334 | Python | 0.106 | 0.087 | Kruskal |
| 100 | 2475 | dense | 2391 | C++ | 0.018 | 0.046 | Prim |
| 100 | 2475 | dense | 2391 | Java | 0.696 | 0.391 | Kruskal |
| 100 | 2475 | dense | 2391 | Python | 0.529 | 0.319 | Kruskal |
| 500 | 1500 | sparse | 100224 | C++ | 0.037 | 0.029 | Kruskal |
| 500 | 1500 | sparse | 100224 | Java | 0.599 | 0.350 | Kruskal |
| 500 | 1500 | sparse | 100224 | Python | 0.716 | 0.442 | Kruskal |
| 500 | 62375 | dense | 2722 | C++ | 1.544 | 2.829 | Prim |
| 500 | 62375 | dense | 2722 | Java | 3.002 | 6.167 | Prim |
| 500 | 62375 | dense | 2722 | Python | 30.634 | 11.137 | Kruskal |
| 1000 | 3000 | sparse | 193800 | C++ | 0.093 | 0.095 | Prim |
| 1000 | 3000 | sparse | 193800 | Java | 0.582 | 0.692 | Prim |
| 1000 | 3000 | sparse | 193800 | Python | 1.674 | 0.973 | Kruskal |
| 1000 | 249750 | dense | 2916 | C++ | 6.854 | 12.087 | Prim |
| 1000 | 249750 | dense | 2916 | Java | 9.949 | 25.506 | Prim |
| 1000 | 249750 | dense | 2916 | Python | 120.877 | 44.228 | Kruskal |
| 2000 | 6000 | sparse | 392096 | C++ | 0.279 | 0.263 | Kruskal |
| 2000 | 6000 | sparse | 392096 | Java | 1.355 | 1.435 | Prim |
| 2000 | 6000 | sparse | 392096 | Python | 4.060 | 2.291 | Kruskal |
| 2000 | 999500 | dense | 3472 | C++ | 31.366 | 51.868 | Prim |
| 2000 | 999500 | dense | 3472 | Java | 51.513 | 106.677 | Prim |
| 2000 | 999500 | dense | 3472 | Python | 737.023 | 194.055 | Kruskal |
<!-- TABLE END -->

### What the numbers show

- **Sparse graphs:** the two are close, there is no clear winner.
- **Large dense graphs, C++ and Java:** Prim is about 2-3x faster. Kruskal has to sort every edge first. Prim also puts every edge in its queue, but that is cheap. Taking one out is the expensive part, and on the biggest graph it took out only about 7 500 of the 999 500 before the tree was complete.
- **Python: Kruskal wins, even on dense graphs.** Kruskal's heavy work is one call to `sorted()`, which is written in C inside Python. Prim's heavy work is a loop written in Python itself, and that is slow.
- **Java looks slow on tiny graphs.** It only starts optimizing code after it has run for a while, and 10 runs on 100 nodes is too short for that.

## Comparison

| | Prim | Kruskal |
|---|---|---|
| Idea | grows one tree from a start node | joins small trees until one is left |
| Looks at | nodes and their neighbours | the sorted list of all edges |
| Graph stored as | adjacency list | edge list |
| Helper structure | priority queue | union-find |
| Time in this code | O(E log E) | O(E log E), because of the sorting |
| Graph not connected | covers only the start node's part | finds a tree for every part (a forest) |

O(E log E) and the O(E log V) you find in books are the same thing here: E is at most V², and log V² is just 2 log V.

### Origin

- **1926, Otakar Borůvka** solved the problem first, for building an electrical network cheaply [1][2]. His algorithm is different from both of these.
- **1930, Vojtěch Jarník** described what we now call Prim's algorithm [2].
- **1956, Joseph Kruskal** published Kruskal's algorithm [3].
- **1957, Robert Prim** found Jarník's algorithm again, and **Dijkstra** did too in 1959 [4]. That's why it is also called the Jarník or Prim-Dijkstra algorithm.

### Advantages and disadvantages

**Prim**
- \+ good on dense graphs, it doesn't need to sort all the edges
- \+ what it has built is one connected tree at every moment
- \- needs a start node and quick access to each node's neighbours
- \- on a graph that isn't connected, it only covers one part

**Kruskal**
- \+ short and simple, only needs a list of edges
- \+ very good if the edges are already sorted
- \+ works on graphs that aren't connected (it gives a forest)
- \- has to sort all the edges, which is slow on dense graphs
- \- needs an extra structure (union-find) to notice cycles

### Where they are used

| Area | What for | Algorithm | Article |
|---|---|---|---|
| Electrical networks | reconfiguring a medium-voltage network so less energy goes undelivered | Prim | [5] |
| Power line planning | modelling the transmission network across the 26 provinces of DR Congo, to reduce investment cost | both, compared with Dijkstra | [6] |
| Image segmentation | pixels are nodes, similar neighbouring pixels get merged into regions | based on Kruskal | [7] |
| Finance | the 30 Dow Jones stocks are nodes, stocks that move together are close; the tree groups them by industry | MST (a later review [9] shows it with Kruskal) | [8] |

### Sources

1. J. Nešetřil, H. Nešetřilová: *The Origins of Minimal Spanning Tree Algorithms: Borůvka and Jarník*. <https://ems.press/content/book-chapter-files/27358?nt=1>
2. J. Nešetřil: *A few remarks on the history of MST-problem* (1997). <https://dml.cz/handle/10338.dmlcz/107593>
3. R. L. Graham, P. Hell: *On the History of the Minimum Spanning Tree Problem* (1985). <https://math.ucdavis.edu/~saito/data/acha.read.w12/graham-hell-mst.pdf>
4. D. Eppstein: *Graph Algorithms, Week 2: Spanning trees* (UC Irvine lecture). <https://www.ics.uci.edu/~eppstein/163/lecture2b.pdf>
5. *Reconfiguration of Medium Voltage Networks Based on Prim's Algorithm* (2007). <https://www.redalyc.org/pdf/772/77215111.pdf>
6. *Comparative studies between minimum spanning tree algorithms and shortest paths tree algorithms* (2023). <https://doaj.org/article/59953fcba7f74db6892ca6b99ab4f219>
7. P. Felzenszwalb, D. Huttenlocher: *Efficient Graph-Based Image Segmentation* (2004). <https://doi.org/10.1023/B:VISI.0000022288.19776.77>
8. R. N. Mantegna: *Hierarchical Structure in Financial Markets* (1999). <https://arxiv.org/abs/cond-mat/9802256>
9. G. Marti et al.: *A review of two decades of correlations, hierarchies, networks and clustering in financial markets*. <https://arxiv.org/abs/1703.00485>

## Questions the teacher might ask

**Why does Prim skip some edges it takes out of the queue?**
When the edge went in, its end node was still new. Since then, a cheaper edge may have reached that node.

**Why does union-find detect a cycle?**
Same leader means there is already a path between the two nodes. One more edge between them would close a loop.

**Why does being greedy work here?**
Split the nodes into two groups any way you like. The cheapest edge between the groups is always safe to take. The tree has to cross somewhere, so swapping its crossing edge for the cheapest one can't make it more expensive. Both algorithms only ever take edges like that.

**Is Prim the same as Dijkstra?**
The code looks almost the same. Prim picks the node closest to the *tree*, Dijkstra picks the node closest to the *start*. So Prim gives the cheapest network, Dijkstra gives the shortest paths.

**Can the two algorithms choose different edges?**
Yes, if some weights are equal. The total cost is still the same.
