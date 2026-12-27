#include <iostream>

int myNum = 3;

void printNum();

int main() {
    int myNum = 1;
    printNum();
    std::cout << ::myNum << '\n'; // prints global (3) instead of local (1)

    return 0;
}

void printNum() {
    int myNum = 2;
    std::cout << ::myNum << '\n'; // prints global (3) instead of local (2)
}
