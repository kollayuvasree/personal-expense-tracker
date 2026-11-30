import mysql.connector

def connect():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='YOUR_PASSWORD',
        database='expense_tracker'
    )
