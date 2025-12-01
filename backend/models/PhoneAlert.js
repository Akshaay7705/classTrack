// models/PhoneAlert.js
const mongoose = require("mongoose");

const phoneAlertSchema = new mongoose.Schema(
  {
    classId: { type: mongoose.Schema.Types.ObjectId, ref: "Class" },
    studentName: { type: String },
    label: { type: String, required: true }, // "SEEING DOWN + PHONE"
    pitch: { type: Number },
    box: { type: [Number] }, // [x1,y1,x2,y2]
    timestamp: { type: Date, default: Date.now },
    resolved: { type: Boolean, default: false }
  },
  { timestamps: true }
);

module.exports = mongoose.model("PhoneAlert", phoneAlertSchema);
