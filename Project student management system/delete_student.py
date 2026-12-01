from data_store import students_dic, find_student,get_student_identity,DEFAULT_MESSAGE


# FUNCTION: Delete student
def delete_student():
    student_id = input("Enter Student ID to delete: ").strip()
    student = find_student(student_id)

    if student is None:
        print(DEFAULT_MESSAGE)
        return

    students_dic.remove(student)
    print("Student deleted successfully!")


# FUNCTION: Display all students
def display_students():
    if not students_dic:
        print("No student records available.")
        return

    print("\n========== STUDENT LIST ==========")

    for student in students_dic:
        identity = get_student_identity(student)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"Department: "
            f"{student.get('department', DEFAULT_MESSAGE)} | "
            f"Marks: {student.get('marks', DEFAULT_MESSAGE)}"
        )
