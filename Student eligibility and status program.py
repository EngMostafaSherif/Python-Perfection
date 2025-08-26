name = input("Enter your name: ")
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))
attendace_percentage = float(input("Enter your attendance percentage: "))

if age >= 18 and gpa <=4.0 and attendace_percentage <=100:
    if gpa >= 3.5:
        grade = "Excellent"
        print("Excellent")
    elif 3.0 <= gpa < 3.5:
        grade = "Very Good"
        print("Very Good")
    elif 2.5 <= gpa < 3.0:
        grade = "Good"
        print("Good")
    elif 2.0 <= gpa < 2.5:
        grade = "Pass"
        print("Pass")
    elif gpa < 2.0:
        grade = "Fail"
        print("Fail")
    else:
        grade = "Invalid GPA"
        print("Invalid GPA")
else:
    print("Invalid Input")

if attendace_percentage >= 75 and gpa >=2.0:
    eligibility = "Eligible"
else:
    eligibility = "NOT Eligible"

print(f'Name: {name}')
print(f'Age: {age}')
print(f'Eligibility: {eligibility}')
print(f'Grade: {grade}')

if grade == "Fail" or eligibility == "NOT Eligible":
    print('Status: Failed')
else:
    print('Status: Passed')