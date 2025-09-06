from apscheduler.schedulers.background import BackgroundScheduler
from ..integrations import mock_data
from ..orchestrator import nlp, metrics, optimizer, planner
from ..storage.repo import InMemoryRepo

repo = InMemoryRepo()
sched = BackgroundScheduler(daemon=True)

def run_cycle():
    issues = mock_data.load_issues()
    commits = mock_data.load_commits()
    prs = mock_data.load_prs()
    standup = nlp.generate_standup(commits, issues, mock_data.load_chats())
    m = metrics.compute_all(issues, commits, prs)
    prio = optimizer.rank_backlog(issues, prs)
    plan = planner.capacity_aware_sprint(prio, commits)
    repo.save("latest", {"standup": standup, "metrics": m, "plan": plan})

def start():
    sched.add_job(run_cycle, "interval", minutes=15, id="cycle")
    sched.start()
