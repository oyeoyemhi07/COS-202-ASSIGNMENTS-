# PERSONAL POCKET CGPA CALCULATOR (PPC)

print("===== PERSONAL POCKET CGPA CALCULATOR =====")

total_points = 0
total_units = 0

courses = int(input("Enter number of courses: "))

for i in range(1, courses + 1):
    print(f"\nCourse {i}")

    unit = int(input("Enter course unit: "))
    grade = input("Enter grade (A-F): ").upper()

    match grade:
        case "A":
            point = 5
        case "B":
            point = 4
        case "C":
            point = 3
        case "D":
            point = 2
        case "E":
            point = 1
        case "F":
            point = 0
        case _:
            print("Invalid grade.")
            point = 0

    total_points += point * unit
    total_units += unit

cgpa = total_points / total_units

print("\n========== RESULT ==========")
print("Total Units:", total_units)
print("Total Grade Points:", total_points)
print("CGPA =", round(cgpa, 2))

if cgpa >= 4.50:
    print("Class of Degree: First Class")
elif cgpa >= 3.50:
    print("Class of Degree: Second Class Upper")
elif cgpa >= 2.40:
    print("Class of Degree: Second Class Lower")
elif cgpa >= 1.50:
    print("Class of Degree: Third Class")
else:
    print("Class of Degree: Pass/Probation")# PERSONAL POCKET CGPA CALCULATOR (PPC)

print("===== PERSONAL POCKET CGPA CALCULATOR =====")

total_points = 0
total_units = 0

courses = int(input("Enter number of courses: "))

for i in range(1, courses + 1):
    print(f"\nCourse {i}")

    unit = int(input("Enter course unit: "))
    grade = input("Enter grade (A-F): ").upper()

    match grade:
        case "A":
            point = 5
        case "B":
            point = 4
        case "C":
            point = 3
        case "D":
            point = 2
        case "E":
            point = 1
        case "F":
            point = 0
        case _:
            print("Invalid grade.")
            point = 0

    total_points += point * unit
    total_units += unit

cgpa = total_points / total_units

print("\n========== RESULT ==========")
print("Total Units:", total_units)
print("Total Grade Points:", total_points)
print("CGPA =", round(cgpa, 2))

if cgpa >= 4.50:
    print("Class of Degree: First Class")
elif cgpa >= 3.50:
    print("Class of Degree: Second Class Upper")
elif cgpa >= 2.40:
    print("Class of Degree: Second Class Lower")
elif cgpa >= 1.50:
    print("Class of Degree: Third Class")
else:
    print("Class of Degree: Pass/Probation")