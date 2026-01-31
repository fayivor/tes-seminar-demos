"""
Demo 09 — AI Resume Generator
==============================
A web app that takes basic info and generates a professional,
ATS-friendly resume. Works in two modes:

1. AI Mode: Uses OpenAI to generate personalized bullet points
2. Demo Mode: Uses smart templates (no API key needed)

Run: python main.py
Open: http://localhost:8090
"""

import os
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ─── Check for OpenAI API key ────────────────────────────────────────────────
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
AI_MODE = bool(OPENAI_API_KEY)

if AI_MODE:
    try:
        import openai
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        print("✅ AI Mode: Using OpenAI for personalized resume content")
    except ImportError:
        AI_MODE = False
        print("⚠️  openai package not installed. Using Demo Mode.")
else:
    print("ℹ️  Demo Mode: Using smart templates (set OPENAI_API_KEY for AI mode)")


# ─── Smart Template Engine (Demo Mode) ──────────────────────────────────────

# Role-specific bullet point templates
ROLE_TEMPLATES = {
    "software engineer": {
        "summary": "Results-driven {role} with {years}+ years of experience building scalable applications and leading cross-functional teams. Proficient in {skills}. Passionate about writing clean, maintainable code and delivering high-impact solutions.",
        "bullets": [
            "Designed and implemented RESTful APIs serving {scale} daily requests, improving response times by 40%",
            "Led migration from monolithic architecture to microservices, reducing deployment time from hours to minutes",
            "Mentored {mentor_count} junior developers through code reviews and pair programming sessions",
            "Implemented automated testing pipeline achieving 95% code coverage across {repo_count} repositories",
            "Optimized database queries reducing page load times by 60%, improving user retention by 25%",
            "Collaborated with product team to deliver {feature_count} features ahead of schedule"
        ]
    },
    "data analyst": {
        "summary": "Analytical {role} with {years}+ years of experience transforming complex datasets into actionable business insights. Skilled in {skills}. Proven track record of driving data-informed decisions that increase revenue and efficiency.",
        "bullets": [
            "Built automated reporting dashboards using Python and Tableau, saving 20+ hours per week of manual work",
            "Analyzed customer behavior data across {scale} records, identifying trends that increased conversion by 35%",
            "Developed predictive models with 92% accuracy for quarterly revenue forecasting",
            "Created ETL pipelines processing {data_volume} of data daily from 8+ sources",
            "Presented data insights to C-suite executives, influencing $2M+ in strategic investments",
            "Standardized KPI definitions across {team_count} departments, improving cross-team alignment"
        ]
    },
    "project manager": {
        "summary": "Strategic {role} with {years}+ years of experience delivering complex projects on time and within budget. Expertise in {skills}. Known for building high-performing teams and driving organizational efficiency.",
        "bullets": [
            "Managed portfolio of {project_count} concurrent projects with combined budget of $5M+",
            "Reduced project delivery time by 30% through implementation of Agile methodologies",
            "Led cross-functional team of {team_size} members across 3 time zones",
            "Achieved 98% stakeholder satisfaction rate through proactive communication and risk management",
            "Implemented project management tools that improved team productivity by 45%",
            "Delivered {deliverable_count} major product launches with zero critical post-launch issues"
        ]
    },
    "devops engineer": {
        "summary": "Experienced {role} with {years}+ years of expertise in CI/CD, cloud infrastructure, and automation. Proficient in {skills}. Passionate about building reliable, scalable systems and reducing manual operational burden.",
        "bullets": [
            "Built and maintained CI/CD pipelines processing {deploy_count} deployments per week across 12 services",
            "Migrated infrastructure to Kubernetes, achieving 99.99% uptime and 40% cost reduction",
            "Automated infrastructure provisioning with Terraform, reducing setup time from days to 15 minutes",
            "Implemented monitoring and alerting systems covering {metric_count} metrics across production environment",
            "Reduced mean time to recovery (MTTR) from 4 hours to 15 minutes through automated runbooks",
            "Led security hardening initiative, achieving SOC 2 compliance ahead of audit deadline"
        ]
    },
    "marketing manager": {
        "summary": "Creative {role} with {years}+ years of experience driving brand growth and customer acquisition. Skilled in {skills}. Track record of executing data-driven campaigns that deliver measurable ROI.",
        "bullets": [
            "Grew social media following from 5K to {follower_count} through strategic content and engagement campaigns",
            "Managed annual marketing budget of ${budget}K, consistently delivering 3x+ ROI on ad spend",
            "Launched {campaign_count} integrated campaigns across email, social, SEM, and display channels",
            "Increased organic traffic by 150% through SEO optimization and content marketing strategy",
            "Built and led marketing team of {team_size} across content, design, and analytics functions",
            "Developed brand partnerships generating ${revenue}K in co-marketing revenue"
        ]
    },
    "default": {
        "summary": "Dedicated {role} with {years}+ years of experience delivering exceptional results. Proficient in {skills}. Known for strong work ethic, attention to detail, and ability to drive meaningful impact in fast-paced environments.",
        "bullets": [
            "Consistently exceeded performance targets by 20%+ through strategic planning and execution",
            "Collaborated with cross-functional teams of {team_size}+ members to deliver key initiatives on schedule",
            "Streamlined operational processes, reducing manual workload by 35% and improving accuracy",
            "Received recognition for outstanding performance, including {award_count} quarterly achievement awards",
            "Trained and mentored {mentor_count} new team members, accelerating their onboarding by 50%",
            "Led process improvement project that saved the organization $150K+ annually"
        ]
    }
}

