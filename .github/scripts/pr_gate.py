#!/usr/bin/env python3
"""Minimum-requirements gate for contributed pull requests.

Runs from the BASE branch under pull_request_target. Content from the pull
request is only fetched through the API and parsed as text, never executed.
"""
import base64
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_readme  # noqa: E402

MARKER = '<!-- pr-gate -->'
MIN_REPO_AGE_DAYS = 90
MAX_IDLE_DAYS = 365
MAX_DESCRIPTION = 200
TRUSTED = {'OWNER', 'MEMBER', 'COLLABORATOR'}
NO_REPO_SECTIONS = {'Desktop and web', 'Hosted services'}
REQUIRED_BOXES = ('contribution guidelines', 'not an MCP server', 'affiliation', 'written and checked')
HYPE = re.compile(r'\b(blazing(ly)?|ultimate|revolutionary|enterprise[- ]grade|powerful|'
                  r'next[- ]gen(eration)?|seamless(ly)?|cutting[- ]edge|best[- ]in[- ]class)\b', re.I)
EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF]')
TRACKING = re.compile(r'[?&](utm_[a-z]+|ref|src|aff|affiliate|via)=', re.I)
SHORTENERS = re.compile(r'^https?://(bit\.ly|t\.co|tinyurl\.com|goo\.gl|is\.gd|go\.[^/]+)/', re.I)
GITHUB = re.compile(r'^https://github\.com/([A-Za-z0-9-]+)/([A-Za-z0-9._-]+)')


def quote(value):
    """Render contributor-controlled text inert inside a Markdown comment."""
    return '`' + str(value).replace('`', "'")[:120] + '`'


def age_days(stamp, now):
    return (now - dt.datetime.fromisoformat(stamp.replace('Z', '+00:00'))).days


def evaluate(base, head, files, body, repo_lookup, now):
    """Return (errors, warnings). repo_lookup(owner, name) -> dict or None."""
    errors, warnings = [], []
    if any(name != 'README.md' for name in files):
        errors.append('Change only `README.md`. Open an issue first for any other change.')

    before = {entry['url'] for entry in check_readme.parse(base)[0]}
    after = check_readme.parse(head)[0]
    added = [entry for entry in after if entry['url'] not in before]
    removed = before - {entry['url'] for entry in after}
    errors += check_readme.check(head)

    if len(added) > 1:
        errors.append(f'One tool per pull request (found {len(added)} new links).')
    known_lines = set(base.splitlines())
    stray = [line for line in head.splitlines() if line not in known_lines
             and 'http' in line and not check_readme.ENTRY.match(line)]
    if stray:
        errors.append('New links are only allowed as list entries.')
    if removed and not added:
        warnings.append(f'Removes {len(removed)} link(s); a maintainer must confirm the reason.')

    new_entries = {(e['name'], e['url'], e['desc']) for e in after if e['url'] in before}
    edited = new_entries - {(e['name'], e['url'], e['desc']) for e in check_readme.parse(base)[0]}
    if edited:
        warnings.append(f'Edits {len(edited)} existing entries; review the new wording.')

    for box in REQUIRED_BOXES:
        if not re.search(r'^- \[[xX]\] .*' + re.escape(box), body or '', re.M):
            errors.append(f'Tick the pull request template checkbox about "{box}".')

    for entry in added:
        name, url, desc = entry['name'], entry['url'], entry['desc']
        if not url.startswith('https://'):
            errors.append(f'{quote(url)}: use HTTPS.')
        if TRACKING.search(url) or SHORTENERS.match(url):
            errors.append(f'{quote(url)}: tracking, affiliate and shortened links are not accepted.')
        if re.search(r'(^|[^a-z])mcp([^a-z]|$)', f'{name} {url}', re.I):
            errors.append(f'{quote(name)}: MCP servers are out of scope for this list.')
        elif re.search(r'\bMCP\b|\bAI agents?\b', desc):
            warnings.append(f'{quote(name)}: mentions MCP or AI agents; a maintainer must confirm scope.')
        if len(desc) > MAX_DESCRIPTION:
            errors.append(f'{quote(name)}: description is over {MAX_DESCRIPTION} characters.')
        if HYPE.search(desc) or EMOJI.search(desc):
            errors.append(f'{quote(name)}: remove marketing words and emoji; state what the tool does.')

        match = GITHUB.match(url)
        if not match:
            if entry['section'] not in NO_REPO_SECTIONS:
                errors.append(f"{quote(name)}: link to the source repository in section {entry['section']}.")
            else:
                warnings.append(f'{quote(name)}: no source repository; needs manual review.')
            continue
        repo = repo_lookup(match[1], match[2].removesuffix('.git'))
        if repo is None:
            errors.append(f'{quote(url)}: repository not found or not public.')
            continue
        if repo['fork']:
            errors.append(f'{quote(name)}: forks are not listed.')
        if repo['archived']:
            errors.append(f'{quote(name)}: repository is archived.')
        if not repo.get('license'):
            errors.append(f'{quote(name)}: repository has no detected license.')
        if age_days(repo['created_at'], now) < MIN_REPO_AGE_DAYS:
            errors.append(f'{quote(name)}: repository must be at least {MIN_REPO_AGE_DAYS} days old.')
        if age_days(repo['pushed_at'], now) > MAX_IDLE_DAYS:
            errors.append(f'{quote(name)}: no commits for more than {MAX_IDLE_DAYS} days.')
    return errors, warnings


