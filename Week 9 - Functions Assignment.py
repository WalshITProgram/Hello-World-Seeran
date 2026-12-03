# Functions Assignment
# I took my While Loops program and put each part into a function
# so the code is cleaner and easier to reuse.

# Characters that are not allowed in each field
bad_name_chars = '!"@#$%^&*()_=+,<>/?;:[]{}\\'
bad_email_chars = '!"\'#$%^&*()=+,<>/?;:[]{}\\'
bad_address_chars = '!"\'@$%^&*_=+<>?;:[]{}'


# This function checks a piece of text for bad characters.
# I use it for the name, email, and address so I don't repeat the same loop.
def has_bad_characters(text, bad_chars):
    for character in text:
        if character in bad_chars:
            return True
    return False


# This function asks for the employee ID until it is valid.
# It must be numbers only and 7 digits or less. "done" is also allowed.
def get_employee_id():
    while True:
        employee_id = input("Enter Employee ID (or type 'done' to finish): ").strip()
        if employee_id.lower() == "done":
            return "done"
        if employee_id.isdigit() and len(employee_id) <= 7:
            return employee_id
        print("Invalid Employee ID. It must be a number with 7 digits or less.")


# This function asks for the employee name until it is valid.
# No numbers or special characters are allowed.
def get_employee_name():
    while True:
        employee_name = input("Enter Employee Name: ").strip()
        has_number = False
        for character in employee_name:
            if character.isdigit():
                has_number = True
        if employee_name != "" and not has_number and not has_bad_characters(employee_name, bad_name_chars):
            return employee_name
        print("Invalid name. Use letters only, no special characters.")


# This function asks for the employee email until it is valid.
# It needs an @ sign and can't have spaces or bad characters.
def get_employee_email():
    while True:
        employee_email = input("Enter Employee Email: ").strip()
        if employee_email != "" and "@" in employee_email and " " not in employee_email and not has_bad_characters(employee_email, bad_email_chars):
            return employee_email
        print("Invalid email address. Please try again.")


# This function asks for the employee address until it is valid.
# The address is optional, so the user can just press Enter.
def get_employee_address():
    while True:
        employee_address = input("Enter Employee Address (press Enter to skip): ").strip()
        if not has_bad_characters(employee_address, bad_address_chars):
            return employee_address
        print("Invalid address. Please try again.")


# Main program

# This list will hold one dictionary for each employee
employees = []

# Keep going until we have 5 employees or the user types "done"
while len(employees) < 5:
    print()
    print("Employee", len(employees) + 1, "of 5")

    # Get the ID first so we can check if the user wants to stop
    employee_id = get_employee_id()
    if employee_id == "done":
        break

    # Use the functions to get the rest of the information
    employee_name = get_employee_name()
    employee_email = get_employee_email()
    employee_address = get_employee_address()

    # Put the employee information in a dictionary and add it to the list
    employee = {
        "employee_id": employee_id,
        "name": employee_name,
        "email": employee_email,
        "address": employee_address
    }
    employees.append(employee)

# Print the final list of employees
print()
print("Final employee list:")
for employee in employees:
    print(employee)