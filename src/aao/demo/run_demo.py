from ..integrations import mock_data
from ..orchestrator import nlp, metrics, optimizer, planner
from pathlib import Path
import json, datetime

def main():
    commits = mock_data.load_commits()
    issues = mock_data.load_issues()
    chats = mock_data.load_chats()
    prs = mock_data.load_prs()

    standup = nlp.generate_standup(commits, issues, chats)
    m = metrics.compute_all(issues, commits, prs)
    prio = optimizer.rank_backlog(issues, prs)
    plan = planner.capacity_aware_sprint(prio, commits)

    result = {
        "generated_at": datetime.datetime.utcnow().isoformat()+"Z",
        "standup": standup,
        "metrics": m,
        "top_priorities": prio[:10],
        "plan": plan
    }
    out_dir = Path(__file__).parent
    (out_dir/"demo_output.json").write_text(json.dumps(result, indent=2))
    # Write simple HTML
    html = f"""<html><head><meta charset='utf-8'><title>AAO Demo Report</title></head>
    <body><h1>AAO Demo Report</h1><pre>{json.dumps(result, indent=2)}</pre></body></html>"""
    (out_dir/"demo_report.html").write_text(html)
    print("Demo done. See:", out_dir/"demo_report.html")

if __name__ == "__main__":
    main()
