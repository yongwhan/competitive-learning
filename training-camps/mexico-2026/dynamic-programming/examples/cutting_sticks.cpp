#include <algorithm>
#include <iostream>
#include <limits>
#include <vector>

long long min_cut_cost(const std::vector<long long>& boundary) {
    const auto n = boundary.size();
    std::vector<std::vector<long long>> cost(n, std::vector<long long>(n));
    for (std::size_t span = 2; span < n; ++span) {
        for (std::size_t i = 0; i + span < n; ++i) {
            const auto j = i + span;
            long long best = std::numeric_limits<long long>::max();
            for (auto k = i + 1; k < j; ++k) {
                best = std::min(best, cost[i][k] + cost[k][j]);
            }
            cost[i][j] = boundary[j] - boundary[i] + best;
        }
    }
    return cost[0][n - 1];
}

int main() {
    long long length;
    int cuts;
    if (!(std::cin >> length >> cuts) || length < 1 || length > 1'000'000'000 ||
        cuts < 0 || cuts > 300) return 1;

    std::vector<long long> boundary{0};
    for (int i = 0; i < cuts; ++i) {
        long long position;
        if (!(std::cin >> position) || position <= boundary.back() || position >= length)
            return 1;
        boundary.push_back(position);
    }
    boundary.push_back(length);
    std::cout << min_cut_cost(boundary) << '\n';
}
