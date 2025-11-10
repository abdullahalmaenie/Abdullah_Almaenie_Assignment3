# Abdullah_Almaenie_Assignment3
COMP 3005 - PostgreSQL CRUD Application


## Database Schema
**Table name:** `students`

| Field | Type | Constraints |
|-------|------|-------------|
| `student_id` | Integer | Primary Key, Auto-increment |
| `first_name` | Text | Not Null |
| `last_name` | Text | Not Null |
| `email` | Text | Not Null, Unique |
| `enrollment_date` | Date | — |


---

## Application Functions

1. **`getAllStudents()`**  
   Retrieves and displays all student records from the `students` table.

2. **`addStudent(first_name, last_name, email, enrollment_date)`**  
   Inserts a new student record.

3. **`updateStudentEmail(student_id, new_email)`**  
   Updates the email address of an existing student.

4. **`deleteStudent(student_id)`**  
   Deletes the student with the specified `student_id`.

---

## Setup Instructions

### 1. Database Setup (pgAdmin)
1. Open **pgAdmin 4**.  
2. Connect to your PostgreSQL server and create a database named **`library_db`**.
3. Open the **Query Tool** and run the following:

   ```sql
   CREATE TABLE students (
       student_id SERIAL PRIMARY KEY,
       first_name TEXT NOT NULL,
       last_name  TEXT NOT NULL,
       email      TEXT NOT NULL UNIQUE,
       enrollment_date DATE
   );

   INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES
   ('John', 'Doe', 'john.doe@example.com', '2023-09-01'),
   ('Jane', 'Smith', 'jane.smith@example.com', '2023-09-01'),
   ('Jim',  'Beam',  'jim.beam@example.com',  '2023-09-02');
   ```

4. Verify the data using:
   ```sql
   SELECT * FROM students;
   ```

---

### 2. Application Setup (VS Code)
**Requirements:**
- Python 3.10 or later
- PostgreSQL running locally
- Python library: `psycopg2-binary`

Install psycopg2:
```bash
pip install psycopg2-binary
```

---

### 3. Configuration
In `app.py`, ensure your connection settings match your PostgreSQL setup:

```python
def get_connection():
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        database="library_db",     # same as in pgAdmin
        user="postgres",           # your PostgreSQL username
        password="student"         # your PostgreSQL password, my password is set to that so i just set it to that
    )
    return conn
```

---

### 4. Run the Application
In VS Code terminal:
```bash
python app.py
```

You will see:

```
Student Database Application
1. View all students
2. Add a new student
3. Update a student's email
4. Delete a student
5. Exit
```



## Video Demonstration Instructions

https://youtu.be/nrV0N7m17bI


---

## GitHub Repository

```
/Assignment3
│
├── app.py
├── init_db.sql
└── README.md
```