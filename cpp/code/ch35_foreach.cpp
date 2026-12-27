#include <iostream>
#include <string>

int main() {
    std::string students[] = {"SpongeBob", "Patrick", "Squidward", "Sandy"};

    for (std::string student : students) {
        std::cout << student << '\n';
    }

    int grades[] = {65, 72, 81, 93};

    for (int grade : grades) {
        std::cout << grade << '\n';
    }

    return 0;
}
