from src.models.student import Student
from src.services.student_service import StudentService

def prompt(msg: str) -> str:
    return input(msg).strip()

def menu() -> None:
    svc = StudentService()
    while True:
        print("\n===== Student Information System =====")
        print("1. Add new student")
        print("2. View all students")
        print("3. Update a student")
        print("4. Delete a student")
        print("5. Find by ID")
        print("0. Exit")
        choice = prompt("Select an option: ")

        if choice == "1":
            sid = prompt("ID: ")
            first = prompt("First name: ")
            last = prompt("Last name: ")
            age = int(prompt("Age: "))
            email = prompt("Email: ")
            try:
                svc.add_student(Student(id=sid, first_name=first, last_name=last, age=age, email=email))
                print("Student added.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            students = svc.list_students()
            if not students:
                print("No students yet.")
            else:
                for s in students:
                    print(f"{s.id} | {s.first_name} {s.last_name} | age {s.age} | {s.email}")

        elif choice == "3":
            sid = prompt("Enter ID to update: ")
            print("Leave a field empty to skip updating it.")
            first = prompt("New first name: ")
            last = prompt("New last name: ")
            age_str = prompt("New age: ")
            email = prompt("New email: ")
            fields = {}
            if first: fields["first_name"] = first
            if last: fields["last_name"] = last
            if age_str: fields["age"] = int(age_str)
            if email: fields["email"] = email
            if svc.update_student(sid, **fields):
                print("Student updated.")
            else:
                print("Student not found or nothing to update.")

        elif choice == "4":
            sid = prompt("Enter ID to delete: ")
            if svc.delete_student(sid):
                print("Student deleted.")
            else:
                print("Student not found.")

        elif choice == "5":
            sid = prompt("Enter ID to find: ")
            s = svc.get_student(sid)
            if s:
                print(f"Found: {s.id} | {s.first_name} {s.last_name} | age {s.age} | {s.email}")
            else:
                print("Student not found.")

        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    menu()
