from pydantic import BaseModel, Field


class ResearchResultOutput(BaseModel):
    question: str = Field(description="The research question being answered")
    query: str = Field(description="The search query used to guide the research")
    result: str = Field(description="A factual, concise answer to the question")
    source:str=Field(description="The result source")