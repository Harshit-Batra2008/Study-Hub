#include <iostream>

int main() {
    // Explicit cast truncates before storing into double
    double x = (int) 3.14;
    std::cout << x << '\n';  // 3

    // ASCII conversion: 100 -> 'd'
    std::cout << (char) 100 << '\n';

    // Fixing integer division
    int correct = 8;
    int questions = 10;
    double score = correct / (double)questions * 100;

    std::cout << score << "%" << '\n';  // 80%

    return 0;
}
