import datetime as dt
import os
import unittest

import pr_gate

NOW = dt.datetime(2026, 12, 25, tzinfo=dt.timezone.utc)
BASE = '# T\n\n## Tools\n\n- [alpha](https://github.com/a/alpha) - A.\n'
BODY = '\n'.join(f'- [x] {box}' for box in pr_gate.REQUIRED_BOXES)
GOOD = {'fork': False, 'archived': False, 'license': {'key': 'mit'},
        'created_at': '2025-01-01T00:00:00Z', 'pushed_at': '2026-12-01T00:00:00Z'}


def run(line, repo=GOOD, files=('README.md',), body=BODY):
    return pr_gate.evaluate(BASE, BASE + line + '\n', list(files), body, lambda o, n: repo, NOW)


class GateTest(unittest.TestCase):
    def assert_error(self, fragment, *args, **kwargs):
        errors, _ = run(*args, **kwargs)
        self.assertTrue(any(fragment in e for e in errors), errors)

    def test_valid_entry(self):
        self.assertEqual(run('- [beta](https://github.com/b/beta) - B.'), ([], []))

    def test_rejections(self):
        line = '- [beta](https://github.com/b/beta) - B.'
        self.assert_error('90 days', line, {**GOOD, 'created_at': '2026-12-01T00:00:00Z'})
        self.assert_error('license', line, {**GOOD, 'license': None})
        self.assert_error('forks', line, {**GOOD, 'fork': True})
        self.assert_error('archived', line, {**GOOD, 'archived': True})
        self.assert_error('not found', line, None)
        self.assert_error('Change only', line, files=('README.md', 'x.py'))
        self.assert_error('checkbox', line, body='')
        self.assert_error('MCP servers', '- [b-mcp](https://github.com/b/b-mcp) - B.')
        self.assert_error('affiliate', '- [beta](https://github.com/b/beta?ref=x) - B.')
        self.assert_error('marketing', '- [beta](https://github.com/b/beta) - Blazing fast.')
        self.assert_error('source repository', '- [beta](https://example.com/) - B.')
        self.assert_error('must come before', '- [aaa](https://github.com/a/aaa) - A.')
        self.assert_error('duplicate', '- [beta](https://github.com/a/alpha/) - B.')
        self.assert_error('list entries', '## More https://spam.example')

    def test_two_tools(self):
        self.assert_error('One tool', '- [beta](https://github.com/b/beta) - B.\n'
                                      '- [gamma](https://github.com/g/gamma) - G.')

    def test_template_has_required_boxes(self):
        path = os.path.join(os.path.dirname(__file__), '..', 'PULL_REQUEST_TEMPLATE.md')
        with open(path, encoding='utf-8') as handle:
            ticked = handle.read().replace('- [ ]', '- [x]')
        self.assertEqual(run('- [beta](https://github.com/b/beta) - B.', body=ticked), ([], []))

    def test_issue_form_sections_exist_in_readme(self):
        root = os.path.join(os.path.dirname(__file__), '..', '..')
        with open(os.path.join(root, 'README.md'), encoding='utf-8') as handle:
            headings = {line[3:] for line in handle.read().splitlines() if line.startswith('## ')}
        with open(os.path.join(root, '.github', 'ISSUE_TEMPLATE', 'add-tool.yml'), encoding='utf-8') as handle:
            form = handle.read()
        options = form.split('options:\n', 1)[1].split('validations:', 1)[0]
        for line in options.splitlines():
            if line.strip():
                self.assertIn(line.strip()[2:], headings)

    def test_quote_neutralises_markdown(self):
        self.assertEqual(pr_gate.quote('a`@b'), "`a'@b`")


if __name__ == '__main__':
    unittest.main()
