from app.services.youtube_service import YouTubeService
from app.agents.action_item_agent import ActionItem
from app.agents.summary_agents import SummaryAgents
from app.agents.orchestror import Orchestrator as VideoAnalysisOrchestrator
from app.schemas.requests import VideoRequests

def main():
    try:
        videoId = input("Enter the Video Id: ")
        request = VideoRequests(videoId=videoId)

        orchestrator = VideoAnalysisOrchestrator()

        response = orchestrator.analyze_video(request)

        print("SUMMARY")
        print("=" * 50)

        print(response.summary)

       
        print("=" * 50)

        for item in response.action_items:
            print(f"- {item.tasks}")
    except Exception as e:
        print(
            f"\n❌ Error: {e}"
        )


if __name__ == "__main__":

    main()