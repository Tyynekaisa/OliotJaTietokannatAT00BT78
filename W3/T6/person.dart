class Person {
    late String first_name;
    late String last_name;
    late int _age;

    Person (String first, String last, int age) {
        first_name = first;
        last_name = last;
        _age = age;
    }

    int getAge() {
        return _age;
    }

    void ageUp() {
        _age += 1;
    }

    String getFullname() {
        String fullname = "${first_name} ${last_name}";
        return fullname;
    }

    void printFullname() {
        String fullname = "${first_name} ${last_name}";
        print(fullname);
    }
}
