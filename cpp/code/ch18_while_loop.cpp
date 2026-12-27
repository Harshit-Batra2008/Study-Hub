#include <iostream>

int main() {
    std::string name;

    while (name.empty()) {
        std::cout << "Enter your name: ";
        std::getline(std::cin, name);
    }

    std::cout << "Hello " << name << '\n';

    // Infinite loop example (avoid unless intentional with a break):
    // while (1 == 1) {
    //     std::cout << "HELP! I'M STUCK IN AN INFINITE LOOP!\n";
    // }

    return 0;
}
