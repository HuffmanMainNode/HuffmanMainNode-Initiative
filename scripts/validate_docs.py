#!/usr/bin/env python3
"""Validate JSON files and local Markdown links using only Python stdlib."""
import json, re, sys
from pathlib import Path
from urllib.parse import unquote, urlparse
ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'!?\[[^\]]*\]\(([^)]+)\)')
errors = []
for path in ROOT.rglob('*.json'):
    if any(part in {'.git', '.venv', 'node_modules'} for part in path.parts): continue
    try: json.loads(path.read_text(encoding='utf-8'))
    except Exception as exc: errors.append(str(path.relative_to(ROOT)) + ': invalid JSON: ' + str(exc))
for path in ROOT.rglob('*.md'):
    if any(part in {'.git', '.venv', 'node_modules'} for part in path.parts): continue
    for match in LINK.finditer(path.read_text(encoding='utf-8')):
        target = match.group(1).strip().split()[0].strip('<>')
        if not target or target.startswith('#'): continue
        parsed = urlparse(target)
        if parsed.scheme or target.startswith('//'): continue
        local = unquote(parsed.path)
        if not local: continue
        candidate = (path.parent / local).resolve()
        try: candidate.relative_to(ROOT.resolve())
        except ValueError:
            errors.append(str(path.relative_to(ROOT)) + ': link escapes repository: ' + target)
            continue
        if not candidate.exists(): errors.append(str(path.relative_to(ROOT)) + ': missing local target: ' + target)
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('Documentation validation passed.')
