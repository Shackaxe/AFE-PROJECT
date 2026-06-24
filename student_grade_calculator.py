def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"

print("=" * 40)
print("     STUDENT GRADE CALCULATOR")
print("=" * 40)

name = input("Enter Student Name: ")
roll = input("Enter Roll Number: ")

subjects = ["Mathematics", "Physics", "Programming"]
marks_list = []

for subject in subjects:
    while True:
        try:
            marks = float(input(f"Enter marks in {subject} (0-100): "))
            if 0 <= marks <= 100:
                marks_list.append(marks)
                break
            else:
                print("Marks should be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

total = sum(marks_list)
average = total / len(marks_list)
grade = calculate_grade(average)

print("\n" + "=" * 40)
print("          STUDENT REPORT")
print("=" * 40)
print(f"Name         : {name}")
print(f"Roll Number  : {roll}")

for subject, marks in zip(subjects, marks_list):
    print(f"{subject:<12}: {marks}")

print(f"\nTotal Marks  : {total}")
print(f"Average      : {average:.2f}")
print(f"Grade        : {grade}")
print("=" * 40)
