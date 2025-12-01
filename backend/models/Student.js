// models/Student.js
const mongoose = require("mongoose");

const studentSchema = new mongoose.Schema(
  {
    user: { type: mongoose.Schema.Types.ObjectId, ref: "User", required: true },
    usn: { type: String, required: true, unique: true },
    classId: { type: mongoose.Schema.Types.ObjectId, ref: "Class" },
    photoPath: { type: String } // path to image file if needed
  },
  { timestamps: true }
);

module.exports = mongoose.model("Student", studentSchema);
