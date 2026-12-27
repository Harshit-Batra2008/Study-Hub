#include <iostream>
#include <string>
#include <algorithm>

int main() {
    const int SIZE = 99;
    std::string foods[SIZE];

    std::fill(foods, foods + (SIZE / 3), "pizza");
    std::fill(foods + (SIZE / 3), foods + (SIZE / 3) * 2, "hamburger");
    std::fill(foods + (SIZE / 3) * 2, foods + SIZE, "hotdog");

    for (std::string food : foods) {
        std::cout << food << '\n';
    }

    return 0;
}
