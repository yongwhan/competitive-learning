#include <algorithm>
#include <cstddef>
#include <iostream>
#include <vector>

using Tree = std::vector<std::vector<int>>;

std::vector<int> parent_first_order(const Tree& tree, std::vector<int>& parent) {
    std::vector<int> order{0};
    order.reserve(tree.size());
    // In a tree, the parent is the only already discovered neighbor.
    for (std::size_t i = 0; i < order.size(); ++i) {
        const int v = order[i];
        for (int child : tree[v]) {
            if (child == parent[v]) continue;
            parent[child] = v;
            order.push_back(child);
        }
    }
    return order;
}

int tree_diameter(const Tree& tree) {
    std::vector<int> parent(tree.size(), -1);
    const auto order = parent_first_order(tree, parent);
    std::vector<int> height(tree.size());
    int diameter = 0;
    for (auto node = order.rbegin(); node != order.rend(); ++node) {
        const int v = *node;
        for (int child : tree[v]) {
            if (child == parent[v]) continue;
            const int leg = 1 + height[child];
            // The previous best leg comes from a different child, or is zero.
            diameter = std::max(diameter, leg + height[v]);
            height[v] = std::max(height[v], leg);
        }
    }
    return diameter;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int n;
    if (!(std::cin >> n) || n < 1 || n > 200'000) return 1;
    Tree tree(n);
    for (int edge = 1; edge < n; ++edge) {
        int u, v;
        if (!(std::cin >> u >> v) || u < 1 || u > n || v < 1 || v > n) return 1;
        --u;
        --v;
        tree[u].push_back(v);
        tree[v].push_back(u);
    }
    std::cout << tree_diameter(tree) << '\n';
}
