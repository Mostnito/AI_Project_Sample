from google.adk.agents.llm_agent import Agent
from .prompt import prompt
root_agent = Agent(
    model='gemini-2.5-flash',
    name='Mostnito',
    description='A helpful assistant for user questions.',
    instruction=prompt,
)
