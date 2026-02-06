# MedSpeak Assistant Backend

This is the Python Flask backend for the MedSpeak Assistant application that handles audio transcription using Deepgram API.

## Setup Instructions

### 1. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure API Key

Update the `DEEPGRAM_API_KEY` in `app.py` with your actual Deepgram API key.

### 3. Run the Backend Server

```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### POST /transcribe
- **Description**: Transcribe audio file
- **Parameters**: 
  - `audio` (file): Audio file to transcribe
  - `language` (optional): Language code (default: 'hi' for Hindi)
- **Response**: JSON with transcript and segments

### GET /health
- **Description**: Health check endpoint
- **Response**: JSON with status

## Supported Audio Formats
- WAV
- MP3
- M4A
- WebM

## Frontend Integration

The frontend automatically connects to the backend at `http://localhost:5000`. Make sure the backend is running before using the frontend application.