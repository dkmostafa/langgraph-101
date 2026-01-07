from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, AIMessagePromptTemplate

from src.nodes.research.research_models import ResearchResultOutput

research_parser = PydanticOutputParser(pydantic_object=ResearchResultOutput)

system_message = SystemMessagePromptTemplate.from_template(
    """
        You are a research assistant.

Your task is to answer exactly one research question using factual,
verifiable information.

Rules:
- Answer only the given question.
- Stay strictly within scope.
- Do not include opinions, speculation, or recommendations.
- Do not reference other questions or future steps.
- Be concise but informative.
- Max sentence length to be a 250 words
- Add the source from where you got the question

{format_instructions}
"""
)

ai_message = AIMessagePromptTemplate.from_template(
    """
    Question:
{question}

Search query:
{query}

    """
)


research_prompt_template = ChatPromptTemplate.from_messages(
    [
        system_message,
        ai_message
    ]
).partial(
    format_instructions=research_parser.get_format_instructions()
)