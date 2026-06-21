from pydantic import BaseModel
from typing import List

class ActionItem(BaseModel):
    tasks : str

class VideoAnalysisResponse(BaseModel):
    videoId : str
    summary : str
    action_items : List[ActionItem]