#include <iostream>
#include <vector>

int max_segments(const std::vector<int>& values) {
    const int n = static_cast<int>(values.size());
    std::vector<bool> in_prefix(n + 1);
    std::vector<int> last_segment(n + 1, -1);
    int prefix_distinct = 0;
    int segment_distinct = 0;
    int segments = 0;
    for (int x : values) {
        if (!in_prefix[x]) {
            in_prefix[x] = true;
            ++prefix_distinct;
        }
        if (last_segment[x] != segments) {
            last_segment[x] = segments;
            ++segment_distinct;
        }
        if (segment_distinct == prefix_distinct) {
            ++segments;
            segment_distinct = 0;
        }
    }
    return segments;  // An incomplete tail is merged into the last segment.
}

int main() {
    int tests;
    if (!(std::cin >> tests)) return 0;
    while (tests-- > 0) {
        int n;
        std::cin >> n;
        std::vector<int> values(n);
        for (int& x : values) std::cin >> x;
        std::cout << max_segments(values) << '\n';
    }
}
