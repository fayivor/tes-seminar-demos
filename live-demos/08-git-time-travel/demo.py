#!/usr/bin/env python3
"""
Demo 08 — Git: Never Lose Your Work Again
==========================================
This script runs a complete Git demo automatically.
It creates a project, makes commits, "breaks" code, and shows
how Git lets you travel back in time to fix everything.

Run: python demo.py
"""

import os
import subprocess
import time
import shutil
import sys

# ─── Colors for terminal output ───────────────────────────────────────────────
class Colors:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RESET = "\033[0m"

def print_header(text):
    """Print a big section header."""
    width = 60
    print(f"\n{Colors.HEADER}{'═' * width}")
    print(f"  {Colors.BOLD}{text}")
    print(f"{'═' * width}{Colors.RESET}\n")

def print_step(step_num, text):
    """Print a numbered step."""
    print(f"  {Colors.CYAN}[Step {step_num}]{Colors.RESET} {Colors.BOLD}{text}{Colors.RESET}")

def print_command(cmd):
    """Show a command being run (like typing it)."""
    print(f"\n  {Colors.GREEN}${Colors.RESET} {Colors.YELLOW}{cmd}{Colors.RESET}")
    time.sleep(0.5)

def print_output(text):
    """Show command output."""
    for line in text.strip().split("\n"):
        print(f"  {Colors.DIM}  {line}{Colors.RESET}")

def print_narrator(text):
    """Narrator explanation for the audience."""
    print(f"\n  {Colors.BLUE}💡 {text}{Colors.RESET}")

def print_danger(text):
    """Show something going wrong."""
    print(f"\n  {Colors.RED}⚠️  {text}{Colors.RESET}")

def print_success(text):
    """Show something going right."""
    print(f"\n  {Colors.GREEN}✅ {text}{Colors.RESET}")

def pause(seconds=1.5):
    """Dramatic pause for the audience."""
    time.sleep(seconds)

def run_git(args, cwd):
    """Run a git command and return output."""
    result = subprocess.run(
        ["git"] + args,
        cwd=cwd,
        capture_output=True,
        text=True,
        env={**os.environ, "GIT_AUTHOR_NAME": "Demo User",
             "GIT_AUTHOR_EMAIL": "demo@example.com",
             "GIT_COMMITTER_NAME": "Demo User",
             "GIT_COMMITTER_EMAIL": "demo@example.com"}
    )
    return result.stdout + result.stderr

def write_file(path, content):
    """Write content to a file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)


def main():
    # ─── Setup: Create a fresh demo project ──────────────────────────────────
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.join(script_dir, "my-project")

    # Clean up any previous run
    if os.path.exists(project_dir):
        shutil.rmtree(project_dir)
    os.makedirs(project_dir)

    print(f"""
{Colors.HEADER}{Colors.BOLD}
  ╔══════════════════════════════════════════════════════════╗
  ║                                                          ║
  ║   🕰️  Git — Never Lose Your Work Again                   ║
  ║                                                          ║
  ║   Time Travel for Your Code                              ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝
{Colors.RESET}""")

    pause(2)

    print_narrator("Imagine you're writing a document in Google Docs.")
    print_narrator("You can always click 'Version History' to see every change you made.")
    print_narrator("Git does the SAME THING — but for code. Let's see it in action!\n")
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # ACT 1: Create a project and make your first "save point"
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("ACT 1: Create a Project")

    print_step(1, "Initialize a Git repository (turn on version tracking)")
    print_command("git init my-project")
    run_git(["init", project_dir], script_dir)
    print_output("Initialized empty Git repository in my-project/.git/")
    print_narrator("This creates a hidden .git folder that tracks everything.")
    print_narrator("Think of it as installing a security camera for your code.")
    pause(2)

    # Create the first version of the app
    print_step(2, "Create a simple web app")
    app_v1 = """<!DOCTYPE html>
