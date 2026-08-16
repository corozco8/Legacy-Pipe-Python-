# LegacyPipe Gateway 🚀

A high-performance backend API gateway and data translation pipeline built with **Python**, **FastAPI**, and **Asynchronous HTTPX**, designed to normalize legacy structured data formats for modern LLM agent ingestion.

It ingests a legacy flat file, which is unstructured and ambiguous, and translates it into JSON. 

## Overview
Legacy infrastructure such as older mainframes and enterprise nose tend to export messy and unformatted text streams that aren't compatible with modern AI processing loops, making it difficult or impossible to understand it's input.  **LegacyPipe** acts as an intermediary middleware layer that takes in raw legacy data, structures the normalization schema, and securely bridges the payload to asynchronous AI agents for anomaly detection and automated health reporting. 

## Key Architecture & Features
- **FastAPI Core:** Utilizes asynchronous routing to handle high-throughput backend requests with minimal latency.
- **Pydantic Validation:** Strictly types and validates incoming payload structures to prevent malformed data injection.
- **Asynchronous AI Integration:** Leverages `httpx` to execute non-blocking outbound requests to LLM endpoints (OpenAI/Anthropic) for dynamic log inspection.
- **Built-in Interactive Docs:** Automatically generates Swagger UI (`/docs`) for live system health testing and endpoint execution.

## Tech Stack
- **Language:** Python 3.10+
- **Framework:** FastAPI, Uvicorn
- **Networking:** Async HTTPX
- **Data Validation:** Pydantic

## Getting Started Locally

1. **Clone the repository and initiate uvicorn:**
   ```bash
   git clone [https://github.com/corozco8/Legacy-Pipe-Python-.git](https://github.com/corozco8/Legacy-Pipe-Python-.git)
   cd Legacy-Pipe-Python-
   uvicorn main:app --reload
   
2. **Open a second bash terminal window:**
   ```bash
   curl -X POST http://localhost:8000/process-record \
     -H "Content-Type: application/json" \
     -d '{"record_id": "ABC-123", "raw_legacy_text": "PAYMENT 1000.00\nCUSTOMER_05\nBATCH_OK"}'
