#include <iostream>
#include <utility>
#include <vector>

void bubble_sort(std::vector<int>& values) {
    for (auto end = values.size(); end > 1; --end) {
        bool swapped = false;
        for (decltype(end) i = 1; i < end; ++i) {
            if (values[i - 1] > values[i]) {
                std::swap(values[i - 1], values[i]);
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}

int main() {
    int count;
    std::cin >> count;
    std::vector<int> values(count);
    for (int& value : values) std::cin >> value;
    bubble_sort(values);
    for (auto i = 0; i < count; ++i) {
        if (i != 0) std::cout << ' ';
        std::cout << values[i];
    }
    std::cout << '\n';
}
