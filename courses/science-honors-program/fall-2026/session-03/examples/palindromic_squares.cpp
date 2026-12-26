#include <algorithm>
#include <iostream>
#include <string>

std::string in_base(int value, int base) {
    const std::string digits = "0123456789ABCDEFGHIJ";
    std::string result;
    do {
        result.push_back(digits[value % base]);
        value /= base;
    } while (value > 0);
    std::reverse(result.begin(), result.end());
    return result;
}

int main() {
    int base;
    if (!(std::cin >> base) || base < 2 || base > 20) return 1;
    for (int n = 1; n <= 300; ++n) {
        const auto square = in_base(n * n, base);
        if (std::equal(square.begin(), square.end(), square.rbegin())) {
            std::cout << in_base(n, base) << ' ' << square << '\n';
        }
    }
}
