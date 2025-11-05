const express = require('express');
const router = express.Router();
const Certificate = require('../../models/CertificateModel.js');
// @route   GET api/certificates/:id
// @desc    Verify a certificate by its ID
// @access  Public
// @route   POST api/certificates
// @desc    Create a new certificate record
// @access  Public (in a real app, this would be protected)
router.post('/', async (req, res) => {
  try {
    const newCertificate = new Certificate({
      certificateId: req.body.certificateId,
      deviceSerial: req.body.deviceSerial,
      deviceModel: req.body.deviceModel, // <-- Add this line
      wipeMethod: req.body.wipeMethod,
    });
    
    const certificate = await newCertificate.save();
    res.json(certificate);
  } catch (err) {
    console.error(err.message);
    res.status(500).send('Server Error');
  }
});
router.get('/:id', async (req, res) => {
  try {
    const certificate = await Certificate.findOne({ certificateId: req.params.id });
    if (!certificate) {
      return res.status(404).json({ msg: 'Certificate not found' });
    }
    res.json(certificate);
  } catch (err) {
    console.error(err.message);
    res.status(500).send('Server Error');
  }
});

module.exports = router;