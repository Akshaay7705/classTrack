🎓 Smart Classroom AI – Real-Time Monitoring System

This project is an advanced AI-powered classroom monitoring system that uses:

Computer Vision (Python + OpenCV + YOLO)

Head pose estimation (PnP algorithm)

Phone detection

Face recognition (Attendance)

Node.js backend (Express + MongoDB)

REST API for dashboards

It enables teachers and administrators to track:

🧑‍🎓 Student attendance

📱 Phone usage during class

👀 Students looking down (lack of attention)

📝 Exam mode cheating detection

📊 Class performance analytics

⚡ Real-time alerts

🚀 Features
🎦 Computer Vision (Python)

Face detection with 6-point landmarks

3D head pose estimation using solvePnP

Detect "SEEING DOWN", "SEEING DOWN + PHONE", "PHONE UNDER TABLE"

YOLO model for mobile phone detection

Face recognition–based attendance

Optimized frame skipping for 2× performance

🔗 Backend (Node.js)

JWT authentication (Admin / Teacher / Student)

Student registration + photo upload

Class management + schedules

Attendance storage

Real-time event ingestion from Python

Exam-mode logic

Alerts for cheating & phone usage

🗄️ Database (MongoDB)

Users

Students

Classes

Attendance

Phone Alerts

Exam Alerts

🧱 System Architecture
 ┌───────────────────────────────────────────────────────────────┐
 │                          Classroom Camera                      │
 └───────────────────────────────────────────────────────────────┘
                           │
                           ▼
 ┌───────────────────────────────────────────────────────────────┐
 │                   Python CV Engine (cv_runner.py)             │
 │  - YOLO phone detection                                       │
 │  - Face detection (face_recognition)                          │
 │  - 6-point landmark extraction                                │
 │  - Head pose estimation (solvePnP)                            │
 │  - Attendance recognition                                     │
 │  - Sends alerts → Node backend                                │
 └───────────────────────────────────────────────────────────────┘
                           │  HTTP POST
                           ▼
 ┌───────────────────────────────────────────────────────────────┐
 │               Node.js Backend (Express + MongoDB)             │
 │  /api/events/phone-alert                                      │
 │  /api/events/exam-alert                                       │
 │  /api/attendance/mark                                         │
 │  Auth (admin / teacher / student)                             │
 │  Class management                                             │
 │  Attendance reporting                                         │
 └───────────────────────────────────────────────────────────────┘
                           │
                           ▼
 ┌───────────────────────────────────────────────────────────────┐
 │                      React Frontend (Coming Soon)             │
 │  - Teacher dashboard                                          │
 │  - Admin panel                                                │
 │  - Student dashboard                                          │
 │  - Real-time alerts (Socket.IO planned)                       │
 └───────────────────────────────────────────────────────────────┘

📁 Project Structure
Classtrack/
│
├── cv/                      # Python CV engine
│   ├── cv_runner.py
│   ├── detectors.py
│   ├── phone_logic.py
│   ├── face_kp_fr.py
│   ├── head_pose.py
│   ├── recognition.py
│   └── models/             # YOLO and face detection models
│
├── backend/                 # Node.js backend
│   ├── server.js
│   ├── config/db.js
│   ├── .env
│   ├── /models
│   ├── /routes
│   ├── /middleware
│   └── package.json
│
└── frontend/ (coming soon)

🛠️ Setup Instructions
1️⃣ Install Dependencies
Python (Recommended: Python 3.10+)
pip install -r requirements.txt


Required packages:

opencv-python
face_recognition
numpy
requests
ultralytics

Node.js (Backend)
cd backend
npm install

MongoDB

Start MongoDB service:

sudo systemctl start mongod


or on macOS:

brew services start mongodb-community

⚙️ Backend Setup (Node.js)
1. Create .env file
PORT=5000
MONGO_URI=mongodb://localhost:27017/classtrack
JWT_SECRET=supersecretkey
JWT_EXPIRES_IN=7d

2. Start server
npm run dev


Backend runs at:

http://localhost:5000

🎥 Run the CV Engine
cd cv
python3 cv_runner.py


You will see:

🎥 Running Smart Classroom CV (Phase 3)... Press 'q' to quit.
📤 Event sent: 201


Events are automatically uploaded to:

POST /api/events/phone-alert

🔌 Python → Backend Event Example
{
  "classId": "674c3e9c29894a0b74e238eb",
  "studentName": "Unknown",
  "label": "SEEING DOWN + PHONE",
  "pitch": 24.2,
  "box": [120, 50, 290, 280],
  "timestamp": 1706702103.55
}

📡 Important API Endpoints
Auth
POST   /api/auth/login
POST   /api/auth/register
GET    /api/auth/me

Admin
POST   /api/admin/student
PUT    /api/admin/class/:id/exam-mode
GET    /api/admin/exam-alerts

Teacher
GET    /api/teacher/classes
PUT    /api/teacher/class/:id/schedule
GET    /api/teacher/alerts/phone
POST   /api/teacher/attendance/mark

Student
GET    /api/student/me/attendance

Events (from Python)
POST   /api/events/phone-alert
POST   /api/events/exam-alert

🧪 Testing the Backend

Use Postman/Thunder Client.

Example login:

POST http://localhost:5000/api/auth/login

{
  "email": "teacher@example.com",
  "password": "123456"
}


Copy the token → use Bearer <token> in all protected routes.