# Session 2 · Containers and graph traversal

Use this text companion with [the slides](../../../../Fall%202026%20SHP_%20Introduction%20to%20Algorithms_%20Session%202.pdf). Choose a container by the operations your program needs, then trace BFS and DFS on the same graph.

Studying independently? Use the [50-minute self-study guide](self-study.md) and [answer key](answers.md).

[Editable slide deck](deck.md) · [Archived slide-source manifest](slides.json) · [Fall 2026 sessions](../)

## Container exercises · Slides 3–17

Perform each sequence in order. Before reading the check column, write down what you expect to observe. Guard access to an empty container.

| Container | Task | Check |
| --- | --- | --- |
| `vector` | Append 4, 7, and 2. Remove the last value. What are element 0 and the size? | 4 and 2 |
| `queue` | Enqueue A, B, and C. Remove one item and inspect the front. | B |
| `stack` | Push 3 and 9, then pop. Push 5 and inspect the top. | 5 |
| `deque` | Push 2 to the back, 1 to the front, and 3 to the back. Pop the back. | Front 1, back 2 |
| `priority_queue` | Push 6, 2, and 9 into the default max-heap. Pop once and inspect the top. | 6 |
| `set` | Insert 4, 1, 4, and 2. Erase 1, then iterate. | 2, 4 |
| `map` | Count the words `red blue red` and iterate over the keys. | `blue 1`, then `red 2` |

`std::queue`, `std::stack`, and `std::priority_queue` are container adaptors. Reset an adaptor by assigning an empty value, such as `q = {};`. If you need to process the contents in order while emptying it, inspect the next item and pop until empty. `std::deque`, `std::vector`, `std::set`, and `std::map` expose `.clear()` directly.

## Breadth-first and depth-first search · Slide 13

Use this undirected graph and visit neighbors in input order. The first line is the number of vertices and edges.

```text
5 5
0 1
0 2
1 3
2 3
2 4
```

- **BFS** uses a FIFO queue. Starting at 0, it enqueues 1 and 2, then reaches 3 through 1 and 4 through 2. Mark a vertex when enqueuing it, so 3 is never queued by both 1 and 2. Order: `0 1 2 3 4`. It finds shortest edge-count distances in an unweighted graph.
- **DFS** uses recursive calls or an explicit stack. Mark each vertex upon entering it, before recursing. Following the first unvisited neighbor leads from 0 to 1, then 3, then 2 and 4. Order: `0 1 3 2 4`.
- Both take O(V + E) time with adjacency lists. A traversal from 0 visits its connected component. To visit an entire disconnected graph, launch another traversal at each still-unvisited vertex. The example uses an explicit stack with O(V) space. Each frame remembers the next neighbor to visit, preserving the recursive traversal order without relying on the call stack.

[Run the BFS and DFS example](examples/graph_traversal.cpp). For a stretch exercise, modify the BFS to output the number of edges from 0 to each reachable vertex, then try a graph with an isolated vertex. A deque supports 0–1 BFS for 0- and 1-weighted edges. Dijkstra uses a minimum-priority queue for nonnegative edge weights.

[Practice for Session 2](../../../../problem-sets/#session-2-containers-and-traversal)
