import cv2
import os
import time


def capture_faces(student_name):
    dataset_path = os.path.join("dataset", student_name)

    os.makedirs(dataset_path, exist_ok=True)

    camera = cv2.VideoCapture(0)

    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    count = 0

    print("Starting face capture...")

    while True:

        ret, frame = camera.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:

            count += 1

            face = frame[y:y+h, x:x+w]

            filename = os.path.join(dataset_path, f"{count}.jpg")

            cv2.imwrite(filename, face)

            cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

            cv2.putText(
                frame,
                f"Captured: {count}/20",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

            time.sleep(0.2)

            if count >= 20:
                break

        cv2.imshow("Face Capture", frame)

        if cv2.waitKey(1) == 27:
            break

        if count >= 20:
            break

    camera.release()
    cv2.destroyAllWindows()

    print("Capture Completed")