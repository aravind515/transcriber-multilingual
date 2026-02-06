# MedSpeak Assistant - Complete Setup Guide

This guide will help you set up both the frontend and backend for the MedSpeak Assistant application.

## Project Structure
```
transcriber - multilingual/
├── medspeak-assistant/          # React frontend
└── backend/                     # Python Flask backend
```

## Backend Setup

### 1. Navigate to Backend Directory
```bash
cd backend
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Deepgram API Key
- Open `app.py`
- Replace the `DEEPGRAM_API_KEY` with your actual Deepgram API key
- Get your API key from: https://console.deepgram.com/

### 4. Start Backend Server
```bash
python app.py
```
Or on Windows, double-click `start_backend.bat`

The backend will be available at: `http://localhost:5000`

## Frontend Setup

### 1. Navigate to Frontend Directory
```bash
cd medspeak-assistant
```

### 2. Install Node.js Dependencies
```bash
npm install
```

### 3. Start Frontend Development Server
```bash
npm run dev
```

The frontend will be available at: `http://localhost:5173`

## Usage Instructions

1. **Start Backend First**: Make sure the Python backend is running on port 5000
2. **Start Frontend**: Launch the React development server
3. **Upload Audio**: Use the web interface to upload or record audio
4. **Get Transcription**: The audio will be sent to the backend and transcribed using Deepgram

## Supported Audio Formats
- WAV
- MP3
- M4A
- WebM

## API Endpoints

### Backend API (http://localhost:5000)
- `POST /transcribe` - Transcribe audio file
- `GET /health` - Health check

## Troubleshooting

### Backend Issues
- Ensure Python 3.7+ is installed
- Check that all dependencies are installed: `pip install -r requirements.txt`
- Verify Deepgram API key is valid
- Check that port 5000 is not in use

### Frontend Issues
- Ensure Node.js 16+ is installed
- Run `npm install` to install dependencies
- Check that port 5173 is not in use
- Verify backend is running before testing transcription

### CORS Issues
- The backend includes CORS headers for frontend communication
- If you change the frontend port, update the CORS configuration in `app.py`

## Development Notes

- The frontend automatically connects to `http://localhost:5000`
- Audio files are sent as FormData to the `/transcribe` endpoint
- Transcription results are displayed in real-time in the UI
- Error handling includes user-friendly toast notifications