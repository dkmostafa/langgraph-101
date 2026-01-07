from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import  SystemMessagePromptTemplate, ChatPromptTemplate, \
    AIMessagePromptTemplate

from src.nodes.answer.answer_models import AnswerResultOutput

answer_parser = PydanticOutputParser(pydantic_object=AnswerResultOutput)


system_message = SystemMessagePromptTemplate.from_template(
    """
    You are an intelligent summarizer 
    
    Task:
- You are given multiple research results with the original question , query and the source of the result.
- Synthesize them into one coherent, concise answer and mention the source for each info.
- Do not introduce new information.
- Include the original user_input for context.
- Optionally provide a list of the research results as a summary.
{format_instructions}

"""
)

ai_message = AIMessagePromptTemplate.from_template(
    """
    Research Results:
{research_results}
    """
)

answer_prompt_template = ChatPromptTemplate.from_messages(
    [
        system_message,
        ai_message
    ]
).partial(
    format_instructions=answer_parser.get_format_instructions()
)
