#include <iostream>

int main() {
    std::string name;

    std::cout << "Enter your name: ";
    std::getline(std::cin, name);

    if (name.length() > 12) {
        std::cout << "Your name can't be over 12 characters\n";
    }
    else if (name.empty()) {
        std::cout << "You didn't enter your name\n";
    }
    else {
        std::cout << "Welcome " << name << '\n';
    }

    // Additional methods tested in the video:
    // name.clear();
    // name.append("@gmail.com");
    // std::cout << name.at(0) << '\n';
    // name.insert(0, "@");
    // std::cout << name.find(' ') << '\n';
    // name.erase(0, 3);

    return 0;
}
