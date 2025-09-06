def score(issue, prs_lookup):
    # Multi-criteria value scorer
    value = issue.get('value', 5)
    risk = issue.get('risk', 2)
    deps = len(issue.get('dependencies', []))
    effort = issue.get('story_points') or 3
    pr_boost = 1
    if issue.get('id') in prs_lookup:
        pr = prs_lookup[issue['id']]
        if pr.get('status')=='open' and pr.get('age_days',0)>1:
            pr_boost += 1  # completing unblocks
    # higher is better
    return value*2 - risk - deps - effort/2 + pr_boost

def rank_backlog(issues, prs):
    prs_lookup = {p.get('issue_id'): p for p in prs if p.get('issue_id')}
    scored = []
    for i in issues:
        if i.get('status') in {'todo','in_progress'}:
            s = score(i, prs_lookup)
            scored.append((s, i))
    scored.sort(key=lambda x: x[0], reverse=True)
    ranked = [i for s,i in scored]
    return ranked
