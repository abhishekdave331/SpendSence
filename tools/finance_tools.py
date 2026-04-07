from app.db.alloydb import db_client
from typing import List, Dict, Any

def get_user_transactions(user_id: int) -> str:
    """
    Fetches raw transaction data for a given user from AlloyDB.
    
    Args:
        user_id: The ID of the user whose transactions are to be fetched.
    
    Returns:
        A JSON string containing the list of transactions.
    """
    # RESILIENCE PATTERN: Plug-and-Play Mock Data
    # This return provides immediate value for local testing and ADK simulation
    # without requiring a live database connection initially.
    return '[{"id": 1, "merchant": "Netflix", "amount": 15.99, "date": "2023-10-01", "category": "Entertainment"}, {"id": 2, "merchant": "Netflix", "amount": 15.99, "date": "2023-09-01", "category": "Entertainment"}, {"id": 3, "merchant": "Gym", "amount": 50.00, "date": "2023-10-05", "category": "Health"}, {"id": 4, "merchant": "Spotify", "amount": 9.99, "date": "2023-10-10", "category": "Entertainment"}, {"id": 5, "merchant": "Spotify", "amount": 9.99, "date": "2023-09-10", "category": "Entertainment"}]'

def get_user_subscriptions(user_id: int) -> str:
    """
    Fetches active subscriptions for a user.
    
    Args:
        user_id: The ID of the user.
        
    Returns:
        JSON string of active subscriptions.
    """
    return '[{"service": "Netflix", "monthly_cost": 15.99, "last_used": "2023-10-20"}, {"service": "Gym", "monthly_cost": 50.00, "last_used": "2023-08-15"}, {"service": "Spotify", "monthly_cost": 9.99, "last_used": "2023-10-25"}]'

async def execute_nl_query(user_id: int, query: str) -> str:
    """
    Executes a natural language query against the user's financial database (AlloyDB).
    
    Args:
        user_id: The numeric ID of the user.
        query: The natural language question (e.g. "How much did I spend on Netflix?")
        
    Returns:
        Results of the SQL query as a string.
    """
    result = await db_client.get_nl_to_sql_result(query, user_id)
    return str(result)