EDUCATION_TEMPLATES = {
    "bachelor": "Bachelor of Science in {field}",
    "master": "Master of Science in {field}",
    "phd": "Doctor of Philosophy in {field}",
    "associate": "Associate Degree in {field}",
    "bootcamp": "Professional Certificate in {field}",
    "self-taught": "Self-Directed Learning & Professional Development in {field}"
}


def generate_demo_resume(data):
    """Generate a resume using smart templates (no AI needed)."""
    name = data.get("name", "Your Name")
    email = data.get("email", "email@example.com")
    phone = data.get("phone", "(555) 123-4567")
    location = data.get("location", "New York, NY")
    linkedin = data.get("linkedin", "")
    role = data.get("role", "Professional").strip()
    years = data.get("years", "3")
    skills = data.get("skills", "Communication, Problem Solving, Teamwork")
    company1 = data.get("company1", "Tech Company Inc.")
    title1 = data.get("title1", role)
    company2 = data.get("company2", "Previous Corp.")
    title2 = data.get("title2", f"Junior {role}")
    education_level = data.get("education_level", "bachelor")
    education_field = data.get("education_field", "Computer Science")
    education_school = data.get("education_school", "State University")
    education_year = data.get("education_year", "2020")

    # Find best matching role template
    role_lower = role.lower()
    template = ROLE_TEMPLATES.get("default")
    for key in ROLE_TEMPLATES:
        if key in role_lower:
            template = ROLE_TEMPLATES[key]
            break

    # Generate summary
    summary = template["summary"].format(
        role=role, years=years, skills=skills
    )

    # Generate bullet points with random-looking numbers
    import random
    random.seed(hash(name + role))  # Deterministic but varied per person

    format_vars = {
        "scale": random.choice(["10K+", "50K+", "100K+", "500K+"]),
        "mentor_count": random.randint(3, 8),
        "repo_count": random.randint(10, 30),
        "feature_count": random.randint(5, 15),
        "data_volume": random.choice(["2TB", "5TB", "10TB"]),
        "team_count": random.randint(4, 10),
        "project_count": random.randint(5, 12),
        "team_size": random.randint(8, 25),
        "deliverable_count": random.randint(3, 8),
        "deploy_count": random.choice(["50+", "100+", "200+"]),
        "metric_count": random.choice(["500+", "1000+", "2000+"]),
        "follower_count": random.choice(["50K", "100K", "250K"]),
        "budget": random.choice(["200", "500", "800"]),
        "campaign_count": random.randint(10, 30),
        "revenue": random.choice(["100", "250", "500"]),
        "award_count": random.randint(2, 5),
    }

    bullets_1 = []
    for b in template["bullets"][:4]:
        try:
            bullets_1.append(b.format(**format_vars))
        except KeyError:
            bullets_1.append(b)

    bullets_2 = []
    for b in template["bullets"][2:6]:
        try:
            bullets_2.append(b.format(**format_vars))
        except KeyError:
            bullets_2.append(b)

    # Generate education
    edu_template = EDUCATION_TEMPLATES.get(education_level, EDUCATION_TEMPLATES["bachelor"])
    degree = edu_template.format(field=education_field)

    # Build resume data
    resume = {
        "name": name,
        "email": email,
        "phone": phone,
        "location": location,
        "linkedin": linkedin,
        "summary": summary,
        "experience": [
            {
                "title": title1,
                "company": company1,
                "dates": f"Jan {int(education_year) + int(years) - 1} — Present",
                "bullets": bullets_1
            },
            {
                "title": title2,
                "company": company2,
                "dates": f"Jun {education_year} — Dec {int(education_year) + int(years) - 2}",
                "bullets": bullets_2
            }
        ],
        "education": {
            "degree": degree,
            "school": education_school,
            "year": education_year
        },
        "skills": [s.strip() for s in skills.split(",")],
        "generated_at": datetime.now().strftime("%B %d, %Y at %I:%M %p"),
        "mode": "ai" if AI_MODE else "demo"
    }

    return resume


