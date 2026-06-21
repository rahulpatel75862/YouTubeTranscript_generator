from pydantic import BaseModel, Field
from typing import Annotated

class VideoRequests(BaseModel):
    videoId: Annotated[
        str,
        Field(
            min_length=11,
            max_length=11,
            description="The video id of the you tube video"
        )
    ]

    