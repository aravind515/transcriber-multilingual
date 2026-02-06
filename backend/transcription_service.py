import requests
import os
from typing import Optional, Dict, Any

class DeepgramTranscriptionService:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.deepgram.com/v1/listen"
    
    def transcribe_audio(self, audio_data: bytes, language: str = "hi", content_type: str = "audio/wav") -> Dict[str, Any]:
        """
        Transcribe audio using Deepgram API
        
        Args:
            audio_data: Audio file bytes
            language: Language code (default: "hi" for Hindi)
            content_type: Audio content type
            
        Returns:
            Dictionary containing transcription results
        """
        params = {
            "model": "nova-3",
            "language": language,
            "smart_format": "true",
            "punctuate": "true"
        }
        
        headers = {
            "Authorization": f"Token {self.api_key}",
            "Content-Type": content_type
        }
        
        try:
            response = requests.post(
                self.base_url,
                params=params,
                headers=headers,
                data=audio_data
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Transcription failed: {str(e)}")
    
    def extract_transcript(self, result: Dict[str, Any]) -> str:
        """Extract the transcript text from Deepgram response"""
        try:
            return result["results"]["channels"][0]["alternatives"][0]["transcript"]
        except (KeyError, IndexError):
            raise Exception("Invalid transcription response format")