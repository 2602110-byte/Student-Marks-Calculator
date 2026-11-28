# Student-Marks-Calculator
"""Calculate a student's total, average, and grade for three subjects."""


def main():
    subjects = ("Mathematics", "Python", "Chemistry")
    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks for {subject}: "))
                marks.append(mark)
                break
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / len(subjects)

    if average >= 80:
        grade = "A"
    elif average >= 60:
        grade = "B"
    else:
        grade = "C"

    print("\n--- Student Results ---")
    print(f"Total marks: {total:g}")
    print(f"Average marks: {average:.2f}")
    print(f"Grade: {grade}")

if __name__ == "__main__":
    main()
