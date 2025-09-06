# Minimal GitHub adapter (skeleton).
from ..config import SETTINGS

class GitHubClient:
    def __init__(self):
        self.token = SETTINGS.github_token

    def enabled(self):
        return bool(self.token)

    def fetch_commits(self, repo: str):
        if not self.enabled():
            raise RuntimeError("GitHub token missing. Use demo data or set .env keys.")
        # TODO: implement real GitHub REST calls here
        raise NotImplementedError("Wire real GitHub REST calls here.")

    def fetch_pull_requests(self, repo: str):
        if not self.enabled():
            raise RuntimeError("GitHub token missing. Use demo data or set .env keys.")
        raise NotImplementedError("Wire real GitHub REST calls here.")
