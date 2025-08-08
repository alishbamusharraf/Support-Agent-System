from agents import Agent, OpenAI
from tools.refund_tool import refund

BillingAgent = Agent(
    name="BillingAgent",
    model=OpenAI(model="gpt-3.5-turbo"),
    tools=[refund]
)
