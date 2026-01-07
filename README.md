# LangGraph 101
This project demonstrates how to build an AI workflow using LangGraph. The system accepts a topic from the user, plans structured research paths, gathers information, and produces a coherent final answer.

## Project Overview
The workflow consists of three main nodes:  
1️⃣ Planner Node: Receives a topic, generates 3 research questions and 3 research queries covering different meaningful angles of the topic.  
2️⃣ Research Node: Takes each query individually, performs structured research, and fetches relevant information.  
3️⃣ Answer Node: Aggregates research output and produces one final, well-structured response.

## What This Sample Covers
- Creating a simple Node
- Creating a simple agent while demonstrating edges and conditional edges  
- Managing graph state to allow data to flow between nodes  
- Integrating LLM capability using Groq  
- Using structured output from LLM responses  
- Integrating LangSmith to monitor graph and LLM behavior  
- Adding unit tests for nodes  
- Adding integration tests for the graph  
- Adding end-to-end tests for the entire app  

## Getting Started
### Create and Activate Virtual Environment
python -m venv .venv  
source .venv/bin/activate  

### Install Requirements
pip install -r requirements.txt  

### Run the Application
python main.py  

## Running Tests
pytest  

## Environment Variables
Create a `.env` file in the project root and add the following:  
LANGSMITH_TRACING=true  
LANGSMITH_API_KEY=  
GROQ_API_KEY=  

## Requirements
- Python 3.10+
- Active virtual environment
- Internet connectivity
- Valid API keys

## Notes
- LangSmith tracing is optional but provides valuable monitoring and debugging insights.
- Ensure dependencies are installed inside the virtual environment.

## Support
For questions, improvements, or issues, feel free to reach out or open an issue.
