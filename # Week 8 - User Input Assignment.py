# Week 8 - User Input Assignment
import sys

# Characters that are not allowed in each field (from the assignment rules)
bad_name_chars = '!"@#$%^&*()_=+,<>/?;:[]{}\\'
bad_email_chars = '!"\'#$%^&*()=+,<>/?;:[]{}\\'
bad_address_chars = '!"\'@$%^&*_=+<>?;:[]{}'

# Employee ID: required, digits only, 7 digits or less
employee_id = input("Enter your Employee ID: ").strip()
if employee_id == "" or not employee_id.isdigit() or len(employee_id) > 7:
    print("Invalid Employee ID. Program ended.")
    sys.exit()

# Employee Name: required, mostly letters, none of the bad characters
employee_name = input("Enter your name: ").strip()
if employee_name == "":
    print("Name is required. Program ended.")
    sys.exit()
for character in employee_name:
    if character in bad_name_chars or character.isdigit():
        print("Invalid name. Program ended.")
        sys.exit()

# Employee Email: required, must have an @, none of the bad characters
employee_email = input("Enter your email address: ").strip()
if employee_email == "" or "@" not in employee_email:
    print("Invalid email address. Program ended.")
    sys.exit()
for character in employee_email:
    if character in bad_email_chars or character == " ":
        print("Invalid email address. Program ended.")
        sys.exit()

# Employee Address: optional, but if given it can't have the bad characters
employee_address = input("Enter your address (press Enter to skip): ").strip()
for character in employee_address:
    if character in bad_address_chars:
        print("Invalid address. Program ended.")
        sys.exit()

# Print the final message
message = "Hello, " + employee_name + ". Your Employee ID is " + employee_id + ", and your email address is " + employee_email + ". "
if employee_address == "":
    message = message + "You did not provide an address."
else:
    message = message + "Your address is " + employee_address + "."
print(message)