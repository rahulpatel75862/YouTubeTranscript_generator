from app.schemas.requests import VideoRequests
from app.services.youtube_service import YouTubeService
from app.agents.action_item_agent import ActionItem as ActionItemAgent
from app.agents.summary_agents import SummaryAgents
from app.schemas.response import (ActionItem as ActionItemResponse, VideoAnalysisResponse)

class Orchestrator:
    def __init__(self):
        self.youtube_services = YouTubeService()
        self.action_agent = ActionItemAgent()
        self.summary_agent = SummaryAgents()

    def analyze_video(self, request: VideoRequests) -> VideoAnalysisResponse:
        transcript = self.youtube_services.process_video(request.videoId)
        summary = self.summary_agent.generate_summary(transcript)
        action_items_text = self.action_agent.generate_action_item(transcript)

        action_items = [
           ActionItemResponse(
               tasks=item.strip("- ").strip()
           )
           for item in action_items_text.split("\n")
           if item.strip()
        ]

        return VideoAnalysisResponse(
            videoId=request.videoId,
            summary=summary,
            action_items=action_items
        )

