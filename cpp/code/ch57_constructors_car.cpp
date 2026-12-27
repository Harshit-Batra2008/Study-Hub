#include <iostream>

class Car {
public:
    std::string make;
    std::string model;
    int year;
    std::string color;

    Car(std::string make, std::string model, int year, std::string color) {
        this->make = make;
        this->model = model;
        this->year = year;
        this->color = color;
    }
};

int main() {
    Car car1("Chevy", "Corvette", 2022, "blue");
    Car car2("Ford", "Mustang", 2023, "red");

    std::cout << car1.make << '\n' << car1.model << '\n' << car1.year << '\n' << car1.color << '\n';
    std::cout << car2.make << '\n' << car2.model << '\n' << car2.year << '\n' << car2.color << '\n';

    return 0;
}
