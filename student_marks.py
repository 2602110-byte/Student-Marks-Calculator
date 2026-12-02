def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 60:
        return "B"
    else:
        return "C"


def main():
    try:
        # 1. Accept marks for three subjects
        sub1 = float(input("Enter marks for Subject 1: "))
        sub2 = float(input("Enter marks for Subject 2: "))
        sub3 = float(input("Enter marks for Subject 3: "))

        # 2. Calculate total marks
        total = sub1 + sub2 + sub3

        # 3. Calculate average marks
        average = total / 3

        # 4. Assign grade based on average
        grade = calculate_grade(average)

        # 5. Display the results
        print("\n--- Result ---")
        print(f"Total Marks   : {total:.2f}")
        print(f"Average Marks : {average:.2f}")
        print(f"Grade         : {grade}")

    except ValueError:
        print("Invalid input. Please enter numeric values for marks.")


if __name__ == "__main__":
    main()