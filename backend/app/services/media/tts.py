import os
from app.core.config import settings

class TTSService:
    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        self._client = None
        self.use_gtts = not self.api_key

    @property
    def client(self):
        if self._client is None and self.api_key:
            import openai
            self._client = openai.OpenAI(api_key=self.api_key)
        return self._client

    async def generate_audio(self, text: str, output_path: str, voice: str = "alloy"):
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        if self.use_gtts:
            from gtts import gTTS
            tts = gTTS(text=text, lang='en') # Defaulting to en for MVP
            tts.save(output_path)
        else:
            response = self.client.audio.speech.create(
                model="tts-1",
                voice=voice,
                input=text
            )
            response.stream_to_file(output_path)
            
        return output_path

tts_service = TTSService()
