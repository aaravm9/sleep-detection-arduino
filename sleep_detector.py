import cv2
import serial
import time

# CHANGE COM PORT IF NEEDED
arduino = serial.Serial('COM3', 9600)
time.sleep(2)

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

cap = cv2.VideoCapture(0)
no_face_frames = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) > 0:
        arduino.write(b'A')   # Awake
        no_face_frames = 0
        status = "AWAKE"
    else:
        no_face_frames += 1
        if no_face_frames > 25:
            arduino.write(b'S')   # Sleeping
            status = "SLEEPING"
        else:
            status = "AWAKE"

    cv2.putText(frame, status, (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)

    cv2.imshow("Sleep Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
