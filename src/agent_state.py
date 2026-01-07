from typing import List

from pydantic import BaseModel, Field

from src.nodes.planner.planner_models import PlannerResultOutput
from src.nodes.research.research_models import ResearchResultOutput


class AgentState (BaseModel):
    user_input:str
    planned_items: PlannerResultOutput = None
    current_item_being_researched:int = 0
    research_results: List[ResearchResultOutput] = Field(default_factory=list)
    final_answer:str=None
    research_summary: List[str] =Field(default_factory=list)