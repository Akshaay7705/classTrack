# # # phone_logic.py

# # import cv2
# # import numpy as np
# # from head_pose import estimate_pitch_from_5pts, is_looking_down


# # def _center(box):
# #     x1, y1, x2, y2 = box
# #     return np.array([(x1 + x2) / 2.0, (y1 + y2) / 2.0], dtype=np.float32)


# # def process_frame(frame, detector, on_event=None):
# #     """
# #     frame: BGR frame
# #     detector: MultiDetector
# #     on_event: callback(event_dict) -> called when a detection event happens
# #     """

# #     persons, phones = detector.detect_persons_and_phones(frame)
# #     faces = detector.detect_faces_with_keypoints(frame)
# #     print("Detected faces:", len(faces))
# #     # Draw phones
# #     for (px1, py1, px2, py2) in phones:
# #         cv2.rectangle(frame, (px1, py1), (px2, py2), (0, 128, 255), 2)
# #         cv2.putText(frame, "phone", (px1, py1 - 6),
# #                     cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,128,255), 2)

# #     # Process faces
# #     for f in faces:
# #         box = f["box"]
# #         kps = f["kps"]
# #         x1, y1, x2, y2 = map(int, box)

# #         face_center = _center(box)
# #         pitch = estimate_pitch_from_5pts(kps)

# #         near_phone = False
# #         phone_under_table = False

# #         for (px1, py1, px2, py2) in phones:
# #             ph_center = _center((px1, py1, px2, py2))
# #             dist = np.linalg.norm(face_center - ph_center)

# #             if dist < 220:
# #                 near_phone = True

# #             if ph_center[1] > (y2 + (y2 - y1) * 0.2):
# #                 phone_under_table = True

# #         # LABELING
# #         label = f"{pitch:.1f}°"
# #         color = (0, 255, 0)

# #         if is_looking_down(pitch) and near_phone:
# #             label = "SEEING DOWN + PHONE"
# #             color = (0, 0, 255)

# #         elif is_looking_down(pitch):
# #             label = "SEEING DOWN"
# #             color = (255, 0, 0)

# #         elif phone_under_table:
# #             label = "PHONE UNDER TABLE"
# #             color = (0, 165, 255)

# #         # Draw bounding box
# #         cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
# #         cv2.putText(frame, label, (x1, y1 - 10),
# #                     cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

# #         # Draw keypoints
# #         for (kx, ky) in kps:
# #             cv2.circle(frame, (int(kx), int(ky)), 2, (255,255,255), -1)

# #         # Trigger backend event
# #         if on_event and label in ["SEEING DOWN + PHONE", "PHONE UNDER TABLE", "SEEING DOWN"]:
# #             event = {
# #                 "label": label,
# #                 "pitch": float(pitch),
# #                 "box": [x1, y1, x2, y2],
# #             }
# #             on_event(event)

# #     return frame


# # phone_logic.py

# import cv2
# import numpy as np

# from head_pose import estimate_pitch_from_5pts, is_looking_down
# from face_kp_fr import detect_faces_with_5pts  # NEW


# def _center(box):
#     x1, y1, x2, y2 = box
#     return np.array([(x1 + x2) / 2.0, (y1 + y2) / 2.0], dtype=np.float32)


# def process_frame(frame, detector, on_event=None):
#     """
#     frame: BGR frame
#     detector: MultiDetector (for phones/persons)
#     on_event: optional callback(event_dict)
#     """

#     persons, phones = detector.detect_persons_and_phones(frame)
#     faces = detect_faces_with_5pts(frame)  # 🔥 face_recognition-based

#     # Draw phones
#     for (px1, py1, px2, py2) in phones:
#         cv2.rectangle(frame, (px1, py1), (px2, py2), (0, 128, 255), 2)
#         cv2.putText(frame, "phone", (px1, py1 - 6),
#                     cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 128, 255), 2)

