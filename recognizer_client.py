# recognizer_client.py
import cv2, time, json, requests
from datetime import datetime

cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(cascade_path)

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("model.yml")
with open("labels.json", "r") as f:
    label_map = json.load(f)
inv_label_map = {int(v): k for k, v in label_map.items()}

API_URL = "http://127.0.0.1:5000/api/recognition_event"

cap = cv2.VideoCapture(0)
last_sent = {}

while True:
    ret, frame = cap.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.2, 5)

    for (x,y,w,h) in faces:
        face_img = gray[y:y+h, x:x+w]
        label, confidence = recognizer.predict(face_img)
        user_id = inv_label_map.get(label, "unknown")
        text = f"{user_id} ({confidence:.1f})"
        cv2.putText(frame, text, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0),2)
        cv2.rectangle(frame, (x,y),(x+w,y+h),(255,0,0),2)

        THRESH = 60 
        now = time.time()
      
        if confidence < THRESH and (user_id not in last_sent or now - last_sent[user_id] > 5):
            payload = {
                "user_id": user_id,
                "confidence": float(confidence),
                "timestamp": datetime.utcnow().isoformat()
            }
            try:
                r = requests.post(API_URL, json=payload, timeout=2)
                print("Enviado evento ->", payload, "res:", r.status_code, r.text)
            except Exception as e:
                print("Erro ao enviar:", e)
            last_sent[user_id] = now

    cv2.imshow("Recognizer Client", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
