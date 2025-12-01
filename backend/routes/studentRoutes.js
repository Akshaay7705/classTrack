// routes/studentRoutes.js
const express = require("express");
const { protect, authorize } = require("../middleware/auth");
const Student = require("../models/Student");
const Attendance = require("../models/Attendance");

const router = express.Router();

// GET /api/student/me/attendance
router.get("/me/attendance", protect, authorize("student"), async (req, res) => {
  try {
    const student = await Student.findOne({ user: req.user._id });
    if (!student) {
      return res.status(404).json({ success: false, message: "Student not found" });
    }

    const records = await Attendance.find({ student: student._id }).lean();

    // Compute subject-wise percentage
    const stats = {};
    for (const rec of records) {
      const subj = rec.subject;
      if (!stats[subj]) stats[subj] = { present: 0, total: 0 };
      if (rec.status === "present") stats[subj].present++;
      stats[subj].total++;
    }

    const result = Object.entries(stats).map(([subject, s]) => ({
      subject,
      present: s.present,
      total: s.total,
      percentage: s.total > 0 ? (s.present / s.total) * 100 : 0,
    }));

    return res.json({ success: true, data: result });
  } catch (err) {
    console.error("Student attendance error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

module.exports = router;
