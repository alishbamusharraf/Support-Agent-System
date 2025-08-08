from agents import Agent, OpenAI
from tools.faq_tool import faq

GeneralAgent = Agent(
    name="GeneralAgent",
    model=OpenAI(model="gpt-3.5-turbo"),
    tools=[faq]
)
