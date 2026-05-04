import os
import sys
import sqlite3
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

# Fix import path
sys.path.insert(0, os.path.dirname(__file__))

# Load .env manually (no dependency on dotenv finding the right folder)
env_path = os.path.join(os.path.dirname(__file__), ".env")
if os.path.exists(env_path):
    with open(env_path) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, val = line.split("=", 1)
                os.environ[key.strip()] = val.strip().strip('"').strip("'")

api_key = os.environ.get("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

client = OpenAI(api_key=api_key)

from database import run_query
from schema import get_schema

# Initialize FastAPI app
app = FastAPI(title="SQL Report Assistant")

# Enable CORS for local frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class QueryRequest(BaseModel):
    question: str

# Response model
class QueryResponse(BaseModel):
    sql: str
    columns: list
    rows: list
    total: int

@app.get("/schema")
async def get_database_schema():
    """Return the database schema for the frontend."""
    return {"schema": get_schema()}

@app.post("/query")
async def execute_query(request: QueryRequest):
    """
    Convert natural language question to SQL and execute it.
    """
    question = request.question.strip()
    
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    
    try:
        # Get schema
        schema = get_schema()
        
        # Prepare system prompt for GPT
        system_prompt = f"""You are a SQLite SQL expert. Given the schema below and a user question, 
return ONLY a valid SQLite SELECT query. No explanation, no markdown, no backticks, just raw SQL.

Schema:
{schema}"""
        
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            temperature=0,
            max_tokens=500
        )
        
        # Extract SQL from response
        sql = response.choices[0].message.content.strip()
        
        # Clean up SQL if it has markdown backticks
        if sql.startswith("```"):
            sql = sql.split("```")[1]
            if sql.startswith("sql"):
                sql = sql[3:]
            sql = sql.strip()
        
        # Execute the SQL query
        columns, rows, error = run_query(sql)
        
        if error:
            raise HTTPException(status_code=400, detail=f"SQL Error: {error}")
        
        return QueryResponse(
            sql=sql,
            columns=columns,
            rows=rows,
            total=len(rows)
        )
    
    except HTTPException:
        raise
    except Exception as e:
        error_str = str(e)
        if "401" in error_str or "authentication" in error_str.lower():
            raise HTTPException(
                status_code=401, 
                detail="Invalid OpenAI API key"
            )
        elif "429" in error_str or "rate_limit" in error_str.lower():
            raise HTTPException(
                status_code=429, 
                detail="OpenAI API rate limit exceeded"
            )
        else:
            raise HTTPException(
                status_code=500, 
                detail=f"Error: {error_str}"
            )

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
