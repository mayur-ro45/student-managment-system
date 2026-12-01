
# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Student Class (Inheritance)
class Student(Person):
    def __init__(self, student_id, name, age, course, marks):
        super().__init__(name, age)

        self.student_id = student_id
        self.course = course
        self.__marks = marks  # Private attribute

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks!")

    # Display student details
    def display(self):
        print("----------------------")
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("Marks:", self.__marks)
        print("----------------------")

# Student Management Class
class StudentManagement:

    def __init__(self):
        self.students = []

    # Add student
    def add_student(self):
        student_id = input("Enter Student ID: ")

        # Check duplicate ID
        for student in self.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        if age <= 0 or not 0 <= marks <= 100:
            print("Invalid age or marks!")
            return

        student = Student(
            student_id, name, age, course, marks
        )

        self.students.append(student)
        print("Student added successfully!")

    # View all students
    def view_students(self):
        if not self.students:
            print("No students found!")
        else:
            for student in self.students:
                student.display()

    # Search student
    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student found!")
                student.display()
                return

        print("Student not found!")

    # Delete student
    def delete_student(self):
        student_id = input("Enter Student ID to delete: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student deleted successfully!")
                return

        print("Student not found!")

# Main Application
app = StudentManagement()

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        app.add_student()

    elif choice == "2":
        app.view_students()

    elif choice == "3":
        app.search_student()

    elif choice == "4":
        app.delete_student()

    elif choice == "5":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
        