#include <iostream>
#include <queue>
#include <vector>

using Graph = std::vector<std::vector<int>>;

std::vector<int> bfs(const Graph& graph, int start) {
    std::vector<int> order;
    std::vector<bool> visited(graph.size());
    std::queue<int> frontier;
    frontier.push(start);
    visited[start] = true;
    while (!frontier.empty()) {
        const int vertex = frontier.front();
        frontier.pop();
        order.push_back(vertex);
        for (int next : graph[vertex]) {
            if (!visited[next]) {
                visited[next] = true;
                frontier.push(next);
            }
        }
    }
    return order;
}

void dfs(const Graph& graph, int vertex, std::vector<bool>& visited,
         std::vector<int>& order) {
    visited[vertex] = true;
    order.push_back(vertex);
    for (int next : graph[vertex]) {
        if (!visited[next]) dfs(graph, next, visited, order);
    }
}

void print(const std::vector<int>& order) {
    for (std::size_t i = 0; i < order.size(); ++i) {
        if (i != 0) std::cout << ' ';
        std::cout << order[i];
    }
    std::cout << '\n';
}

int main() {
    int vertices, edges;
    std::cin >> vertices >> edges;  // At least one vertex, numbered from 0.
    Graph graph(vertices);
    for (int i = 0; i < edges; ++i) {
        int u, v;
        std::cin >> u >> v;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }
    print(bfs(graph, 0));

    std::vector<int> order;
    std::vector<bool> visited(vertices);
    dfs(graph, 0, visited, order);
    print(order);
}
