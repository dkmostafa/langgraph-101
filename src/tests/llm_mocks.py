planner_mock="""
{"items":[{"question":"Q1","query":"QUERY1"}]}
"""

research_mock=    """
    {
    "question": "How does AI impact healthcare?",
    "query": "AI impact healthcare",
    "result": "AI helps in diagnostics, treatment planning, and patient monitoring.",
    "source": "https://example.com/ai-healthcare"
}
"""

answer_mock=   """
{
  "user_input": "How does AI impact healthcare?",
  "answer": "AI significantly enhances healthcare by improving diagnostic accuracy, enabling personalized treatment plans, optimizing hospital workflows, and supporting remote patient monitoring. It helps clinicians make faster and more informed decisions while reducing operational costs.",
  "research_summary": [
    "AI assists doctors in early disease detection through advanced imaging and pattern recognition.",
    "Machine learning enables personalized treatment recommendations based on patient data.",
    "AI-powered automation improves hospital efficiency and reduces administrative workload.",
    "Remote monitoring tools help track chronic conditions and improve patient outcomes."
  ]
}
"""