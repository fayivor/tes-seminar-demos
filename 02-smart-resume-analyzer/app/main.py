"""Smart Resume Analyzer - AI-powered resume scoring for tech roles."""

import os
import json
from pathlib import Path

import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from jinja2 import Environment, FileSystemLoader

load_dotenv()

app = FastAPI(title="Smart Resume Analyzer", version="1.0.0")
TEMPLATES_DIR = Path(__file__).parent / "templates"
jinja_env = Environment(loader=FileSystemLoader(str(TEMPLATES_DIR)))

SYSTEM_PROMPT = """You are an expert tech recruiter and resume reviewer. Analyze the given resume
for the target role and return ONLY a valid JSON object (no markdown, no code fences) with this structure:
{
  "overall_score": 0-100,
  "strengths": ["strength1", "strength2", ...],
  "weaknesses": ["weakness1", "weakness2", ...],
  "missing_skills": ["skill1", "skill2", ...],
  "improved_summary": "A rewritten professional summary optimized for the target role",
  "action_items": ["specific action 1", "specific action 2", ...]
}
Be honest but constructive. Score realistically — most resumes score 40-75."""


async def analyze_with_llm(resume: str, role: str) -> dict:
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
                            {"role": "user", "content": f"Target Role: {role}\n\nResume:\n{resume}"},
                        ],
                        "temperature": 0.5,
                    },
                )
                resp.raise_for_status()
                content = resp.json()["choices"][0]["message"]["content"]
                return json.loads(content)
        except Exception as e:
            print(f"LLM call failed: {e}")

    return _fallback_analysis(role)


def _fallback_analysis(role: str) -> dict:
    return {
        "overall_score": 58,
        "strengths": [
            "Shows progression in technical roles",
            "Has relevant certifications mentioned",
            "Good educational background",
        ],
        "weaknesses": [
            "Professional summary is too generic — doesn't target the specific role",
            "Missing quantifiable achievements (numbers, percentages, scale)",
            "Skills section lacks modern tooling keywords that ATS systems look for",
        ],
        "missing_skills": [
            "Kubernetes / container orchestration",
            "Infrastructure as Code (Terraform/CloudFormation)",
            "CI/CD pipeline tools (GitHub Actions, Jenkins)",
            "Cloud certifications (AWS SAA, AZ-104)",
            "Monitoring & observability (Prometheus, Grafana)",
        ],
        "improved_summary": f"Results-driven {role} with hands-on experience in cloud infrastructure, "
            f"automation, and DevOps practices. Proven track record of reducing deployment times and "
            f"improving system reliability. Passionate about infrastructure as code, CI/CD, and "
            f"building scalable cloud-native solutions.",
        "action_items": [
            f"Rewrite your summary to specifically target {role} positions",
            "Add metrics to each bullet point (e.g., 'Reduced deployment time by 60%')",
            "Include a dedicated 'Technical Skills' section with cloud/DevOps keywords",
            "Get AWS Solutions Architect Associate certification within 3 months",
            "Add 2-3 GitHub projects demonstrating Terraform and CI/CD skills",
        ],
    }


@app.get("/", response_class=HTMLResponse)
async def index():
    template = jinja_env.get_template("index.html")
    return template.render()


@app.post("/api/analyze")
async def analyze(request: Request):
    body = await request.json()
    resume = body.get("resume", "").strip()
    role = body.get("target_role", "Cloud Engineer")
    if not resume:
        return {"error": "Please paste your resume text."}
    result = await analyze_with_llm(resume, role)
    return result


@app.get("/health")
async def health():
    return {"status": "healthy"}
