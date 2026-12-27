#include <iostream>
#include <string>

int main() {
    std::string cars[] = {"Corvette", "Mustang", "Camry"};
    cars[0] = "Camaro";

    std::cout << cars[0] << '\n';
    std::cout << cars[1] << '\n';
    std::cout << cars[2] << '\n';

    // Declaring first, assigning later (size required):
    // std::string cars[3];
    // cars[0] = "Camaro";
    // cars[1] = "Mustang";
    // cars[2] = "Camry";

    double prices[] = {5.00, 7.50, 9.99, 15.00};
    std::cout << prices[0] << '\n';
    std::cout << prices[1] << '\n';
    std::cout << prices[2] << '\n';
    std::cout << prices[3] << '\n';

    return 0;
}
