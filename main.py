"""
LegacyPipe for mainframe modernization

take messy flat-file data as input, normalize it, and route it to an LLM for analysis
"""

import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx  # Modern, asynchronous HTTP client for Python


#Creates the FastAPI web instance
app = FastAPI(
    title="LegacyPipe Gateway", 
    version="1.0",
    description="AI-native pipeline for mainframe data modernization"
)

#validates incoming requests and rejects invalid input with error 422
class LegacySystemPayload(BaseModel):  
    record_id: str
    raw_legacy_text: str

#normalize messy mainframe text into structured data (Legacy -> JSON)
def clean_legacy_data(raw_text: str) -> dict:
    #first, remove outer whitespace and collapse new lines into spaces
    cleaned_string = raw_text.strip().replace("\n", " ")
    #return structured JSON with metadata
    return {
        #status and source provides traceability
        "status": "normalized",
        "processed_content": cleaned_string,
        "source": "mainframe_mock_node_4"
    }

#Legacy data -> Normalization -> AI analysis -> JSON
@app.post("/process-record")
async def process_legacy_record(payload: LegacySystemPayload):
    try:
        # Step 1: Normalize the messy legacy data into structured JSON
        structured_data = clean_legacy_data(payload.raw_legacy_text)
        
        # Step 2: Prepare prompt for the AI Agent by providing context and allow to analyze for anomolies
        prompt = f"Analyze this normalized mainframe record and summarize any anomalies: {structured_data['processed_content']}"
        
        # Step 3: Call an LLM API asynchronously (Using OpenAI as an example)
        # Note: You would set your OPENAI_API_KEY environment variable in real usage.
        api_key = os.getenv("OPENAI_API_KEY", "mock_key_for_testing")
        
        if api_key == "mock_key_for_testing":
            # Fallback simulated response if no live key is plugged in yet
            # key not required for local testing
            ai_analysis = "MOCK ANALYSIS: Record processed successfully. No structural anomalies detected."
        else:
            # Real LLM call with timeout for reliability to prevent hanging indefinitely
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={"Authorization": f"Bearer {api_key}"},
                    json={
                        "model": "gpt-4o-mini", # Easy cost efficient model
                        "messages": [{"role": "user", "content": prompt}]
                    },
                    timeout=10.0 # Seconds to timeout
                )
                result = response.json()
                ai_analysis = result["choices"][0]["message"]["content"]

        # Step 4: Return the final integrated payload as JSON object
        return {
            "record_id": payload.record_id,
            "normalization_layer": structured_data,
            "agent_insights": ai_analysis
        }

    # Prevent internal error crashes
    # In production we'd need more such as timeouts, bad API responses and malformed API response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
