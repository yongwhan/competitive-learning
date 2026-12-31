# Self-study · Containers and graph traversal

Allow about 50 minutes. You should be able to compile a simple C++17 program. Review the [container and traversal notes](README.md) for any unfamiliar operations.

## Objectives

By the end of the session, you should be able to:

- Choose a queue, stack, set, or map for a task and identify the operation that supports your choice.
- Trace BFS and DFS from the same start vertex using a fixed neighbor order.
- Compute shortest distances in an unweighted graph, marking unreachable vertices as `-1`.
- Count all connected components, including isolated vertices, and explain the O(V + E) time bound.

## Starter · 8 minutes

1. Push A, B, C, and D in order into a queue. Pop once. What is at the front? Repeat with a stack. What is on top?
2. For the words `red blue red`, choose a container to list distinct words and one to count occurrences. Write the result in the containers' default sorted key order.

Check your predictions against the [starter key](answers.md#starter).

## Worked example · A cycle and an isolated vertex

Build [the traversal example](examples/graph_traversal.cpp) from this session directory:

```sh
c++ -std=c++17 -Wall -Wextra examples/graph_traversal.cpp -o graph_traversal
```

The first line is the number of vertices and edges. Edges are undirected, and each vertex considers its neighbors in input order. The example starts both searches from vertex 0.

```text
6 5
0 2
0 1
2 3
1 3
3 4
```

- **BFS.** Discover 2 then 1 from 0. Vertex 2 discovers 3 while 1 is still in the queue. When processing 1, skip the already-discovered 3. Then 3 discovers 4. The printed order is `0 2 1 3 4`.
- **DFS.** Follow 0 → 2 → 3 → 1 before returning to 3 and visiting 4. The second printed line is `0 2 3 1 4`.
- **Distances.** With BFS, assign each neighbor its distance as soon as it is enqueued. From vertex 0, the distances in vertex order 0 through 5 are `0 1 1 2 3 -1`. Vertex 5 is isolated.

## Independent tasks · 25 minutes

Use this input:

```text
7 5
0 1
1 2
2 0
2 3
4 5
```

1. Predict both traversal orders, then run the example and check its output.
2. In a copy of the example, add a BFS distance array. Initialize every entry to `-1` and set vertex 0 to `0` before enqueuing it. Print the seven distances in vertex order.
3. Write a loop that counts components by starting a search at each still-unvisited vertex. Use a fresh visited array for the component pass. List the vertices of each component and justify the total O(V + E) time.

## Check your work

Check the [answer key](answers.md#independent-tasks) for both orders, all seven distances, and the component count. In your code review, look for the discovery mark at queue insertion and a shared visited array across the component searches. Before moving on, solve [First reachable group](../../../../problem-sets/local/#session-2--first-reachable-group) without a judge account. Explain why reversing every edge in the input leaves the answer unchanged and why marking a vertex when you enqueue it bounds the queue work. Run the local checker. Try the [Session 2 judge problems](../../../../problem-sets/#session-2-containers-and-traversal) after both checks pass.
