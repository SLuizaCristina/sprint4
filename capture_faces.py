import cv2
import os

cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(cascade_path)

user_id = input("Digite user_id (ex: user_1): ").strip()
out_dir = os.path.join("data", user_id)
os.makedirs(out_dir, exist_ok=True)

cap = cv2.VideoCapture(0)
count = 0
print("Pressione 'c' para capturar, 'q' para sair.")


while True:
    ret, frame = cap.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.2, 5)
    for (x,y,w,h) in faces:
        cv2.rectangle(frame, (x,y),(x+w,y+h),(255,0,0),2)
    cv2.imshow("Capture Faces", frame)
    k = cv2.waitKey(1) & 0xFF
    if k == ord('c'):
        if len(faces) == 0:
            print("Nenhuma face detectada. Ajuste posição.")
            continue
      
        (x,y,w,h) = faces[0]
        face_img = gray[y:y+h, x:x+w]
        path = os.path.join(out_dir, f"{user_id}_{count}.jpg")
        cv2.imwrite(path, face_img)
        print("Salvo", path)
        count += 1
    elif k == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
