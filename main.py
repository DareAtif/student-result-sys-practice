def calculate_percentage(marks):
    return sum(marks) / len(marks)


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "Fail"


def add_student():
    name = input("Enter student name: ")
    marks = []

    for i in range(3):
        mark = int(input(f"Enter marks for subject {i+1}: "))
        marks.append(mark)

    percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)

    print("\nResult Summary")
    print("Name:", name)
    print("Percentage:", round(percentage, 2))
    print("Grade:", grade)

    # Save data to file
    with open("data.txt", "a") as file:
        file.write(f"{name},{percentage},{grade}\n")


def main():
    while True:
        print("\n1. Add Student")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            print("Exiting...")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()