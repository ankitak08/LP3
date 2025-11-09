#include <iostream>
using namespace std;

int board[10][10];
int N, fixRow, fixCol;

// Check if placing a queen is safe
bool isSafe(int row, int col) {
    for (int i = 0; i < row; i++) {
        if (board[i][col]) return false;
        if (col - (row - i) >= 0 && board[i][col - (row - i)]) return false;
        if (col + (row - i) < N && board[i][col + (row - i)]) return false;
    }
    return true;
}

// Backtracking function
bool solve(int row) {
    if (row == N) return true;

    if (row == fixRow)  // Skip fixed queen's row
        return solve(row + 1);

    for (int col = 0; col < N; col++) {
        if (isSafe(row, col)) {
            board[row][col] = 1;
            if (solve(row + 1)) return true;
            board[row][col] = 0; // backtrack
        }
    }
    return false;
}

int main() {
    cout << "Enter N (board size): ";
    cin >> N;

    cout << "Enter fixed queen position (row col, 1-based): ";
    cin >> fixRow >> fixCol;
    fixRow--; fixCol--;

    // initialize board
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++)
            board[i][j] = 0;

    // place fixed queen
    board[fixRow][fixCol] = 1;

    if (solve(0)) {
        cout << "\nFinal N-Queens Matrix:\n";
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++)
                cout << board[i][j] << " ";
            cout << endl;
        }
    } else {
        cout << "\nNo solution exists.\n";
    }

    return 0;
}
