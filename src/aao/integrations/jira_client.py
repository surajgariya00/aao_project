# Minimal Jira adapter (skeleton). Fill environment variables in .env.
# Replace 'pass' with real API logic using atlassian or requests libs.
from ..config import SETTINGS

class JiraClient:
    def __init__(self):
        self.base = SETTINGS.jira_base_url
        self.email = SETTINGS.jira_email
        self.token = SETTINGS.jira_api_token

    def enabled(self):
        return all([self.base, self.email, self.token])

    def fetch_issues(self, jql: str = "project = DEMO ORDER BY priority DESC"):
        if not self.enabled():
            raise RuntimeError("Jira credentials missing. Use demo data or set .env keys.")
        # TODO: implement real REST calls here
        raise NotImplementedError("Wire real Jira REST calls here.")
