////////////////////////////////////////////////////////
// Task: W3_T4
// Title: Java
// Developer: Kaisa Juhola
// Date: 2025-02-14
////////////////////////////////////////////////////////

public class PersonProject {
    public static void main(String args[]) {
        System.out.println("Program starting.");
        // 1. Initialize
        System.out.println("Creating person...");
        Person person = new Person("John", "Doe", 30);
        System.out.println("Person created.");
        // 2. Operate
        System.out.println("Name: " + person.getFullname());
        System.out.println("Age: " + person.getAge());
        System.out.println("Person has now birthday...");
        person.ageUp();
        System.out.println("New age: " + person.getAge());
        // 3. Cleanup
        System.out.println("Program ending.");
    }
}