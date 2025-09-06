class ProductOwnerAgent:
    def review(self, priorities):
        notes = []
        for i in priorities[:5]:
            notes.append(f"Prioritize {i['id']} — {i['title']} (SP={i.get('story_points',3)})")
        return notes

class DevAgent:
    def review(self, metrics):
        n = []
        for f in metrics.get('cycle_time_flags', []):
            n.append(f"Watch long-running item {f['id']}")
        for pr in metrics.get('stale_prs', []):
            n.append(f"Review stale PR {pr['id']} ({pr['age_days']}d)")
        return n

class QAAgent:
    def review(self, metrics):
        return ["Ensure tests cover top 3 prioritized stories", "Focus on flaky areas from last sprint"]

class ScrumMasterAgent:
    def coach(self, metrics, team_health):
        t = team_health.get('status')
        guidance = ["Keep WIP under control" if not metrics.get('wip',{}).get('wip_ok', True) else "WIP looks healthy"]
        if t == 'risky':
            guidance.append("Mood is trending down — run a quick retro on blockers")
        return guidance
