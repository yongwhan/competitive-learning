#include <iostream>

constexpr long long MOD = 1'000'000'007;
struct Mat { long long a, b, c, d; };
Mat mul(Mat x, Mat y) {
    return {(x.a*y.a + x.b*y.c) % MOD,
            (x.a*y.b + x.b*y.d) % MOD,
            (x.c*y.a + x.d*y.c) % MOD,
            (x.c*y.b + x.d*y.d) % MOD};
}
long long fib(long long n) {
    Mat r{1, 0, 0, 1}, x{1, 1, 1, 0};
    for (; n > 0; n >>= 1) {
        if (n & 1) r = mul(r, x);
        x = mul(x, x);
    }
    return r.b;
}

int main() {
    long long n;
    if (!(std::cin >> n) || n < 0 || n > 1'000'000'000'000'000'000LL) return 1;
    std::cout << fib(n) << '\n';
}
