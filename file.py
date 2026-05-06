# Student Grade Calculator

students = {}

def add_student():
    name = input("Enter student name: ")
    marks = []
    for i in range(3):
        mark = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(mark)
    avg = sum(marks) / len(marks)
    students[name] = {"marks": marks, "average": avg}
    print(f"✅ {name} added successfully!\n")

def show_results():
    if not students:
        print("No students added yet!\n")
        return
    print("\n--- Results ---")
    for name, data in students.items():
        avg = data["average"]
        if avg >= 90:
            grade = "A+"
        elif avg >= 75:
            grade = "A"
        elif avg >= 60:
            grade = "B"
        elif avg >= 50:
            grade = "C"
        else:
            grade = "Fail"
        print(f"{name} | Avg: {avg:.2f} | Grade: {grade}")
    print()

def main():
    while True:
        print("=== Student Grade Calculator ===")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_results()
        elif choice == "3":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice! Try again.\n")

main()