#     # Process faces
#     for f in faces:
#         box = f["box"]
#         kps = f["kps"]          # (5,2)
#         x1, y1, x2, y2 = map(int, box)

#         face_center = _center(box)
#         pitch = estimate_pitch_from_5pts(kps)

#         near_phone = False
#         phone_under_table = False

#         for (px1, py1, px2, py2) in phones:
#             ph_center = _center((px1, py1, px2, py2))
#             dist = np.linalg.norm(face_center - ph_center)

#             if dist < 220:
#                 near_phone = True

#             if ph_center[1] > (y2 + (y2 - y1) * 0.2):
#                 phone_under_table = True

#         label = f"{pitch:.1f}°"
#         color = (0, 255, 0)

#         if is_looking_down(pitch) and near_phone:
#             label = "SEEING DOWN + PHONE"
#             color = (0, 0, 255)
#         elif is_looking_down(pitch):
#             label = "SEEING DOWN"
#             color = (255, 0, 0)
#         elif phone_under_table:
#             label = "PHONE UNDER TABLE"
#             color = (0, 165, 255)

#         cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
#         cv2.putText(frame, label, (x1, y1 - 10),
#                     cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

#         for (kx, ky) in kps:
#             cv2.circle(frame, (int(kx), int(ky)), 2, (255, 255, 255), -1)

#         if on_event and label in ["SEEING DOWN + PHONE", "PHONE UNDER TABLE", "SEEING DOWN"]:
#             event = {
#                 "label": label,
#                 "pitch": float(pitch),
#                 "box": [x1, y1, x2, y2],
#             }
#             on_event(event)

#     return frame


# phone_logic.py

# import cv2
# import numpy as np

# from head_pose import  is_looking_down, estimate_pitch_from_6pts
# from face_kp_fr import detect_faces_with_5pts, detect_faces_with_6pts


# def _center(box):
#     x1, y1, x2, y2 = box
#     return np.array([(x1 + x2) / 2.0, (y1 + y2) / 2.0], dtype=np.float32)


# def process_frame(frame, detector, recognizer=None, on_event=None,
#                   phones_cached=None, faces_cached=None,
#                   use_cached_phones=False, use_cached_faces=False):
#     """
#     phones_cached, faces_cached:
#       last detections (to reuse between frames)
#     use_cached_* flags:
#       if True -> skip heavy detection and reuse cached results
#     """

#     if use_cached_phones and phones_cached is not None:
#         persons, phones = [], phones_cached
#     else:
#         persons, phones = detector.detect_persons_and_phones(frame)

#     if use_cached_faces and faces_cached is not None:
#         faces = faces_cached
#     else:
#         faces = detect_faces_with_6pts(frame)

#     # Draw phones
#     for (px1, py1, px2, py2) in phones:
#         cv2.rectangle(frame, (px1, py1), (px2, py2), (0, 128, 255), 2)
#         cv2.putText(
#             frame,
#             "phone",
#             (px1, py1 - 6),
#             cv2.FONT_HERSHEY_SIMPLEX,
#             0.6,
#             (0, 128, 255),
#             2,
#         )

#     # Process faces
#     for f in faces:
#         box = f["box"]
#         kps = f["kps"]  # (5,2)
#         x1, y1, x2, y2 = map(int, box)

#         face_center = _center(box)
#         pitch = estimate_pitch_from_6pts(f["kps6"])

#         near_phone = False
#         phone_under_table = False

#         for (px1, py1, px2, py2) in phones:
#             ph_center = _center((px1, py1, px2, py2))
#             dist = np.linalg.norm(face_center - ph_center)

#             if dist < 420:
#                 near_phone = True

#             if ph_center[1] > (y2 + (y2 - y1) * 0.2):
#                 phone_under_table = True

#         label = f"{pitch:.1f}°"
#         color = (0, 255, 0)

