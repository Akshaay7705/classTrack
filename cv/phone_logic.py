
# # phone_logic.py
# import cv2
# import numpy as np
# from head_pose import estimate_pitch_from_6pts, is_looking_down
# from face_kp_fr import detect_faces_with_6pts


# def _center(box):
#     x1, y1, x2, y2 = box
#     return np.array([(x1 + x2) / 2.0, (y1 + y2) / 2.0], dtype=np.float32)


# def _centroid_from_fr_box(fr_box):
#     # fr_box: (left, top, right, bottom)
#     left, top, right, bottom = fr_box
#     return np.array([(left + right) / 2.0, (top + bottom) / 2.0], dtype=np.float32)


# def _match_recognitions_to_faces(faces, recognitions, max_dist=120):
#     """
#     faces: list of dicts with "box": [x1,y1,x2,y2]
#     recognitions: list of dicts {"name","box":(l,t,r,b)}
#     returns: for each face dict adds field "name"
#     """
#     # compute centers
#     face_centers = [((f["box"][0] + f["box"][2]) / 2.0, (f["box"][1] + f["box"][3]) / 2.0) for f in faces]
#     rec_centers = [_centroid_from_fr_box(r["box"]) for r in recognitions]

#     for i, f in enumerate(faces):
#         f["name"] = "Unknown"
#         fc = np.array(face_centers[i], dtype=np.float32)
#         best_idx = None
#         best_dist = float("inf")
#         for j, rc in enumerate(rec_centers):
#             d = np.linalg.norm(fc - rc)
#             if d < best_dist:
#                 best_dist = d
#                 best_idx = j
#         if best_idx is not None and best_dist < max_dist:
#             f["name"] = recognitions[best_idx]["name"]
#     return faces


# def process_frame(
#     frame,
#     detector,
#     recognizer=None,
#     on_event=None,
#     phones_cached=None,
#     faces_cached=None,
#     use_cached_phones=False,
#     use_cached_faces=False,
# ):
#     """
#     Returns: frame, phones, faces, recognized_names
#     faces is list of dicts {box, kps6, name}
#     recognized_names is list of names detected this frame
#     """

#     # Phone detection (YOLO)
#     if use_cached_phones and phones_cached is not None:
#         persons, phones = [], phones_cached
#     else:
#         persons, phones = detector.detect_persons_and_phones(frame)

#     # Face detection (face_recognition landmarks)
#     if use_cached_faces and faces_cached is not None:
#         faces = faces_cached
#     else:
#         faces = detect_faces_with_6pts(frame)
#         print("Faces detected:", len(faces))

#     # Run recognizer on whole frame and match to faces
#     recognized_names = []
#     if recognizer is not None and len(faces) > 0:
#         try:
#             recognitions = recognizer.recognize(frame)
#             faces = _match_recognitions_to_faces(faces, recognitions, max_dist=140)
#         except Exception as e:
#             print("[process_frame] recognizer error:", e)
#     else:
#         for f in faces:
#             f["name"] = "Unknown"

#     # Draw phones
#     for (px1, py1, px2, py2) in phones:
#         cv2.rectangle(frame, (px1, py1), (px2, py2), (0, 128, 255), 2)
#         cv2.putText(frame, "phone", (px1, py1 - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 128, 255), 2)

#     # Process faces and events
#     for f in faces:
#         box = f["box"]
#         kps = f["kps6"]
#         name = f.get("name", "Unknown")

#         x1, y1, x2, y2 = map(int, box)
#         face_center = _center(box)
#         pitch = estimate_pitch_from_6pts(kps)

#         # determine phone relation
#         near_phone = False
#         phone_under_table = False
#         for (px1, py1, px2, py2) in phones:
#             ph_center = _center((px1, py1, px2, py2))
#             dist = np.linalg.norm(face_center - ph_center)
#             if dist < 400:
#                 near_phone = True
#             if ph_center[1] > (y2 + (y2 - y1) * 0.2):
#                 phone_under_table = True

#         # label selection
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

#         # overlay name and label
#         display_text = f"{name} | {label}" if name and name != "Unknown" else label
#         cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
#         cv2.putText(frame, display_text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

