
from students import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

from utils import show_header, show_menu


def main():

    while True:

        show_header()
        show_menu()

        choice = input("Choose menu (1-6): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("\nThank you for using Student Management System!")
            break

        else:
            print("\nInvalid choice! Please select 1-6.")


if __name__ == "__main__":
    main()
