# # recognition.py
# import face_recognition
# import os
# import numpy as np


# class FaceRecognizer:
#     def __init__(self, known_dir="known_faces"):
#         self.known_encodings = []
#         self.known_names = []
#         self.load_known_faces(known_dir)

#     def load_known_faces(self, known_dir):
#         print(f"📁 Loading known faces from: {known_dir}")

#         for filename in os.listdir(known_dir):
#             if not filename.lower().endswith((".jpg", ".png", ".jpeg")):
#                 continue

#             path = os.path.join(known_dir, filename)
#             name = os.path.splitext(filename)[0]  # filename = "John Doe.jpg"

#             img = face_recognition.load_image_file(path)
#             encodings = face_recognition.face_encodings(img)

#             if encodings:
#                 self.known_encodings.append(encodings[0])
#                 self.known_names.append(name)
#                 print(f"✔ Loaded face: {name}")
#             else:
#                 print(f"⚠️ WARNING: No face found in image {filename}")

#     def recognize(self, frame_rgb):
#         """
#         Returns: list of { name, (top,right,bottom,left) }
#         """
#         face_locations = face_recognition.face_locations(frame_rgb)
#         face_encodings = face_recognition.face_encodings(frame_rgb, face_locations)

#         results = []

#         for (top, right, bottom, left), enc in zip(face_locations, face_encodings):
#             matches = face_recognition.compare_faces(self.known_encodings, enc)
#             face_dist = face_recognition.face_distance(self.known_encodings, enc)

#             name = "Unknown"

#             if len(face_dist) > 0:
#                 idx = np.argmin(face_dist)
#                 if matches[idx]:
#                     name = self.known_names[idx]

#             results.append({
#                 "name": name,
#                 "box": (top, right, bottom, left)
#             })

#         return results


# # recognition.py
# import face_recognition
# import os
# import numpy as np
# import cv2


# class FaceRecognizer:
#     def __init__(self, known_dir="known_faces"):
#         self.known_encodings = []
#         self.known_names = []
#         self.load_known_faces(known_dir)

#     def load_known_faces(self, known_dir):
#         print(f"[FaceRecognizer] Loading known faces from {known_dir}")
#         if not os.path.isdir(known_dir):
#             print("[FaceRecognizer] known_faces directory not found:", known_dir)
#             return

#         for fname in os.listdir(known_dir):
#             if not fname.lower().endswith((".jpg", ".jpeg", ".png")):
#                 continue
#             path = os.path.join(known_dir, fname)
#             name = os.path.splitext(fname)[0]
#             img = face_recognition.load_image_file(path)
#             encs = face_recognition.face_encodings(img)
#             if encs:
#                 self.known_encodings.append(encs[0])
#                 self.known_names.append(name)
#                 print(f"[FaceRecognizer] Loaded: {name}")
#             else:
#                 print(f"[FaceRecognizer] No face found in {fname}")

#     def recognize(self, frame_bgr):
#         """
#         Recognize faces in BGR frame.
#         Returns list of dicts: {"name": str, "box": (x1,y1,x2,y2)}
#         Uses face_recognition (HOG/CNN).
#         """
#         frame_rgb = frame_bgr[:, :, ::-1]
#         locations = face_recognition.face_locations(frame_rgb)
#         encodings = face_recognition.face_encodings(frame_rgb, locations)

#         results = []
#         for (top, right, bottom, left), enc in zip(locations, encodings):
#             name = "Unknown"
#             if len(self.known_encodings) > 0:
#                 dists = face_recognition.face_distance(self.known_encodings, enc)
#                 best_idx = np.argmin(dists)
#                 if dists[best_idx] < 0.55:  # threshold, tune if needed
#                     name = self.known_names[best_idx]
#             results.append({"name": name, "box": (left, top, right, bottom)})
#         return results


# recognition.py

import face_recognition
import os
import numpy as np

class FaceRecognizer:
    def __init__(self, known_dir="known_faces"):
        self.known_encodings = []
        self.known_names = []
        self.load_known_faces(known_dir)

    def load_known_faces(self, known_dir):
        print("[FaceRecognizer] Loading known faces")

        for file in os.listdir(known_dir):
            if not file.lower().endswith((".jpg",".jpeg",".png")):
                continue

            name = file.split(".")[0]
            img = face_recognition.load_image_file(os.path.join(known_dir,file))
            enc = face_recognition.face_encodings(img)

            if enc:
                self.known_encodings.append(enc[0])
                self.known_names.append(name)
                print("[FaceRecognizer] Loaded:", name)

    def recognize(self, frame_rgb):

        locs = face_recognition.face_locations(frame_rgb)
        encs = face_recognition.face_encodings(frame_rgb, locs)

        results = []
        for (top,right,bottom,left), enc in zip(locs, encs):

            matches = face_recognition.compare_faces(self.known_encodings, enc)
            dist = face_recognition.face_distance(self.known_encodings, enc)

            name = "Unknown"
            if len(dist) > 0:
                idx = np.argmin(dist)
                if matches[idx]:
                    name = self.known_names[idx]

            results.append({"name": name, "box": (left, top, right, bottom)})

        return results
