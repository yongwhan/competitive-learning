# Competitive Programming · SHP Session 2

Science Honors Program · Data structures

Christian Yongwhan Lim · October 10, 2026

<!-- slide -->

# Standard library containers and adaptors

- Sequence containers: vector and deque
- Container adaptors: queue, stack, and priority queue
- Ordered associative containers: set and map

<!-- slide -->

# Vector

A vector is a resizable array.

Use indexing for random access, push_back and pop_back at the end, and clear, size, and empty to manage or inspect the contents.

<!-- slide -->

# Practice with vector

Append 4, 7, and 2. Remove the last item with pop_back().

Print the value at index 0 and the size.

**Check: 4 and 2**

<!-- slide -->

# Queue: first in, first out

Use push() at the back, front() to inspect the next item, and pop() to remove it. Check empty() before inspecting or popping.

std::queue has size() and empty(). To discard its contents, assign an empty queue, for example q = {}.

Breadth-first search uses a queue to explore vertices by distance.

<!-- slide -->

# Practice with queue

Enqueue A, B, and C in that order. Remove one item and inspect the front.

**Check: B**

<!-- slide -->

# Stack: last in, first out

Use push() to add an item, top() to inspect it, and pop() to discard it. Call empty() before accessing the top.

Reset a stack with an empty value, for example s = {}.

Recursive depth-first search uses the call stack; an iterative traversal can use a stack you manage.

<!-- slide -->

# Practice with stack

Push 3 and 9, then pop. Push 5 and inspect the top.

**Check: 5**

<!-- slide -->

# Deque

A deque supports indexing, push_front and pop_front, push_back and pop_back, plus clear, size, and empty.

A deque is useful for 0–1 BFS, where pushing at either end lets the algorithm handle zero-weight and one-weight edges.

<!-- slide -->

# Practice with deque

Push 2 to the back, 1 to the front, and 3 to the back. Pop from the back.

**Check: front 1, back 2**

<!-- slide -->

# Priority queue

Use push(), top(), and pop(). A default std::priority_queue puts the greatest item on top.

Check size() or empty(). Reset it with an empty value, for example pq = {}.

Dijkstra uses a minimum-priority queue to process the smallest tentative distance first.

<!-- slide -->

# Practice with priority_queue

Push 6, 2, and 9 into a default priority queue. Pop once and inspect the top.

**Check: 6**

<!-- slide -->

# Trace BFS and DFS

Undirected edges in input order: 0-1, 0-2, 1-3, 2-3, 2-4. Start at 0 and consider neighbors in that order.

BFS: mark when inserting in the queue. The order is 0, 1, 2, 3, 4. Each vertex is queued once.

DFS: mark on entering a recursive call. Follow 0, 1, 3, 2, 4 before rewinding.

Both scan adjacency lists in O(V + E) time. Repeat from any unvisited vertex to cover disconnected components.

<!-- slide -->

# Set

An ordered set stores unique values in sorted order.

Use insert, find, erase, clear, and size. Lookups with find take logarithmic time.

<!-- slide -->

# Practice with set

Insert 4, 1, 4, and 2. Erase 1 and print the set in iteration order.

**Check: 2, 4**

<!-- slide -->

# Map

An ordered map stores key–value pairs in key order.

Use indexing, find, erase, clear, and size. For frequency counting, indexing can initialize a missing integer count to zero.

<!-- slide -->

# Practice with map

Read the words red, blue, red. Count the occurrences of each word by using it as a key. Print the keys and counts in iteration order.

**Check: blue 1, then red 2**

<!-- slide -->

# Break

Take a short break.

<!-- slide -->

# Group exercise

Implement BFS and DFS on the graph from slide 13. Predict both traversal orders first, then compare your output.

Add an isolated vertex and adapt the traversal to count all connected components.

As a stretch task, compute shortest distances from vertex 0 and identify vertices it cannot reach.

<!-- slide -->

# Thank you
