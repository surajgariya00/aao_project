# Minimal Slack adapter (skeleton).
from ..config import SETTINGS

class SlackClient:
    def __init__(self):
        self.token = SETTINGS.slack_bot_token

    def enabled(self): return bool(self.token)

    def post_message(self, channel: str, text: str):
        if not self.enabled():
            raise RuntimeError("Slack token missing. Use demo or set .env key.")
        # TODO: implement real Slack chat.postMessage call
        raise NotImplementedError("Wire Slack API here.")
