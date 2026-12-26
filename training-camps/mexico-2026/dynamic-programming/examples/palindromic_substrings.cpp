#include <cstddef>
#include <iostream>
#include <string>
#include <vector>

long long count_palindromic_substrings(const std::string& s) {
    const std::size_t n = s.size();
    std::vector<std::vector<bool>> palindrome(n, std::vector<bool>(n));
    long long count = 0;
    for (std::size_t len = 1; len <= n; ++len) {
        for (std::size_t l = 0; l <= n - len; ++l) {
            const std::size_t r = l + len - 1;
            palindrome[l][r] = s[l] == s[r] &&
                (len <= 2 || palindrome[l + 1][r - 1]);
            if (palindrome[l][r]) ++count;
        }
    }
    return count;
}

int main() {
    std::string s;
    if (!std::getline(std::cin, s)) return 1;
    std::cout << count_palindromic_substrings(s) << '\n';
}
