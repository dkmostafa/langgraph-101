from unittest.mock import MagicMock

from src.agent_state import AgentState
from src.nodes.answer.answer_node import answer_node
from src.nodes.answer.tests.mocks import mock_research_results
from src.tests.llm_mocks import answer_mock

mock_llm = MagicMock()

mock_llm.return_value = answer_mock


def test_answer_node():
    state = AgentState(
        user_input="How does AI impact healthcare?",
        research_results=mock_research_results

    )

    new_state = answer_node(state,mock_llm)
    assert new_state.final_answer


