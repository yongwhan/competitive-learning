#include <iostream>

int best_divisor(int n) {
    int best = 2;
    int best_sum = 0;
    for (int x = 2; x <= n; ++x) {
        int sum = 0;
        for (int multiple = x; multiple <= n; multiple += x) {
            sum += multiple;
        }
        if (sum > best_sum) {
            best = x;
            best_sum = sum;
        }
    }
    return best;
}

int main() {
    int cases;
    std::cin >> cases;
    while (cases-- > 0) {
        int n;
        std::cin >> n;
        std::cout << best_divisor(n) << '\n';
    }
}
