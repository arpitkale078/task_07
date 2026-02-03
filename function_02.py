

marks = int(input("Enter marks : "))

def result(marks):
    print("-" * 30)

    if marks < 0 or marks > 100:
        print("Invalid marks")

    elif marks >= 90:
        print("Grade: A+ | Excellent")

    elif marks >= 75:
        print("Grade: A | Very Good")

    elif marks >= 60:
        print("Grade: B | Good")

    elif marks >= 35:
        print("Grade: C | Pass")

    else:
        print("Fail")

    print("-" * 30)

result(marks)
