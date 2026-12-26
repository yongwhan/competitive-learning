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

std::vector<int> dfs(const Graph& graph, int start) {
    struct Frame {
        int vertex;
        std::size_t next_neighbor;
    };
    std::vector<int> order{start};
    std::vector<bool> visited(graph.size());
    visited[start] = true;

    // A frame remembers where the recursive traversal would resume.
    std::vector<Frame> stack{{start, 0}};
    while (!stack.empty()) {
        auto& frame = stack.back();
        const auto& neighbors = graph[frame.vertex];
        if (frame.next_neighbor == neighbors.size()) {
            stack.pop_back();
            continue;
        }
        const int next = neighbors[frame.next_neighbor++];
        if (!visited[next]) {
            visited[next] = true;
            order.push_back(next);
            stack.push_back({next, 0});
        }
    }
    return order;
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
    if (!(std::cin >> vertices >> edges) || vertices <= 0 || edges < 0) return 1;
    // Vertices are numbered from 0.
    Graph graph(vertices);
    for (int i = 0; i < edges; ++i) {
        int u, v;
        if (!(std::cin >> u >> v) || u < 0 || u >= vertices || v < 0 || v >= vertices) return 1;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }
    print(bfs(graph, 0));
    print(dfs(graph, 0));
}
