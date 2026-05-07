import cv2
import os
from datetime import datetime
from database import get_connection

def save_result(message):
    with open("attendance_result.txt", "w", encoding="utf-8") as f:
        f.write(message)

# Load face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("face_trainer.yml")

# Load Haar cascade
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Connect to database
conn = get_connection()
cursor = conn.cursor()

# Open webcam
cap = cv2.VideoCapture(0)

# To avoid repeated messages
attendance_done = False

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to open webcam.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face_id, confidence = recognizer.predict(gray[y:y+h, x:x+w])

        # Better confidence check
        if confidence < 65:
            cursor.execute("SELECT name FROM students WHERE student_id = %s", (face_id,))
            result = cursor.fetchone()

            if result:
                name = result[0]
                today = datetime.now().date()
                current_time = datetime.now().strftime("%H:%M:%S")

                # Check if attendance already marked today
                cursor.execute(
                    "SELECT * FROM attendance WHERE student_id = %s AND date = %s",
                    (face_id, today)
                )
                already_marked = cursor.fetchone()

                if not already_marked:
                    cursor.execute(
                        "INSERT INTO attendance (student_id, name, date, time, status) VALUES (%s, %s, %s, %s, %s)",
                        (face_id, name, today, current_time, "Present")
                    )
                    conn.commit()
                    save_result(f"Attendance marked for {name}")
                    print(f"Attendance marked for {name}")
                else:
                    save_result(f"Attendance already marked today for {name}")
                    print(f"Attendance already marked today for {name}")

                attendance_done = True

                # Show name on webcam
                cv2.putText(frame, f"{name} ({round(confidence, 1)})", (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
            else:
                cv2.putText(frame, "Unknown", (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        else:
            cv2.putText(frame, "Unknown", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

        # Draw rectangle
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

    cv2.imshow("Mark Attendance", frame)

    # Auto-close after successful attendance
    if attendance_done:
        cv2.waitKey(2000)  # wait 2 seconds
        break

    # Press Q to quit manually
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
cursor.close()
conn.close()