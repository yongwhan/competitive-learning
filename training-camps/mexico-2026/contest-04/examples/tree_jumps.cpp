#include <iostream>
#include <vector>

int count_sequences(const std::vector<int>& parent) {
    constexpr int mod = 998244353;
    const int n = static_cast<int>(parent.size());
    std::vector<int> depth(n), dp(n);
    std::vector<std::vector<int>> levels(n);
    for (int v = 1; v < n; ++v) {
        depth[v] = depth[parent[v]] + 1;
        levels[depth[v]].push_back(v);
    }
    dp[0] = 1;
    int previous_sum = 1;
    int answer = 1;
    for (int d = 1; d < n && !levels[d].empty(); ++d) {
        int level_sum = 0;
        for (int v : levels[d]) {
            dp[v] = d == 1 ? 1 : (previous_sum - dp[parent[v]] + mod) % mod;
            level_sum = (level_sum + dp[v]) % mod;
        }
        answer = (answer + level_sum) % mod;
        previous_sum = level_sum;
    }
    return answer;
}

int main() {
    int tests;
    if (!(std::cin >> tests)) return 0;
    while (tests-- > 0) {
        int n;
        std::cin >> n;
        std::vector<int> parent(n);
        for (int v = 1; v < n; ++v) {
            std::cin >> parent[v];
            --parent[v];
        }
        std::cout << count_sequences(parent) << '\n';
    }
}
