from data_store import students_dic, find_student,get_student_identity,DEFAULT_MESSAGE


# FUNCTION: Add a new student
def add_student():
    print("\n--- Add New Student ---")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    if find_student(student_id) is not None:
        print("This Student ID already exists!")
        return

    name = input("Enter Name: ").strip()
    department = input("Enter Department: ").strip()

    try:
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks (0-100): "))

        if age <= 0 or not 0 <= marks <= 100:
            print("Invalid age or marks.")
        return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one student's information
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "department": department,
        "marks": marks,
    }

    # LIST: Add the dictionary to the list
    students_dic.append(student)

    print("Student added successfully!")
