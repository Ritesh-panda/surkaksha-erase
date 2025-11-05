const mongoose = require('mongoose');
const CertificateSchema = new mongoose.Schema({
  certificateId: { type: String, required: true, unique: true },
  deviceSerial: { type: String, required: true },
  deviceModel: { type: String }, // <-- Add this line
  wipeMethod: { type: String, required: true },
  timestamp: { type: Date, default: Date.now },
});
module.exports = mongoose.model('Certificate', CertificateSchema);