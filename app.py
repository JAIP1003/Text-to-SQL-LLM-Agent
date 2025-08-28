from dotenv import load_dotenv
load_dotenv() # load all the invironment variables

import streamlit as st
import os
import sqlite3

import google.generativeai as genai

# Configure our model Api Key
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# Function to load Gemini llm model and provide sql query as response
def get_gemini_response(question , response):
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content([prompt[0],question])
    return response.text


# Function to retreive query from sql database
def read_sql_database(query, db):
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(query)
    rows = cur.fetchall()
    conn.commit()
    conn.close()

    for row in rows:
        print("data retreive: ", row)
    return rows

## Define your prompts
prompt=["""

    You are an expert in converting English question to sql query!
    The SQL database has the table name STUDENT and the following columns - NAME, CLASS, SECTION
    \n\n for exmaple \n example 1 - How many entries of records are present?,
    SQL command will be somethings like this SELECT * from STUDENT;
    \n example 2 - tell me all students studing in data science class?,
    the SQL commnad will be something like this SELECT * FROM STUDENT WHERE CLASS = "data science";
    also sql code should not have ``` in beginning or end and sql word in the output.
    Remove backtick or any extra text from the query. Return only SQL code.
    You must query code like sql SELECT COUNT(*) FROM STUDENT; without ```
"""]


## Streamlit App

st.set_page_config(page_title="I can retrieve any SQL query")
st.header("Gemini App to Retrieve SQL Data")

question = st.text_input("Input: ",key="input")

submit = st.button("Ask the Question")

# If the submit clicked
if submit:
    response = get_gemini_response(question, prompt)
    print("sql response: ",response)
    data = read_sql_database(response,"student.db")
    st.subheader("The Response is ")
    for row in data:
        st.header(row)

