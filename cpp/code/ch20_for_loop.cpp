#include <iostream>

int main() {
    // Count up 1..10:
    // for (int i = 1; i <= 10; i++) {
    //     std::cout << i << '\n';
    // }

    // Countdown 10..0 by 2s:
    for (int i = 10; i >= 0; i -= 2) {
        std::cout << i << '\n';
    }

    std::cout << "HAPPY NEW YEAR!\n";

    return 0;
}
