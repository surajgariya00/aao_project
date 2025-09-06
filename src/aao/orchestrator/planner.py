from .metrics import velocity

def capacity_aware_sprint(prioritized_issues, commits):
    # Use historical velocity as capacity
    dummy_issues = [{"status": "done", "story_points": 12, "sprint": "S-1"},
                    {"status": "done", "story_points": 8, "sprint": "S-2"}]
    cap = velocity(dummy_issues)["avg_velocity"]  # fallback ~10-12
    plan, used = [], 0
    for i in prioritized_issues:
        sp = i.get('story_points') or 3
        if used + sp <= cap:
            plan.append({"id": i["id"], "title": i["title"], "story_points": sp, "assignee": i.get("assignee","tbd")})
            used += sp
    return {"capacity_sp": cap, "planned_sp": used, "items": plan}
