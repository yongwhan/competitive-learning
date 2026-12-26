#include <iostream>
#include <queue>
#include <vector>

using Graph = std::vector<std::vector<int>>;

void search(const Graph& graph, int start, std::vector<int>& distance) {
    std::queue<int> pending;
    distance[start] = 0;
    pending.push(start);
    while (!pending.empty()) {
        const int vertex = pending.front();
        pending.pop();
        for (int next : graph[vertex]) {
            if (distance[next] != -1) continue;
            distance[next] = distance[vertex] + 1;
            pending.push(next);
        }
    }
}

int main() {
    int vertices, edges;
    if (!(std::cin >> vertices >> edges) || vertices <= 0 || edges < 0) return 1;
    Graph graph(vertices);
    for (int i = 0; i < edges; ++i) {
        int u, v;
        if (!(std::cin >> u >> v) || u < 0 || u >= vertices || v < 0 || v >= vertices) return 1;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }

    std::vector<int> distance(vertices, -1);
    search(graph, 0, distance);
    for (int v = 0; v < vertices; ++v) {
        if (v != 0) std::cout << ' ';
        std::cout << distance[v];
    }
    std::cout << '\n';

    // Distances in this pass are only used as visited marks.
    std::vector<int> seen(vertices, -1);
    int components = 0;
    for (int v = 0; v < vertices; ++v) {
        if (seen[v] != -1) continue;
        ++components;
        search(graph, v, seen);
    }
    std::cout << components << '\n';
}
