from fastapi import FastAPI
from pydantic import BaseModel
from agent import get_analyst_response # We'll build this next 

app = FastAPI()

class QueryRequest(BaseModel):
    question: str
    model_name: str
    session_id: str

@app.post("/ask")
async def ask_buddy(req: QueryRequest):
    # This calls the LangChain agent with the chosen model [cite: 174, 179]
    # The agent returns a JSON with: sql, explanation, data, insight [cite: 41-43]
    result = get_analyst_response(req.question, req.model_name, req.session_id)
    return {"output": result}