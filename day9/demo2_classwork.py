import mysql.connector


connection = mysql.connector.connect(
    host = "localhost",
    port = 3306,
    user = "root",
    password = "abcd",
    database = "mydb"
)

v_roll_no = int(input("Enter the roll_no to update the row :"))
v_email = input("Enter the new email :")

q1 = f"update student set email = '{v_email}' where roll_no = {v_roll_no};"

c1 = connection.cursor()

c1.execute(q1)

connection.commit()

print("Data updated.")

c1.close()

connection.close()

