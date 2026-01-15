<?php

////////////////////////////////////////////////////////
// Task: W3_T5
// Title: PHP
// Developer: Kaisa Juhola
// Date: 2025-02-14
////////////////////////////////////////////////////////

class Person {
    public string $first_name;
    public string $last_name;
    private int $age;

    public function __construct(string $first, string $last, int $age) {
        $this->first_name = $first;
        $this->last_name = $last;
        $this->age = $age; 
    }

    public function getAge(): int {
        return $this->age;
    }

    public function ageUp(): void {
        $this->age += 1;
    }

    public function getFullname(): string {
        return "{$this->first_name} {$this->last_name}";
    }

    public function printFullname(): void {
        echo "{$this->first_name} {$this->last_name}";
    }

}

class Main {
    public function __construct() {
        echo "Program starting.\n";
        // 1. Initialize
        echo "Creating person...\n";
        $person = new Person("John", "Doe", 30);
        echo "Person created.\n";
        // 2. Operate
        echo "Name: " . $person->getFullname() . "\n";
        echo "Age: " . $person->getAge() . "\n";
        echo "Person has now birthday...\n";
        $person->ageUp();
        echo "New age: " . $person->getAge() . "\n";
        // 3. Cleanup
        echo "Program ending.\n";
    }
}

$main = new Main();
?>