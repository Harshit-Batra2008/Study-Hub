#include <iostream>

int main() {
    int students = 20;

    // Addition
    students = students + 1;
    students += 1;
    students++;

    // Subtraction
    students = students - 1;
    students -= 1;
    students--;

    // Multiplication & Division
    students *= 2;
    students /= 2;

    // Remainder (modulus)
    int remainder = students % 3;

    // Order of precedence
    int resultA = 6 - 5 + 4 * 3 / 2;    // 7
    int resultB = 6 - (5 + 4) * 3 / 2;  // -7

    std::cout << "students: " << students << '\n';
    std::cout << "remainder: " << remainder << '\n';
    std::cout << "resultA: " << resultA << '\n';
    std::cout << "resultB: " << resultB << '\n';

    return 0;
}
