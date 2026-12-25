import mysql.connector
connection = mysql.connector.connect(
    host = "127.0.0.1",
    port = 3306,
    user = "root",
    password = "abcd",
    database = "mydb"
)
roll_no = int(input("Enter the roll no :"))
name = input("Enter the name :")
email = input("Enter the email :")
course = input("Enter the course :")

query = f"INSERT INTO student VALUES({roll_no},'{name}','{email}','{course}');"
c1 = connection.cursor()

c1.execute(query)
connection.commit()

print(f"Data written")
c1.close()


connection.close()

