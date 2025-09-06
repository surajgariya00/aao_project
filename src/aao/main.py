from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .config import SETTINGS
from .orchestrator import nlp, metrics, planner, optimizer, agents
from .integrations import mock_data
from .storage.repo import InMemoryRepo

app = FastAPI(title="Autonomous Agile Orchestration (AAO)")

app.mount("/static", StaticFiles(directory="src/aao/ui/static"), name="static")
templates = Jinja2Templates(directory="src/aao/ui/templates")

repo = InMemoryRepo()

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    # Load sample data (or swap with real adapters)
    commits = mock_data.load_commits()
    issues = mock_data.load_issues()
    chats = mock_data.load_chats()
    prs = mock_data.load_prs()

    standup = nlp.generate_standup(commits, issues, chats)
    team_health = nlp.team_health(chats)
    m = metrics.compute_all(issues, commits, prs)
    priorities = optimizer.rank_backlog(issues, prs)
    plan = planner.capacity_aware_sprint(priorities, commits)

    # Agents propose adjustments
    po = agents.ProductOwnerAgent()
    dev = agents.DevAgent()
    qa = agents.QAAgent()
    sm = agents.ScrumMasterAgent()

    po_notes = po.review(priorities)
    dev_notes = dev.review(m)
    qa_notes = qa.review(m)
    sm_notes = sm.coach(m, team_health)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "project_name": SETTINGS.project_name,
        "standup": standup,
        "team_health": team_health,
        "metrics": m,
        "priorities": priorities[:10],
        "plan": plan,
        "po_notes": po_notes,
        "dev_notes": dev_notes,
        "qa_notes": qa_notes,
        "sm_notes": sm_notes
    })

@app.get("/api/standup")
def api_standup():
    commits = mock_data.load_commits()
    issues = mock_data.load_issues()
    chats = mock_data.load_chats()
    return JSONResponse(nlp.generate_standup(commits, issues, chats))

@app.get("/api/plan")
def api_plan():
    commits = mock_data.load_commits()
    issues = mock_data.load_issues()
    prs = mock_data.load_prs()
    priorities = optimizer.rank_backlog(issues, prs)
    return JSONResponse(planner.capacity_aware_sprint(priorities, commits))
