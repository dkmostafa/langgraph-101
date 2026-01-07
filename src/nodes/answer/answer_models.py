from typing import List

from pydantic import BaseModel, Field


class AnswerResultOutput(BaseModel):
    user_input: str = Field(description="The original user question or topic")
    answer: str = Field(description="Synthesized answer based on research results")
    research_summary: List[str] = Field(
        description="Optional summary of individual research results"
    )