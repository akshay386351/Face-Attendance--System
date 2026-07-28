import os
import pickle
from deepface import DeepFace

DATASET_DIR = "dataset"
EMBEDDING_FILE = "embeddings/face_embeddings.pkl"

def train_faces():
    embeddings = {}

    for student in os.listdir(DATASET_DIR):

        student_path = os.path.join(DATASET_DIR, student)

        if not os.path.isdir(student_path):
            continue

        embeddings[student] = []

        for image in os.listdir(student_path):

            image_path = os.path.join(student_path, image)

            try:

                result = DeepFace.represent(
                    img_path=image_path,
                    model_name="Facenet512",
                    enforce_detection=False
                )

                embeddings[student].append(result[0]["embedding"])

                print(f"Processed {student}/{image}")

            except Exception as e:

                print(f"Skipped {image}: {e}")

    os.makedirs("embeddings", exist_ok=True)

    with open(EMBEDDING_FILE, "wb") as f:
        pickle.dump(embeddings, f)

    print("Training Completed!")

if __name__ == "__main__":
    train_faces()