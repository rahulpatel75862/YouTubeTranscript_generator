from app.services.llm_service import LLMService
from app.config.prompt import summary_prompt


class SummaryAgents:
    def __init__(self):
        self.llm_service = LLMService()

    def generate_summary(self, transcript:str)->str:
        try:
            prompt = summary_prompt.format(
            user_transcript = transcript
            )

            summary = self.llm_service.generate(prompt)
            if len(summary)==0:
                raise ValueError("Empty Summary")
            return summary
        except Exception as e:
            raise ValueError(f"Error in generate summary: {e}") from e
        

