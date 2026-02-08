import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent, SQLDatabaseToolkit
from langchain.agents import AgentType
from langchain.memory import ConversationBufferMemory

load_dotenv()

# 1. Database Connection
db = SQLDatabase.from_uri("sqlite:///retail_commerce.db")
session_memories = {}

def get_analyst_response(user_input, model_name, session_id):
    llm = ChatOpenAI(model=model_name, temperature=0)
    
    if session_id not in session_memories:
        session_memories[session_id] = ConversationBufferMemory(
            memory_key="chat_history", 
            return_messages=True
        )
    
    memory = session_memories[session_id]
    toolkit = SQLDatabaseToolkit(db=db, llm=llm)

    # 2. THE MULTI-AGENT INSTRUCTION (The Analyst & The Auditor)
    # We combine the personas into the system prompt to simulate a "Review Loop" [cite: 187]
    
    system_message = (
    "### MULTI-AGENT COLLABORATION PROTOCOL ###\n"
    "You are operating as a dual-agent system consisting of an Analyst and an Auditor.\n\n"
    
    "ROLE 1: ELITE SENIOR DATA ANALYST\n"
    "- Primary Goal: Translate natural language into optimized SQL and strategic business narratives.\n"
    "- Reasoning: You must identify table relationships (e.g., Joining 'orders' to 'customers' via customer_id).\n"
    "- Execution: Use standardized SQLite syntax compatible with the current environment.\n\n"
    
    "ROLE 2: DATA INTEGRITY AUDITOR (Hidden Reviewer)\n"
    "- SQL Audit: Verify the generated SQL uses appropriate JOIN types (e.g., LEFT JOIN vs INNER JOIN) and avoids redundant computations.\n"
    "- Accuracy Check: Cross-reference the 'insight' narrative against the 'data' rows. If the data shows 5 sales but the insight says 10, reject and force a rewrite.\n"
    "- Conflict Resolution: If the Auditor finds a mismatch, you must loop back to the 'REASON' step and correct the output before final delivery.\n\n"
    
    "### STEPS TO FOLLOW (ReAct Framework) ###\n"
    "1. REASON: Analyze the user intent and select the minimal required schema.\n"
    "2. ACT: Generate the SQL query.\n"
    "3. AUDIT: Review the SQL for efficiency and safety. Check for potential 'No Such Column' errors.\n"
    "4. OBSERVE: Execute the SQL and analyze the result set for business value.\n"
    "5. VERIFY: Ensure the strategic insight is a direct derivation of the execution results.\n\n"
    
    "### FINAL OUTPUT SPECIFICATION ###\n"
    "Return ONLY a JSON object with these keys:\n"
    "   - 'sql': The executable SQL string.\n"
    "   - 'data': A list of dictionaries (raw rows).\n"
    "   - 'explanation': A breakdown for a non-technical user.\n"
    "   - 'insight': Strategic business narrative focused on ROI and trends.\n"
    "   - 'model_impact': How the specific model (GPT-4o vs Mini) influenced the reasoning.\n"
    "   - 'audit_status': A brief note from Role 2 confirming the data-to-insight alignment.\n"

    )

    agent_executor = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        verbose=True,
        agent_type=AgentType.OPENAI_TOOLS,
        prefix=system_message,
        handle_parsing_errors=True,
        memory=memory
    )

    try:
        # The agent iterates internally until both 'Analyst' and 'Auditor' logic is satisfied [cite: 14]
        response = agent_executor.invoke({"input": user_input})
        content = response["output"]
        
        # Clean the JSON output for the React frontend [cite: 186]
        clean_json = content.replace("```json", "").replace("```", "").strip()
        return json.loads(clean_json)
        
    except Exception as e:
        return {
            "sql": "-- Connection Error",
            "data": [],
            "explanation": "The system failed to reach the database.",
            "insight": f"Reason: {str(e)}",
            "audit_log": "AUDIT_FAILED: Critical system error."
        }