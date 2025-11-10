import psycopg2

# My Python app connects to PostgreSQL using psycopg2 and this get_connection() function

def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="library_db",   
        user="postgres",     
        password="student"
    )
    return conn

# bellow you'll see that I implemented four functions: getAllStudents, addStudent, updateStudentEmail, and deleteStudent, each running the corresponding SQL query.
# Retrieve and display all students from the 'students' table.
def getAllStudents():
    conn = get_connection()
    cur = conn.cursor()
    # Select all relevant columns ordered by student_id.
    cur.execute("SELECT student_id, first_name, last_name, email, enrollment_date FROM students ORDER BY student_id;")
    rows = cur.fetchall()

    print("\n--- All Students ---")
    if not rows:
        print("No students found.")
    else:
        # Loop through each row and print in a readable format.
        for row in rows:
            student_id, first_name, last_name, email, enrollment_date = row
            print(f"ID: {student_id}, Name: {first_name} {last_name}, Email: {email}, Enrolled: {enrollment_date}")
    print("--------------------\n")

    cur.close()
    conn.close()

# Insert a new student record into the 'students' table.

def addStudent(first_name, last_name, email, enrollment_date):
    conn = get_connection()
    cur = conn.cursor()

    insert_query = """
        INSERT INTO students (first_name, last_name, email, enrollment_date)
        VALUES (%s, %s, %s, %s);
    """
    cur.execute(insert_query, (first_name, last_name, email, enrollment_date))
    conn.commit() # Save the change in the database.

    print("New student added successfully.\n")

    cur.close()
    conn.close()

# Update the email address for a specific student.

def updateStudentEmail(student_id, new_email):
    conn = get_connection()
    cur = conn.cursor()

    update_query = """
        UPDATE students
        SET email = %s
        WHERE student_id = %s;
    """
    cur.execute(update_query, (new_email, student_id))
    conn.commit()

    # cur.rowcount tells us how many rows were affected.
    if cur.rowcount == 0:
        print("No student found with that ID.\n")
    else:
        print("Student email updated successfully.\n")

    cur.close()
    conn.close()

# Delete a student record by student_id.


def deleteStudent(student_id):
    conn = get_connection()
    cur = conn.cursor()

    delete_query = """
        DELETE FROM students
        WHERE student_id = %s;
    """
    cur.execute(delete_query, (student_id,))
    conn.commit()

    if cur.rowcount == 0:
        print("No student found with that ID.\n")
    else:
        print("Student deleted successfully.\n")

    cur.close()
    conn.close()
# The main() function provides a simple text menu to call these functions.
def main():
    while True:
        print("Student Database Application")
        print("1. View all students")
        print("2. Add a new student")
        print("3. Update a student's email")
        print("4. Delete a student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            getAllStudents()

        elif choice == "2":
             # CREATE: collect input for a new student and insert it
            first_name = input("Enter first name: ")
            last_name = input("Enter last name: ")
            email = input("Enter email: ")
            enrollment_date = input("Enter enrollment date (YYYY-MM-DD): ")
            addStudent(first_name, last_name, email, enrollment_date)

        elif choice == "3":
            # UPDATE: change email for a specific student
            student_id = input("Enter student ID to update: ")
            new_email = input("Enter new email: ")
            updateStudentEmail(student_id, new_email)

        elif choice == "4":
            # DELETE: remove a student by ID
            student_id = input("Enter student ID to delete: ")
            deleteStudent(student_id)

        elif choice == "5":
             # Exit the loop and end the program
            print("Exiting application.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.\n")

if __name__ == "__main__":
    main()
