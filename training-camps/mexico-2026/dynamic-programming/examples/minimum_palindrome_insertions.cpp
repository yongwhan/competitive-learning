#include <algorithm>
#include <cstddef>
#include <iostream>
#include <string>
#include <vector>

std::size_t minimum_palindrome_insertions(const std::string& s) {
    const std::size_t n = s.size();
    if (n == 0) return 0;
    std::vector<std::vector<std::size_t>> dp(n, std::vector<std::size_t>(n));
    for (std::size_t len = 2; len <= n; ++len) {
        for (std::size_t l = 0; l <= n - len; ++l) {
            const std::size_t r = l + len - 1;
            if (s[l] == s[r]) {
                dp[l][r] = len == 2 ? 0 : dp[l + 1][r - 1];
            } else {
                dp[l][r] = 1 + std::min(dp[l + 1][r], dp[l][r - 1]);
            }
        }
    }
    return dp[0][n - 1];
}

int main() {
    std::string s;
    if (!std::getline(std::cin, s)) return 1;
    std::cout << minimum_palindrome_insertions(s) << '\n';
}
