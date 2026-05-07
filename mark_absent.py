from datetime import datetime
from database import get_connection

def save_result(message):
    with open("absent_result.txt", "w", encoding="utf-8") as f:
        f.write(message)

conn = get_connection()
cursor = conn.cursor()

today = datetime.now().date()

# Get all students
cursor.execute("SELECT student_id, name FROM students")
students = cursor.fetchall()

absent_students = []

for student in students:
    student_id = student[0]
    name = student[1]

    # Check if attendance already marked today
    cursor.execute(
        "SELECT * FROM attendance WHERE student_id = %s AND date = %s",
        (student_id, today)
    )
    record = cursor.fetchone()

    # If no attendance today, mark absent
    if not record:
        cursor.execute(
            "INSERT INTO attendance (student_id, name, date, time, status) VALUES (%s, %s, %s, %s, %s)",
            (student_id, name, today, "00:00:00", "Absent")
        )
        absent_students.append(name)

conn.commit()

if absent_students:
    result_message = "Absent students marked successfully.\n\n"
    result_message += f"Total absent students: {len(absent_students)}\n\n"
    result_message += "Absent Students:\n" + "\n".join(absent_students)
else:
    result_message = "No absent students found.\nAll students are already marked."

save_result(result_message)
print(result_message)

cursor.close()
conn.close()