
# # cv_runner.py
# import cv2
# import time
# import requests
# from detectors import MultiDetector
# from phone_logic import process_frame
# from recognition import FaceRecognizer

# # intervals & backend config
# PHONE_DETECT_INTERVAL = 2
# FACE_DETECT_INTERVAL = 3
# BACKEND_URL = "http://localhost:5001"  # change if needed
# TEACHER_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY5MmZlNTYxYzNlMTdmOTBkOGI1ZDMwZSIsImlhdCI6MTc2NDc0NjYwOCwiZXhwIjoxNzY1MzUxNDA4fQ.fYEWMvbXyPLTvUQ5EBtuc_SJU-MMR10nMm0udfbdlcw"  # replace with real teacher token

# # attendance dedupe (avoid marking same student repeatedly per class)
# att_marked = set()
# active_class = {
#     "active": True,
#     "classId": "674c3e9c29894a0b74e238eb",   # <-- your real CLASS _id
#     "className": "CSE A",
#     "section": "A",
#     "subject": "Maths"
# }
# last_schedule_check = 0


# def get_current_class_for_teacher(teacher_token):
#     """
#     Calls backend GET /api/teacher/current-class (protected)
#     """
#     try:
#         res = requests.get(
#             f"{BACKEND_URL}/api/teacher/current-class",
#             headers={"Authorization": f"Bearer {teacher_token}"},
#             timeout=1,
#         )
#         if res.status_code != 200:
#             return {"active": False}
#         return res.json()
#     except Exception as e:
#         print("❌ Could not get class schedule:", e)
#         return {"active": False}


# def send_event_to_backend(event):
#     payload = {
#         "classId": active_class["classId"] if active_class and active_class.get("active") else None,
#         "studentName": event.get("name", "Unknown"),
#         "label": event["label"],
#         "pitch": event["pitch"],
#         "box": event["box"],
#         "timestamp": time.time(),
#     }
#     try:
#         res = requests.post(f"{BACKEND_URL}/api/events/phone-alert", json=payload, timeout=0.5)
#         print("📤 Sent event → backend:", res.status_code)
#     except Exception as e:
#         print("❌ Failed to send alert to backend:", e)


# def send_attendance_to_backend(student_name):
#     if not active_class or not active_class.get("active"):
#         print("⏳ No active class; attendance not sent.")
#         return
#     # dedupe: single mark per run per student per class
#     key = (student_name, active_class["classId"])
#     if key in att_marked:
#         return
#     payload = {"studentName": student_name, "classId": active_class["classId"], "subject": active_class["subject"]}
#     try:
#         res = requests.post(f"{BACKEND_URL}/api/attendance/mark", json=payload, timeout=0.5)
#         if res.status_code in (200, 201):
#             att_marked.add(key)
#         print("📤 Attendance marked:", res.status_code, student_name)
#     except Exception as e:
#         print("❌ Attendance send failed:", e)


# def main():
#     global active_class, last_schedule_check

#     cap = cv2.VideoCapture(0)
#     detector = MultiDetector(phone_model_path="models/yolov8n.pt")
#     recognizer = FaceRecognizer(known_dir="known_faces")

#     if not cap.isOpened():
#         print("❌ Camera not found")
#         return

#     print("🎥 Running Smart Classroom CV (Phase 3)... Press 'q' to quit.")

#     frame_idx = 0
#     cached_phones = None
#     cached_faces = None

#     # initial schedule fetch
#     # if TEACHER_TOKEN and TEACHER_TOKEN != "<PUT_TEACHER_JWT_HERE>":
#     #     active_class = get_current_class_for_teacher(TEACHER_TOKEN)
#     #     print("📘 initial schedule:", active_class)
#     # else:
#     #     print("⚠️ TEACHER_TOKEN not set; attendance/class auto-detection disabled.")

#     while True:
#         ret, frame = cap.read()
#         if not ret:
#             print("Failed to read frame.")
#             break

#         frame_idx += 1

#         # refresh schedule every 60 seconds
#         now = time.time()
#         # if TEACHER_TOKEN and now - last_schedule_check > 60:
#         #     active_class = get_current_class_for_teacher(TEACHER_TOKEN)
#         #     last_schedule_check = now
#         #     print("📘 Schedule Update:", active_class)

#         use_cached_phones = (frame_idx % PHONE_DETECT_INTERVAL) != 0
#         use_cached_faces = (frame_idx % FACE_DETECT_INTERVAL) != 0

#         frame, cached_phones, cached_faces, recognized_names = process_frame(
#             frame,
#             detector,
#             recognizer=recognizer,
#             on_event=send_event_to_backend,
#             phones_cached=cached_phones,
#             faces_cached=cached_faces,
#             use_cached_phones=use_cached_phones,
#             use_cached_faces=use_cached_faces,
#         )

#         # mark attendance for recognized students (deduped)
#         for name in recognized_names:
#             if name != "Unknown":
#                 send_attendance_to_backend(name)

#         cv2.imshow("Smart Classroom AI - Phase 3", frame)
#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             break

#     cap.release()
#     cv2.destroyAllWindows()


# if __name__ == "__main__":
#     main()


# cv_runner.py

import cv2
from detectors import MultiDetector
from phone_logic import process_frame
from recognition import FaceRecognizer
import time
import requests

# HARD-CODED CLASS (for now)
ACTIVE_CLASS = {
    "active": True,
    "classId": "674c3e9c29894a0b74e238eb",
    "className": "CSE A",
    "section": "A",
    "subject": "Maths"
}

BACKEND_URL = "http://localhost:5001"
TEACHER_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpZCI6IjY5MmZlNTYxYzNlMTdmOTBkOGI1ZDMwZSIsImlhdCI6MTc2NDc0NjYwOCwiZXhwIjoxNzY1MzUxNDA4fQ.fYEWMvbXyPLTvUQ5EBtuc_SJU-MMR10nMm0udfbdlcw"
PHONE_DETECT_INTERVAL = 2
FACE_DETECT_INTERVAL = 3

def send_attendance_to_backend(student_name):
    if not ACTIVE_CLASS["active"]:
        print("⏳ No active class; attendance not sent")
        return

    payload = {
        "studentName": student_name,
        "classId": ACTIVE_CLASS["classId"],
        "subject": ACTIVE_CLASS["subject"]
    }

    try:
        res = requests.post(f"{BACKEND_URL}/api/teacher/attendance/mark", headers={"Authorization": f"Bearer {TEACHER_TOKEN}"},json=payload, timeout=1)
        print("📤 Attendance POST → status:", res.status_code)
        print("Response:", res.text)
    except Exception as e:
        print("❌ ERROR sending attendance:", e)

def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Camera not found")
        return

    detector = MultiDetector("models/yolov8n.pt")
    recognizer = FaceRecognizer("known_faces")

    print("🎥 Smart Classroom CV Running... Press 'q' to quit.")

    frame_idx = 0
    cached_phones = None
    cached_faces = None

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to read frame.")
            break

        frame_idx += 1
        use_cached_phones = (frame_idx % PHONE_DETECT_INTERVAL) != 0
        use_cached_faces = (frame_idx % FACE_DETECT_INTERVAL) != 0

        frame, cached_phones, cached_faces, recognized_names = process_frame(
            frame,
            detector,
            recognizer=recognizer,
            phones_cached=cached_phones,
            faces_cached=cached_faces,
            use_cached_phones=use_cached_phones,
            use_cached_faces=use_cached_faces,
        )

        # MARK ATTENDANCE
        for name in recognized_names:
            send_attendance_to_backend(name)

        cv2.imshow("Smart Classroom AI - Phase 3", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
