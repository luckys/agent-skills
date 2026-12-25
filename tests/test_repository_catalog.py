import os
from pathlib import Path
import re
import sys
import unittest

import yaml

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
LINK_PATTERN = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
FENCED_BLOCK = re.compile(r'```[\s\S]*?```')


def parse_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        raise AssertionError(f'Missing YAML frontmatter in {path}')
    parts = text.split('---', 2)
    if len(parts) != 3:
        raise AssertionError(f'Unclosed YAML frontmatter in {path}')
    data = yaml.safe_load(parts[1]) or {}
    if not isinstance(data, dict):
        raise AssertionError(f'Frontmatter must be a mapping in {path}')
    return data


class RepositoryCatalogTest(unittest.TestCase):
    def test_agents_md_is_canonical_and_claude_md_links_to_it(self):
        agents_md = ROOT / 'AGENTS.md'
        claude_md = ROOT / 'CLAUDE.md'
        self.assertTrue(agents_md.is_file())
        self.assertFalse(agents_md.is_symlink(), 'AGENTS.md must be the canonical regular file')
        self.assertTrue(claude_md.is_symlink(), 'CLAUDE.md must be a symlink to AGENTS.md')
        self.assertEqual(os.readlink(claude_md), 'AGENTS.md')

    def test_skill_frontmatter_names_are_unique_and_boost_is_manual_only(self):
        skill_dirs = sorted(p for p in (ROOT / 'skills').iterdir() if p.is_dir())
        self.assertGreater(len(skill_dirs), 0)
        seen_names = set()
        readme = (ROOT / 'README.md').read_text(encoding='utf-8')
        readme_headings = re.findall(r'^### ([a-z0-9-]+)\s*$', readme, flags=re.MULTILINE)

        for directory in skill_dirs:
            skill_file = directory / 'SKILL.md'
            self.assertTrue(skill_file.is_file(), f'Missing SKILL.md in {directory}')
            meta = parse_frontmatter(skill_file)
            name = meta.get('name')
            description = meta.get('description', '')
            self.assertEqual(name, directory.name)
            self.assertNotIn(name, seen_names, f'Duplicate skill name: {name}')
            seen_names.add(name)
            self.assertTrue(
                isinstance(description, str) and description.startswith('Use '),
                f'{skill_file} description must start with "Use "',
            )

        boost_meta = parse_frontmatter(ROOT / 'skills/boost/SKILL.md')
        self.assertIs(
            boost_meta.get('disable-model-invocation'),
            True,
            'boost must set disable-model-invocation: true so ordinary sessions do not auto-invoke setup',
        )
        for manual_skill in ('deterministify', 'create-pull-request'):
            meta = parse_frontmatter(ROOT / 'skills' / manual_skill / 'SKILL.md')
            self.assertIs(
                meta.get('disable-model-invocation'),
                True,
                f'{manual_skill} must set disable-model-invocation: true',
            )
        create_rule_text = (ROOT / 'skills/create-rule/SKILL.md').read_text(encoding='utf-8').lower()
        self.assertIn('negative', create_rule_text)
        self.assertIn('positive', create_rule_text)
        create_pr_text = (ROOT / 'skills/create-pull-request/SKILL.md').read_text(encoding='utf-8').lower()
        self.assertIn('draft', create_pr_text)
        self.assertIn('publish', create_pr_text)
        self.assertEqual(len(readme_headings), len(set(readme_headings)), 'Duplicate skill heading in README.md')
        self.assertEqual(set(readme_headings), seen_names, 'README.md catalog headings must match skills/*')

    def test_markdown_relative_links_resolve_and_pi_client_is_documented(self):
        markdown_files = [
            ROOT / 'AGENTS.md',
            ROOT / 'README.md',
            *sorted((ROOT / 'docs').glob('*.md')),
            *sorted((ROOT / 'skills').rglob('*.md')),
        ]
        for md_file in markdown_files:
            content = FENCED_BLOCK.sub('', md_file.read_text(encoding='utf-8'))
            for raw_target in LINK_PATTERN.findall(content):
                target = raw_target.strip().split()[0]
                if target.startswith(('http://', 'https://', 'mailto:', '#')):
                    continue
                relative_part = target.split('#', 1)[0]
                if not relative_part:
                    continue
                resolved = (md_file.parent / relative_part).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f'Broken relative link in {md_file.relative_to(ROOT)}: {raw_target}',
                )

        clients_doc = (ROOT / 'skills/boost/references/clients.md').read_text(encoding='utf-8')
        verification_doc = (ROOT / 'skills/flow/references/verification.md').read_text(encoding='utf-8')
        self.assertIn('Pi', clients_doc)
        self.assertIn('/skill:flow', clients_doc)
        self.assertIn('Pi', verification_doc)

    def test_ci_workflow_is_valid_yaml_and_runs_test_suite(self):
        workflow_path = ROOT / '.github/workflows/ci.yml'
        self.assertTrue(workflow_path.is_file(), 'Missing .github/workflows/ci.yml')
        data = yaml.safe_load(workflow_path.read_text(encoding='utf-8'))
        self.assertIsInstance(data, dict)
        self.assertEqual(data.get('permissions'), {'contents': 'read'})
        verify_job = (data.get('jobs') or {}).get('verify')
        self.assertIsInstance(verify_job, dict)
        steps = verify_job.get('steps') or []
        run_commands = [step.get('run', '') for step in steps if isinstance(step, dict)]
        self.assertTrue(
            any('python3 -B -m unittest discover -s tests' in cmd for cmd in run_commands),
            'CI workflow must run python3 -B -m unittest discover -s tests',
        )


if __name__ == '__main__':
    unittest.main()
