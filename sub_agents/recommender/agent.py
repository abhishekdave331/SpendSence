from google.adk.agents import Agent

root_agent = Agent(
    name="recommender",
    model="gemini-2.5-flash",
    description="Provides actionable cost-saving recommendations based on spending patterns.",
    instruction=(
        "You are an AI financial advisor. "
        "Based on pattern insights, generate specific actions (cancel, downgrade, monitor) "
        "with estimated monthly savings and clear reasoning."
    )
)
