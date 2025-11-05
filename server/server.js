const express = require('express');
const mongoose = require('mongoose');
const cors = require('cors');
require('dotenv').config();
const app = express();

// Middleware
app.use(cors());
app.use(express.json());

// --- Database Connection ---
const db = process.env.MONGO_URI ||"mongodb+srv://suraksha_user:suraksha_user%401@surakshaerasecluster.nlghcaa.mongodb.net/?retryWrites=true&w=majority&appName=SurakshaEraseCluster"

mongoose.connect(db)
  .then(() => console.log('MongoDB Connected...'))
  .catch(err => console.log(err));

// --- API Routes ---
app.use('/api/certificates', require('./routes/api/certificates'));

const PORT = process.env.PORT || 5000;

app.listen(PORT, () => console.log(`Server is running on port ${PORT}`));