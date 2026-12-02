
from grading import calculate_grade, calculate_average

students = []


# CREATE: Menambahkan mahasiswa
def add_student():
    print("\n===== ADD STUDENT =====")

    student_id = input("Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Student Name: ")
    major = input("Major: ")

    try:
        scores = [
            float(input("Math Score: ")),
            float(input("Science Score: ")),
            float(input("English Score: "))
        ]

        if any(score < 0 or score > 100 for score in scores):
            print("Score must be between 0 and 100!")
            return

    except ValueError:
        print("Invalid score! Please enter a number.")
        return

    average = calculate_average(scores)
    grade = calculate_grade(average)

    student = {
        "id": student_id,
        "name": name,
        "major": major,
        "scores": scores,
        "average": average,
        "grade": grade
    }

    students.append(student)

    print("Student added successfully!")


# READ: Menampilkan semua mahasiswa
def view_students():
    print("\n===== STUDENT LIST =====")

    if not students:
        print("No student data available.")
        return

    for student in students:
        print("-------------------------")
        print(f"ID      : {student['id']}")
        print(f"Name    : {student['name']}")
        print(f"Major   : {student['major']}")
        print(f"Average : {student['average']:.2f}")
        print(f"Grade   : {student['grade']}")


# SEARCH: Mencari mahasiswa
def search_student():
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student Found!")
            print(f"Name: {student['name']}")
            print(f"Major: {student['major']}")
            print(f"Grade: {student['grade']}")
            return

    print("Student not found!")


# UPDATE: Mengubah data mahasiswa
def update_student():
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:

            student["name"] = input("New Name: ")
            student["major"] = input("New Major: ")

            print("Student updated successfully!")
            return

    print("Student not found!")


# DELETE: Menghapus mahasiswa
def delete_student():
    student_id = input("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")
