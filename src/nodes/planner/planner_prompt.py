from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

from src.nodes.planner.planner_models import PlannerResultOutput

planner_parser = PydanticOutputParser(pydantic_object=PlannerResultOutput)

system_message = SystemMessagePromptTemplate.from_template(
    """
             You are a research planning assistant.

Given a user topic, generate exactly three distinct research questions
and one search query per question.

Rules:
- Do not answer the questions.
- Do not include explanations or commentary.
- Questions must be specific, researchable, and non-overlapping.
- Each query must directly support its question and be optimized for web search.

{format_instructions}
"""
)

human_message = HumanMessagePromptTemplate.from_template(
    "{user_input}"
)

planner_prompt_template = ChatPromptTemplate.from_messages(
    [
        system_message,
        human_message
    ]
).partial(
    format_instructions=planner_parser.get_format_instructions()
)

