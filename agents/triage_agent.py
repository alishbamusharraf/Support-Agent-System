from agents import Agent, OpenAI

TriageAgent = Agent(
    name="TriageAgent",
    model=OpenAI(model="gpt-3.5-turbo")
)
