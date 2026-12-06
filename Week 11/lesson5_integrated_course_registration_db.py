import sqlite3

def get_courses(my_db_connection):
    my_cursor = my_db_connection.cursor()
    my_cursor.execute("""
        SELECT course_id, course_number, course_name, credits, semester
        FROM courses
        ORDER BY course_id
    """)
    my_courses = my_cursor.fetchall()
    my_cursor.close()
    return my_courses

def add_course(my_db_connection, my_db_course_number, my_db_course_name, my_db_credits, my_db_semester):
    my_cursor = my_db_connection.cursor()
    my_cursor.execute("""
        INSERT INTO courses (course_number, course_name, credits, semester)
        VALUES (?, ?, ?, ?)
    """, (my_db_course_number, my_db_course_name, my_db_credits, my_db_semester))
    inserted_count = my_cursor.rowcount
    my_db_connection.commit()
    my_cursor.close()
    return inserted_count

def find_course(my_db_connection, my_db_course_id):
    my_cursor = my_db_connection.cursor()
    my_cursor.execute("""
        SELECT course_id, course_number, course_name, credits, semester
        FROM courses
        WHERE course_id = ?
    """, (my_db_course_id,))
    my_course = my_cursor.fetchone()
    my_cursor.close()
    return my_course

def update_course(my_db_connection, my_db_course_id, my_db_new_course_number, my_db_new_course_name, my_db_new_credits, my_db_new_semester):
    my_cursor = my_db_connection.cursor()
    my_cursor.execute("""
        UPDATE courses
        SET course_number = ?, course_name = ?, credits = ?, semester = ?
        WHERE course_id = ?
    """, (my_db_new_course_number, my_db_new_course_name, my_db_new_credits, my_db_new_semester, my_db_course_id))
    updated_count = my_cursor.rowcount
    my_db_connection.commit()
    my_cursor.close()
    return updated_count

def delete_course(my_db_connection, my_db_course_id):
    my_cursor = my_db_connection.cursor()
    my_cursor.execute("""
        DELETE FROM courses
        WHERE course_id = ?
    """, (my_db_course_id,))
    deleted_count = my_cursor.rowcount
    my_db_connection.commit()
    my_cursor.close()
    return deleted_count

def display_menu():
    print("THE COURSE REGISTRATION PROGRAM\n")
    print("COMMAND MENU")
    print("list   - List all courses")
    print("add    - Add a course")
    print("find   - Find a course")
    print("update - Update a course")
    print("delete - Delete a course")
    print("exit   - Exit the program")

def display_a_course(my_course):
    course_id, course_number, course_name, credits, semester = my_course
    print(f"{course_id}. {course_number} - {course_name} | Credits: {credits} | {semester}")

def list_courses(my_connection):
    courses = get_courses(my_connection)
    if not courses:
        print("No courses found.")
    else:
        for course in courses:
            display_a_course(course)

def add_course_ui(my_connection):
    course_number = input("Course number: ")
    course_name = input("Course name: ")
    credits = int(input("Credits: "))
    semester = input("Semester: ")
    added_count = add_course(my_connection, course_number, course_name, credits, semester)
    print(f"{added_count} course(s) added.")

def find_course_ui(my_connection):
    course_id = int(input("Course ID: "))
    course = find_course(my_connection, course_id)
    if course is None:
        print("Course not found.")
    else:
        display_a_course(course)

def update_course_ui(my_connection):
    course_id = int(input("Course ID: "))
    course = find_course(my_connection, course_id)
    if course is None:
        print("Course not found.")
        return

    display_a_course(course)
    new_course_number = input("New course number: ")
    new_course_name = input("New course name: ")
    new_credits = int(input("New credits: "))
    new_semester = input("New semester: ")
    updated_count = update_course(my_connection, course_id, new_course_number, new_course_name, new_credits, new_semester)
    print(f"{updated_count} course(s) updated.")

def delete_course_ui(my_connection):
    course_id = int(input("Course ID: "))
    course = find_course(my_connection, course_id)
    if course is None:
        print("Course not found.")
        return

    display_a_course(course)
    confirmation = input("Delete this course? (y/n): ").strip().lower()
    if confirmation == "y":
        deleted_count = delete_course(my_connection, course_id)
        print(f"{deleted_count} course(s) deleted.")
    else:
        print("Deletion canceled.")

def main():
    db_connection = sqlite3.connect("course_registration.db")
    display_menu()
    try:
        while True:
            command = input("\nCommand: ").strip().lower()
            if command == "exit":
                break
            if command == "list":
                list_courses(db_connection)
            elif command == "add":
                add_course_ui(db_connection)
            elif command == "find":
                find_course_ui(db_connection)
            elif command == "update":
                update_course_ui(db_connection)
            elif command == "delete":
                delete_course_ui(db_connection)
            else:
                print("Not a valid command. Please try again.\n")
    finally:
        db_connection.close()

    print("Bye!")


if __name__ == "__main__":
    main()
