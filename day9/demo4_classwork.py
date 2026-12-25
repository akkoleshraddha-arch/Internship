import mysql.connector

connection = mysql.connector.connect(
    host = "127.0.0.1",
    port = 3306,
    user = "root",
    password = "abcd",
    database = "mydb"
)
query = f"SELECT * FROM student"

c1 = connection.cursor()

c1.execute(query)

student = c1.fetchall()

print("Student Data :")

for roll_no,name,email,course in student:
    print(f"rollno = {roll_no}, name = {name}, email = {email},course = {course}")
    
c1.close()

connection.close()