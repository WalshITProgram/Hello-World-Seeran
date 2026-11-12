# 1. Create a list of courses taken at Walsh, all in lowercase
courses_taken_in_Walsh = ["com 210", "ids 400", "it 203", "it 204"]

already_taken_courses = courses_taken_in_Walsh[:]

# 2. Sort the list and print each course in uppercase with the message
courses_taken_in_Walsh.sort()
for course in courses_taken_in_Walsh:
    print("I have taken " + course.upper() + " at Walsh College.")

# 3. Add upcoming courses (in lowercase), re-sort, and print the list
courses_taken_in_Walsh.append("cybersecurity")
courses_taken_in_Walsh.append("it 305")
courses_taken_in_Walsh.sort()
print("This is my course of study with upcoming courses added:")
for course in courses_taken_in_Walsh:
    print(course)

# 4. Remove the courses already taken and print each removed course
print("I do not have to take these courses:")
for course in already_taken_courses:
    courses_taken_in_Walsh.remove(course)
    print(course)

# 5. Print the courses left, each on its own line
print("I plan to take the following courses next term")
for course in courses_taken_in_Walsh:
    print(course)

# 6. Create a list of numbers from 1 to 1000 that are divisible by 6
numbers_divisible_by_6 = [num for num in range(1, 1001) if num % 6 == 0]

# 7. Print the first 20 numbers, each on its own line
print("Here are twenty numbers divisible by 6.")
for num in numbers_divisible_by_6[:20]:
    print(num)

# 8. Calculate the maximum number and store it in a variable
max_number = max(numbers_divisible_by_6)

# 9. Print the maximum number with the message
print("The maximum value in the list is:", max_number)

# 10. Sum the values from the 10th to the 50th value in the list
sum_of_values = sum(numbers_divisible_by_6[9:50])
print("Here is the sum of several values in the list:", sum_of_values)

# 11. Overwrite the original courses variable with the list of numbers
courses_taken_in_Walsh = numbers_divisible_by_6