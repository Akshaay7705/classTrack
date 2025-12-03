# # head_pose.py

# import numpy as np
# import cv2

# # Standard 6-point 3D face model
# MODEL_3D_POINTS = np.array([
#     [0.0, 0.0, 0.0],             # Nose tip
#     [0.0, -63.6, -12.5],         # Chin
#     [-43.3, 32.7, -26.0],        # Left eye left corner
#     [43.3, 32.7, -26.0],         # Right eye right corner
#     [-28.9, -28.9, -24.1],       # Left mouth corner
#     [28.9, -28.9, -24.1]         # Right mouth corner
# ], dtype=np.float32)


# def estimate_pitch_from_6pts(landmarks_2d):
#     """
#     landmarks_2d = np.array shape (6,2)
#     """

#     # Approx camera matrix
#     focal_length = 1000.0
#     center = (0, 0)
#     camera_matrix = np.array([
#         [focal_length, 0.0, center[0]],
#         [0.0, focal_length, center[1]],
#         [0.0, 0.0, 1.0]
#     ], dtype="double")

#     dist_coeffs = np.zeros((4, 1))

#     success, rotation_vector, translation_vector = cv2.solvePnP(
#         MODEL_3D_POINTS,
#         landmarks_2d,
#         camera_matrix,
#         dist_coeffs,
#         flags=cv2.SOLVEPNP_ITERATIVE
#     )

#     if not success:
#         return 0.0

#     rot_matrix, _ = cv2.Rodrigues(rotation_vector)

#     # pitch = rotation around X-axis
#     pitch_rad = np.arctan2(-rot_matrix[2, 0], np.sqrt(rot_matrix[2, 1]**2 + rot_matrix[2, 2]**2))
#     pitch_deg = float(np.degrees(pitch_rad))

#     return pitch_deg


# def is_looking_down(pitch, threshold=15):
#     return pitch > threshold


# # head_pose.py
# import numpy as np
# import cv2

# MODEL_3D_POINTS = np.array(
#     [
#         [0.0, 0.0, 0.0],  # nose tip
#         [0.0, -63.6, -12.5],  # chin
#         [-43.3, 32.7, -26.0],  # left eye left corner
#         [43.3, 32.7, -26.0],  # right eye right corner
#         [-28.9, -28.9, -24.1],  # left mouth corner
#         [28.9, -28.9, -24.1],  # right mouth corner
#     ],
#     dtype=np.float32,
# )


# def estimate_pitch_from_6pts(landmarks_2d):
#     """
#     landmarks_2d: (6,2) numpy float32
#     returns pitch in degrees (positive = looking down)
#     """
#     if landmarks_2d is None or len(landmarks_2d) != 6:
#         return 0.0

#     focal_length = 1000.0
#     center = (0.0, 0.0)
#     camera_matrix = np.array(
#         [[focal_length, 0.0, center[0]], [0.0, focal_length, center[1]], [0.0, 0.0, 1.0]],
#         dtype="double",
#     )
#     dist_coeffs = np.zeros((4, 1))

#     success, rotation_vector, translation_vector = cv2.solvePnP(
#         MODEL_3D_POINTS, landmarks_2d, camera_matrix, dist_coeffs, flags=cv2.SOLVEPNP_ITERATIVE
#     )
#     if not success:
#         return 0.0

#     rot_matrix, _ = cv2.Rodrigues(rotation_vector)
#     pitch_rad = np.arctan2(-rot_matrix[2, 0], np.sqrt(rot_matrix[2, 1] ** 2 + rot_matrix[2, 2] ** 2))
#     pitch_deg = float(np.degrees(pitch_rad))
#     return pitch_deg


# def is_looking_down(pitch, threshold=15):
#     return pitch > threshold


# head_pose.py

import numpy as np
import cv2

MODEL_3D_POINTS = np.array([
    [0.0, 0.0, 0.0],             
    [0.0, -63.6, -12.5],         
    [-43.3, 32.7, -26.0],        
    [43.3, 32.7, -26.0],        
    [-28.9, -28.9, -24.1],       
    [28.9, -28.9, -24.1]
], dtype=np.float32)

def estimate_pitch_from_6pts(kps):
    focal = 1000
    cam_matrix = np.array([[focal,0,0],[0,focal,0],[0,0,1]],dtype=float)
    dist = np.zeros((4,1))

    ok, rvec, tvec = cv2.solvePnP(MODEL_3D_POINTS, kps, cam_matrix, dist, flags=cv2.SOLVEPNP_ITERATIVE)
    if not ok:
        return 0

    R, _ = cv2.Rodrigues(rvec)
    pitch = float(np.degrees(np.arctan2(-R[2,0], np.sqrt(R[2,1]**2 + R[2,2]**2))))
    return pitch

def is_looking_down(pitch, th=15):
    return pitch > th
