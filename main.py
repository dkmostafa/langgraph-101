from llm import get_groq_llm
from src.agent_state import AgentState
from src.graph import build_graph

llm = get_groq_llm()
app = build_graph(llm)


def run():
    initial_state = AgentState(
        user_input='Lebanon'
    )
    final_state = app.invoke(initial_state)
    print(final_state)



run()
