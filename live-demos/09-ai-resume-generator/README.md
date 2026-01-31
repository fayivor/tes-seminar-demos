# Demo 09 — AI Generates a Professional Resume

> **What the audience sees:** You type in basic details — name, job title, skills — and within seconds, a beautifully formatted, ATS-friendly resume appears on screen, complete with achievement-focused bullet points and professional formatting. The AI does in 5 seconds what takes most people 3-4 hours.

---

## Watch Me Do It (Live Demo Script)

```bash
# Option A: With Docker
docker-compose up

# Option B: Without Docker
pip install flask
python app/main.py

# Open http://localhost:8090
```

**During the demo:**
1. Click one of the **quick-fill buttons** (e.g., "Software Engineer") to pre-fill the form
2. Click **"Generate My Resume"** — watch it appear instantly
3. Show the audience the professional formatting, bullet points, and skills section
4. Click **"Print / Save as PDF"** to show how easy it is to download
5. Clear the form and fill in a **completely different role** (e.g., "Marketing Manager") to show versatility

**Point out:**
- "Notice every bullet point starts with an action verb and includes specific numbers — that's what recruiters look for"
- "This format is ATS-friendly — it gets past the automated screening that 75% of companies use"
- "Without AI, writing a resume this polished takes 3-4 hours. We just did it in 5 seconds."
- "The skills section automatically formats your skills into clean badges — perfect for scannability"

---

## What Just Happened? (Plain English)

### Why Resumes Matter So Much

Before a human ever reads your resume, a computer scans it first. This is called an **ATS (Applicant Tracking System)** — software that filters out resumes that don't match the job description.

| Statistic | What It Means |
|-----------|--------------|
| **75% of resumes** are rejected by ATS before a human sees them | Your formatting matters as much as your experience |
| **7.4 seconds** average time a recruiter spends reading a resume | You need to make an instant impression |
| **40% of hiring managers** reject resumes with typos | Professional formatting catches fewer errors |
| **3-4 hours** average time to write a good resume from scratch | AI does it in seconds |

### What Makes This Resume Professional?

The generator follows resume best practices used by career coaches:

| Element | Why It Works |
|---------|-------------|
| **Action verb bullet points** | "Designed and implemented..." beats "Responsible for..." |
| **Specific metrics** | "Improved performance by 40%" beats "Improved performance" |
| **Clean formatting** | White background, clear sections, consistent fonts — ATS-friendly |
| **Skills badges** | Easy for recruiters to scan in 7 seconds |
| **Reverse chronological order** | Most recent job first — industry standard |
| **Professional summary** | A 3-sentence pitch at the top grabs attention |

### Two Modes

| Mode | How It Works | When to Use |
|------|-------------|-------------|
| **Demo Mode** | Uses smart templates with role-specific bullet points | No API key needed — great for live demos |
| **AI Mode** | OpenAI generates fully personalized content | Set `OPENAI_API_KEY` for truly custom resumes |

Both modes produce professional-quality results. Demo mode uses carefully crafted templates for 5+ common roles.

---

## Try It Yourself (Step-by-Step)

### What You Need

- **Python 3** and **pip**, OR **Docker**
- **Optional:** An OpenAI API key for AI-powered generation

### Quick Start

```bash
# Clone the project
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/09-ai-resume-generator

# Run it (Demo Mode — no API key needed)
pip install flask
python app/main.py

# Open http://localhost:8090
```

### Enable AI Mode (Optional)

```bash
# Set your OpenAI API key
export OPENAI_API_KEY="sk-your-key-here"

# Install the OpenAI package
pip install flask openai

# Run it
python app/main.py
# You'll see: "✅ AI Mode: Using OpenAI for personalized resume content"
```

### What to Try

1. **Click a quick-fill profile** — See how a Software Engineer resume differs from a Marketing Manager
2. **Enter your own details** — Put in your real name and skills
3. **Try different roles** — Generate resumes for 3+ different careers to compare
4. **Print to PDF** — Click "Print / Save as PDF" to download a real resume
5. **Copy the text** — Click "Copy Text" and paste into a Word doc

---

## Career Connection

Resume building connects directly to AI/ML engineering, one of the fastest-growing fields in tech.

### How Companies Use AI for Hiring

| Company | How They Use AI |
|---------|----------------|
| **LinkedIn** | AI suggests profile improvements and matches you to jobs |
| **Indeed** | AI scores resumes against job descriptions |
| **HireVue** | AI analyzes video interviews |
| **Textio** | AI optimizes job postings for inclusivity |

### Career Paths That Build Tools Like This

| Role | Average Salary | What They Build |
|------|---------------|----------------|
| **AI/ML Engineer** | $130K - $200K | AI models that generate and analyze text |
| **Full-Stack Developer** | $100K - $160K | Web apps with AI integrations |
| **Product Manager (AI)** | $120K - $180K | Strategy for AI-powered products |
| **UX Designer** | $90K - $140K | User interfaces for AI tools |
| **Data Scientist** | $100K - $155K | Models that analyze resume effectiveness |

### Skills Demonstrated in This Demo

| Skill | Where You See It |
|-------|-----------------|
| **API Integration** | Connecting to OpenAI's API |
| **Template Engine** | Smart templates with role-specific content |
| **Web Development** | Flask backend + responsive HTML/CSS/JS frontend |
| **JSON Processing** | Sending/receiving structured data between frontend and backend |
| **Responsive Design** | Works on mobile and desktop |

---

## Files in This Project

```
09-ai-resume-generator/
├── app/
│   ├── main.py              # Flask backend with AI + template generation
│   ├── requirements.txt     # Flask + OpenAI
│   └── templates/
│       └── index.html       # Resume builder form + preview UI
├── .env.example             # Example environment variables
├── Dockerfile               # Container recipe
├── docker-compose.yml       # One-command startup
└── README.md                # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