<html>
<head>
    <title>My Awesome App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 50px auto;
            text-align: center;
            background: #f0f8ff;
        }
        h1 { color: #2c3e50; }
        .feature {
            background: white;
            padding: 15px;
            margin: 10px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
    </style>
</head>
<body>
    <h1>🚀 My Awesome App</h1>
    <p>Version 1.0 — The Beginning</p>

    <div class="feature">
        <h3>✅ Feature 1: User Login</h3>
        <p>Users can sign in securely</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 2: Dashboard</h3>
        <p>See your data at a glance</p>
    </div>
</body>
</html>"""

    write_file(os.path.join(project_dir, "index.html"), app_v1)
    print_command("# Created index.html with 2 features")

    # Show the file
    print(f"""
  {Colors.DIM}  📄 index.html:{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 1: User Login{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 2: Dashboard{Colors.RESET}
""")
    pause(1)

    # First commit (save point)
    print_step(3, 'Save this version (create a "commit")')
    print_command("git add .")
    run_git(["add", "."], project_dir)
    print_command('git commit -m "Version 1: Login and Dashboard working"')
    run_git(["commit", "-m", "Version 1: Login and Dashboard working"], project_dir)
    print_success('SAVED! This is like a checkpoint in a video game.')
    print_narrator('No matter what happens next, we can ALWAYS come back to this moment.')
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # ACT 2: Add more features
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("ACT 2: Keep Building")

    print_step(4, "Add Feature 3: Settings Page")
    app_v2 = """<!DOCTYPE html>
<html>
<head>
    <title>My Awesome App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 50px auto;
            text-align: center;
            background: #f0f8ff;
        }
        h1 { color: #2c3e50; }
        .feature {
            background: white;
            padding: 15px;
            margin: 10px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
    </style>
</head>
<body>
    <h1>🚀 My Awesome App</h1>
    <p>Version 2.0 — Growing Fast!</p>

    <div class="feature">
        <h3>✅ Feature 1: User Login</h3>
        <p>Users can sign in securely</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 2: Dashboard</h3>
        <p>See your data at a glance</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 3: Settings</h3>
        <p>Customize your experience</p>
    </div>
</body>
</html>"""

    write_file(os.path.join(project_dir, "index.html"), app_v2)
    print_command("# Added Feature 3: Settings")

    print(f"""
  {Colors.DIM}  📄 index.html:{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 1: User Login{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 2: Dashboard{Colors.RESET}
  {Colors.CYAN}    ✅ Feature 3: Settings  ← NEW!{Colors.RESET}
""")

    # Second commit
    print_command('git commit -am "Version 2: Added Settings page"')
    run_git(["add", "."], project_dir)
    run_git(["commit", "-m", "Version 2: Added Settings page"], project_dir)
    print_success("SAVED! Now we have 2 save points.")
    pause(2)

    # Add even more
    print_step(5, "Add Feature 4: Notifications")
    app_v3 = """<!DOCTYPE html>
<html>
<head>
    <title>My Awesome App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 50px auto;
            text-align: center;
            background: #f0f8ff;
        }
        h1 { color: #2c3e50; }
        .feature {
            background: white;
            padding: 15px;
            margin: 10px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
    </style>
</head>
<body>
    <h1>🚀 My Awesome App</h1>
    <p>Version 3.0 — Feature Complete!</p>

    <div class="feature">
        <h3>✅ Feature 1: User Login</h3>
        <p>Users can sign in securely</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 2: Dashboard</h3>
        <p>See your data at a glance</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 3: Settings</h3>
        <p>Customize your experience</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 4: Notifications</h3>
        <p>Never miss an update</p>
    </div>
</body>
</html>"""

    write_file(os.path.join(project_dir, "index.html"), app_v3)
    print_command("# Added Feature 4: Notifications")

    print(f"""
  {Colors.DIM}  📄 index.html:{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 1: User Login{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 2: Dashboard{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 3: Settings{Colors.RESET}
  {Colors.CYAN}    ✅ Feature 4: Notifications  ← NEW!{Colors.RESET}
""")

    # Third commit
    print_command('git commit -am "Version 3: Added Notifications"')
    run_git(["add", "."], project_dir)
    run_git(["commit", "-m", "Version 3: Added Notifications"], project_dir)
    print_success("SAVED! We now have 3 save points in our history.")
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # ACT 3: View the timeline
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("ACT 3: View Your Timeline")

    print_narrator("Let's see every save point we've created...")
    print_command("git log --oneline")

    log_output = run_git(["log", "--oneline"], project_dir)
    print_output(log_output)

    print_narrator("Each line is a 'commit' — a snapshot of your entire project at that moment.")
    print_narrator("The weird letters/numbers on the left? That's the commit ID — like a serial number.")
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # ACT 4: DISASTER STRIKES!
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("ACT 4: DISASTER STRIKES! 💥")

    print_danger("Oh no! It's 2 AM and you accidentally delete everything!")
    pause(1)

    app_broken = """<!DOCTYPE html>
<html>
<head>
    <title>BROKEN APP</title>
</head>
<body>
    <!-- OOPS! Someone deleted all the features! -->
    <h1>💀 EVERYTHING IS BROKEN 💀</h1>
    <p style="color: red; font-size: 24px;">
        All features have been deleted!
        The app is completely destroyed!
    </p>
</body>
</html>"""

    write_file(os.path.join(project_dir, "index.html"), app_broken)

    print(f"""
  {Colors.RED}  📄 index.html (DESTROYED!):{Colors.RESET}
  {Colors.RED}    💀 EVERYTHING IS BROKEN 💀{Colors.RESET}
  {Colors.RED}    ❌ Feature 1: DELETED{Colors.RESET}
  {Colors.RED}    ❌ Feature 2: DELETED{Colors.RESET}
  {Colors.RED}    ❌ Feature 3: DELETED{Colors.RESET}
  {Colors.RED}    ❌ Feature 4: DELETED{Colors.RESET}
""")
    pause(1)

    print_danger("Without Git, you'd have to rewrite EVERYTHING from scratch.")
    print_danger("That could take hours... days... or you might not even remember the code!")
    pause(2)

    # Show git status
    print_narrator("But wait — let's ask Git what happened...")
    print_command("git status")
    status_output = run_git(["status"], project_dir)
    print_output(status_output)

    print_narrator("Git knows the file was modified! It's been watching the whole time.")
    pause(2)

    # Show the diff
    print_narrator("Let's see exactly what changed...")
    print_command("git diff")
    diff_output = run_git(["diff", "--stat"], project_dir)
    print_output(diff_output)
    print_narrator("Git tracked every single line that was changed. Nothing escapes Git!")
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # ACT 5: TIME TRAVEL! Undo the disaster
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("ACT 5: TIME TRAVEL! ⏰")

    print(f"""
  {Colors.BOLD}{Colors.CYAN}
    ╔═══════════════════════════════════════════════════╗
    ║                                                   ║
    ║   🕰️  Activating Time Machine...                  ║
    ║                                                   ║
    ║   Going back to Version 3 (before the disaster)   ║
    ║                                                   ║
    ╚═══════════════════════════════════════════════════╝
  {Colors.RESET}""")
    pause(2)

    print_command("git checkout -- index.html")
    run_git(["checkout", "--", "index.html"], project_dir)
    pause(1)

    # Read the restored file to prove it worked
    with open(os.path.join(project_dir, "index.html")) as f:
        restored = f.read()

    print_success("FILE RESTORED! Let's check...")
    print(f"""
  {Colors.GREEN}  📄 index.html (RESTORED!):{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 1: User Login      ← BACK!{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 2: Dashboard        ← BACK!{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 3: Settings         ← BACK!{Colors.RESET}
  {Colors.GREEN}    ✅ Feature 4: Notifications    ← BACK!{Colors.RESET}
""")

    print_success("ONE COMMAND undid the disaster! Everything is back!")
    print_narrator("This is why EVERY developer uses Git. It's your safety net.")
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # ACT 6: Go EVEN FURTHER back in time
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("ACT 6: Go Even Further Back in Time")

    print_narrator("What if you want to see what the app looked like in Version 1?")
    print_narrator("When it only had 2 features? Git can do that too!")
    pause(1)

    # Get the first commit hash
    first_commit = run_git(["log", "--reverse", "--format=%H", "--max-count=1"], project_dir).strip()

    print_command(f"git show {first_commit[:7]}:index.html")
    old_content = run_git(["show", f"{first_commit}:index.html"], project_dir)

    print(f"""
  {Colors.YELLOW}  📄 index.html (Version 1 — from the past!):{Colors.RESET}
  {Colors.YELLOW}    ✅ Feature 1: User Login{Colors.RESET}
  {Colors.YELLOW}    ✅ Feature 2: Dashboard{Colors.RESET}
  {Colors.DIM}    (Features 3 and 4 didn't exist yet!){Colors.RESET}
""")

    print_narrator("Git remembers EVERY version of EVERY file.")
    print_narrator("You can look at any point in your project's history!")
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # ACT 7: Branches — Work on new ideas safely
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("ACT 7: Branches — Experiment Safely")

    print_narrator("What if you want to try a crazy new idea, but you're not sure it'll work?")
    print_narrator("Branches let you experiment WITHOUT risking your working code!")
    pause(1)

    print_command("git checkout -b experimental-dark-mode")
    run_git(["checkout", "-b", "experimental-dark-mode"], project_dir)
    print_output("Switched to a new branch 'experimental-dark-mode'")

    print_narrator('Think of a branch like making a COPY of your project to experiment on.')
    print_narrator("If the experiment works — great, merge it back!")
    print_narrator("If it fails — just delete the branch. Your original code is safe.")
    pause(1)

    # Make changes on the branch
    app_dark = """<!DOCTYPE html>
<html>
<head>
    <title>My Awesome App — Dark Mode!</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 600px;
            margin: 50px auto;
            text-align: center;
            background: #1a1a2e;
            color: #eee;
        }
        h1 { color: #e94560; }
        .feature {
            background: #16213e;
            padding: 15px;
            margin: 10px;
            border-radius: 8px;
            border: 1px solid #0f3460;
        }
    </style>
</head>
<body>
    <h1>🌙 My Awesome App — Dark Mode</h1>
    <p>Experimental Branch — Testing Dark Theme!</p>

    <div class="feature">
        <h3>✅ Feature 1: User Login</h3>
        <p>Users can sign in securely</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 2: Dashboard</h3>
        <p>See your data at a glance</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 3: Settings</h3>
        <p>Customize your experience</p>
    </div>

    <div class="feature">
        <h3>✅ Feature 4: Notifications</h3>
        <p>Never miss an update</p>
    </div>

    <div class="feature">
        <h3>🌙 Feature 5: Dark Mode</h3>
        <p>Easy on the eyes at night!</p>
    </div>
</body>
</html>"""

    write_file(os.path.join(project_dir, "index.html"), app_dark)
    run_git(["add", "."], project_dir)
    run_git(["commit", "-m", "Experiment: Added dark mode theme"], project_dir)

    print(f"""
  {Colors.CYAN}  📄 index.html (on experimental branch):{Colors.RESET}
  {Colors.CYAN}    🌙 Dark background, light text{Colors.RESET}
  {Colors.CYAN}    🌙 NEW Feature 5: Dark Mode{Colors.RESET}
""")
    pause(1)

    # Switch back to main
    print_narrator("Now let's switch back to our original (safe) version...")
    print_command("git checkout master")
    run_git(["checkout", "master"], project_dir)
    print_output("Switched to branch 'master'")

    # Read main to prove it's unchanged
    print(f"""
  {Colors.GREEN}  📄 index.html (back on main branch):{Colors.RESET}
  {Colors.GREEN}    Light background — the original!{Colors.RESET}
  {Colors.GREEN}    Only 4 features (dark mode isn't here){Colors.RESET}
""")

    print_success("The original code is completely untouched!")
    print_narrator("The dark mode experiment lives on its own branch.")
    print_narrator("We can merge it in later, or just delete it.")
    pause(2)

    # ═══════════════════════════════════════════════════════════════════════════
    # FINALE: Summary
    # ═══════════════════════════════════════════════════════════════════════════
    print_header("RECAP: What You Just Saw")

    print(f"""
  {Colors.BOLD}Git lets you:{Colors.RESET}

  {Colors.GREEN}  1. 📸 Save snapshots{Colors.RESET}    — Never lose your progress
  {Colors.GREEN}  2. ⏰ Time travel{Colors.RESET}       — Go back to any version
  {Colors.GREEN}  3. 🔍 See what changed{Colors.RESET}  — Know exactly what was modified
  {Colors.GREEN}  4. 🌿 Branch out{Colors.RESET}        — Experiment without risk
  {Colors.GREEN}  5. 🛡️ Recover instantly{Colors.RESET}  — Undo disasters in seconds
""")
    pause(1)

    print(f"""
  {Colors.HEADER}╔══════════════════════════════════════════════════════════╗
  ║                                                          ║
  ║  💰 Git is used at EVERY tech company in the world       ║
  ║                                                          ║
  ║  Google, Netflix, Amazon, Microsoft, Meta — they ALL     ║
  ║  use Git. It's the #1 most important tool to learn.      ║
  ║                                                          ║
  ║  88 million developers use GitHub (the Git platform).    ║
  ║                                                          ║
  ╚══════════════════════════════════════════════════════════╝{Colors.RESET}
""")

    # Show final git log
    print_narrator("Here's your complete project history:")
    print_command("git log --oneline --all --graph")
    final_log = run_git(["log", "--oneline", "--all", "--graph"], project_dir)
    print_output(final_log)

    print(f"""
  {Colors.BOLD}{Colors.GREEN}
  ✅ Demo complete! The 'my-project' folder contains a real
     Git repository. Open it in your terminal and try:

     cd my-project
     git log              # See the history
     git branch           # See the branches
     git diff HEAD~1      # See what changed in the last commit
  {Colors.RESET}""")


if __name__ == "__main__":
    main()
