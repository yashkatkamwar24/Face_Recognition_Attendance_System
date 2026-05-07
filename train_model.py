import cv2
import os
import numpy as np

data_dir = "dataset"

faces = []
ids = []

for student_folder in os.listdir(data_dir):
    student_path = os.path.join(data_dir, student_folder)

    if not os.path.isdir(student_path):
        continue

    for image_name in os.listdir(student_path):
        image_path = os.path.join(student_path, image_name)

        img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue

        faces.append(np.array(img, "uint8"))
        ids.append(int(student_folder))

ids = np.array(ids)

clf = cv2.face.LBPHFaceRecognizer_create()
clf.train(faces, ids)
clf.write("face_trainer.yml")

print("Training completed successfully.")