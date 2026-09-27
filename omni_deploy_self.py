import subprocess
import os
from pathlib import Path

# --- CONFIG ---
GITHUB_USER = "jasonclarkagain"
REPO_NAME = "OMNICOMMANDER-IDRAE-CORE"
PROJECT_DIR = Path("~/omnicommander_project").expanduser()

def push_entire_project():
    os.chdir(PROJECT_DIR)
    
    # 1. Create a .gitignore to keep the repo clean
    gitignore_content = """
venv/
__pycache__/
*.json
*.csv
*.txt
.omnicommander/
sandbox_test.py
"""
    (PROJECT_DIR / ".gitignore").write_text(gitignore_content)
    
    print(f"[*] Initializing Repository: {REPO_NAME}")
    
    # 2. Git Workflow
    try:
        if (PROJECT_DIR / ".git").exists():
            subprocess.run(["rm", "-rf", ".git"])
            
        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", "Initial Deployment: Full Command Center"], check=True)
        subprocess.run(["git", "branch", "-M", "main"], check=True)
        
        # 3. Create Repo and Push
        print(f"[*] Pushing to GitHub...")
        subprocess.run(["gh", "repo", "create", REPO_NAME, "--public", "--source=.", "--push"], check=True)
        
        print(f"\n✅ SUCCESS: Project is live at https://github.com/{GITHUB_USER}/{REPO_NAME}")
    except Exception as e:
        print(f"❌ Deployment failed: {e}")

if __name__ == "__main__":
    push_entire_project()
