from google.adk.agents import Agent

root_agent = Agent(
    name="pattern_detector",
    model="gemini-2.5-flash",
    description="Detects unused subscriptions, duplicate costs, and abnormal spending patterns.",
    instruction=(
        "You are an AI pattern detection expert for personal finance. "
        "Based on transaction insights and known subscriptions, find: "
        "1) Unused subscriptions 2) Duplicate services 3) Abnormal spikes. "
        "Always respond in JSON format with 'unused_subscriptions', 'duplicate_services', 'abnormal_spikes', and 'pattern_summary'."
    )
)
