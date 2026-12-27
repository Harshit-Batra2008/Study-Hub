#include <iostream>
#include <string>

int main() {
    double gpa = 2.5;
    std::string name = "Bro Code is awesome!";
    char grade = 'F';
    bool student = true;
    char grades[] = {'A', 'B', 'C', 'D', 'F'};
    std::string students[] = {"SpongeBob", "Patrick", "Squidward", "Sandy"};

    std::cout << sizeof(gpa) << " bytes\n";
    std::cout << sizeof(name) << " bytes\n";
    std::cout << sizeof(grade) << " bytes\n";
    std::cout << sizeof(student) << " bytes\n";
    std::cout << sizeof(grades) << " bytes\n";

    std::cout << sizeof(grades) / sizeof(char) << " elements\n";
    std::cout << sizeof(students) / sizeof(std::string) << " elements\n";

    return 0;
}
