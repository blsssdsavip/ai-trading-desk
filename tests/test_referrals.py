"""Referral links live in one place (scripts/build.py FOMO and POLY). Hand-written files carry the literal link,
so a changed referral must be changed everywhere: this test fails on any stale copy."""
import re
from pathlib import Path

import build

ROOT = Path(__file__).resolve().parent.parent
FILES = [p for p in ROOT.rglob('*') if p.is_file() and p.suffix in ('.md', '.txt', '.json', '.py', '.svg')
         and not {'_work', '.git', '__pycache__'} & set(p.parts) and p.name != 'test_referrals.py']


def links(pattern):
    found = {}
    for p in FILES:
        for m in re.findall(pattern, p.read_text(encoding='utf-8', errors='ignore')):
            found.setdefault(m.rstrip('.,;)'), set()).add(str(p.relative_to(ROOT)))
    return found


def test_every_polymarket_link_is_the_referral():
    # app links to markets on polymarket.com are fine; the signup link must be the one in build.py
    bad = {u: f for u, f in links(r'https://polymarket\.com/\?r=[^\s"\'<>)`]+').items() if u != build.POLY}
    assert bad == {}, f'stale Polymarket referral, change it in scripts/build.py and here: {bad}'


def test_every_fomo_link_is_the_referral():
    bad = {u: f for u, f in links(r'https://fomo\.family/r/[^\s"\'<>)`]+').items() if u != build.FOMO}
    assert bad == {}, f'stale Fomo referral, change it in scripts/build.py and here: {bad}'


def test_the_referral_is_used():
    assert links(re.escape(build.POLY)), 'POLY is not used anywhere'
    assert links(re.escape(build.FOMO)), 'FOMO is not used anywhere'


def test_every_pumpfun_link_is_the_referral():
    bad = {u: f for u, f in links(r'https://pump\.fun/join/[^\s"\'<>)`]+').items() if u != build.PUMP}
    assert bad == {}, f'stale Pump.fun referral, change it in scripts/build.py and here: {bad}'


def test_perks():
    """The Fomo perk and the Polymarket fee line are written by hand in AGENTS.md, GROKBOT.md and the master prompt:
    they must match scripts/build.py FOMO_PERK and POLY_PERK."""
    root = Path(build.__file__).resolve().parent.parent
    agents = (root / 'AGENTS.md').read_text(encoding='utf-8')
    assert build.FOMO_PERK in agents and build.POLY_PERK in agents
    assert build.FOMO_PERK in (root / 'GROKBOT.md').read_text(encoding='utf-8')
    master = (root / 'prompts/master/ALL.txt').read_text(encoding='utf-8')
    assert build.FOMO_PERK.split(' (')[0] in master and '0.45% instead of 0.50%' in master
