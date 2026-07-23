from groq import Groq
from src.config import GROQ_API_KEY, MODEL_NAME, TEMPERATURE


class ParameterExtractor:
    def __init__(self):
        self.client = Groq(api_key=GROQ_API_KEY)

    def extract(self, prompt: str, snippet: str) -> str:
        messages = [
            {
                "role": "system",
                "content": prompt
            },
            {
                "role": "user",
                "content": snippet
            }
        ]

        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            temperature=TEMPERATURE,
            messages=messages
        )

        return response.choices[0].message.content