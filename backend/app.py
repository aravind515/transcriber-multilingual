from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from transcription_service import DeepgramTranscriptionService

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Language mapping
LANGUAGE_MAP = {
    "english": "en",
    "tamil": "ta",
    "hindi": "hi",
    "telugu": "te",
    "malayalam": "ml",
    "kannada": "kn",
    "marathi": "mr",
    "bengali": "bn",
    "gujarati": "gu",
    "punjabi": "pa",
    "urdu": "ur",
    "spanish": "es",
    "french": "fr",
    "german": "de",
    "italian": "it",
    "portuguese": "pt",
    "japanese": "ja",
    "korean": "ko",
    "chinese": "zh"
}

# Initialize Deepgram service
DEEPGRAM_API_KEY = "a87863d8c5d51c0471c0d3776c36dd7d02a1f3ce"
transcription_service = DeepgramTranscriptionService(DEEPGRAM_API_KEY)

@app.route('/transcribe', methods=['POST'])
def transcribe_audio():
    try:
        # Check if audio file is present
        if 'audio' not in request.files:
            return jsonify({'error': 'No audio file provided'}), 400
        
        audio_file = request.files['audio']
        if audio_file.filename == '':
            return jsonify({'error': 'No audio file selected'}), 400
        
        # Get language parameter and map it
        language_name = request.form.get('language', 'hindi').lower()
        language_code = LANGUAGE_MAP.get(language_name, 'hi')
        
        # Read audio data
        audio_data = audio_file.read()
        
        # Determine content type based on file extension
        filename = audio_file.filename.lower()
        if filename.endswith('.wav'):
            content_type = 'audio/wav'
        elif filename.endswith('.mp3'):
            content_type = 'audio/mpeg'
        elif filename.endswith('.m4a'):
            content_type = 'audio/mp4'
        elif filename.endswith('.webm'):
            content_type = 'audio/webm'
        else:
            content_type = 'audio/wav'  # default
        
        # Transcribe audio
        result = transcription_service.transcribe_audio(audio_data, language_code, content_type)
        transcript = transcription_service.extract_transcript(result)
        
        # Format response for frontend
        response = {
            'transcript': transcript,
            'language': language_code,
            'segments': [
                {
                    'id': '1',
                    'speaker': 'patient',
                    'text': transcript,
                    'timestamp': '00:00:00'
                }
            ]
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)