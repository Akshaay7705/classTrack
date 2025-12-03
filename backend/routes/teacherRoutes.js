// routes/teacherRoutes.js
const express = require("express");
const { protect, authorize } = require("../middleware/auth");
const ClassModel = require("../models/Class");
const Attendance = require("../models/Attendance");
const PhoneAlert = require("../models/PhoneAlert");
const Student = require('../models/Student.js')
const router = express.Router();

// GET /api/teacher/classes
router.get("/classes", protect, authorize("teacher"), async (req, res) => {
  try {
    const classes = await ClassModel.find({ teacher: req.user._id });
    return res.json({ success: true, data: classes });
  } catch (err) {
    console.error("Teacher classes error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

// PUT /api/teacher/class/:id/schedule
router.put("/class/:id/schedule", protect, authorize("teacher"), async (req, res) => {
  try {
    const { schedule } = req.body; // [{subject, dayOfWeek, startTime, endTime}]
    const cls = await ClassModel.findOneAndUpdate(
      { _id: req.params.id, teacher: req.user._id },
      { schedule },
      { new: true }
    );
    if (!cls) {
      return res.status(404).json({ success: false, message: "Class not found" });
    }
    return res.json({ success: true, data: cls });
  } catch (err) {
    console.error("Schedule error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

// GET /api/teacher/alerts/phone?classId=...
router.get("/alerts/phone", protect, authorize("teacher"), async (req, res) => {
  try {
    const { classId } = req.query;
    const query = {};
    if (classId) query.classId = classId;

    const alerts = await PhoneAlert.find(query)
      .sort({ createdAt: -1 })
      .limit(100);
    return res.json({ success: true, data: alerts });
  } catch (err) {
    console.error("Phone alerts error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

// POST /api/teacher/attendance/mark
router.post("/attendance/mark", async (req, res) => {
  try {
    const { studentName, classId, subject } = req.body;

    if (!studentName || !classId || !subject) {
      return res.status(400).json({ message: "Missing fields" });
    }

    // find student by exact name
    const student = await Student.findOne({ name: studentName });

    if (!student) {
      return res.status(404).json({ message: `Student '${studentName}' not found` });
    }

    const today = new Date();

    const record = await Attendance.create({
      student: student._id,
      classId,
      subject,
      date: today,          // FIX 1: valid date
      status: "present",     // FIX 2: required field
    });

    return res.json({
      success: true,
      record
    });

  } catch (err) {
    console.error("Mark attendance error:", err);
    return res.status(500).json({ message: err.message });
  }
});


// GET /api/teacher/current-class?teacherId=xxx
router.get("/current-class", protect, authorize("teacher"), async (req, res) => {
  try {
    const teacherId = req.user._id;

    // Fetch teacher's classes
    const classes = await ClassModel.find({ teacher: teacherId }).lean();

    const now = new Date();
    const currentDay = now.getDay();  // 0-6
    const currentTime = now.toTimeString().slice(0,5); // "HH:MM"

    let activeClass = null;
    let activeSubject = null;

    for (const cls of classes) {
      for (const period of cls.schedule) {
        if (period.dayOfWeek === currentDay) {
          if (period.startTime <= currentTime && currentTime <= period.endTime) {
            activeClass = cls;
            activeSubject = period.subject;
            break;
          }
        }
      }
    }

    if (!activeClass) {
      return res.json({
        active: false,
        message: "No class scheduled right now"
      });
    }

    return res.json({
      active: true,
      classId: activeClass._id,
      className: activeClass.name,
      section: activeClass.section,
      subject: activeSubject
    });
  } catch (err) {
    console.error("current-class error", err);
    return res.status(500).json({ message: "Server error" });
  }
});


module.exports = router;
