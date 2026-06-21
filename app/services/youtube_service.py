from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
    CouldNotRetrieveTranscript
)


class YouTubeService:
    def get_transcript(self, videoId: str):
        try:
            api = YouTubeTranscriptApi()

            transcript = api.fetch(videoId, languages=["en", "hi"])
            return transcript

        except TranscriptsDisabled as e:
            raise ValueError("❌ Transcripts are disabled for this video.") from e
        except NoTranscriptFound as e:
            raise ValueError ("❌ No transcript found in the requested languages.") from e
        except VideoUnavailable as e:
            raise ValueError("❌ Video Not available.") from e
        except CouldNotRetrieveTranscript as e:
            raise ValueError("❌ Too Many requests, Try again later.") from e

    def clean_transcript(self,raw_transcript):
        try:
            temp_list = []
            for entry in raw_transcript:
                temp_list.append(entry.text)

            transcript_parts = " ".join(temp_list)
            result = " ".join(transcript_parts.split())
            return result
        except (TypeError, AttributeError) as e:
            raise ValueError(f"❌ Failed to clean the transcript: {e}")

    def validate_transcript(self,transcript):
        try:
            if transcript is None:
                raise ValueError("Transcript is none")
            
            if len(transcript)==0:
                raise ValueError("Transcript is empty")


            for i, entry in enumerate(transcript):
                if not isinstance(entry.text, str):
                    raise TypeError("Transcript should be text")
            return True
        except (TypeError, AttributeError) as e:
            raise ValueError(f"❌ Failed to validate the transcript: {e}")
        


    def process_video(self,videoId):
        try:
            transcript_chunks = self.get_transcript(videoId)
            self.validate_transcript(transcript_chunks)
            transcript = self.clean_transcript(transcript_chunks)
            return transcript
        except Exception as e:
            raise ValueError(f"❌ Error processing video: {e}") from e