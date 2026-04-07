import asyncpg
import os
from google import genai
from typing import List, Dict, Any

class AlloyDBClient:
    def __init__(self):
        # Read from environment variables with safe fallbacks for local dev/testing
        self.user = os.getenv("DB_USER", "postgres")
        self.password = os.getenv("DB_PASSWORD", "password")
        self.database = os.getenv("DB_NAME", "spendsense")
        self.host = os.getenv("DB_HOST", "localhost")
        self.port = os.getenv("DB_PORT", "5432")
        self.pool = None
        
        # Initialize GenAI client for NL-to-SQL using Gemini reasoning model
        self.ai_client = genai.Client()

    async def connect(self):
        """Initialize the connection pool for AlloyDB."""
        try:
            self.pool = await asyncpg.create_pool(
                user=self.user,
                password=self.password,
                database=self.database,
                host=self.host,
                port=self.port,
            )
            print("Connected to AlloyDB")
        except Exception as e:
            print(f"Warning: Could not connect to AlloyDB (Mock mode active): {e}")

    async def execute_query(self, query: str, *args) -> List[Dict[str, Any]]:
        """Executes a parsed SQL query against structured data."""
        # RESILIENCE PATTERN: Graceful Connection Fallback
        # If the DB pool is not initialized (e.g., missing env vars or network issues),
        # we return a structured mock response instead of crashing the process.
        if not self.pool:
            return [{"mock": "No DB connection. Returning mock output for query execution."}]
            
        async with self.pool.acquire() as connection:
            records = await connection.fetch(query, *args)
            return [dict(record) for record in records]

    def _get_schema_context(self) -> str:
        return """
        Table: transactions (id, user_id, amount, merchant, date, category)
        Table: subscriptions (id, user_id, service, monthly_cost, last_used)
        Table: usage_logs (id, user_id, service, usage_frequency)
        """

    async def get_nl_to_sql_result(self, nl_query: str, user_id: int) -> List[Dict[str, Any]]:
        """Uses Gemini to translate natural language into SQL, then executes it."""
        schema_context = self._get_schema_context()
        prompt = f"""
        Given the following database schema: {schema_context}
        Convert this user request into a strictly valid, read-only PostgreSQL query.
        User Request: "{nl_query}"
        User ID constraint: You MUST filter the query by user_id = {user_id}.
        Target exact matching or simple ILIKE matching. Only return the raw SQL query, no markdown blocks.
        """
        
        try:
            # Step 1: LLM Reasoning to get SQL
            response = self.ai_client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config={'temperature': 0.0}
            )
            
            raw_sql = response.text.replace('```sql', '').replace('```', '').strip()
            
            # Basic validation: ensure it's a SELECT query and not destructive
            if not raw_sql.lower().startswith("select"):
                raise ValueError("Generated query must be a SELECT statement.")
                
            print(f"Executing LLM-generated SQL: {raw_sql}")
            return await self.execute_query(raw_sql)
            
        except Exception as e:
            print(f"Failed NL-to-SQL: {e}")
            return [{"error": "Could not determine exact query from natural language."}]

db_client = AlloyDBClient()
