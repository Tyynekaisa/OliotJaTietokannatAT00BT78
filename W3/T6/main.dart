////////////////////////////////////////////////////////
// Task: W3_T6
// Title: Dart
// Developer: Kaisa Juhola
// Date: 2025-02-14
////////////////////////////////////////////////////////
import 'person.dart';

class Main {
    Main() {
        print("Program starting.");
        // 1. Initialize
        print("Creating person...");
        var person = Person("John", "Doe", 30);
        print("Person created.");
        // 2. Operate
        print("Name: ${person.getFullname()}");
        print("Age: ${person.getAge()}");
        print("Person has now birthday...");
        person.ageUp();
        print("New age: ${person.getAge()}");
        // 3. Cleanup
        print("Program ending.");
    }
}

void main() {
    var app = Main();
}