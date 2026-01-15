#include <sstream>
#include <string>
#include <iostream>
#include <cstdlib>

class Person {
    private:
        int age;
    public:
        std::string first_name;
        std::string last_name;

        Person (std::string first, std::string last, int howold) {
        first_name = first;
        last_name = last;
        age = howold;
        }

        int getAge() {
            return this->age;
        }

        void ageUp() {
            this->age++;
            return;
        }

        std::string getFullname() {
            std::string fullname = this->first_name + " " + this->last_name;
            return fullname;
        }

        void printFullname() {
            std::string fullname = this->first_name + " " + this->last_name;
            std::cout << fullname << std::endl;
            return;
    }
};
