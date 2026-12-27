#include <iostream>

int main() {
    // Declaration and assignment combined
    int x = 5;
    int y = 6;
    int sum = x + y;

    // int (whole number)
    int age = 21;
    int year = 2023;
    int days = 7;

    // double (includes decimal)
    double price = 10.99;
    double gpa = 2.5;
    double temperature = 25.1;

    // char (single character)
    char grade = 'A';
    char initial = 'B';
    char currency = '$';

    // bool (true or false)
    bool student = false;
    bool power = true;
    bool forSale = true;

    // std::string (sequence of text)
    std::string name = "Bro";
    std::string day = "Friday";
    std::string food = "pizza";
    std::string address = "123 Fake St.";

    std::cout << "Hello " << name << '\n';
    std::cout << "You are " << age << " years old" << '\n';
    std::cout << "Sum: " << sum << '\n';
    std::cout << "Price: " << currency << price << '\n';

    return 0;
}
