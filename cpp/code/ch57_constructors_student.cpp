#include <iostream>

class Student {
public:
    std::string name;
    int age;
    double gpa;

    Student(std::string name, int age, double gpa) {
        this->name = name;
        this->age = age;
        this->gpa = gpa;
    }
};

int main() {
    Student student1("SpongeBob", 25, 3.2);
    Student student2("Patrick", 40, 1.5);
    Student student3("Sandy", 21, 4.0);

    std::cout << student1.name << '\n' << student1.age << '\n' << student1.gpa << '\n';
    std::cout << student2.name << '\n' << student2.age << '\n' << student2.gpa << '\n';
    std::cout << student3.name << '\n' << student3.age << '\n' << student3.gpa << '\n';

    return 0;
}
