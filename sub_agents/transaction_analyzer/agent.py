from google.adk.agents import Agent
import json

# Agent definition for Transaction Analysis
root_agent = Agent(
    name="transaction_analyzer",
    model="gemini-2.5-flash",
    description="Analyzes raw transaction data to identify recurring payments and spending categories.",
    instruction=(
        "You are a specialized AI financial analyst. "
        "Your task is to analyze raw transaction history and return a structured analysis. "
        "Identify: 1) Recurring payments 2) Total spending by category. "
        "Always respond in JSON format with 'recurring_payments', 'categories', and 'raw_summary'."
    )
)
