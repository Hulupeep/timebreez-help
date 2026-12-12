#!/usr/bin/env python3
"""Check _data/guides.yml (Hulupeep/timebreez#1175).

Usage: python3 scripts/check_guides.py [path/to/timebreez checkout] [--site _site]

1. Shape: every guide has id, title, phrases, roles, access, steps, articlePath.
2. Links: articlePath (page and #anchor) exists in the built site (needs _site).
3. Labels: every **bold label** in steps and note still appears in the app's
   source on main (src/ and supabase/functions/), outside tests, the old in-app
   help text and the demo guide. A label that is gone means the screen changed:
   fix the guide from the code, never guess.

Exit 1 on any failure, so the nightly run does not publish a stale guide.
"""
import os, re, sys, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROLES = {'admin', 'manager', 'staff', 'payroll', 'parent'}
CONTEXT = {'role', 'rooms', 'week_close', 'leave_types', 'leave_approvers', 'payroll_system', 'messaging'}
SKIP = ('__tests__', '.test.', '/src/lib/helpContent.ts', '/features/demo/', '/e2e/')
# Words that are bold for emphasis in a step but are not one label on screen.
NOT_LABELS = {'Timebreez staff app'}


def norm(s):
    return s.replace('’', "'").replace('‘', "'").replace('&apos;', "'").replace('&amp;', '&')


def load_source(app):
    chunks = []
    for base in ('src', 'supabase/functions'):
        for d, _, files in os.walk(os.path.join(app, base)):
            for f in files:
                p = os.path.join(d, f)
                if not f.endswith(('.ts', '.tsx', '.json')) or any(s in p for s in SKIP):
                    continue
                with open(p, encoding='utf-8', errors='ignore') as fh:
                    chunks.append(norm(fh.read()))
    return '\n'.join(chunks)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    site = os.path.join(ROOT, '_site')
    if '--site' in sys.argv:
        site = sys.argv[sys.argv.index('--site') + 1]
        args = [a for a in args if a != site]
    app = args[0] if args else None
    guides = yaml.safe_load(open(os.path.join(ROOT, '_data', 'guides.yml'), encoding='utf-8'))
    source = load_source(app) if app else None
    errors, seen = [], set()
    for g in guides:
        gid = g.get('id', '?')
        for key in ('id', 'title', 'phrases', 'roles', 'access', 'steps', 'articlePath'):
            if not g.get(key):
                errors.append(f'{gid}: missing {key}')
        if gid in seen:
            errors.append(f'{gid}: duplicate id')
        seen.add(gid)
        for r in g.get('roles') or []:
            if r not in ROLES:
                errors.append(f'{gid}: unknown role {r}')
        for c in g.get('context') or []:
            if c not in CONTEXT:
                errors.append(f'{gid}: unknown context key {c}')
        if 'action' in g and not (isinstance(g['action'], dict) and g['action'].get('tool')):
            errors.append(f'{gid}: action needs a tool name')
        if len(g.get('title', '')) > 120 or len(g.get('access', '')) > 300 or len(g.get('note') or '') > 600:
            errors.append(f'{gid}: title, access or note too long for the readers')
        if not 1 <= len(g.get('phrases') or []) <= 40 or any(len(p) > 80 for p in g.get('phrases') or []):
            errors.append(f'{gid}: phrases must be 1-40 items of at most 80 characters')
        if not 1 <= len(g.get('steps') or []) <= 12 or any(len(p) > 600 for p in g.get('steps') or []):
            errors.append(f'{gid}: steps must be 1-12 items of at most 600 characters')
        for key in ('articlePath', 'appPath'):
            v = g.get(key)
            if v and not re.fullmatch(r'/(?!/)[^\s<>()]*', v):
                errors.append(f'{gid}: {key} must start with one / and have no spaces or brackets')
        path = g.get('articlePath', '')
        if os.path.isdir(site) and path:
            page, _, anchor = path.partition('#')
            html = os.path.join(site, 'docs', 'app', page.strip('/'), 'index.html')
            if not os.path.exists(html):
                errors.append(f'{gid}: no help page for {path}')
            elif anchor and f'id="{anchor}"' not in open(html, encoding='utf-8').read():
                errors.append(f'{gid}: no heading #{anchor} on {page}')
        if source is not None:
            for text in list(g.get('steps') or []) + [g.get('note') or '']:
                for bold in re.findall(r'\*\*(.+?)\*\*', text):
                    if bold in NOT_LABELS:
                        continue
                    for label in re.split(r'\s*(?:→|>)\s*', bold):
                        if norm(label) not in source and norm(label).lower() not in source.lower():
                            errors.append(f'{gid}: label not in the app on main: "{label}"')
    for e in errors:
        print('FAIL', e)
    print(f'{len(guides)} guides checked' + ('' if app else ' (shape and links only: no app checkout given)')
          + f', {len(errors)} problem(s)')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
