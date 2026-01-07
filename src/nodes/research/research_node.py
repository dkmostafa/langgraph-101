
from src.agent_state import AgentState
from src.nodes.research.research_models import ResearchResultOutput
from src.nodes.research.research_prompt import research_prompt_template, research_parser


def research_node(state:AgentState, llm)->AgentState:
    chain = research_prompt_template | llm | research_parser

    current_item_to_research = state.current_item_being_researched
    query_to_search = state.planned_items.items[current_item_to_research].query
    question_to_answer = state.planned_items.items[current_item_to_research].question

    result : ResearchResultOutput = chain.invoke(
        {
            "question": question_to_answer,
            "query": query_to_search,
        }
    )

    return state.model_copy(
        update={
            "research_results": state.research_results + [result],
            "current_item_being_researched": state.current_item_being_researched + 1,
        }
    )
