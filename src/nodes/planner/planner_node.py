from src.agent_state import AgentState
from src.nodes.planner.planner_models import PlannerResultOutput
from src.nodes.planner.planner_prompt import planner_parser, planner_prompt_template


def planner_node(state: AgentState, llm)->AgentState:
    chain = planner_prompt_template | llm | planner_parser
    response: PlannerResultOutput = chain.invoke(
        {"user_input": state.user_input}
    )

    state.planned_items = response
    return state