def generate_ai_resume(data):
    """Generate a resume using OpenAI for personalized content."""
    if not AI_MODE:
        return generate_demo_resume(data)

    try:
        name = data.get("name", "Your Name")
        role = data.get("role", "Professional")
        years = data.get("years", "3")
        skills = data.get("skills", "Communication, Problem Solving")
        company1 = data.get("company1", "Tech Company Inc.")
        company2 = data.get("company2", "Previous Corp.")

        prompt = f"""Generate a professional resume JSON for:
Name: {name}
Target Role: {role}
Years of Experience: {years}
Key Skills: {skills}
Current Company: {company1}
Previous Company: {company2}

Return ONLY valid JSON with this structure:
{{
    "summary": "3 sentence professional summary",
    "experience1_bullets": ["4 achievement-focused bullet points for current role"],
    "experience2_bullets": ["4 achievement-focused bullet points for previous role"]
}}

Rules:
- Start each bullet with a strong action verb
- Include specific metrics and numbers
- Focus on achievements, not responsibilities
- Make it ATS-friendly
- Keep each bullet under 2 lines"""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional resume writer. Return only valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=800
        )

        ai_content = json.loads(response.choices[0].message.content)

        # Build resume using AI content + user data
        resume = generate_demo_resume(data)
        resume["summary"] = ai_content.get("summary", resume["summary"])
        if ai_content.get("experience1_bullets"):
            resume["experience"][0]["bullets"] = ai_content["experience1_bullets"][:4]
        if ai_content.get("experience2_bullets"):
            resume["experience"][1]["bullets"] = ai_content["experience2_bullets"][:4]
        resume["mode"] = "ai"
        return resume

    except Exception as e:
        print(f"AI generation failed: {e}. Falling back to demo mode.")
        return generate_demo_resume(data)


# ─── Routes ──────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Show the resume builder form."""
    return render_template("index.html", ai_mode=AI_MODE)


@app.route("/generate", methods=["POST"])
def generate():
    """Generate a resume from form data."""
    data = request.json

    if AI_MODE:
        resume = generate_ai_resume(data)
    else:
        resume = generate_demo_resume(data)

    return jsonify(resume)


@app.route("/health")
def health():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "mode": "ai" if AI_MODE else "demo",
        "timestamp": datetime.now().isoformat()
    })


if __name__ == "__main__":
    print(f"""
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   📄 AI Resume Generator                                 ║
║                                                          ║
║   Mode: {"🤖 AI (OpenAI)" if AI_MODE else "📋 Demo (Smart Templates)"}{"       " if AI_MODE else "  "}                      ║
║   Open: http://localhost:8090                            ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
""")
    app.run(host="0.0.0.0", port=8090, debug=True)
