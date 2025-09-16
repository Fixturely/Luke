import openai
from typing import Dict, Any, List
import json
from config import config


class LLMService:
    def __init__(self):
        self.client = openai.OpenAI(api_key=config['OPENAI_API_KEY'])
        self.model = config['OPENAI_MODEL']

    def analyze_question(self, question: str) -> Dict[str, Any]:
        # This will analyze the question and extract entities
        pass
    
    def format_response(self, question: str, data: List[Dict]) -> str:
        # This will format database results into natural language
        pass