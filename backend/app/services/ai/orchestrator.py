import json
from typing import Dict, Any
from app.core.config import settings
from app.services.ai.prompts import TOPIC_ANALYSIS_PROMPT, SCRIPT_GENERATION_PROMPT
import google.generativeai as genai

class AIOrchestrator:
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self._model = None

    @property
    def model(self):
        if self._model is None:
            if not self.api_key:
                raise ValueError("GEMINI_API_KEY is not set in environment or .env file")
            genai.configure(api_key=self.api_key)
            self._model = genai.GenerativeModel('models/gemini-2.0-flash')
        return self._model

    async def analyze_topic(self, topic: str, input_language: str = "en") -> Dict[str, Any]:
        prompt = TOPIC_ANALYSIS_PROMPT.format(topic=topic, input_language=input_language)
        response = self.model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json"
            )
        )
        return json.loads(response.text)

    async def generate_script(self, video_title: str, canonical_language: str = "en") -> Dict[str, Any]:
        prompt = SCRIPT_GENERATION_PROMPT.format(video_title=video_title, canonical_language=canonical_language)
        response = self.model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json"
            )
        )
        return json.loads(response.text)

ai_orchestrator = AIOrchestrator()
