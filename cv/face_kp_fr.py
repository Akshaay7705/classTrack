# import cv2
# import numpy as np
# import face_recognition


# def detect_faces_with_5pts(frame_bgr):
#     """
#     Returns:
#       [
#         {
#           "box": [x1, y1, x2, y2],
#           "kps": np.ndarray (5,2) = 
#                  [left_eye, right_eye, nose, left_mouth, right_mouth]
#         }
#       ]
#     """

#     # Downscale for speed
#     scale = 0.5
#     small_bgr = cv2.resize(frame_bgr, None, fx=scale, fy=scale)
#     small_rgb = cv2.cvtColor(small_bgr, cv2.COLOR_BGR2RGB)

#     # CNN model recommended for accuracy + stability
#     face_locations = face_recognition.face_locations(small_rgb, model="cnn")
#     face_landmarks_list = face_recognition.face_landmarks(small_rgb)

#     faces = []

#     # Process each face
#     for (top, right, bottom, left), landmarks in zip(face_locations, face_landmarks_list):

#         # Scale boxes back to original
#         x1, y1, x2, y2 = (
#             int(left   / scale),
#             int(top    / scale),
#             int(right  / scale),
#             int(bottom / scale)
#         )

#         # Helper: compute mean & rescale
#         def scaled_mean(points):
#             pts = np.array(points, dtype=np.float32)
#             return pts.mean(axis=0) / scale

#         # ---- 1. Eyes ----
#         left_eye_center  = scaled_mean(landmarks["left_eye"])
#         right_eye_center = scaled_mean(landmarks["right_eye"])

#         # ---- 2. Nose (true nose tip) ----
#         # face_recognition nose_tip = 5 points on bottom nose
#         nose_center = scaled_mean(landmarks["nose_tip"])

#         # ---- 3. Mouth corners (correct & symmetric) ----
#         # top_lip = [left corner, ..., right corner]
#         left_mouth  = np.array(landmarks["top_lip"][0])  / scale
#         right_mouth = np.array(landmarks["top_lip"][6])  / scale

#         kps = np.stack(
#             [
#                 left_eye_center,
#                 right_eye_center,
#                 nose_center,
#                 left_mouth,
#                 right_mouth,
#             ],
#             axis=0,
#         )

#         faces.append({
#             "box": np.array([x1, y1, x2, y2], dtype=np.float32),
#             "kps": kps
#         })

#     return faces


# def detect_faces_with_6pts(frame_bgr):
#     """
#     Returns:
#       box: (x1, y1, x2, y2)
#       kps6: (6,2) for solvePnP
#     """

#     scale = 0.5
#     small_bgr = cv2.resize(frame_bgr, None, fx=scale, fy=scale)
#     small_rgb = cv2.cvtColor(small_bgr, cv2.COLOR_BGR2RGB)

#     face_locations = face_recognition.face_locations(small_rgb, model="cnn")
#     face_landmarks = face_recognition.face_landmarks(small_rgb)

#     faces = []

#     for (top, right, bottom, left), lm in zip(face_locations, face_landmarks):
#         # scale back
#         x1, y1, x2, y2 = (
#             int(left   / scale),
#             int(top    / scale),
#             int(right  / scale),
#             int(bottom / scale),
#         )

#         # Extract keypoints in original scale
#         nose_tip = np.array(lm["nose_tip"][2]) / scale
#         chin = np.array(lm["chin"][8]) / scale
#         left_eye_corner = np.array(lm["left_eye"][0]) / scale
#         right_eye_corner = np.array(lm["right_eye"][3]) / scale
#         left_mouth = np.array(lm["top_lip"][0]) / scale
#         right_mouth = np.array(lm["top_lip"][6]) / scale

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


# face_kp_fr.py

import cv2
import numpy as np
import face_recognition


def detect_faces_with_6pts(frame_bgr):
    """
    Returns a list of:
    {
        "box": [x1, y1, x2, y2],
        "kps6": (6,2) np.ndarray
    }
    """

    scale = 0.5
    small_bgr = cv2.resize(frame_bgr, None, fx=scale, fy=scale)
    small_rgb = cv2.cvtColor(small_bgr, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(small_rgb, model="cnn")
    face_landmarks = face_recognition.face_landmarks(small_rgb)

    faces = []

    for (top, right, bottom, left), lm in zip(face_locations, face_landmarks):

        # Scale back to original resolution
        x1, y1, x2, y2 = (
            int(left   / scale),
            int(top    / scale),
            int(right  / scale),
            int(bottom / scale)
        )

        # Extract stabilized 6 keypoints
        nose_tip        = np.array(lm["nose_tip"][2])  / scale
        chin            = np.array(lm["chin"][8])      / scale
        left_eye_corner = np.array(lm["left_eye"][0])  / scale
        right_eye_corner= np.array(lm["right_eye"][3]) / scale
        left_mouth      = np.array(lm["top_lip"][0])   / scale
        right_mouth     = np.array(lm["top_lip"][6])   / scale

        kps6 = np.array([
            nose_tip,
            chin,
            left_eye_corner,
            right_eye_corner,
            left_mouth,
            right_mouth
        ], dtype=np.float32)

        faces.append({
            "box": np.array([x1, y1, x2, y2], dtype=np.float32),
            "kps6": kps6
        })

    return faces
