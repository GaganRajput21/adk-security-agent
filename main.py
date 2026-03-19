from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import SecurityClassifierAgent
import json

app = FastAPI(title="ADK Security Classifier Agent")
agent = SecurityClassifierAgent()

# Define the expected format of the incoming HTTP POST request
class UserRequest(BaseModel):
    prompt: str

@app.post("/analyze")
async def run_agent(request: UserRequest):
    try:
        # Pass the HTTP input to the ADK agent logic
        raw_response = agent.analyze_input(request.prompt)
        
        # Parse the JSON string returned by Gemini into a Python dictionary
        result = json.loads(raw_response)
        
        return {
            "status": "success", 
            "agent_response": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent Execution Failed: {str(e)}")

# A simple health check endpoint for Cloud Run
@app.get("/")
async def health_check():
    return {"status": "Agent is running"}