"""
Portfolio Generator — Fill in your details, get a professional website.
Technology Excellence Services — Seminar Live Demo 05

Run:
  python generate.py

It asks you 5 questions, then generates a beautiful portfolio website
in the 'output/' folder. Open output/index.html in your browser.
"""

import os

def ask(prompt, default=""):
    """Ask the user a question with an optional default."""
    if default:
        response = input(f"  {prompt} [{default}]: ").strip()
        return response if response else default
    return input(f"  {prompt}: ").strip()


def generate_portfolio():
    print()
    print("=" * 55)
    print("  ✨ Professional Portfolio Generator")
    print("  Answer 5 questions and get a live portfolio website")
    print("=" * 55)
    print()

    # Gather info
    name = ask("Your full name", "John Doe")
    title = ask("Your title/role", "Aspiring Cloud Engineer")
    bio = ask("A short bio (1-2 sentences)", "Passionate about technology and eager to build a career in Cloud & DevOps.")
    skills = ask("Your skills (comma-separated)", "Python, AWS, Docker, Linux, Git")
    email = ask("Your email", "hello@example.com")

    skills_list = [s.strip() for s in skills.split(",")]

    # Generate skill cards HTML
    skill_colors = ["#3b82f6", "#8b5cf6", "#22c55e", "#ef4444", "#f59e0b", "#ec4899", "#06b6d4", "#6366f1"]
    skills_html = ""
    for i, skill in enumerate(skills_list):
        color = skill_colors[i % len(skill_colors)]
        skills_html += f'            <span class="skill" style="background: {color}15; color: {color}; border: 1px solid {color}40;">{skill}</span>\n'

    # Generate HTML
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{name} — Portfolio</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: 'Inter', sans-serif;
            background: #0f172a;
            color: #e2e8f0;
            min-height: 100vh;
        }}

        /* Hero Section */
        .hero {{
            min-height: 70vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 4rem 2rem;
            background: linear-gradient(-45deg, #0f172a, #1e3a5f, #1a1a3e, #0f172a);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
            position: relative;
        }}

        @keyframes gradientShift {{
            0% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
            100% {{ background-position: 0% 50%; }}
        }}

        .avatar {{
            width: 120px;
            height: 120px;
            border-radius: 50%;
            background: linear-gradient(135deg, #3b82f6, #8b5cf6);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: 1.5rem;
            border: 4px solid rgba(255,255,255,0.1);
        }}

        h1 {{
            font-size: clamp(2rem, 5vw, 3.5rem);
            font-weight: 800;
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, #ffffff, #60a5fa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}

        .title {{
            font-size: 1.2rem;
            color: #60a5fa;
            font-weight: 600;
            margin-bottom: 1rem;
        }}

        .bio {{
            font-size: 1rem;
            color: #94a3b8;
            max-width: 500px;
            line-height: 1.6;
            margin-bottom: 2rem;
        }}

        .cta {{
            display: inline-block;
            background: linear-gradient(135deg, #3b82f6, #8b5cf6);
            color: white;
            padding: 0.9rem 2rem;
            border-radius: 0.75rem;
            text-decoration: none;
            font-weight: 700;
            transition: transform 0.2s, box-shadow 0.2s;
            box-shadow: 0 4px 15px rgba(59, 130, 246, 0.3);
        }}

        .cta:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(59, 130, 246, 0.4);
        }}

        /* Skills Section */
        .section {{
            max-width: 700px;
            margin: 0 auto;
            padding: 4rem 2rem;
        }}

        .section h2 {{
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 1.5rem;
            text-align: center;
        }}

        .skills-grid {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.75rem;
            justify-content: center;
        }}

        .skill {{
            padding: 0.5rem 1.25rem;
            border-radius: 9999px;
            font-size: 0.85rem;
            font-weight: 600;
        }}

        /* Projects Section */
        .projects-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.25rem;
        }}

        .project-card {{
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 1rem;
            padding: 1.5rem;
            transition: transform 0.2s, border-color 0.2s;
        }}

        .project-card:hover {{
            transform: translateY(-4px);
            border-color: #3b82f6;
        }}

        .project-card h3 {{
            font-size: 1rem;
            margin-bottom: 0.5rem;
            color: #f1f5f9;
        }}

        .project-card p {{
            font-size: 0.85rem;
            color: #94a3b8;
            line-height: 1.5;
        }}

        .project-tag {{
            display: inline-block;
            font-size: 0.7rem;
            padding: 0.2rem 0.6rem;
            border-radius: 0.25rem;
            background: rgba(59, 130, 246, 0.1);
            color: #60a5fa;
            margin-top: 0.75rem;
            margin-right: 0.3rem;
        }}

        /* Footer */
        .footer {{
            text-align: center;
            padding: 2rem;
            color: #475569;
            font-size: 0.8rem;
            border-top: 1px solid #1e293b;
        }}

        .footer a {{ color: #3b82f6; text-decoration: none; }}
    </style>
</head>
<body>
    <div class="hero">
        <div class="avatar">{name[0].upper()}{name.split()[-1][0].upper() if ' ' in name else ''}</div>
        <h1>{name}</h1>
        <div class="title">{title}</div>
        <p class="bio">{bio}</p>
        <a href="mailto:{email}" class="cta">Get In Touch</a>
    </div>

    <div class="section">
        <h2>Skills & Technologies</h2>
        <div class="skills-grid">
{skills_html}        </div>
    </div>

    <div class="section">
        <h2>Projects</h2>
        <div class="projects-grid">
            <div class="project-card">
                <h3>&#9729;&#65039; Cloud Infrastructure</h3>
                <p>Deployed a scalable web application on AWS using S3, EC2, and CloudFront. Managed infrastructure with Terraform.</p>
                <span class="project-tag">AWS</span>
                <span class="project-tag">Terraform</span>
            </div>
            <div class="project-card">
                <h3>&#128300; CI/CD Pipeline</h3>
                <p>Built an automated deployment pipeline using GitHub Actions. Code pushes trigger tests and deploy to production.</p>
                <span class="project-tag">GitHub Actions</span>
                <span class="project-tag">Docker</span>
            </div>
            <div class="project-card">
                <h3>&#129302; AI Application</h3>
                <p>Created an AI-powered chatbot using Python and the OpenAI API. Deployed as a containerized microservice.</p>
                <span class="project-tag">Python</span>
                <span class="project-tag">OpenAI</span>
            </div>
        </div>
    </div>

    <div class="footer">
        Built with the <a href="https://elevatehub.guru/seminar">TES Portfolio Generator</a> &middot; {name} &copy; 2026
    </div>
</body>
</html>"""

    # Write output
    os.makedirs("output", exist_ok=True)
    output_path = os.path.join("output", "index.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print()
    print("=" * 55)
    print("  🎉 Your portfolio is ready!")
    print(f"  Open this file in your browser:")
    print(f"  → {os.path.abspath(output_path)}")
    print()
    print("  To deploy it to the cloud, run:")
    print("  → Copy output/index.html to the 01-deploy-to-cloud demo")
    print("=" * 55)
    print()


if __name__ == "__main__":
    generate_portfolio()
