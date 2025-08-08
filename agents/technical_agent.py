from agents import Agent, OpenAI
from tools.restart_service_tool import restart_service

TechnicalAgent = Agent(
    name="TechnicalAgent",
    model=OpenAI(model="gpt-3.5-turbo"),
    tools=[restart_service]
)
