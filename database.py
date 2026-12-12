
import sqlite3

connection = sqlite3.connect("student.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    NAME TEXT,
    COURSE TEXT,
    SECTION TEXT,
    MARKS INTEGER
)
""")

cursor.execute("""
INSERT INTO students VALUES
('Student1', 'Data Science', 'A', 95),
('Student2', 'Data Science', 'B', 90),
('Student3', 'Data Science', 'A', 88),
('Student4', 'DEVOPS', 'A', 50),
('Student5', 'DEVOPS', 'A', 35)
""")

connection.commit()

cursor.execute("SELECT * FROM students")

for row in cursor.fetchall():
    print(row)

connection.close()

