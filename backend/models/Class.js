// models/Class.js
const mongoose = require("mongoose");

const scheduleSchema = new mongoose.Schema(
  {
    subject: { type: String, required: true },
    dayOfWeek: { type: Number, min: 0, max: 6 }, // 0 = Sunday
    startTime: { type: String }, // "09:00"
    endTime: { type: String }    // "10:00"
  },
  { _id: false }
);

const classSchema = new mongoose.Schema(
  {
    name: { type: String, required: true },      // e.g. "10"
    section: { type: String, required: true },   // e.g. "A"
    teacher: { type: mongoose.Schema.Types.ObjectId, ref: "User" },
    examMode: { type: Boolean, default: false },
    schedule: [scheduleSchema]
  },
  { timestamps: true }
);

module.exports = mongoose.model("Class", classSchema);
