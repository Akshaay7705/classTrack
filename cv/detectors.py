
# # detectors.py
# import numpy as np
# from ultralytics import YOLO
# import supervision as sv


# class MultiDetector:
#     def __init__(
#         self,
#         phone_model_path="models/yolov8n.pt",  # change if needed
#         person_class_id=0,
#         phone_class_id=67,
#     ):
#         self.phone_model = YOLO(phone_model_path)
#         self.person_class_id = person_class_id
#         self.phone_class_id = phone_class_id
#         self.person_tracker = sv.ByteTrack()

#     def detect_persons_and_phones(self, frame):
#         """
#         returns: persons, phones
#         persons = list of (x1,y1,x2,y2)
#         phones  = list of (x1,y1,x2,y2)
#         """
#         res = self.phone_model(frame, verbose=False, conf=0.25, imgsz=960)[0]
#         det = sv.Detections.from_ultralytics(res)

#         tracked = self.person_tracker.update_with_detections(det)

#         persons = []
#         for xyxy, cls_id in zip(tracked.xyxy, tracked.class_id):
#             if int(cls_id) == self.person_class_id:
#                 x1, y1, x2, y2 = map(int, xyxy)
#                 persons.append((x1, y1, x2, y2))

#         phones = []
#         if res.boxes is not None:
#             for box in res.boxes:
#                 cls_id = int(box.cls[0])
#                 if cls_id == self.phone_class_id:
#                     x1, y1, x2, y2 = map(int, box.xyxy[0].cpu().numpy())
#                     phones.append((x1, y1, x2, y2))

#         return persons, phones


# detectors.py

import numpy as np
from ultralytics import YOLO
import supervision as sv

class MultiDetector:
    def __init__(self, phone_model_path="models/yolov8n.pt", person_class_id=0, phone_class_id=67):
        self.phone_model = YOLO(phone_model_path)
        self.person_tracker = sv.ByteTrack()
        self.person_class_id = person_class_id
        self.phone_class_id = phone_class_id

    def detect_persons_and_phones(self, frame):

        res = self.phone_model(frame, verbose=False, conf=0.25, imgsz=960)[0]
        det = sv.Detections.from_ultralytics(res)

        tracked = self.person_tracker.update_with_detections(det)

        persons = []
        phones = []

        for xyxy, cls_id in zip(tracked.xyxy, tracked.class_id):
            if int(cls_id) == self.person_class_id:
                x1, y1, x2, y2 = map(int, xyxy)
                persons.append((x1, y1, x2, y2))

        if res.boxes is not None:
            for box in res.boxes:
                if int(box.cls[0]) == self.phone_class_id:
                    x1, y1, x2, y2 = map(int, box.xyxy[0].cpu().numpy())
                    phones.append((x1, y1, x2, y2))

        return persons, phones
