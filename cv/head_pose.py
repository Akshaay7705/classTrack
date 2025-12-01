# # head_pose.py

# import numpy as np

# def estimate_pitch_from_5pts(kps: np.ndarray) -> float:
#     left_eye, right_eye, nose, left_mouth, right_mouth = kps

#     eye_center = (left_eye + right_eye) / 2.0
#     mouth_center = (left_mouth + right_mouth) / 2.0

#     dy = mouth_center[1] - eye_center[1]
#     dx = np.linalg.norm(mouth_center - eye_center) + 1e-6

#     pitch_rad = np.arctan2(dy, dx)
#     return float(np.degrees(pitch_rad))


# def is_looking_down(pitch_deg: float, threshold: float = 7.0) -> bool:
#     return pitch_deg > threshold



# import numpy as np
# import cv2

# # 3D model points of a generic face (nose, eyes, mouth corners)
# MODEL_3D_POINTS = np.array([
#     [0.0, 0.0, 0.0],          # Nose tip
#     [-30.0, -30.0, -30.0],    # Left eye
#     [30.0, -30.0, -30.0],     # Right eye
#     [-40.0, 30.0, -30.0],     # Left mouth
#     [40.0, 30.0, -30.0]       # Right mouth
# ])

# def estimate_pitch_from_5pts(kps):
#     """
#     kps = (5,2) landmarks from face_kp_fr:
#         0 left_eye
#         1 right_eye
#         2 nose
#         3 left_mouth
#         4 right_mouth
#     """

#     image_points = np.array([
#         kps[2],       # nose tip
#         kps[0],       # left eye
#         kps[1],       # right eye
#         kps[3],       # left mouth
#         kps[4],       # right mouth
#     ], dtype=np.float32)

#     # Camera matrix (approximate)
#     focal_length = 1.0
#     center = (0, 0)
#     camera_matrix = np.array([
#         [focal_length, 0, center[0]],
#         [0, focal_length, center[1]],
#         [0, 0, 1]
#     ], dtype="double")

#     dist_coeffs = np.zeros((4, 1))

#     success, rotation_vector, translation_vector = cv2.solvePnP(
#         MODEL_3D_POINTS,
#         image_points,
#         camera_matrix,
#         dist_coeffs,
#         flags=cv2.SOLVEPNP_ITERATIVE
#     )

#     if not success:
#         return 0.0

#     # Convert rotation vector to matrix
#     rotation_matrix, _ = cv2.Rodrigues(rotation_vector)

#     # Extract pitch angle in degrees
#     pitch = -np.arcsin(rotation_matrix[2, 0]) * (180.0 / np.pi)

#     return pitch


# def is_looking_down(pitch, threshold=15):
#     return pitch > threshold
# head_pose.py

import numpy as np
import cv2

# Standard 6-point 3D face model
MODEL_3D_POINTS = np.array([
    [0.0, 0.0, 0.0],             # Nose tip
    [0.0, -63.6, -12.5],         # Chin
    [-43.3, 32.7, -26.0],        # Left eye left corner
    [43.3, 32.7, -26.0],         # Right eye right corner
    [-28.9, -28.9, -24.1],       # Left mouth corner
    [28.9, -28.9, -24.1]         # Right mouth corner
], dtype=np.float32)


def estimate_pitch_from_6pts(landmarks_2d):
    """
    landmarks_2d = np.array shape (6,2)
    """

    # Approx camera matrix
    focal_length = 1000.0
    center = (0, 0)
    camera_matrix = np.array([
        [focal_length, 0.0, center[0]],
        [0.0, focal_length, center[1]],
        [0.0, 0.0, 1.0]
    ], dtype="double")

    dist_coeffs = np.zeros((4, 1))

    success, rotation_vector, translation_vector = cv2.solvePnP(
        MODEL_3D_POINTS,
        landmarks_2d,
        camera_matrix,
        dist_coeffs,
        flags=cv2.SOLVEPNP_ITERATIVE
    )

    if not success:
        return 0.0

    rot_matrix, _ = cv2.Rodrigues(rotation_vector)

    # pitch = rotation around X-axis
    pitch_rad = np.arctan2(-rot_matrix[2, 0], np.sqrt(rot_matrix[2, 1]**2 + rot_matrix[2, 2]**2))
    pitch_deg = float(np.degrees(pitch_rad))

    return pitch_deg


def is_looking_down(pitch, threshold=15):
    return pitch > threshold
