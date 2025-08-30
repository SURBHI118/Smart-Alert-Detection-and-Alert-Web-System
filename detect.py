import cv2
import winsound  # For beep sound (Windows only)
import smtplib
from email.mime.text import MIMEText
import os

# Email credentials
sender_email = "surbhigoswami13062007@gmail.com"
sender_password = "gvya qnpd xshr nwbt"
receiver_email = "goswamisurbhi242@gmail.com"

# Load pre-trained face detection model
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

running = False  # Global flag to control start/stop detection

def send_email_alert():
    msg = MIMEText("Alert! A person has been detected in the camera feed.")
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = "Human Intrusion Alert"

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        print("Email alert sent.")
    except Exception as e:
        print("Failed to send email:", e)

def detect_faces(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    if len(faces) > 0:
        print("Face(s) detected!")
    return faces

def start_detection():
    global running
    running = True

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not os.path.exists('static'):
        os.makedirs('static')

    out = cv2.VideoWriter('output_video.avi', cv2.VideoWriter_fourcc(*'XVID'), 20.0, (640, 480))
    email_sent = False

    while running:
        ret, frame = cap.read()
        if not ret:
            break

        faces = detect_faces(frame)
        if len(faces) > 0:
            winsound.Beep(1000, 600)

            if not email_sent:
                send_email_alert()
                email_sent = True

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        else:
            email_sent = False

        cv2.imwrite('static/current_frame.jpg', frame)
        out.write(frame)
        cv2.imshow('Video Feed', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()

def stop_detection():
    global running
    running = False