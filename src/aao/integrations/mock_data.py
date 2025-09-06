import json, os

BASE = os.path.dirname(__file__)
SAMPLE = os.path.join(os.path.dirname(BASE), "data", "sample")

def _load(name):
    with open(os.path.join(SAMPLE, name), "r") as f:
        return json.load(f)

def load_commits(): return _load("commits.json")
def load_issues(): return _load("issues.json")
def load_chats(): return _load("chats.json")
def load_prs(): return _load("prs.json")
