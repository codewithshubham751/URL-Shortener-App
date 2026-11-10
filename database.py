import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="shubh@123",
        database="url_shortener"
    )
    return connection



connection = get_connection()
connection.close()
