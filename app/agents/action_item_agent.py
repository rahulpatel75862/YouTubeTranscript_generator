from app.services.llm_service import LLMService
from app.config.prompt import ACTION_ITEM_PROMPT

class ActionItem:
    def __init__(self):
        self.llm_service = LLMService()

    def generate_action_item(self, transcript:str)->str:
        try:
            prompt = ACTION_ITEM_PROMPT.format(
                user_transcript = transcript
            )
            action_item = self.llm_service.generate(prompt)
            if len(action_item)==0:
                raise ValueError("Empty Action item")
            return action_item
        except Exception as e:
            raise ValueError(f"Something went wrong: {e}")