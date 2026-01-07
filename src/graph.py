from langgraph.constants import END, START
from langgraph.graph import StateGraph

from src.agent_state import AgentState
from src.conditional_functions import should_research_node_end
from src.nodes.answer.answer_node import answer_node
from src.nodes.planner.planner_node import planner_node
from src.nodes.research.research_node import research_node


def build_graph(llm):
    graph = StateGraph(AgentState)
    graph.add_node("planner", lambda s: planner_node(s, llm))
    graph.add_node("research", lambda s: research_node(s, llm))
    graph.add_node("answer", lambda s: answer_node(s, llm))

    graph.add_edge(START, "planner")
    graph.add_edge("planner", "research")

    graph.add_conditional_edges(
        "research",
        should_research_node_end,
        {
            "research": "research",
            "end": 'answer',
        },
    )

    graph.add_edge('answer',END)

    return graph.compile()

