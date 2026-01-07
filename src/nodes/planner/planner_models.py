from typing import List

from pydantic import BaseModel, Field


class PlannerItem(BaseModel):
    question : str = Field(description="A specific, researchable question")
    query: str = Field(description="A search-engine-optimized query")


class PlannerResultOutput(BaseModel):
    items: List[PlannerItem] = Field(
        description="research questions and queries"
    )
