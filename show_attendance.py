from database import get_connection


def show_attendance():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM attendance ORDER BY date DESC, time DESC")
    rows = cursor.fetchall()

    print("\n========== ATTENDANCE RECORD ==========\n")
    print(f"{'Std Roll No.':<15} {'Name':<25} {'Date':<12} {'Time':<10} {'Status':<10}")
    print("-" * 80)

    for row in rows:
        print(f"{row[1]:<15} {row[2]:<25} {str(row[3]):<12} {str(row[4]):<10} {row[5]:<10}")

    conn.close()

show_attendance()