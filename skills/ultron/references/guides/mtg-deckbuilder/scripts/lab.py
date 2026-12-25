"""Estimate opening hands with at least one named card. Exclude commanders."""
import argparse
import json
from pathlib import Path
import random

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('library', type=Path, help='quantity and name per line, no zones')
p.add_argument('names', nargs='+', help='exact names, quoted separately')
p.add_argument('--trials', type=int, default=10000)
p.add_argument('--seed', type=int, default=42)
p.add_argument('--size', type=int, default=99)
a = p.parse_args()
if not 7 <= a.size <= 100 or not 1 <= a.trials <= 1000000:
    p.error('Use size 7..100 and trials 1..1000000')
cards = []
for row in a.library.read_text(encoding='utf-8-sig').splitlines():
    if not row.strip():
        continue
    pair = row.split(maxsplit=1)
    if len(pair) != 2 or not pair[0].isdecimal() or not 1 <= int(pair[0]) <= a.size - len(cards):
        p.error('Invalid library record or too many cards')
    cards.extend([pair[1].strip()] * int(pair[0]))
if len(cards) != a.size or set(a.names).difference(cards):
    p.error('Check library size and exact card names')
rng = random.Random(a.seed)
wanted = set(a.names)
hits = sum(not wanted.isdisjoint(rng.sample(cards, 7)) for _ in range(a.trials))
print(json.dumps(dict(hits=hits, trials=a.trials, seed=a.seed, rate=hits/a.trials)))
