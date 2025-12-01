# # # cv_runner.py

# # import cv2
# # from detectors import MultiDetector
# # from phone_logic import process_frame

# # def debug_event_handler(event):
# #     """Temporary event logger (replace with backend API later)."""
# #     print("\n⚠️ EVENT DETECTED:")
# #     print(event)

# # def main():
# #     cap = cv2.VideoCapture(0)
# #     detector = MultiDetector(
# #         phone_model_path="models/yolov8n.pt",
# #         face_model_path="models/yolov8n-face.pt"
# #     )

# #     if not cap.isOpened():
# #         print("❌ Camera not found")
# #         return

# #     print("🎥 Running Smart Classroom CV System... Press 'q' to quit.")

# #     while True:
# #         ret, frame = cap.read()
# #         if not ret:
# #             print("Failed to read frame.")
# #             break

# #         frame = process_frame(frame, detector, on_event=debug_event_handler)

# #         cv2.imshow("Smart Classroom AI", frame)

# #         if cv2.waitKey(1) & 0xFF == ord("q"):
# #             break

# #     cap.release()
# #     cv2.destroyAllWindows()


# # if __name__ == "__main__":
# #     main()



# # cv_runner.py

# import cv2
# from detectors import MultiDetector
# from phone_logic import process_frame

# def debug_event_handler(event):
#     print("\n⚠️ EVENT DETECTED:", event)

# def main():
#     cap = cv2.VideoCapture(0)
#     detector = MultiDetector(
#         phone_model_path="models/yolov8n.pt"  # or yolov11.pt if that works well
#     )

#     if not cap.isOpened():
#         print("❌ Camera not found")
#         return

#     print("🎥 Running Smart Classroom CV System... Press 'q' to quit.")

#     while True:
#         ret, frame = cap.read()
#         if not ret:
#             print("Failed to read frame.")
#             break

#         frame = process_frame(frame, detector, on_event=debug_event_handler)

#         cv2.imshow("Smart Classroom AI", frame)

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
import requests
import time

PHONE_DETECT_INTERVAL = 2   # run YOLO every 5 frames
FACE_DETECT_INTERVAL = 3   # run face_recognition every 2 frames


BACKEND_URL = "http://localhost:5001"   # Node backend URL


def send_event_to_backend(event):
    """
    event = {
        "label": ...,
        "pitch": ...,
        "box": [...],
        "name": <optional> from recognizer
    }
    """

    payload = {
        "classId": "674c3e9c29894a0b74e238eb",   # ← REPLACE with actual Class _id from MongoDB
        "studentName": event.get("name", "Unknown"),
        "label": event["label"],
        "pitch": event["pitch"],
        "box": event["box"],
        "timestamp": time.time()
    }

    try:
        res = requests.post(f"{BACKEND_URL}/api/events/phone-alert",
                            json=payload, timeout=0.25)

        print("📤 Sent event → backend:", res.status_code)

    except Exception as e:
        print("❌ Failed to send alert to backend:", e)


def debug_event_handler(event):
    print("\n⚠️ EVENT DETECTED:", event)


def main():
    cap = cv2.VideoCapture(0)
    detector = MultiDetector(
        phone_model_path="models/yolov8n.pt"  # or yolov11
    )
    recognizer = FaceRecognizer(known_dir="known_faces")  # optional

    if not cap.isOpened():
        print("❌ Camera not found")
        return

    print("🎥 Running Smart Classroom CV (Phase 3)... Press 'q' to quit.")

    frame_idx = 0
    cached_phones = None
    cached_faces = None

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to read frame.")
            break

        frame_idx += 1

        use_cached_phones = (frame_idx % PHONE_DETECT_INTERVAL) != 0
        use_cached_faces = (frame_idx % FACE_DETECT_INTERVAL) != 0

        frame, cached_phones, cached_faces = process_frame(
            frame,
            detector,
            recognizer=recognizer,
            on_event=send_event_to_backend,
            phones_cached=cached_phones,
            faces_cached=cached_faces,
            use_cached_phones=use_cached_phones,
            use_cached_faces=use_cached_faces,
        )

        cv2.imshow("Smart Classroom AI - Phase 3", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
