
# # face_kp_fr.py

# import cv2
# import numpy as np
# import face_recognition


# def detect_faces_with_6pts(frame_bgr):
#     """
#     Returns a list of:
#     {
#         "box": [x1, y1, x2, y2],
#         "kps6": (6,2) np.ndarray
#     }
#     """

#     scale = 0.5
#     small_bgr = cv2.resize(frame_bgr, None, fx=scale, fy=scale)
#     small_rgb = cv2.cvtColor(small_bgr, cv2.COLOR_BGR2RGB)

#     face_locations = face_recognition.face_locations(small_rgb, model="cnn")
#     face_landmarks = face_recognition.face_landmarks(small_rgb)

#     faces = []

#     for (top, right, bottom, left), lm in zip(face_locations, face_landmarks):

#         # Scale back to original resolution
#         x1, y1, x2, y2 = (
#             int(left   / scale),
#             int(top    / scale),
#             int(right  / scale),
#             int(bottom / scale)
#         )

#         # Extract stabilized 6 keypoints
#         nose_tip        = np.array(lm["nose_tip"][2])  / scale
#         chin            = np.array(lm["chin"][8])      / scale
#         left_eye_corner = np.array(lm["left_eye"][0])  / scale
#         right_eye_corner= np.array(lm["right_eye"][3]) / scale
#         left_mouth      = np.array(lm["top_lip"][0])   / scale
#         right_mouth     = np.array(lm["top_lip"][6])   / scale

#         kps6 = np.array([
#             nose_tip,
#             chin,
#             left_eye_corner,
#             right_eye_corner,
#             left_mouth,
#             right_mouth
#         ], dtype=np.float32)

#         faces.append({
#             "box": np.array([x1, y1, x2, y2], dtype=np.float32),
#             "kps6": kps6
#         })

#     return faces


# # face_kp_fr.py
# import cv2
# import numpy as np
# import face_recognition


# def detect_faces_with_6pts(frame_bgr):
#     """
#     Returns list of dicts:
#     {
#       "box": np.array([x1,y1,x2,y2]),
#       "kps6": np.array((6,2), dtype=float)
#     }
#     """
#     scale = 0.5
#     small_bgr = cv2.resize(frame_bgr, None, fx=scale, fy=scale)
#     small_rgb = cv2.cvtColor(small_bgr, cv2.COLOR_BGR2RGB)

#     face_locations = face_recognition.face_locations(small_rgb, model="cnn")
#     face_landmarks = face_recognition.face_landmarks(small_rgb)

#     faces = []
#     for (top, right, bottom, left), lm in zip(face_locations, face_landmarks):
#         x1, y1, x2, y2 = (
#             int(left / scale),
#             int(top / scale),
#             int(right / scale),
#             int(bottom / scale),
#         )

#         # pick stable keypoints (scaled back)
#         try:
#             nose_tip = np.array(lm["nose_tip"][2]) / scale
#             chin = np.array(lm["chin"][8]) / scale
#             left_eye_corner = np.array(lm["left_eye"][0]) / scale
#             right_eye_corner = np.array(lm["right_eye"][-1]) / scale
#             left_mouth = np.array(lm["top_lip"][0]) / scale
#             right_mouth = np.array(lm["top_lip"][-1]) / scale
#         except Exception:
#             # if any landmark missing skip
#             continue

#         kps6 = np.array(
#             [nose_tip, chin, left_eye_corner, right_eye_corner, left_mouth, right_mouth],
#             dtype=np.float32,
#         )

#         faces.append({"box": np.array([x1, y1, x2, y2], dtype=np.float32), "kps6": kps6})

#     return faces


# face_kp_fr.py

import cv2
import numpy as np
import face_recognition

def detect_faces_with_6pts(frame_bgr):

    scale = 0.5
    small_bgr = cv2.resize(frame_bgr, None, fx=scale, fy=scale)
    small_rgb = cv2.cvtColor(small_bgr, cv2.COLOR_BGR2RGB)

    locations = face_recognition.face_locations(small_rgb, model="cnn")
    landmarks_list = face_recognition.face_landmarks(small_rgb)

    faces = []

    for (top, right, bottom, left), lm in zip(locations, landmarks_list):

        x1, y1 = int(left/scale), int(top/scale)
        x2, y2 = int(right/scale), int(bottom/scale)

        # extract stable 6 keypoints
        kps6 = np.array([
            np.array(lm["nose_tip"][2]) / scale,
            np.array(lm["chin"][8]) / scale,
            np.array(lm["left_eye"][0]) / scale,
            np.array(lm["right_eye"][3]) / scale,
            np.array(lm["top_lip"][0]) / scale,
            np.array(lm["top_lip"][6]) / scale
        ], dtype=np.float32)

        faces.append({
            "box": np.array([x1, y1, x2, y2]),
            "kps6": kps6
        })

    return faces
