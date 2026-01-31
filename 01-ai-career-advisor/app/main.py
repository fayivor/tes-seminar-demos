"""AI Career Advisor - GenAI chatbot for Cloud/DevOps career guidance."""

import os
import json
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader

load_dotenv()

app = FastAPI(title="AI Career Advisor", version="1.0.0")

TEMPLATES_DIR = Path(__file__).parent / "templates"
jinja_env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))

SYSTEM_PROMPT = """You are a senior Cloud & DevOps career advisor with 15+ years of experience.
When a user shares their background, provide a structured response with these sections:

## Recommended Roles
- 3-4 specific job titles with brief explanations

## Salary Expectations
- Realistic USD salary ranges for entry/mid/senior levels

## Certification Path
- 2-3 certifications in priority order with provider, study time, cost

## 90-Day Action Plan
- Week 1-2: Quick wins
- Week 3-4: Foundation building
- Month 2: Skill development
- Month 3: Job search prep

## Key Skills to Develop
- Top 5 technical skills + 2-3 soft skills

Be specific, practical, and encouraging. Use real certification names and realistic timelines."""


async def call_llm(user_message: str) -> str:
    """Call OpenAI or Anthropic API, falling back to static response."""
    api_key = os.getenv("OPENAI_API_KEY", "")
    if api_key:
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                resp = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                    json={
                        "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                        "messages": [
                            {"role": "system", "content": SYSTEM_PROMPT},
                            {"role": "user", "content": user_message},
                        ],
                        "temperature": 0.7,
                        "max_tokens": 2000,
                    },
                )
                resp.raise_for_status()
                return resp.json()["choices"][0]["message"]["content"]
        except Exception as e:
            print(f"OpenAI call failed: {e}")

    return _fallback_response()


def _fallback_response() -> str:
    return """## Recommended Roles
- **Cloud Engineer** – Great entry point, high demand across all industries
- **DevOps Engineer** – Combines development and operations, $130K+ average
- **Site Reliability Engineer (SRE)** – Premium pay, focuses on automation & reliability
- **Platform Engineer** – Emerging role building internal developer platforms

## Salary Expectations
| Role | Entry | Mid | Senior |
|------|-------|-----|--------|
| Cloud Engineer | $85K-$110K | $120K-$155K | $160K-$200K |
| DevOps Engineer | $90K-$120K | $130K-$165K | $170K-$220K |
| SRE | $100K-$130K | $140K-$175K | $180K-$240K |

## Certification Path
1. **AWS Solutions Architect Associate** (~$300, 2-3 months) – Start here
2. **Certified Kubernetes Administrator (CKA)** (~$395, 2 months) – High market value
3. **HashiCorp Terraform Associate** (~$70, 1 month) – Quick win

## 90-Day Action Plan
- **Week 1-2:** Set up AWS free tier, complete Terraform tutorial, deploy first ECS service
- **Week 3-4:** Build CI/CD pipeline with GitHub Actions, containerize an app
- **Month 2:** Study for AWS SAA, build portfolio project, start networking on LinkedIn
- **Month 3:** Take AWS exam, update resume, apply to 5+ roles per week

## Key Skills to Develop
**Technical:** Docker, Kubernetes, Terraform, CI/CD (GitHub Actions), Python
**Soft Skills:** Communication, incident management, technical writing

> *Demo mode – configure OPENAI_API_KEY for personalized AI advice.*"""


@app.get("/", response_class=HTMLResponse)
async def index():
    template = jinja_env.get_template("index.html")
    return template.render()


@app.post("/api/career-advice")
async def career_advice(request: Request):
    body = await request.json()
    background = body.get("background", "").strip()
    experience = body.get("experience_level", "Beginner")
    interests = body.get("interests", [])

    if not background:
        return {"error": "Please provide your background."}

    interests_str = ", ".join(interests) if interests else "Cloud/DevOps"
    user_msg = f"Background: {background}\nExperience: {experience}\nInterests: {interests_str}"

    advice = await call_llm(user_msg)
    return {"advice": advice}


@app.get("/health")
async def health():
    return {"status": "healthy"}
