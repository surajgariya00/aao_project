from collections import defaultdict
from statistics import mean

def _by_author(items, key='author'):
    d = defaultdict(list)
    for it in items:
        d[it.get(key,'unknown')].append(it)
    return d

def generate_standup(commits, issues, chats):
    # "Yesterday/Today/Blockers" heuristic summary
    by_dev = _by_author(commits, 'author')
    yesterday, today, blockers = {}, {}, {}
    for dev, cs in by_dev.items():
        if not cs: 
            continue
        last_msgs = sorted(cs, key=lambda x: x.get('timestamp',''))[-3:]
        yesterday[dev] = [c['message'] for c in last_msgs]
        today[dev] = [f"Continue {last_msgs[-1]['scope']} or pick top backlog item"]
    # blockers from issues
    for issue in issues:
        if issue.get('status') == 'blocked':
            who = issue.get('assignee') or 'unassigned'
            blockers.setdefault(who, []).append(f"{issue['id']}: {issue['title']}")
    # chat "sentiment-ish"
    team_mood = team_health(chats)
    return {
        "yesterday": yesterday,
        "today": today,
        "blockers": blockers,
        "team_mood": team_mood
    }

def team_health(chats):
    # naive sentiment proxy: presence of good/bad words
    POS = {'great','thanks','awesome','fixed','nice','ship','win'}
    NEG = {'stuck','blocked','fail','bug','angry','late','issue'}
    scores = []
    for msg in chats:
        text = msg.get('text','').lower()
        score = sum(1 for w in POS if w in text) - sum(1 for w in NEG if w in text)
        scores.append(score)
    avg = mean(scores) if scores else 0
    status = "good" if avg>0 else ("risky" if avg<0 else "neutral")
    return {"score": avg, "status": status}
