#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <string>

using Board = std::array<std::string, 8>;
using Columns = std::array<int, 8>;

bool can_place(const Board& board, const Columns& columns) {
    for (int row = 0; row < 8; ++row) {
        if (board[row][columns[row]] == '*') return false;
        for (int earlier = 0; earlier < row; ++earlier) {
            const int distance = std::abs(columns[row] - columns[earlier]);
            if (distance == row - earlier) {
                return false;
            }
        }
    }
    return true;
}

int main() {
    Board board;
    for (auto& row : board) std::cin >> row;
    Columns columns{0, 1, 2, 3, 4, 5, 6, 7};
    int count = 0;
    do {
        if (can_place(board, columns)) ++count;
    } while (std::next_permutation(columns.begin(), columns.end()));
    std::cout << count << '\n';
}
