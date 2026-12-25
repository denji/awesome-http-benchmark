#!/usr/bin/env python3
"""Structural checks for README.md (stdlib only)."""
import re
import sys

ENTRY = re.compile(r'^- \[(?P<name>[^\]]+)\]\((?P<url>https?://[^)\s]+)\) - (?P<desc>\S.*)$')


def slug(heading):
    return re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')


def parse(text):
    """Return (entries, errors). Lines before the first section after Contents are ignored."""
    entries, errors, section = [], [], None
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith('##'):
            title = line.lstrip('#').strip()
            section = None if title in ('Contents', 'Acknowledgements') else title
        elif section and re.match(r'^\s*[*+-] ', line):
            match = ENTRY.match(line)
            if match:
                entries.append({**match.groupdict(), 'section': section, 'line': number})
            else:
                errors.append(f'line {number}: expected "- [name](url) - Description."')
    return entries, errors


def check(text):
    entries, errors = parse(text)
    seen, previous = {}, {}
    for entry in entries:
        key = entry['url'].lower().rstrip('/')
        if key in seen:
            errors.append(f"line {entry['line']}: duplicate URL, first used on line {seen[key]}")
        seen.setdefault(key, entry['line'])
        last = previous.get(entry['section'])
        if last and entry['name'].lower() < last.lower():
            errors.append(f"line {entry['line']}: \"{entry['name']}\" must come before \"{last}\"")
        previous[entry['section']] = entry['name']
    anchors = {slug(line.lstrip('#').strip()) for line in text.splitlines() if line.startswith('#')}
    for anchor in re.findall(r'\]\(#([^)]+)\)', text):
        if anchor not in anchors:
            errors.append(f'broken table of contents anchor: #{anchor}')
    return errors


if __name__ == '__main__':
    with open(sys.argv[1] if len(sys.argv) > 1 else 'README.md', encoding='utf-8') as handle:
        problems = check(handle.read())
    for problem in problems:
        print(problem)
    sys.exit(1 if problems else 0)
