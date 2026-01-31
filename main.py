from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from groq import Groq
import os
import re
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
app = FastAPI()

# Enable CORS for frontend communication to avoid browser blocks
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Groq client with API key from .env
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class CodeReviewRequest(BaseModel):
    code: str
    language: str
    focus_areas: list

@app.get("/", response_class=HTMLResponse)
async def serve_login():
    """Serves the initial login page at the root URL """
    try:
        # Matches your project structure: backend and frontend are siblings
        with open("../frontend/login.html", "r", encoding='utf-8') as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>login.html not found. Check project structure.</h1>")

@app.get("/app", response_class=HTMLResponse)
async def serve_tool():
    """Serve the tool page after login"""
    try:
        with open("../frontend/index.html", "r", encoding='utf-8') as f:
            return HTMLResponse(content=f.read())
    except FileNotFoundError:
        return HTMLResponse(content="<h1>index.html not found. Check project structure.</h1>")

@app.post("/api/review")
async def review_code(request: CodeReviewRequest):
    """Review code using Groq API and Llama 3.3 70B"""
    if not request.code.strip():
        # Validate that the code input is not empty
        raise HTTPException(status_code=400, detail="Code cannot be empty")
    
    # Format user-selected focus areas for the prompt
    focus_str = ", ".join(request.focus_areas)
    
    # Construct the expert persona prompt
    prompt = (
        f"You are an expert code reviewer with 15+ years of experience. "
        f"Analyze this {request.language} code focusing on {focus_str}. "
        f"Provide a structured review with these exact sections: "
        f"### Critical Issues, ### High Priority, ### Medium Priority, and ### Low Priority. "
        f"\n\nCode:\n{request.code}"
    )

    # Execute ultra-fast LLM inference via Groq
    response = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="llama-3.3-70b-versatile", # Defined model
        temperature=0.3, # Generation settings
        max_tokens=2000, # Generation settings
        top_p=0.9 # Generation settings
    )
    
    # Return structured review content for frontend rendering
    return {"review": response.choices[0].message.content}

if __name__ == "__main__":
    import uvicorn
    # Start server process on localhost port 8000
    uvicorn.run(app, host="127.0.0.1", port=8000)