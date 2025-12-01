// routes/alertRoutes.js
const express = require("express");
const ClassModel = require("../models/Class");
const PhoneAlert = require("../models/PhoneAlert");
const ExamAlert = require("../models/ExamAlert");

const router = express.Router();

/**
 * Called by Python:
 * POST /api/events/phone-alert
 * body: { classId, studentName, label, pitch, box, timestamp }
 */
router.post("/phone-alert", async (req, res) => {
  try {
    const { classId, studentName, label, pitch, box, timestamp } = req.body;

    const alert = await PhoneAlert.create({
      classId,
      studentName,
      label,
      pitch,
      box,
      timestamp: timestamp ? new Date(timestamp * 1000) : new Date(),
    });

    // If class is in examMode -> also create exam alert
    if (classId) {
      const cls = await ClassModel.findById(classId);
      if (cls && cls.examMode) {
        await ExamAlert.create({
          classId,
          studentName,
          label: "EXAM: " + label,
          pitch,
          box,
          timestamp: timestamp ? new Date(timestamp * 1000) : new Date(),
        });
      }
    }

    return res.status(201).json({ success: true, data: alert });
  } catch (err) {
    console.error("phone-alert error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

/**
 * Optional: direct exam-cheat alert from Python
 * POST /api/events/exam-alert
 */
router.post("/exam-alert", async (req, res) => {
  try {
    const { classId, studentName, label, pitch, box, timestamp } = req.body;
    const alert = await ExamAlert.create({
      classId,
      studentName,
      label,
      pitch,
      box,
      timestamp: timestamp ? new Date(timestamp * 1000) : new Date(),
    });
    return res.status(201).json({ success: true, data: alert });
  } catch (err) {
    console.error("exam-alert error:", err.message);
    return res.status(500).json({ success: false, message: "Server error" });
  }
});

module.exports = router;
