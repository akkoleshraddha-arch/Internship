import mysql.connector

connection = mysql.connector.connect(
    host = "127.0.0.1",
    port = 3306,
    user = "root",
    password = "abcd",
    database = "mydb"
)

v_roll_no = int(input("Enter the roll no to delete the student :"))

query = f"DELETE FROM student WHERE roll_no = {v_roll_no}"

c1 = connection.cursor()

c1.execute(query)

connection.commit()

print("Data deleted.")

c1.close()

connection.close()
