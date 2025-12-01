// routes/adminRoutes.js
const express = require("express");
const { protect, authorize } = require("../middleware/auth");
const Student = require("../models/Student");
const ClassModel = require("../models/Class");
const ExamAlert = require("../models/ExamAlert");

const router = express.Router();

// POST /api/admin/student  (add new student)
router.post("/student", protect, authorize("admin"), async (req, res) => {
  try {
    const { userId, usn, classId } = req.body;

    const student = await Student.create({
      user: userId,
      usn,
      classId,
    });

    return res.status(201).json({ success: true, data: student });
  } catch (err) {
    console.error("Add student error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

// GET /api/admin/exam-alerts
router.get("/exam-alerts", protect, authorize("admin"), async (req, res) => {
  try {
    const alerts = await ExamAlert.find({})
      .sort({ createdAt: -1 })
      .limit(100)
      .populate("classId", "name section");
    return res.json({ success: true, data: alerts });
  } catch (err) {
    console.error("Exam alerts error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

// PUT /api/admin/class/:id/exam-mode
router.put(
  "/class/:id/exam-mode",
  protect,
  authorize("admin"),
  async (req, res) => {
    try {
      const { examMode } = req.body;
      const cls = await ClassModel.findByIdAndUpdate(
        req.params.id,
        { examMode },
        { new: true }
      );
      if (!cls) {
        return res.status(404).json({ success: false, message: "Class not found" });
      }
      return res.json({ success: true, data: cls });
    } catch (err) {
      console.error("Exam mode error:", err.message);
      return res.status(500).json({ success: false, message: "Server error" });
    }
  }
);

module.exports = router;
