print("START")

try:
    print("Trying to import database...")
    from database import get_connection
    print("Import successful")

    print("Trying to connect...")
    conn = get_connection()
    print("Database connected successfully")

    conn.close()
    print("Connection closed")

except Exception as e:
    print("ERROR:", e)

print("END")
input("Press Enter to close...")