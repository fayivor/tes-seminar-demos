# 01 - AI Career Advisor

> GenAI-powered chatbot that provides personalized Cloud, DevOps & AI career guidance using LLM APIs.

**Tech Stack:** Python, FastAPI, OpenAI/Claude API, Docker, Terraform, AWS ECS Fargate

---

## 🎯 Learning Objectives

By building this project, you will learn:

1. **LLM API integration** — Connect to OpenAI/Claude APIs with structured system prompts
2. **Prompt engineering** — Design system prompts that produce consistent, useful career advice
3. **Fallback patterns** — Build applications that work gracefully without an API key (demo mode)
4. **FastAPI development** — Build modern async Python APIs with automatic docs
5. **Containerization** — Package a Python web app with Docker
6. **Cloud deployment** — Deploy to AWS ECS Fargate using Terraform IaC

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│                  Browser                     │
│  ┌──────────────────────────────────────┐   │
│  │  Career Advisor Chat Interface       │   │
│  │  • Background selector               │   │
│  │  • Experience level                   │   │
│  │  • Interest areas                     │   │
│  │  • Markdown-rendered AI response      │   │
│  └──────────────┬───────────────────────┘   │
└─────────────────┼───────────────────────────┘
                  │ POST /api/advice
┌─────────────────▼───────────────────────────┐
│             FastAPI Backend                   │
│  ┌────────────────────────────────────────┐  │
│  │  System Prompt + User Context          │  │
│  │  → OpenAI / Claude API                 │  │
│  │  → OR fallback static response         │  │
│  └────────────────────────────────────────┘  │
└──────────────────────────────────────────────┘
                  │
         (Optional) AWS ECS Fargate
         via Terraform deployment
```

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Works immediately — no API key needed (demo mode)
docker-compose up --build
# Open http://localhost:8000
```

### Option 2: With Real AI (OpenAI API)

```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
docker-compose up --build
```

### Option 3: Run Locally (No Docker)

```bash
python -m venv venv
source venv/bin/activate     # macOS/Linux
# venv\Scripts\activate      # Windows

pip install -r app/requirements.txt
python app/main.py
# Open http://localhost:8000
```

### Option 4: Deploy to AWS

```bash
cd terraform
terraform init
terraform apply -var="api_key=sk-your-openai-key"
# Access via the ALB URL in the output
```

## 📊 What It Does

1. **User provides context**: Background (developer, sysadmin, student, career changer), experience level, and interest areas
2. **AI generates advice**: The system prompt instructs the LLM to act as a senior tech career coach
3. **Structured response**: Career roadmap with recommended certifications, skills to learn, salary expectations, and a 90-day action plan
4. **Demo mode**: Without an API key, returns a realistic pre-built career plan

## 📁 Project Structure

```
01-ai-career-advisor/
├── app/
│   ├── main.py              # FastAPI app with LLM integration + fallback
│   ├── requirements.txt     # Python dependencies
│   └── templates/
│       └── index.html       # Chat interface with Tailwind CSS + marked.js
├── terraform/
│   └── main.tf              # AWS ECS Fargate deployment (VPC, ALB, ECS)
├── Dockerfile               # Python 3.11 container
├── docker-compose.yml       # One-command local setup
├── .env.example             # Environment variable template
└── README.md                # This file
```

## 🔧 Key Skills Demonstrated

| Skill | How It's Used |
|-------|---------------|
| **LLM API Integration** | OpenAI chat completions with system + user messages |
| **Prompt Engineering** | Structured system prompt for career advisor persona |
| **Fallback Pattern** | Demo mode returns realistic data when no API key is set |
| **FastAPI** | Async REST API with Jinja2 templates |
| **Docker** | Multi-stage build with slim Python base |
| **Terraform** | ECS Fargate deployment with ALB, VPC, and IAM roles |
| **Frontend** | Tailwind CSS + marked.js for Markdown rendering |

## 🤖 How the Prompt Engineering Works

The system prompt is designed to produce consistent, actionable career advice:

```
You are a senior technology career advisor specializing in Cloud Computing,
DevOps, and AI/ML careers. Provide specific, actionable advice including:
- Recommended learning path (ordered by priority)
- Key certifications to pursue
- Salary expectations by experience level
- A 90-day action plan
```

The user's background, experience, and interests are injected as context, giving the LLM personalized information to work with.

## 🧪 Self-Reflection & Extension Ideas

After completing this project, ask yourself:

- [ ] Can I explain how the system prompt affects the LLM's output?
- [ ] What happens when the API key is missing? How does the fallback work?
- [ ] Could I switch from OpenAI to Claude API? What would change?
- [ ] How does the Terraform deployment handle secrets (API key)?
- [ ] What's the difference between ECS Fargate and EC2 launch type?

### Stretch Goals

1. **Add Claude API support** — Allow switching between OpenAI and Anthropic
2. **Conversation memory** — Remember previous questions in the session
3. **RAG integration** — Add a vector store with real job market data
4. **Streaming responses** — Use SSE to stream the AI response token-by-token
5. **User profiles** — Save career plans and track progress over time
6. **Rate limiting** — Add API rate limits to prevent abuse

## 📚 Related Concepts

- [OpenAI Chat Completions API](https://platform.openai.com/docs/guides/text-generation)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [AWS ECS Fargate](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/AWS_Fargate.html)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
