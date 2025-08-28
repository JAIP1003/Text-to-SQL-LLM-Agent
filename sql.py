import sqlite3

## Connect to sqlite3
connection = sqlite3.connect("student.db")

## Create a cursor object to create table, insert data, retreive data

cursor = connection.cursor()

## Create Table
table_info="""
    Create table STUDENT( NAME VARCHAR(25), CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT);

"""

cursor.execute(table_info)

## Insert some records
cursor.execute(''' Insert into STUDENT values("Jai", "2", "Data Science",60)''')
cursor.execute(''' Insert into STUDENT values("Ram", "2", "Data Science",70)''')
cursor.execute(''' Insert into STUDENT values("Om", "2", "DevOps",80)''')
cursor.execute(''' Insert into STUDENT values("Pawan", "2", "DevOps",50)''')
cursor.execute(''' Insert into STUDENT values("Subu", "2", "Database",80)''')

## Display all records

data = cursor.execute('''Select * from STUDENT''')

for row in data:
    print("Table data: ",row)

## Close connection

connection.commit()
connection.close()