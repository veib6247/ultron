"""Validate a local JSON list of claim, source and evidence strings. No network."""
import argparse
import json
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('notes', type=Path)
a = p.parse_args()
try:
    rows = json.loads(a.notes.read_text(encoding='utf8'))
except (OSError, ValueError) as exc:
    p.error(str(exc))
if not isinstance(rows, list) or not rows:
    p.error('Supply a nonempty array')
for number, record in enumerate(rows, 1):
    for key in ('claim', 'source', 'evidence'):
        if not isinstance(record, dict) or not isinstance(record.get(key), str) or not record[key].strip():
            p.error(f'Entry {number}: missing {key}')
print(f'{len(rows)} complete entries; factual accuracy not checked')
