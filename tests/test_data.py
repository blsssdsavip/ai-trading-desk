import json
from pathlib import Path
import validate

ROOT = Path(__file__).resolve().parent.parent


def test_data_matches_schema_and_rules():
    assert validate.problems() == []


def test_tools_are_recent_and_not_archived():
    d = json.load(open(ROOT / 'data/tools.json', encoding='utf-8'))
    from datetime import date
    checked = date.fromisoformat(d['checked'])
    for t in d['tools']:
        age = (checked - date.fromisoformat(t['pushed'])).days
        assert age <= 60, f"{t['repo']} last push {t['pushed']} is {age} days before the check"


def test_every_listed_page_exists():
    tools = json.load(open(ROOT / 'data/tools.json', encoding='utf-8'))['tools']
    bots = json.load(open(ROOT / 'data/grok-bots.json', encoding='utf-8'))['bots']
    missing = [t['id'] for t in tools if not (ROOT / 'tools' / f"{t['id']}.md").exists()]
    missing += [b['id'] for b in bots if not (ROOT / 'grok-bots/bots' / f"{b['id']}.md").exists()]
    assert missing == []
