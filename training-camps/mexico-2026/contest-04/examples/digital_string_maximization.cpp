#include <algorithm>
#include <iostream>
#include <string>

std::string maximize(std::string digits) {
    const int n = static_cast<int>(digits.size());
    for (int i = 0; i < n; ++i) {
        int best = i;
        for (int j = i + 1; j < n && j - i <= 9; ++j) {
            if (digits[j] - j > digits[best] - best) best = j;
        }
        while (best > i) {
            --digits[best];
            std::swap(digits[best], digits[best - 1]);
            --best;
        }
    }
    return digits;
}

int main() {
    int tests;
    if (!(std::cin >> tests)) return 0;
    while (tests-- > 0) {
        std::string digits;
        std::cin >> digits;
        std::cout << maximize(digits) << '\n';
    }
}
