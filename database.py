import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="faceuser",
        password="face123",
        database="face_attendance",
        auth_plugin="mysql_native_password",
        connection_timeout=5
    )
    return connection