class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade
class StudentManager:
    def __init__(self):
        self.students = []  # список всех студентов

    def add_student(self, student):
        self.students.append(student)
        print("Student added.\n")

    def view_students(self):
        if not self.students:
            print("No students found.\n")
        else:
            print("--- Student List ---")
            for s in self.students:
                print(f"ID: {s.id} | Name: {s.name} | Grade: {s.grade}")
            print()

    def update_grade(self, student_id, new_grade):
        for s in self.students:
            if s.id == student_id:
                s.grade = new_grade
                print("Grade updated.\n")
                return
        print("Student not found.\n")
def main():
    manager = StudentManager()  # создаем менеджера студентов
    
    while True:
        print("=== Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Grade")
        print("4. Exit")
        
        choice = input("Type a number (1–4) and press Enter: ")
        print()
        
        if choice == "1":
            student_id = input("Enter Student ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            manager.add_student(Student(student_id, name, grade))
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            student_id = input("Enter ID: ")
            new_grade = input("Enter new grade: ")
            manager.update_grade(student_id, new_grade)
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("Invalid choice. Please type 1–4.\n")
if __name__ == "__main__":
    main()
