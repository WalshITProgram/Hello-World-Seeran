# Week 10 - Classes Assignment
# This program collects information about students and instructors


# The Validator class checks if what the user typed is correct.
# Each method answers True (good) or False (bad).
class Validator:

    # The answer cannot be empty
    def valid_required(self, text):
        return text.strip() != ""

    # An ID must be only numbers and not longer than the limit
    def valid_id(self, number, max_length):
        return number.isdigit() and len(number) <= max_length

    # A name cannot have the banned characters and must be mostly letters
    def valid_name(self, name):
        banned = '!"@#$%^&*()_=+,<>/?;:[]{}\\'
        letters = 0

        for character in name:
            if character in banned:
                return False
            if character.isalpha():
                letters = letters + 1

        return letters > len(name) / 2

    # An email cannot have the banned characters and must be mostly
    # letters and numbers. It also needs one @ sign.
    def valid_email(self, email):
        banned = '!"\'#$%^&*()=+,<>/?;:[]{}\\'
        letters_and_numbers = 0

        for character in email:
            if character in banned:
                return False
            if character.isalnum():
                letters_and_numbers = letters_and_numbers + 1

        return email.count("@") == 1 and letters_and_numbers > len(email) / 2


# Parent class: things that BOTH students and instructors have
class Person:

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def displayInformation(self):
        print("Name:", self.name)
        print("Email:", self.email)


# Child class: Student gets everything from Person, plus two more things
class Student(Person):

    def __init__(self, name, email, student_id, program):
        super().__init__(name, email)
        self.student_id = student_id
        self.program = program

    def displayInformation(self):
        print("Type: Student")
        super().displayInformation()
        print("Student ID:", self.student_id)
        print("Program of study:", self.program)


# Child class: Instructor gets everything from Person, plus three more things
class Instructor(Person):

    def __init__(self, name, email, instructor_id, institution, degree):
        super().__init__(name, email)
        self.instructor_id = instructor_id
        self.institution = institution
        self.degree = degree

    def displayInformation(self):
        print("Type: Instructor")
        super().displayInformation()
        print("Instructor ID:", self.instructor_id)
        print("Last institution:", self.institution)
        print("Highest degree:", self.degree)


# ---------- The main program Working----------

validator = Validator()
college_records = []     # an empty list to hold everyone
another = "yes"

# Keep adding people until the user says no
while another == "yes":

    # Ask what type of person (repeat until it is correct)
    person_type = input("\nStudent or instructor? ").strip().lower()
    while person_type != "student" and person_type != "instructor":
        person_type = input("Please type student or instructor: ").strip().lower()

    # Ask for the name
    name = input("Name: ").strip()
    while not validator.valid_name(name):
        name = input("Invalid name. Enter it again: ").strip()

    # Ask for the email
    email = input("Email: ").strip()
    while not validator.valid_email(email):
        email = input("Invalid email. Enter it again: ").strip()

    if person_type == "student":

        # Student ID: numbers only, 7 digits or less
        student_id = input("Student ID: ").strip()
        while not validator.valid_id(student_id, 7):
            student_id = input("Use numbers only, up to 7 digits: ").strip()

        # Program of study: cannot be empty
        program = input("Program of study: ").strip()
        while not validator.valid_required(program):
            program = input("This is required. Program of study: ").strip()

        # Create the student and add it to the list
        student = Student(name, email, student_id, program)
        college_records.append(student)

    else:

        # Instructor ID: numbers only, 5 digits or less
        instructor_id = input("Instructor ID: ").strip()
        while not validator.valid_id(instructor_id, 5):
            instructor_id = input("Use numbers only, up to 5 digits: ").strip()

        # Last institution: cannot be empty
        institution = input("Last institution graduated from: ").strip()
        while not validator.valid_required(institution):
            institution = input("This is required. Institution: ").strip()

        # Highest degree: cannot be empty
        degree = input("Highest degree earned: ").strip()
        while not validator.valid_required(degree):
            degree = input("This is required. Highest degree: ").strip()

        # Create the instructor and add it to the list
        instructor = Instructor(name, email, instructor_id, institution, degree)
        college_records.append(instructor)

    # Ask if there is another person
    another = input("Add another person? (yes/no): ").strip().lower()
    while another != "yes" and another != "no":
        another = input("Please type yes or no: ").strip().lower()

# Print everyone in the list
print("\n===== College Records =====")
for person in college_records:
    print()
    person.displayInformation()