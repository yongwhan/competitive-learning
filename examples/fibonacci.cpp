#include <cstdint>
#include <iostream>

std::uint64_t fibonacci_recursive(int n) {
    if (n < 2) return 1;
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2);
}

std::uint64_t fibonacci_iterative(int n) {
    std::uint64_t previous = 1;
    std::uint64_t current = 1;
    for (int i = 2; i <= n; ++i) {
        const auto next = previous + current;
        previous = current;
        current = next;
    }
    return current;
}

int main() {
    int n;
    if (!(std::cin >> n) || n < 0 || n > 30) {
        std::cerr << "Enter an integer from 0 to 30.\n";
        return 1;
    }
    std::cout << fibonacci_recursive(n) << ' ' << fibonacci_iterative(n) << '\n';
}
