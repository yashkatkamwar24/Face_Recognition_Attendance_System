import cv2
import os
import sys
from database import get_connection
from tkinter import messagebox

face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

def face_cropped(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_classifier.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = img[y:y+h, x:x+w]
        return face
    return None

def get_student_name(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM students WHERE student_id = %s", (student_id,))
    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0]
    return None


if len(sys.argv) > 1:
    student_id = sys.argv[1]
else:
    student_id = input("Enter Student ID: ")

student_name = get_student_name(student_id)

if not student_name:
    print("Student ID not found in database.")
    exit()

path = f"dataset/{student_id}"
os.makedirs(path, exist_ok=True)

cap = cv2.VideoCapture(0)
img_id = 0

print(f"Capturing face images for {student_name}...")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cropped_face = face_cropped(frame)
    if cropped_face is not None:
        img_id += 1
        face = cv2.resize(cropped_face, (200, 200))
        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

        file_name_path = f"{path}/{img_id}.jpg"
        cv2.imwrite(file_name_path, face)
        
        cv2.putText(frame, f"Capturing: {img_id}/50", (10,30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        
        frame = cv2.resize(frame, (350, 300))

        cv2.putText(face, f"Image {img_id}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imshow("Capturing Faces", frame)

    if cv2.waitKey(1) == 13 or img_id == 50:
        break

cap.release()
cv2.destroyAllWindows()

print(f"Face images saved for {student_name} (ID: {student_id})")
messagebox.showinfo("Success", f"Face registration completed for {student_name}")
