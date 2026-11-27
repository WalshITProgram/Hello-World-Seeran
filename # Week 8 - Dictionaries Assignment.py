# Week 8 - Dictionaries Assignment
# Requirement 1: Create a single list with all of the data
data = [
    1121, "Jackie Grainger", 22.22,
    1122, "Jignesh Thrakkar", 25.25,
    1127, "Dion Green", 28.75, False,
    24.32, 1132, "Jacob Gerber",
    "Sarah Sanderson", 23.45, 1137, True,
    "Brandon Heck", 1138, 25.84, True,
    1152, "David Toma", 22.65,
    23.75, 1157, "Charles King", False,
    "Jackie Grainger", 1121, 22.22, False,
    22.65, 1152, "David Toma"
]

# Requirements 2 and 3: Sort the data into three lists
# with no duplicates

employee_numbers = []
employee_names = []
employee_salaries = []

for item in data:
    # Booleans (True/False) count as ints in Python, so skip them first
    if isinstance(item, bool):
        continue
    # Whole number -> employee number (only add it if it isn't there yet)
    elif isinstance(item, int):
        if item not in employee_numbers:
            employee_numbers.append(item)
    # Text -> employee name
    elif isinstance(item, str):
        if item not in employee_names:
            employee_names.append(item)
    # Decimal number -> hourly salary
    elif isinstance(item, float):
        if item not in employee_salaries:
            employee_salaries.append(item)

print("Employee numbers:", employee_numbers)
print("Employee names:", employee_names)
print("Employee salaries:", employee_salaries)

# Requirement 4: Total hourly rate (salary * 1.3) and
# budget warning if the maximum is over 37.30

total_hourly_rate = []
for salary in employee_salaries:
    total_hourly_rate.append(round(salary * 1.3, 2))

max_rate = max(total_hourly_rate)
print("Total hourly rates:", total_hourly_rate)
print("Maximum total hourly rate:", max_rate)

if max_rate > 37.30:
    print("Warning: someone's salary may be a budget concern.")

# Requirement 5: Total hourly rates between 28.15 and 30.65
# go into underpaid_salaries

underpaid_salaries = []
for rate in total_hourly_rate:
    if rate >= 28.15 and rate <= 30.65:
        underpaid_salaries.append(rate)

print("Underpaid salaries:", underpaid_salaries)

# Requirement 6: Calculate the raise in dollars for each
# unmodified salary and store it in company_raises
company_raises = []
for salary in employee_salaries:
    if salary >= 22 and salary < 24:
        raise_amount = salary * 0.05  # 5% raise
    elif salary >= 24 and salary < 26:
        raise_amount = salary * 0.04  # 4% raise
    elif salary >= 26 and salary < 28:
        raise_amount = salary * 0.03  # 3% raise
    else:
        raise_amount = salary * 0.02  # standard 2% raise
    company_raises.append(round(raise_amount, 2))

print("Company raises (in dollars):", company_raises)

# Requirement 7: My own complex condition (4 truth tests, one line)
# Behavior: look at each employee and print their name if ALL of these are true:
#   1. their employee number is greater than 1125 (a newer employee), AND
#   2. their hourly salary is less than 26, AND
#   3. their name does not start with the letter "J", AND
#   4. their raise is at least 1 dollar.
for i in range(len(employee_names)):
    if employee_numbers[i] > 1125 and employee_salaries[i] < 26 and not employee_names[i].startswith("J") and company_raises[i] >= 1:
        print(employee_names[i] + " meets all four conditions.")

# Week 8: Combine the lists into a list of dictionaries


# This list will hold one dictionary per employee,
# so it works like a small database table
employee_database = []

# The lists are all in the same order, so position i in each list
# belongs to the same employee
for i in range(len(employee_numbers)):

    # Build one dictionary for this employee, using the same keys every time
    employee = {
        "employee_number": employee_numbers[i],
        "name": employee_names[i],
        "salary": employee_salaries[i],
        "total_hourly_rate": total_hourly_rate[i],
        "company_raise": company_raises[i]
    }

    # Add this employee's dictionary to the database list
    employee_database.append(employee)

# Print the final list of dictionaries
print("Final employee database:")
print(employee_database)

# Print one employee per line so it is easier to read
for employee in employee_database:
    print(employee)