from collections import defaultdict
from statistics import mean

def _story_points(issue):
    sp = issue.get('story_points')
    if sp is None:
        # guess from labels/complexity
        sp = 3
        if 'backend' in issue.get('labels',[]): sp += 1
        if 'critical' in issue.get('labels',[]): sp += 2
        if 'chore' in issue.get('labels',[]): sp -= 1
    return max(1, sp)

def velocity(issues):
    # naive: average completed story points per sprint (tagged by 'sprint')
    done = [i for i in issues if i.get('status')=='done']
    by_sprint = defaultdict(list)
    for i in done:
        by_sprint[i.get('sprint','S-0')].append(_story_points(i))
    vals = [sum(v) for v in by_sprint.values()]
    return {"avg_velocity": mean(vals) if vals else 10, "by_sprint": dict(zip(by_sprint.keys(), vals))}

def burndown_projection(issues):
    total = sum(_story_points(i) for i in issues)
    done = sum(_story_points(i) for i in issues if i.get('status')=='done')
    remaining = total - done
    # simple linear projection: complete avg 8 SP/day
    daily = 8
    days_left = max(0, (remaining + daily - 1)//daily)
    return {"total_sp": total, "done_sp": done, "remaining_sp": remaining, "projected_days_left": days_left}

def wip_limits(issues):
    in_progress = [i for i in issues if i.get('status')=='in_progress']
    return {"in_progress_count": len(in_progress), "wip_ok": len(in_progress) <= 7}

def cycle_time_flags(issues):
    flags = []
    for i in issues:
        if i.get('status')=='in_progress' and i.get('age_days',0) > 7:
            flags.append({"id": i['id'], "reason": "Long cycle time (>7d)"})
    return flags

def stale_prs(prs):
    stale = []
    for p in prs:
        if p.get('status')=='open' and p.get('age_days',0) > 3:
            stale.append({"id": p['id'], "title": p['title'], "age_days": p['age_days']})
    return stale

def compute_all(issues, commits, prs):
    v = velocity(issues)
    b = burndown_projection(issues)
    wip = wip_limits(issues)
    ct = cycle_time_flags(issues)
    sp = stale_prs(prs)
    imbalance = workload_imbalance(commits, issues)
    return {"velocity": v, "burndown": b, "wip": wip, "cycle_time_flags": ct, "stale_prs": sp, "workload_imbalance": imbalance}

def workload_imbalance(commits, issues):
    by_dev = defaultdict(int)
    for i in issues:
        if i.get('status') in {'in_progress','todo'}:
            by_dev[i.get('assignee','unassigned')] += 1
    worst = sorted(by_dev.items(), key=lambda x: x[1], reverse=True)[:3]
    return {"by_dev": dict(by_dev), "heaviest": worst}
