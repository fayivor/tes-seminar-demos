"""
Build Your Own AI Chatbot — Like ChatGPT, but YOU built it.
Technology Excellence Services — Seminar Live Demo 04

This app connects to OpenAI's API (the same AI behind ChatGPT)
and wraps it in a beautiful chat interface. If no API key is set,
it runs in demo mode with realistic pre-built responses.
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import httpx
import os
import random

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Your OpenAI API key (optional — works without it in demo mode)
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")

# ---------------------------------------------------------------------------
# Demo mode responses (used when no API key is set)
# These simulate realistic AI responses so the demo always works.
# ---------------------------------------------------------------------------
DEMO_RESPONSES = {
    "default": [
        "That's a great question! In the world of Cloud and DevOps, the key is to start with foundational skills like Linux, networking basics, and one cloud platform (AWS is the most popular). From there, learn Docker for containerization, then move into CI/CD pipelines and Infrastructure as Code with Terraform. Most professionals who follow this path land their first cloud role within 6-12 months.",
        "Great question! The tech industry is booming right now. Here are the top 3 career paths with the highest demand:\n\n1. **Cloud Engineer** ($110K-$160K) — Managing cloud infrastructure on AWS, Azure, or GCP\n2. **DevOps Engineer** ($120K-$170K) — Automating software delivery pipelines\n3. **AI/ML Engineer** ($130K-$200K) — Building intelligent systems and applications\n\nAll three paths are accessible even if you're starting from scratch. The key is structured learning + hands-on projects.",
        "I'd recommend starting with these steps:\n\n**Month 1-2:** Learn Linux basics and computer networking\n**Month 3-4:** Get comfortable with one cloud platform (start with AWS)\n**Month 5-6:** Learn Docker and containerization\n**Month 7-8:** Study CI/CD and automation tools\n**Month 9-10:** Build 3-5 portfolio projects\n**Month 11-12:** Get your first certification (AWS Cloud Practitioner)\n\nThis roadmap has helped hundreds of our students land six-figure remote jobs.",
    ],
    "salary": [
        "Tech salaries are incredibly competitive right now. Here's what I'm seeing in 2025-2026:\n\n| Role | Entry Level | Mid Level | Senior |\n|------|-----------|----------|--------|\n| Cloud Engineer | $90K | $130K | $170K |\n| DevOps Engineer | $95K | $140K | $180K |\n| AI Engineer | $100K | $150K | $200K+ |\n| SRE | $100K | $145K | $190K |\n\nThese are US-based salaries. Remote roles from other countries typically pay 60-80% of these rates, which is still life-changing income in most parts of the world.",
    ],
    "beginner": [
        "Absolutely, you don't need any prior experience! Many of our most successful students started with zero tech background. Here's why:\n\n1. **Cloud computing** didn't exist 15 years ago — everyone learned it from scratch\n2. **DevOps** is about processes and tools, not complex math\n3. **AI tools** are becoming easier to use, not harder\n\nThe most important qualities are:\n- Curiosity and willingness to learn\n- Consistency (30-60 minutes per day)\n- Willingness to build projects, not just watch tutorials\n\nIf you can follow instructions and search Google, you can become a cloud engineer.",
    ],
}


def get_demo_response(message: str) -> str:
    """Pick a relevant demo response based on the user's message."""
    msg = message.lower()

    if any(word in msg for word in ["salary", "pay", "money", "earn", "income", "how much"]):
        return random.choice(DEMO_RESPONSES["salary"])
    elif any(word in msg for word in ["beginner", "start", "no experience", "new", "first", "zero"]):
        return random.choice(DEMO_RESPONSES["beginner"])
    else:
        return random.choice(DEMO_RESPONSES["default"])


# ---------------------------------------------------------------------------
# Chat with real AI (when API key is available)
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """You are a friendly and knowledgeable tech career advisor for
Technology Excellence Services (TES). You help people understand Cloud Computing,
DevOps, and AI career paths.

Keep responses concise (2-3 paragraphs max), use bullet points when helpful,
and always be encouraging. If someone is a complete beginner, reassure them
that these skills are learnable. Include specific salary ranges and job titles
when relevant. Use markdown formatting for readability."""


async def chat_with_ai(message: str) -> str:
    """Call the OpenAI API to get a real AI response."""
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {OPENAI_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "gpt-3.5-turbo",
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": message},
                    ],
                    "max_tokens": 500,
                    "temperature": 0.7,
                },
                timeout=30.0,
            )
            data = response.json()
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"Sorry, I had trouble connecting to the AI. Error: {str(e)}"


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
class ChatMessage(BaseModel):
    message: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    mode = "AI Mode (OpenAI)" if OPENAI_API_KEY else "Demo Mode (No API Key)"
    return templates.TemplateResponse("chat.html", {
        "request": request,
        "mode": mode,
    })


@app.post("/api/chat")
async def chat(msg: ChatMessage):
    if OPENAI_API_KEY:
        response = await chat_with_ai(msg.message)
    else:
        response = get_demo_response(msg.message)

    return {"response": response}


@app.get("/health")
async def health():
    return {"status": "healthy", "mode": "ai" if OPENAI_API_KEY else "demo"}


if __name__ == "__main__":
    import uvicorn
    print("=" * 55)
    print("  Your AI Chatbot is running!")
    print(f"  Mode: {'AI (OpenAI)' if OPENAI_API_KEY else 'Demo (no API key)'}")
    print("  Open http://localhost:8000 in your browser")
    print("=" * 55)
    uvicorn.run(app, host="0.0.0.0", port=8000)
