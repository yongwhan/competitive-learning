# Answer key · SHP Session 2

[Return to the self-study guide](self-study.md).

## Starter

- The queue's front is **B** after removing A. The stack's top is **C** after removing D. A queue removes the oldest item, and a stack removes the newest.
- Use a `std::set` for the distinct values `blue red`. Use a `std::map` for the frequencies `blue 1` and `red 2`. The ordered containers iterate by key.

## Independent tasks

### Traversal orders

The example prints:

```text
0 1 2 3
0 1 2 3
```

BFS enqueues 1 and 2 directly from 0. DFS first picks 1 from 0 and reaches 2 through 1. Each reaches 3 from 2. The discovery routes differ even though the printed orders agree on this graph.

### Shortest distances

```text
0 1 1 2 -1 -1 -1
```

Vertex 2 has distance 1 because the edge 2–0 can be traversed in either direction. Vertex 3 needs two edges. Vertices 4, 5, and 6 are unreachable from 0.

Model the enqueue step as follows:

```text
if distance[neighbor] == -1:
    distance[neighbor] = distance[current] + 1
    enqueue neighbor
```

The queue processes vertices in increasing distance layers, so first discovery gives the shortest edge count.

### Components

The three components are `{0,1,2,3}`, `{4,5}`, and `{6}`. Iterate vertices from 0 through 6 and start searches at 0, 4, and 6. Use one shared visited array so later starts skip every previously reached vertex. Each vertex contributes O(1) discovery work, and each undirected edge appears twice in the adjacency lists. That gives O(V + E) time and O(V) auxiliary space for the visited array and traversal frontier, excluding graph storage.

## Run the graph practice answer

After trying the extension, compare your code with the [C++17 answer](examples/graph_practice_answer.cpp). From this session's directory:

```sh
c++ -std=c++17 examples/graph_practice_answer.cpp -o graph_practice_answer
./graph_practice_answer
```

Paste the exercise input. The answer prints `0 1 1 2 -1 -1 -1` on the first line and `3` on the second. It uses the same standard input format as the traversal example. Each vertex is enqueued once per pass and each edge is examined at most twice per pass, so the total time is O(V + E).
