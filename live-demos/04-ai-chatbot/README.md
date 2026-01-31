# Demo 04 — Build Your Own AI Chatbot

> **What the audience sees:** You type a question, an AI answers it in real time — and you just built it yourself. It's like having your own ChatGPT.

---

## Watch Me Do It (Live Demo Script)

```bash
# One command to start your chatbot
docker-compose up

# Open http://localhost:8000
# Click a suggestion like "How do I start a cloud career?"
# Watch the AI respond with personalized career advice 🤖
```

**During the demo, show:**
1. Click a suggestion button → AI responds instantly
2. Type a custom question → AI gives a detailed answer
3. Show the code (`main.py`) — "This is only 60 lines of Python"
4. "Companies pay $130K-$200K for engineers who can build AI apps like this"

---

## What Just Happened? (Plain English)

You just built a **chatbot** — a computer program that can have a conversation with a human.

### How Does AI Actually Work?

Imagine you've read every book, article, and website on the internet. Now someone asks you a question — you'd probably give a pretty good answer, right?

That's basically what AI language models (like ChatGPT) do:

1. **Training:** The AI read billions of pages of text and learned patterns in language
2. **Your question:** You type "How do I start a cloud career?"
3. **Processing:** The AI finds the most relevant patterns from everything it learned
4. **Response:** It generates an answer word by word, based on those patterns

### What Did YOU Build?

```
Your Chatbot
├── A beautiful chat interface (HTML/CSS/JavaScript)
├── A backend server (Python FastAPI)
├── A connection to OpenAI's AI (the same one behind ChatGPT)
└── A system prompt that makes the AI act as a career advisor
```

The **system prompt** is the secret sauce. It's a set of instructions you give the AI:
> "You are a friendly tech career advisor. Help people understand Cloud, DevOps, and AI careers..."

Change this prompt, and the chatbot becomes anything: a fitness coach, a recipe generator, a language tutor, a customer support agent.

### Why This Matters

Every company is adding AI to their products right now. The engineers who can build AI-powered applications are the most in-demand professionals in tech. You just saw how simple the code actually is.

---

## Try It Yourself (Step-by-Step)

### What You Need

1. **Docker Desktop** — Free from [docker.com](https://docs.docker.com/get-docker/)
2. (Optional) An **OpenAI API key** — $5 of credit lasts months for chat usage

### Option A: Demo Mode (No API Key Needed)

```bash
# Clone the repo
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/04-ai-chatbot

# Start the chatbot
docker-compose up

# Open http://localhost:8000
```

The chatbot works immediately with realistic pre-built responses. No API key needed.

### Option B: With Real AI (OpenAI API)

```bash
# 1. Get an API key from https://platform.openai.com/api-keys
# 2. Edit docker-compose.yml and add your key:
#    OPENAI_API_KEY=sk-your-key-here

# 3. Start the chatbot
docker-compose up --build

# Now the chatbot uses real AI to answer any question!
```

### Option C: Run Without Docker

```bash
cd tes-seminar-demos/live-demos/04-ai-chatbot

# Create a virtual environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
# venv\Scripts\activate    # Windows

# Install dependencies
pip install -r app/requirements.txt

# Run the app
python app/main.py
# Open http://localhost:8000
```

---

## How the Code Works (Simplified)

The entire chatbot is about **60 lines of Python**. Here's the key part:

```python
# 1. The user sends a message
@app.post("/api/chat")
async def chat(msg: ChatMessage):

    # 2. We send it to OpenAI's API
    response = await client.post(
        "https://api.openai.com/v1/chat/completions",
        json={
            "model": "gpt-3.5-turbo",
            "messages": [
                {"role": "system", "content": "You are a career advisor..."},
                {"role": "user", "content": msg.message},
            ],
        },
    )

    # 3. We return the AI's response to the browser
    return {"response": response}
```

That's it. Send a message → AI responds → show the response. The rest is just the chat interface (HTML/CSS).

---

## Career Connection

AI engineering is the **fastest growing** and **highest paying** field in tech right now.

| Role | Average Salary | What They Build |
|------|---------------|----------------|
| **AI Engineer** | $130,000 - $200,000/year | Chatbots, AI assistants, intelligent apps |
| **ML Engineer** | $140,000 - $210,000/year | Recommendation engines, prediction models |
| **Prompt Engineer** | $100,000 - $150,000/year | Craft instructions for AI models |
| **Full-Stack + AI** | $120,000 - $170,000/year | Web apps with AI features (like this one!) |

### Skills You Just Saw

- **OpenAI API** — The most popular AI service (powers ChatGPT)
- **Prompt engineering** — Writing instructions that control AI behavior
- **FastAPI** — Modern Python web framework (fast, simple, popular)
- **Frontend chat UI** — Real-time messaging interface
- **Docker** — Containerized deployment

### Companies Using This Exact Pattern

Every one of these companies has chatbots built the same way:
- **Customer support:** Zendesk AI, Intercom, Drift
- **Search:** Perplexity, You.com, Bing Chat
- **Productivity:** Notion AI, Grammarly, Jasper
- **Developer tools:** GitHub Copilot, Cursor, Replit

---

## Files in This Project

```
04-ai-chatbot/
├── app/
│   ├── main.py              # Chatbot backend (FastAPI + OpenAI API)
│   ├── requirements.txt     # Python dependencies
│   └── templates/
│       └── chat.html        # Chat interface (dark theme, markdown support)
├── Dockerfile               # Container recipe
├── docker-compose.yml       # One-command startup
├── .env.example             # API key template
└── README.md                # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
