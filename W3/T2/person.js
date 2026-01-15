class Person {
    /** @type {string}*/
    first_name;
    /** @type {string}*/
    last_name;
    /** @type {number}*/
    #age;

    constructor(first, last, age) {
        this.first_name = first;
        this.last_name = last;
        this.#age = age;
    }

    /** @returns {number} */
    getAge() {
        return this.#age;
    }

    ageUp() {
        this.#age ++;
    }

    /** @returns {string} */
    getFullname() {
        var fullname = this.first_name + " " + this.last_name;
        return fullname;
    }

    printFullname() {
        var fullname = this.first_name + " " + this.last_name;
        console.log(fullname);
    }
}

// export { Person };
module.exports = Person;


