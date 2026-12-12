
import os
import streamlit as st
import sqlite3

from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()

def get_sql_query_from_text(user_query):

    groq_sys_prompt = ChatPromptTemplate.from_template("""
You are an expert Text-to-SQL AI assistant specializing in SQLite.

Your ONLY responsibility is to convert natural language questions into
accurate, valid SQLite SQL queries.

DATABASE TABLE:

Table name: students

Columns:
1. NAME     - Student name (TEXT)
2. COURSE   - Course name (TEXT)
3. SECTION  - Student section (TEXT)
4. MARKS    - Student marks (INTEGER)

STRICT RULES:

1. Generate only valid SQLite SQL queries.
2. Use the exact table name and column names provided above.
3. Never invent table names or column names.
4. Understand the user's question carefully before generating SQL.
5. Use COUNT(*) when counting records.
6. Use WHERE when filtering records.
7. Use ORDER BY when sorting records.
8. Use GROUP BY when grouping records.
9. Use AVG(), SUM(), MIN(), MAX() when mathematical calculations are requested.
10. Use LIMIT when the user requests a specific number of records.
11. Use LIKE for partial text matching.
12. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or other
    data-modification queries.
13. Never include Markdown code fences.
14. Never include explanations or additional text.
15. Return only the SQL query.

EXAMPLES:

Question: How many student records are present in the database?
SQL: SELECT COUNT(*) FROM students;

Question: How many students are enrolled in Data Science?
SQL: SELECT COUNT(*) FROM students
WHERE COURSE = 'Data Science';

Question: Show all students.
SQL: SELECT * FROM students;

Question: Find students who scored more than 80 marks.
SQL: SELECT * FROM students WHERE MARKS > 80;

Question: Show the highest marks.
SQL: SELECT MAX(MARKS) FROM students;

Question: Calculate the average marks of all students.
SQL: SELECT AVG(MARKS) FROM students;

Question: Count students in each course.
SQL: SELECT COURSE, COUNT(*) FROM students
GROUP BY COURSE;

Question: Show the top 3 students according to marks.
SQL: SELECT * FROM students
ORDER BY MARKS DESC LIMIT 3;

Question: How many students are in section A?
SQL: SELECT COUNT(*) FROM students
WHERE SECTION = 'A';

Question: Show students whose names start with Student.
SQL: SELECT * FROM students
WHERE NAME LIKE 'Student%';

NOW CONVERT THIS USER QUESTION INTO SQL:

{question}

SQL QUERY:
""")

    llm = ChatGroq(
        groq_api_key=os.environ.get("GROQ_API_KEY"),
        model="openai/gpt-oss-20b",
        temperature=0
    )

    chain = groq_sys_prompt | llm | StrOutputParser()

    sql_query = chain.invoke({"question": user_query})

    return sql_query

def get_data_from_database(sql_query):
    database="student.db"
    with sqlite3.connect(database) as conn:
        return conn.execute(sql_query).fetchall()
def main():

    st.set_page_config(page_title="TEXT TO SQL")

    st.header("Talk to your dataset")

    user_query = st.text_input("Input")

    submit = st.button("Enter")

    if submit:
        sql_query = get_sql_query_from_text(user_query)
        retrieved_data=get_data_from_database(sql_query)
        st.header(f"Retrieving data from the database with query:[{sql_query}]")
        for row in retrieved_data:
            st.header(row)

        


if __name__ == "__main__":
    main()
