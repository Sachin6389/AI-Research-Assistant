from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=3,
        max_length=2000
    )


class ResearchResponse(BaseModel):

    success: bool
    question: str
    answer: str