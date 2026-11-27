# Week 8 - While Loops Assignment

# Characters that are not allowed in each field (from the assignment rules)
bad_name_chars = '!"@#$%^&*()_=+,<>/?;:[]{}\\'
bad_email_chars = '!"\'#$%^&*()=+,<>/?;:[]{}\\'
bad_address_chars = '!"\'@$%^&*_=+<>?;:[]{}'

# This list will hold one dictionary for each employee
employees = []

# Keep going until we have 5 employees or the user types "done"
while len(employees) < 5:
    print()
    print("Employee", len(employees) + 1, "of 5")

    # Employee ID: keep asking until it is digits only, 7 digits or less
    while True:
        employee_id = input("Enter Employee ID (or type 'done' to finish): ").strip()
        if employee_id.lower() == "done":
            break
        if employee_id.isdigit() and len(employee_id) <= 7:
            break
        print("Invalid Employee ID. It must be a number with 7 digits or less.")

    # If the user typed done, leave the main loop
    if employee_id.lower() == "done":
        break

    # Employee Name: keep asking until it is valid
    while True:
        employee_name = input("Enter Employee Name: ").strip()
        valid = employee_name != ""
        for character in employee_name:
            if character in bad_name_chars or character.isdigit():
                valid = False
        if valid:
            break
        print("Invalid name. Use letters only, no special characters.")

    # Employee Email: keep asking until it is valid
    while True:
        employee_email = input("Enter Employee Email: ").strip()
        valid = employee_email != "" and "@" in employee_email
        for character in employee_email:
            if character in bad_email_chars or character == " ":
                valid = False
        if valid:
            break
        print("Invalid email address. Please try again.")

    # Employee Address: optional, but keep asking if it has bad characters
    while True:
        employee_address = input("Enter Employee Address (press Enter to skip): ").strip()
        valid = True
        for character in employee_address:
            if character in bad_address_chars:
                valid = False
        if valid:
            break
        print("Invalid address. Please try again.")

    # Store this employee as a dictionary and add it to the list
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