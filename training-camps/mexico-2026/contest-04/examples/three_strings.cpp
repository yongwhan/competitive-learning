#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int min_mismatches(const std::string& a, const std::string& b, const std::string& target) {
    const auto m = a.size();
    const auto n = b.size();
    std::vector<int> dp(n + 1);
    for (std::size_t j = 1; j <= n; ++j) {
        dp[j] = dp[j - 1] + (b[j - 1] != target[j - 1]);
    }
    for (std::size_t i = 1; i <= m; ++i) {
        dp[0] += a[i - 1] != target[i - 1];
        for (std::size_t j = 1; j <= n; ++j) {
            const char next = target[i + j - 1];
            dp[j] = std::min(dp[j] + (a[i - 1] != next),
                             dp[j - 1] + (b[j - 1] != next));
        }
    }
    return dp[n];
}

int main() {
    int tests;
    if (!(std::cin >> tests)) return 0;
    while (tests-- > 0) {
        std::string a, b, target;
        std::cin >> a >> b >> target;
        std::cout << min_mismatches(a, b, target) << '\n';
    }
}
