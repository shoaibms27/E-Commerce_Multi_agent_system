# Agentic_Ai_yt

Light-weight local agent project using CrewAI + Litellm (Groq) with a simple Streamlit UI.

**Contents**
- `agents.py` — agent definitions and LLM setup
- `main.py` — example runner that runs the crew/tasks
- `tools.py` — helper tools (search, etc.)
- `app_streamlit.py` — Streamlit UI to run agents and view results
- `requirements.txt` — minimal dependencies to install
- `.env` — (NOT checked in) environment variables (API keys)

**Requirements**
- Python 3.11+ (project was developed on Windows)
- Git (optional, for pushing to GitHub)
- A Groq API key (or another provider supported by `litellm`) if you want to run models

Quick setup (PowerShell)
```powershell
# from project root
# 1) Create venv (if not present)
python -m venv venv

# 2) Activate venv (PowerShell)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force
. .\venv\Scripts\Activate.ps1

# 3) Install dependencies
.\venv\Scripts\pip.exe install -r requirements.txt
```

Environment variables
- Create a `.env` file in project root with your provider key (do NOT commit `.env`):
```
GROQ_API_KEY="your_real_groq_api_key"
```
The code loads `.env` at startup (via `python-dotenv`).

Run the example runner
```powershell
# with venv active
.\venv\Scripts\python.exe main.py
```

Run the Streamlit UI
```powershell
# with venv active
.\venv\Scripts\python.exe -m streamlit run app_streamlit.py
# then open http://localhost:8501 in your browser
```

Notes and tips
- Do NOT commit `venv/` or `.env`. Ensure `.gitignore` contains at least:
```
venv/
.env
__pycache__/
*.pyc
```
- If the app raises a Pydantic/environment error about API keys, check your `.env` or use the Streamlit UI to set the key.
- Some providers/models may change or be decommissioned; if you see model errors, try a different model id (for Groq the project used `groq/llama-3.1-8b-instant`).

Pushing to GitHub (quick)
```powershell
# initialize and commit (if not already)
git init
git checkout -b main
git add .
git commit -m "Initial commit: Agentic AI project"

# create remote via gh CLI (recommended) and push
# (install gh: https://cli.github.com/)
gh auth login
gh repo create USERNAME/REPO --public --source=. --remote=origin --push

# OR add remote manually and push
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main
```

If you accidentally committed `.env`
```powershell
git rm --cached .env
git commit -m "Remove .env"
git push
```
To expunge secrets from history use BFG or `git filter-branch` — ask me if you need help.

Where to go next
- Provide your `GROQ_API_KEY` and run the Streamlit UI to verify the app.
- If you want I can run the `git` commands here to create a commit and push (I will need you to either create the remote or authorize `gh`).

Questions? Reply with whether you want me to:
- Commit and push to a new GitHub repo using `gh`, or
- Just prepare the repo locally and show steps for you to push manually.