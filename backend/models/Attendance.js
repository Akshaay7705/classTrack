// models/Attendance.js
const mongoose = require("mongoose");

const attendanceSchema = new mongoose.Schema({
  student: { type: mongoose.Schema.Types.ObjectId, ref: "Student", required: true },
  classId: { type: mongoose.Schema.Types.ObjectId, required: true },
  subject: { type: String, required: true },
  
  date: { type: Date, default: Date.now },   // IMPORTANT
  status: { type: String, default: "present" }
});


module.exports = mongoose.model("Attendance", attendanceSchema);