#         if is_looking_down(pitch) and near_phone:
#             label = "SEEING DOWN + PHONE"
#             color = (0, 0, 255)
#         elif is_looking_down(pitch):
#             label = "SEEING DOWN"
#             color = (255, 0, 0)
#         elif phone_under_table:
#             label = "PHONE UNDER TABLE"
#             color = (0, 165, 255)

#         # Optional: identity
#         name = None
#         if recognizer is not None:
#             name = recognizer.identify(frame, box)
#             if name != "Unknown":
#                 label = f"{name} | {label}"

#         cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
#         cv2.putText(
#             frame,
#             label,
#             (x1, y1 - 10),
#             cv2.FONT_HERSHEY_SIMPLEX,
#             0.7,
#             color,
#             2,
#         )

#         for (kx, ky) in kps:
#             cv2.circle(frame, (int(kx), int(ky)), 2, (255, 255, 255), -1)

#         if on_event and label.startswith(("SEEING DOWN", "PHONE UNDER TABLE")):
#             event = {
#                 "label": label,
#                 "pitch": float(pitch),
#                 "box": [x1, y1, x2, y2],
#                 "name": name,
#             }
#             on_event(event)

#     return frame, phones, faces


# phone_logic.py

import cv2
import numpy as np

from head_pose import estimate_pitch_from_6pts, is_looking_down
from face_kp_fr import detect_faces_with_6pts


def _center(box):
    x1, y1, x2, y2 = box
    return np.array([(x1 + x2) / 2, (y1 + y2) / 2], dtype=np.float32)


def process_frame(
    frame,
    detector,
    recognizer=None,
    on_event=None,
    phones_cached=None,
    faces_cached=None,
    use_cached_phones=False,
    use_cached_faces=False
):

    # Phone detection (YOLO)
    if use_cached_phones and phones_cached is not None:
        persons, phones = [], phones_cached
    else:
        persons, phones = detector.detect_persons_and_phones(frame)

    # Face detection (face_recognition)
    if use_cached_faces and faces_cached is not None:
        faces = faces_cached
    else:
        faces = detect_faces_with_6pts(frame)

    # Draw phone boxes
    for (px1, py1, px2, py2) in phones:
        cv2.rectangle(frame, (px1, py1), (px2, py2), (0, 128, 255), 2)
        cv2.putText(frame, "phone", (px1, py1 - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 128, 255), 2)

    # Process all faces
    for f in faces:
        box = f["box"]
        kps = f["kps6"]  # NEW 6-POINT KEYPOINTS

        x1, y1, x2, y2 = map(int, box)
        face_center = _center(box)

        # Compute pitch
        pitch = estimate_pitch_from_6pts(kps)

        # Determine phone relationship
        near_phone = False
        phone_under_table = False

        for (px1, py1, px2, py2) in phones:
            ph_center = _center((px1, py1, px2, py2))
            dist = np.linalg.norm(face_center - ph_center)

            if dist < 400:
                near_phone = True

            if ph_center[1] > (y2 + (y2 - y1) * 0.2):
                phone_under_table = True

        # Decide label
        label = f"{pitch:.1f}°"
        color = (0, 255, 0)

        if is_looking_down(pitch) and near_phone:
            label = "SEEING DOWN + PHONE"
            color = (0, 0, 255)
        elif is_looking_down(pitch):
            label = "SEEING DOWN"
            color = (255, 0, 0)
        elif phone_under_table:
            label = "PHONE UNDER TABLE"
            color = (0, 165, 255)

        # Draw face box & label
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        cv2.putText(frame, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        # Draw keypoints
        for (kx, ky) in kps:
            cv2.circle(frame, (int(kx), int(ky)), 3, (255, 255, 255), -1)

        # Call event handler
        if on_event and label.startswith(("SEEING DOWN", "PHONE UNDER TABLE")):
            event = {
                "label": label,
                "pitch": float(pitch),
                "box": [x1, y1, x2, y2]
            }
            on_event(event)

    return frame, phones, faces