#         # draw keypoints
#         for (kx, ky) in kps:
#             cv2.circle(frame, (int(kx), int(ky)), 3, (255, 255, 255), -1)

#         # trigger event (include name)
#         if on_event and label.startswith(("SEEING DOWN", "PHONE UNDER TABLE")):
#             event = {"label": label, "pitch": float(pitch), "box": [x1, y1, x2, y2], "name": name}
#             try:
#                 on_event(event)
#             except Exception as e:
#                 print("[process_frame] on_event error:", e)

#         if name and name != "Unknown":
#             recognized_names.append(name)

#     # deduplicate names
#     recognized_names = list(dict.fromkeys(recognized_names))
#     return frame, phones, faces, recognized_names


# phone_logic.py

import cv2
import numpy as np

from head_pose import estimate_pitch_from_6pts, is_looking_down
from face_kp_fr import detect_faces_with_6pts


def _center(box):
    x1, y1, x2, y2 = box
    return np.array([(x1+x2)/2, (y1+y2)/2], dtype=np.float32)


def _match_recognitions_to_faces(faces, recognitions, max_dist=280):

    for f in faces:
        f["name"] = "Unknown"

    if not recognitions or not faces:
        return faces

    for rec in recognitions:
        (l,t,r,b) = rec["box"]
        rc = np.array([(l+r)/2, (t+b)/2])

        best_idx = None
        best_dist = float("inf")

        for i, f in enumerate(faces):
            x1,y1,x2,y2 = f["box"]
            fc = np.array([(x1+x2)/2, (y1+y2)/2])
            d = np.linalg.norm(fc - rc)

            if d < best_dist:
                best_dist = d
                best_idx = i

        if best_dist < max_dist:
            faces[best_idx]["name"] = rec["name"]

    return faces


def process_frame(
    frame,
    detector,
    recognizer=None,
    phones_cached=None,
    faces_cached=None,
    use_cached_phones=False,
    use_cached_faces=False,
):

    # YOLO PHONE DETECTION
    if use_cached_phones and phones_cached is not None:
        persons, phones = [], phones_cached
    else:
        persons, phones = detector.detect_persons_and_phones(frame)

    # FACE 6-POINT DETECTION
    if use_cached_faces and faces_cached is not None:
        faces = faces_cached
    else:
        faces = detect_faces_with_6pts(frame)

    # FACE RECOGNITION
    recognitions = []
    if recognizer:
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        recognitions = recognizer.recognize(rgb)

    # MERGE NAME + FACE BOX
    faces = _match_recognitions_to_faces(faces, recognitions)

    # DRAW PHONES
    for (x1,y1,x2,y2) in phones:
        cv2.rectangle(frame,(x1,y1),(x2,y2),(0,128,255),2)
        cv2.putText(frame,"phone",(x1,y1-5),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,128,255),2)

    recognized_names = []

    # PROCESS FACES
    for f in faces:
        name = f["name"]
        box = f["box"]
        kps = f["kps6"]

        x1,y1,x2,y2 = map(int, box)
        face_center = _center(box)

        pitch = estimate_pitch_from_6pts(kps)

        near_phone = False
        phone_under_table = False

        for (px1,py1,px2,py2) in phones:
            phc = _center((px1,py1,px2,py2))
            dist = np.linalg.norm(phc - face_center)

            if dist < 400:
                near_phone = True

            if phc[1] > y2 + (y2-y1)*0.2:
                phone_under_table = True

        label = f"{pitch:.1f}°"
        color = (0,255,0)

        if is_looking_down(pitch) and near_phone:
            label = "SEEING DOWN + PHONE"
            color = (0,0,255)
        elif is_looking_down(pitch):
            label = "SEEING DOWN"
            color = (255,0,0)
        elif phone_under_table:
            label = "PHONE UNDER TABLE"
            color = (0,165,255)

        display = f"{name} | {label}"

        cv2.rectangle(frame, (x1,y1), (x2,y2), color, 2)
        cv2.putText(frame, display, (x1, y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        for (kx,ky) in kps:
            cv2.circle(frame, (int(kx),int(ky)), 2, (255,255,255), -1)

        if name != "Unknown":
            recognized_names.append(name)

    return frame, phones, faces, recognized_names
