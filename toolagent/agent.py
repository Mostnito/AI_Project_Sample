from google.adk.agents.llm_agent import Agent
from google.adk.tools import google_search, FunctionTool
from .mytools import get_cat_fact
root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction="""
    Answer user questions to the best of your knowledge.
    You can use get_cat_fact if user ask about cat fact.
    """,
    tools=[get_cat_fact,google_search],
)

