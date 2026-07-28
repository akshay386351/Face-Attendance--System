import cv2
import pickle
import numpy as np
from deepface import DeepFace
from services.attendance_service import mark_attendance

EMBEDDING_FILE = "embeddings/face_embeddings.pkl"

# Load embeddings
with open(EMBEDDING_FILE, "rb") as f:
    known_embeddings = pickle.load(f)

print("Loading AI Model...")
DeepFace.build_model("Facenet512")
print("Model Loaded Successfully")


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def recognize_face():

    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not camera.isOpened():
        print("❌ Cannot open webcam")
        return

    print("✅ Webcam Opened Successfully")

    recognized = False
    frame_count = 0

    last_person = None
    same_count = 0

    while True:

        ret, frame = camera.read()

        if not ret:
            print("❌ Failed to capture frame")
            break

        frame_count += 1

        # Process every 10th frame
        if frame_count % 5 == 0:

            try:

                result = DeepFace.represent(
                    img_path=frame,
                    model_name="Facenet512",
                    detector_backend="opencv",
                    enforce_detection=False
                )

                embedding = result[0]["embedding"]

                best_match = None
                best_score = -1

                for student_name, vectors in known_embeddings.items():

                    for vector in vectors:

                        score = cosine_similarity(embedding, vector)

                        if score > best_score:
                            best_score = score
                            best_match = student_name

                if best_match is not None:

                    cv2.putText(
                        frame,
                        f"{best_match} ({best_score:.2f})",
                        (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        2
                    )
                    print(f"Best Match: {best_match}")
                    print(f"Similarity Score: {best_score:.4f}")
                    if best_score > 0.75:

                      if best_match == last_person:
                       same_count += 1
                      else:
                        last_person = best_match
                        same_count = 1

                      if same_count >= 3:

                        status = mark_attendance(best_match)

                        cv2.putText(
                            frame,
                            f"{best_match} - {status}",
                            (20,40),
                            cv2.FONT_HERSHEY_SIMPLEX,
                             1,
                            (0,255,0),
                              2
                             )

                        recognized = True

            except Exception as e:
                print("Recognition Error:", e)

        cv2.imshow("AI Face Attendance", frame)

        if recognized:
            cv2.waitKey(2500)
            break

        key = cv2.waitKey(1) & 0xFF

        if key == 27:
            break

    camera.release()
    cv2.destroyAllWindows()