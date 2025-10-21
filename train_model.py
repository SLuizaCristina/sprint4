import os
import cv2
import numpy as np

data_dir = "data"
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(cascade_path)

# criar listas
faces = []
labels = []
label_map = {}  # map string id -> int
cur_label = 0

for user_id in os.listdir(data_dir):
    user_path = os.path.join(data_dir, user_id)
    if not os.path.isdir(user_path):
        continue
    if user_id not in label_map:
        label_map[user_id] = cur_label
        cur_label += 1
    lbl = label_map[user_id]
    for img_name in os.listdir(user_path):
        img_path = os.path.join(user_path, img_name)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue


faces_np = faces
labels_np = np.array(labels)

# Criar reconhecedor LBPH
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces_np, labels_np)
recognizer.write("model.yml")

# salvar label_map
import json
with open("labels.json", "w") as f:
    json.dump(label_map, f)

print("Treinamento finalizado. Model: model.yml, labels.json")
