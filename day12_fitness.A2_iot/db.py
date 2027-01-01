
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        database="fitness_tracker",
        user="root",
        password="abcd"
    )


# SELECT QUERY
def execute_select_query(query, values=None):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(query, values or ())
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# INSERT, UPDATE, DELETE QUERY
def execute_query(query, values=None):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(query, values or ())
        connection.commit()
        return cursor.rowcount

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
