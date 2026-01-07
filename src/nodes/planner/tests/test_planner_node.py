from unittest.mock import MagicMock


from src.agent_state import AgentState
from src.nodes.planner.planner_node import planner_node
from src.tests.llm_mocks import planner_mock

mock_llm = MagicMock()

mock_llm.return_value = planner_mock
def test_planner_node():
    state = AgentState(user_input="Impact of AI on healthcare")
    new_state = planner_node(state, mock_llm)
    assert len(new_state.planned_items.items)==1