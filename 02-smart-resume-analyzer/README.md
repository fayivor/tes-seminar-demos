# 02 - Smart Resume Analyzer

> AI-powered resume scoring and improvement engine for Cloud, DevOps & AI roles.

**Tech Stack:** Python, FastAPI, OpenAI API, Docker

---

## 🎯 Learning Objectives

By building this project, you will learn:

1. **Structured LLM output** — Force AI to return JSON with specific fields (scores, arrays, sections)
2. **Document analysis pipeline** — Process unstructured text and extract structured insights
3. **Data visualization** — Build SVG score gauges and color-coded feedback sections
4. **API design** — Create a file-upload endpoint that processes and returns structured data
5. **Demo mode pattern** — Generate realistic sample data when no AI service is available
6. **Containerized microservices** — Package and run the analyzer as a Docker service

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                   Browser                        │
│  ┌────────────────────────────────────────────┐ │
│  │  Resume Upload Interface                    │ │
│  │  • Paste resume text or upload file         │ │
│  │  • Select target role                       │ │
│  │  • Visual score gauge (SVG)                 │ │
│  │  • Color-coded feedback sections            │ │
│  └──────────────────┬─────────────────────────┘ │
└─────────────────────┼───────────────────────────┘
                      │ POST /api/analyze
┌─────────────────────▼───────────────────────────┐
│              FastAPI Backend                      │
│                                                   │
│  1. Receive resume text + target role             │
│  2. Build analysis prompt                         │
│  3. Call LLM API (or use demo fallback)           │
│  4. Parse structured JSON response                │
│  5. Return: score, strengths, weaknesses,         │
│     missing skills, improved summary,             │
│     action items                                  │
└──────────────────────────────────────────────────┘
```

### AI Output Structure

```json
{
  "overall_score": 72,
  "strengths": ["Strong cloud certifications", "Good project descriptions"],
  "weaknesses": ["Missing quantified achievements", "No CI/CD experience listed"],
  "missing_skills": ["Kubernetes", "Terraform", "GitHub Actions"],
  "improved_summary": "Results-driven Cloud Engineer with 5+ years...",
  "action_items": ["Add metrics to project bullets", "Include DevOps tools section"]
}
```

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Works immediately in demo mode
docker-compose up --build
# Open http://localhost:8001
```

### Option 2: With Real AI Analysis

```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
docker-compose up --build
```

### Option 3: Run Locally

```bash
python -m venv venv
source venv/bin/activate     # macOS/Linux
# venv\Scripts\activate      # Windows

pip install -r app/requirements.txt
python app/main.py
# Open http://localhost:8001
```

## 📊 What You'll See

The analyzer provides a comprehensive resume review:

| Section | Description |
|---------|-------------|
| **Overall Score** | 0-100 gauge with color-coded ring (red/yellow/green) |
| **Strengths** | What the resume does well (green section) |
| **Weaknesses** | Areas needing improvement (red section) |
| **Missing Skills** | Key technologies not mentioned for the target role |
| **Improved Summary** | AI-rewritten professional summary |
| **Action Items** | Specific steps to improve the resume |

## 📁 Project Structure

```
02-smart-resume-analyzer/
├── app/
│   ├── main.py              # FastAPI with LLM analysis + structured JSON parsing
│   ├── requirements.txt     # Python dependencies
│   └── templates/
│       └── index.html       # Two-column layout with SVG gauge + feedback cards
├── Dockerfile               # Python 3.11 container
├── docker-compose.yml       # One-command local setup
├── .env.example             # API key template
└── README.md                # This file
```

## 🔧 Key Skills Demonstrated

| Skill | How It's Used |
|-------|---------------|
| **Structured LLM Output** | Forcing JSON response format with specific schema |
| **JSON Parsing** | Extracting and validating AI-generated structured data |
| **SVG Data Viz** | Dynamic score gauge with animated ring |
| **FastAPI File Handling** | Text input processing and analysis pipeline |
| **CSS Grid/Flexbox** | Two-column responsive layout for results |
| **Docker** | Containerized deployment on port 8001 |
| **Fallback Pattern** | Realistic demo data when no API key is configured |

## 🤖 How the Analysis Works

1. **Resume text** is received along with the target role
2. **Prompt construction**: A structured prompt asks the LLM to act as a technical recruiter and return a JSON object
3. **JSON extraction**: The response is parsed to extract the score, strengths, weaknesses, etc.
4. **Visualization**: The frontend renders the score as an SVG gauge and the feedback in color-coded cards
5. **Demo mode**: If no API key, a realistic pre-built analysis is returned for demonstration

### Why Structured Output Matters

In production AI applications, you rarely want free-form text. By constraining the LLM to return JSON with a specific schema, you can:
- Reliably parse the response
- Display data in structured UI components
- Store results in a database
- Compare analyses across resumes

## 🧪 Self-Reflection & Extension Ideas

After completing this project, ask yourself:

- [ ] Can I explain how to force an LLM to return valid JSON?
- [ ] What happens if the LLM returns malformed JSON? How would I handle it?
- [ ] Could I add PDF upload support? What library would I use?
- [ ] How would I batch-analyze multiple resumes?
- [ ] What's the difference between structured output and function calling?

### Stretch Goals

1. **PDF upload** — Use PyPDF2 or pdfminer to extract text from uploaded PDFs
2. **Multiple roles** — Compare the same resume against different target roles
3. **ATS scoring** — Add keyword matching against common ATS requirements
4. **History** — Save past analyses and show improvement over time
5. **Comparison mode** — Analyze two versions of a resume side-by-side
6. **Export** — Generate a PDF report of the analysis

## 📚 Related Concepts

- [OpenAI Structured Outputs](https://platform.openai.com/docs/guides/structured-outputs)
- [FastAPI Request Files](https://fastapi.tiangolo.com/tutorial/request-files/)
- [SVG Circle Progress](https://css-tricks.com/building-progress-ring-quickly/)
- [ATS Resume Optimization](https://www.jobscan.co/blog/ats-resume/)

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
