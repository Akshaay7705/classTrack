// routes/teacherRoutes.js
const express = require("express");
const { protect, authorize } = require("../middleware/auth");
const ClassModel = require("../models/Class");
const Attendance = require("../models/Attendance");
const PhoneAlert = require("../models/PhoneAlert");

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
router.post("/attendance/mark", protect, authorize("teacher"), async (req, res) => {
  try {
    const { studentId, classId, subject, date, status } = req.body;
    const att = await Attendance.create({
      student: studentId,
      classId,
      subject,
      date: new Date(date),
      status,
    });
    return res.status(201).json({ success: true, data: att });
  } catch (err) {
    console.error("Mark attendance error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

module.exports = router;
