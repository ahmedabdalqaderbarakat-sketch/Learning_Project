
# Function: Validate student grades
def validate_grades(grades):

    all_valid = True

    for grade in grades:
        if grade < 0 or grade > 100:
            print("Invalid grade:", grade)
            all_valid = False
        else:
            print("Valid grade:", grade)

    return all_valid


# Main Program

d = {}

# 1. Get student information
d["name"] = input("Enter your name: ")

d["grades"] = list(
    map(int, input("Enter exactly 5 grades: ").split())
)

# 2. Check number of grades
if len(d["grades"]) == 5:

    # 3. Call validation function
    valid_grades = validate_grades(d["grades"])

    # 4. Calculate average if grades are valid
    if valid_grades:

        average = sum(d["grades"]) / len(d["grades"])

        print("========================================")
        print("Average:", average)

        # 5. Determine student grade
        if average >= 90:
            print("Excellent")
        elif average >= 80:
            print("Very Good")
        else:
            print("Needs Improvement")

    else:
        print("Cannot calculate average!")

else:
    print("Please enter exactly 5 grades.")

# 6. Display student information
print("========================================")
print("Student:", d["name"])
