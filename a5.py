#Task 1
# 1. Create a dictionary of students and their marks
student_marks = {
    'Alice': 85,
    'Bob': 92,
    'Charlie': 78,
    'Diana': 90
}

name = input("Enter the student's name: ")

marks = student_marks.get(name)

if marks is not None:
    print(f"{name} scored {marks}.")
else:
    print(f"Student '{name}' not found.")


#Task 2

# 1. Create a list of numbers from 1 to 10
numbers = list(range(1, 11))


first_five = numbers[:5]


reversed_first_five = first_five[::-1]

print("Original list:", numbers)
print("Extracted list:", first_five)
print("Reversed extracted list:", reversed_first_five)