from src.agent_state import AgentState
from src.nodes.answer.answer_models import AnswerResultOutput
from src.nodes.answer.answer_prompt import answer_prompt_template, answer_parser

def answer_node(state:AgentState, llm)->AgentState:

    chain = answer_prompt_template | llm | answer_parser

    result : AnswerResultOutput = chain.invoke(
        {
            "research_results":state.research_results
        }
    )

    return state.model_copy(
        update={
            "final_answer": result.answer,
            "research_summary": result.research_summary,
        }
    )