def api(path, method='GET', data=None):
    request = urllib.request.Request(
        'https://api.github.com' + path, method=method,
        data=None if data is None else json.dumps(data).encode(),
        headers={'Authorization': 'Bearer ' + os.environ['GITHUB_TOKEN'],
                 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read()
    return json.loads(raw) if raw else None


def optional(path, method='GET'):
    try:
        return api(path, method)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def readme_at(repo, ref):
    content = api(f'/repos/{repo}/contents/README.md?ref={ref}')['content']
    return base64.b64decode(content).decode('utf-8', errors='replace')


def main():
    with open(os.environ['GITHUB_EVENT_PATH'], encoding='utf-8') as handle:
        pull = json.load(handle)['pull_request']
    if pull['author_association'] in TRUSTED:
        print('Maintainer pull request: gate skipped.')
        return 0
    repo = os.environ['GITHUB_REPOSITORY']
    number = pull['number']
    files = []
    for page in range(1, 4):
        batch = api(f'/repos/{repo}/pulls/{number}/files?per_page=100&page={page}')
        files += [item['filename'] for item in batch]
        if len(batch) < 100:
            break
    head_sha = pull['head']['sha']
    merge_base = api(f"/repos/{repo}/compare/{pull['base']['sha']}...{head_sha}")['merge_base_commit']['sha']
    errors, warnings = evaluate(
        readme_at(repo, merge_base), readme_at(repo, head_sha), files, pull['body'],
        lambda owner, name: optional(f'/repos/{owner}/{name}'),
        dt.datetime.now(dt.timezone.utc))

    lines = [MARKER, '### Contribution check']
    if errors:
        lines += ['This pull request does not meet the minimum requirements yet '
                  '([guidelines](../blob/' + pull['base']['ref'] + '/.github/CONTRIBUTING.md)):', '']
        lines += [f'- {item}' for item in errors]
    else:
        lines += ['Automated checks passed. A maintainer will still review the content.']
    if warnings:
        lines += ['', '**For the maintainer:**', ''] + [f'- {item}' for item in warnings]
    text = '\n'.join(lines)
    print(text)

    comments = api(f'/repos/{repo}/issues/{number}/comments?per_page=100')
    mine = next((c for c in comments if c['user']['login'] == 'github-actions[bot]'
                 and c['body'].startswith(MARKER)), None)
    if mine:
        api(f"/repos/{repo}/issues/comments/{mine['id']}", 'PATCH', {'body': text})
    else:
        api(f'/repos/{repo}/issues/{number}/comments', 'POST', {'body': text})
    if errors:
        api(f'/repos/{repo}/issues/{number}/labels', 'POST', {'labels': ['needs-work']})
    else:
        optional(f'/repos/{repo}/issues/{number}/labels/needs-work', 'DELETE')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
