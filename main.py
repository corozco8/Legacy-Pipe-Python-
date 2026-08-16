import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx  # Modern, asynchronous HTTP client for Python

app = FastAPI(title="LegacyPipe Gateway", version="1.0")

# Define the structure of the incoming request using Pydantic
class LegacySystemPayload(BaseModel):  # Standard Python data validation
    record_id: str
    raw_legacy_text: str

# Mock function simulating cleaning a messy mainframe export
def clean_legacy_data(raw_text: str) -> dict:
    # In a real pipeline, you'd parse fixed-width strings or messy XML here.
    # For now, we strip whitespace and structure it into a clean dictionary.
    cleaned_string = raw_text.strip().replace("\n", " ")
    return {
        "status": "normalized",
        "processed_content": cleaned_string,
        "source": "mainframe_mock_node_4"
    }

@app.post("/process-record")
async def process_legacy_record(payload: LegacySystemPayload):
    try:
        # Step 1: Normalize the messy legacy data
        structured_data = clean_legacy_data(payload.raw_legacy_text)
        
        # Step 2: Prepare prompt for the AI Agent
        prompt = f"Analyze this normalized mainframe record and summarize any anomalies: {structured_data['processed_content']}"
        
        # Step 3: Call an LLM API asynchronously (Using OpenAI as an example)
        # Note: You would set your OPENAI_API_KEY environment variable in real usage.
        api_key = os.getenv("OPENAI_API_KEY", "mock_key_for_testing")
        
        if api_key == "mock_key_for_testing":
            # Fallback simulated response if no live key is plugged in yet
            ai_analysis = "MOCK ANALYSIS: Record processed successfully. No structural anomalies detected."
        else:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={"Authorization": f"Bearer {api_key}"},
                    json={
                        "model": "gpt-4o-mini",
                        "messages": [{"role": "user", "content": prompt}]
                    },
                    timeout=10.0
                )
                result = response.json()
                ai_analysis = result["choices"][0]["message"]["content"]

        # Step 4: Return the final integrated payload
        return {
            "record_id": payload.record_id,
            "normalization_layer": structured_data,
            "agent_insights": ai_analysis
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
