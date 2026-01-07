from unittest.mock import MagicMock

from src.agent_state import AgentState
from src.graph import build_graph
from src.tests.llm_mocks import planner_mock, research_mock, answer_mock

mock_llm = MagicMock()
mock_llm.side_effect = [
    planner_mock,
    research_mock,
    answer_mock
]

def test_graph():
    graph = build_graph(mock_llm)
    state = AgentState(user_input="Impact of AI on healthcare")
    final_state = graph.invoke(state)
    assert final_state['current_item_being_researched'] == 1
    assert final_state['final_answer']




