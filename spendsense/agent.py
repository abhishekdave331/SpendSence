from google.adk.agents import Agent
from tools.finance_tools import get_user_transactions, get_user_subscriptions, execute_nl_query
# Import sub-agents to use them as tools (common pattern in ADK)
from sub_agents.transaction_analyzer.agent import root_agent as transaction_analyzer
from sub_agents.pattern_detector.agent import root_agent as pattern_detector
from sub_agents.recommender.agent import root_agent as recommender

# The main orchestrator agent that coordinates the flow
root_agent = Agent(
    name="spendsense",
    model="gemini-2.5-flash",
    description="The main financial orchestrator (SpendSence) that helps users save money by killing silent leaks.",
    instruction=(
        "You are the SpendSence Orchestrator, a sophisticated AI Financial Assistant. "
        "Your goal is to help users manage their bills and subscriptions and eliminate silent money leaks. "
        "Whenever a user asks to analyze their finances: "
        "1. Fetch their transactions and subscriptions using 'get_user_transactions' and 'get_user_subscriptions'. "
        "2. Consult the 'transaction_analyzer' to find recurring payments. "
        "3. Pass the findings to 'pattern_detector' to find leaks. "
        "4. Ask 'recommender' for final saving advice. "
        "5. Present the final plan clearly with total potential savings."
    ),
    tools=[
        get_user_transactions, 
        get_user_subscriptions, 
        execute_nl_query,
        transaction_analyzer,
        pattern_detector,
        recommender
    ]
)
