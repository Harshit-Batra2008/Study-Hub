#include <iostream>

int main() {
    for (int i = 1; i <= 20; i++) {
        if (i == 13) {
            // break;   // stops the loop: prints 1 to 12
            continue;   // skips 13: prints 1 to 20 without 13
        }
        std::cout << i << '\n';
    }

    return 0;
}
