import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import get_analyst_response # We'll build this next 

app = FastAPI()

# Allow the frontend (Vite dev server) to call the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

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

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)