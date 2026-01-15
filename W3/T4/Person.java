public class Person {
    public String first_name;
    public String last_name;
    private int age;

    public Person(String first, String last, int age) {
        this.first_name = first;
        this.last_name = last;
        this.age = age;
    }

    public int getAge() {
        return this.age;
    }

    public void ageUp() {
        this.age++;
    }

    public String getFullname() {
        String fullname = this.first_name + " " + this.last_name;
        return fullname;
    }

    public void printFullname() {
        String fullname = this.first_name + " " + this.last_name;
        System.out.println(fullname);
    }
}