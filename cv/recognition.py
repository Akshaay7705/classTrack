# recognition.py

import face_recognition
import os
import numpy as np

class FaceRecognizer:
    def __init__(self, known_dir="known_faces"):
        """
        known_dir structure:
          known_faces/
            student1.jpg
            student2.png
        """
        self.known_names = []
        self.known_encodings = []

        if not os.path.isdir(known_dir):
            print(f"[FaceRecognizer] Directory {known_dir} not found, skipping load.")
            return

        for file in os.listdir(known_dir):
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                path = os.path.join(known_dir, file)
                img = face_recognition.load_image_file(path)
                encs = face_recognition.face_encodings(img)
                if encs:
                    self.known_encodings.append(encs[0])
                    self.known_names.append(os.path.splitext(file)[0])

        print(f"[FaceRecognizer] Loaded {len(self.known_names)} known faces")

    def identify(self, frame_bgr, box):
        """
        frame_bgr: full frame
        box: [x1, y1, x2, y2]
        returns: name or "Unknown"
        """
        if not self.known_encodings:
            return "Unknown"

        x1, y1, x2, y2 = map(int, box)
        face_crop = frame_bgr[y1:y2, x1:x2]
        if face_crop.size == 0:
            return "Unknown"

        rgb = face_crop[:, :, ::-1]
        encs = face_recognition.face_encodings(rgb)
        if not encs:
            return "Unknown"

        enc = encs[0]
        matches = face_recognition.compare_faces(self.known_encodings, enc)
        face_distances = face_recognition.face_distance(self.known_encodings, enc)
        best_idx = np.argmin(face_distances)

        if matches[best_idx]:
            return self.known_names[best_idx]
        return "Unknown"
