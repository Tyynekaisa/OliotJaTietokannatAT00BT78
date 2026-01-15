////////////////////////////////////////////////////////
// Task: W3_T7
// Title: C++
// Developer: Kaisa Juhola
// Date: 2025-02-14
////////////////////////////////////////////////////////
#include <sstream>
#include <string>
#include <iostream>
#include <cstdlib>
#include "person.cpp"


int main() {
    std::cout << "Program starting." << std::endl;
    // 1. Initialize
    std::cout << "Creating person..." << std::endl;
    Person person("John", "Doe", 30);
    std::cout << "Person created." << std::endl;
    // 2. Operate
    std::cout << "Name: " << person.getFullname() << "\n";
    std::cout << "Age: " << std::to_string(person.getAge()) << "\n";
    std::cout << "Person has now birthday..." << std::endl;
    person.ageUp();
    std::cout << "New age: " << std::to_string(person.getAge()) << "\n";
    // 3. Cleanup
    std::cout << "Program ending." << std::endl;
    return 0;
}
