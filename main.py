from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.db.alloydb import db_client
from spendsense.agent import root_agent

app = FastAPI(title="SpendSence")

class AnalyzeRequest(BaseModel):
    user_id: int
    query: str

@app.on_event("startup")
async def startup_event():
    # Initialize the database connection (AlloyDB)
    await db_client.connect()

@app.post("/analyze")
async def analyze_finances(request: AnalyzeRequest):
    """
    Main endpoint for user financial analysis.
    Orchestrates the multi-agent workflow via the Google ADK SpendSense agent.
    """
    try:
        # Pass the user context into the agent query if necessary, 
        # or rely on the agent calling tools that use the context.
        # Here we concatenate the user_id into the query for simplicity in this hub-and-spoke model.
        enriched_query = f"User ID: {request.user_id}. {request.query}"
        
        # Run the ADK Agent (ADK agents can be invoked directly)
        # Note: Depending on the ADK version, you might use agent.run() or just call the agent.
        response = root_agent.run(enriched_query)
        
        # Access the structured data from the response
        # ADK responses typically have a .text attribute or a .model_dump() if it's a structured response.
        return {
            "summary": response.text,
            "agent_response": response.model_dump() if hasattr(response, 'model_dump') else str(response)
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/nl-query")
async def natural_language_query(request: AnalyzeRequest):
    """
    Endpoint strictly for natural language to SQL translation 
    using AlloyDB and Google GenAI.
    """
    try:
        res = await db_client.get_nl_to_sql_result(request.query, request.user_id)
        return {"sql_results": res}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
