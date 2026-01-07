from unittest.mock import MagicMock

from src.agent_state import AgentState
from src.nodes.planner.planner_models import PlannerResultOutput, PlannerItem
from src.nodes.research.research_node import research_node
from src.tests.llm_mocks import research_mock

mock_llm = MagicMock()

mock_llm.return_value = research_mock

def test_research_node():
    state = AgentState(
        user_input="Impact of AI on healthcare",
        planned_items=PlannerResultOutput(
            items=[
                PlannerItem(
                    question="Q1",
                    query="What is the capital of France?",
                ),
                PlannerItem(
                    question="Q2",
                    query="What is the capital of Lebanon?",
                )
            ]
        )

    )

    state = research_node(state, mock_llm)
    assert state.user_input==state.user_input
    assert state.planned_items==state.planned_items
    assert state.current_item_being_researched==1
    assert len(state.research_results)>0
