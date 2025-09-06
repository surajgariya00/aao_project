from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    project_name: str = os.getenv("AAO_PROJECT_NAME", "Demo Project")
    debug: bool = os.getenv("AAO_DEBUG", "true").lower() == "true"

    # Optional LLM
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")

    # Jira
    jira_base_url: str | None = os.getenv("JIRA_BASE_URL")
    jira_email: str | None = os.getenv("JIRA_EMAIL")
    jira_api_token: str | None = os.getenv("JIRA_API_TOKEN")

    # GitHub
    github_token: str | None = os.getenv("GITHUB_TOKEN")

    # Slack
    slack_bot_token: str | None = os.getenv("SLACK_BOT_TOKEN")

SETTINGS = Settings()
