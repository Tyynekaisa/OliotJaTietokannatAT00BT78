////////////////////////////////////////////////////////
// Task: W3_T2
// Title: JavaScript
// Developer: Kaisa Juhola
// Date: 2025-02-12
////////////////////////////////////////////////////////

// import { Person } from './person.js';
const Person = require('./person');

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

const app = new Main()
