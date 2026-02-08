import os
import json
import re
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent, SQLDatabaseToolkit
from langchain.agents import AgentType
from langchain_community.chat_message_histories import SQLChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

# 1. Database Connection
db_path = "retail_commerce.db"
if not os.path.exists(db_path):
    raise FileNotFoundError(f"Database not found: {db_path}")
db = SQLDatabase.from_uri(f"sqlite:///{db_path}")

# Persistent chat memory stored in a separate SQLite database
MEMORY_DB_URI = "sqlite:///chat_memory.db"

def get_session_history(session_id: str) -> SQLChatMessageHistory:
    """Get or create a persistent chat history for the given session."""
    return SQLChatMessageHistory(
        session_id=session_id,
        connection=MEMORY_DB_URI,
    )

def get_analyst_response(user_input, model_name, session_id):
    llm = ChatOpenAI(model=model_name, temperature=0)
    
    history = get_session_history(session_id)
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
        agent_type=AgentType.OPENAI_FUNCTIONS,
        prefix=system_message,
        handle_parsing_errors=True,
    )

    # Build contextual input by prepending chat history from the persistent database
    past_messages = history.messages
    if past_messages:
        history_text = "\n".join(
            f"{'User' if isinstance(msg, HumanMessage) else 'Assistant'}: {msg.content}"
            for msg in past_messages
        )
        contextual_input = (
            f"Previous conversation:\n{history_text}\n\n"
            f"Current question: {user_input}"
        )
    else:
        contextual_input = user_input

    try:
        # The agent iterates internally until both 'Analyst' and 'Auditor' logic is satisfied [cite: 14]
        response = agent_executor.invoke({"input": contextual_input})
        
        # Persist both messages to the database
        history.add_message(HumanMessage(content=user_input))
        history.add_message(AIMessage(content=response["output"]))
        
        print(f"\n[AUDITOR_REVIEW_PHASE]\nRaw Content: {response['output'][:500]}...")

        # Robust JSON parsing: try raw first, then strip markdown fences, then regex extract
        raw_output = response["output"].strip()
        parsed = None
        for attempt in [
            raw_output,
            raw_output.replace("```json", "").replace("```", "").strip(),
        ]:
            try:
                parsed = json.loads(attempt)
                break
            except json.JSONDecodeError:
                continue

        if parsed is None:
            # Last resort: extract the first JSON object via regex
            match = re.search(r'\{[\s\S]*\}', raw_output)
            if match:
                parsed = json.loads(match.group())
            else:
                raise ValueError("Could not extract valid JSON from agent response.")

        print(f"[AUDIT_SUCCESS] Status: {parsed.get('audit_status')}")
        
        return parsed    
        
    except Exception as e:
        print(f"[CRITICAL_FAILURE] Error: {str(e)}")
        return {
            "sql": "-- Connection Error",
            "data": [],
            "explanation": "The system failed to reach the database.",
            "insight": f"Reason: {str(e)}",
            "model_impact": "N/A",
            "audit_status": "AUDIT_FAILED: Critical system error."
        }