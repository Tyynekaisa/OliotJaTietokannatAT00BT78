////////////////////////////////////////////////////////
// Task: W3_T3
// Title: TypeScript
// Developer: Kaisa Juhola
// Date: 2025-02-14
////////////////////////////////////////////////////////

class Person {
    first_name: string;
    last_name: string;
    private age: number;

    constructor(first: string, last: string, age: number) {
        this.first_name = first;
        this.last_name = last;
        this.age = age;
    }

    getAge(): number {
        return this.age;
    }

    ageUp(): void {
        this.age ++;
    }

    getFullname(): string {
        var fullname = this.first_name + " " + this.last_name;
        return fullname;
    }

    printFullname(): void {
        var fullname = this.first_name + " " + this.last_name;
        console.log(fullname);
    }

}

class Main {
    constructor() {
        console.log("Program starting.");
        // 1. Initialize
        console.log("Creating person...")
        const person = new Person("John", "Doe", 30);
        console.log("Person created.")
        // 2. Operate
        console.log("Name: " + person.getFullname());
        console.log("Age: " + person.getAge());
        console.log("Person has now birthday...");
        person.ageUp();
        console.log("New age: " + person.getAge());
        // 3. Cleanup
        console.log("Program ending.")
    }

}

const app = new Main();