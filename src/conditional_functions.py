from src.agent_state import AgentState


def should_research_node_end(state: AgentState)->str:

    if state.current_item_being_researched < len(state.planned_items.items):
        return "research"
    else:
        return "end"


