// models/ExamAlert.js
const mongoose = require("mongoose");

const examAlertSchema = new mongoose.Schema(
  {
    classId: { type: mongoose.Schema.Types.ObjectId, ref: "Class" },
    studentName: { type: String },
    label: { type: String, required: true },  // "EXAM: SEEING DOWN + PHONE"
    pitch: { type: Number },
    box: { type: [Number] },
    timestamp: { type: Date, default: Date.now },
    resolved: { type: Boolean, default: false }
  },
  { timestamps: true }
);

module.exports = mongoose.model("ExamAlert", examAlertSchema);
