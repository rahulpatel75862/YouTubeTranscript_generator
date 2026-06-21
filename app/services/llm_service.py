from openai import OpenAI
from app.config.settings import settings

class LLMService:
    def __init__(self):
        self.client = OpenAI(
            api_key=settings.GEMINI_API_KEY,
            base_url=settings.BASE_URL
        )

    def generate(self, prompt:str):
        try:
            response = self.client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=[
                {
                    'role': "user",
                    "content": prompt
                }
            ],
            max_tokens=settings.MAX_TOKENS,
            temperature=settings.TEMPERATURE
        )

            return self.validate_response(response)
        except Exception as e:
            raise ValueError(f"LLM generation Failed: {e}") from e
    
    
    def validate_response(self, response:str):
        try:
            if not response:
                raise ValueError("Empty Response from Model")
            if not response.choices:
                raise ValueError("No Choices from model")
            content = response.choices[0].message.content
            if not content:
                raise ValueError("Model Returned Empty Content")
            
            return content.strip()
        except Exception as e:
            raise ValueError(f"Response Validation Failed: {e}")


