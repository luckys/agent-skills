import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/boost/scripts'))
import resources as r


class AnalysisTest(unittest.TestCase):
    def test_deep_domain_code_ci_and_container_are_found_without_guessing_a_cloud(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            domain = project / 'layers/trading/server/trading/domain/Order.ts'
            domain.parent.mkdir(parents=True)
            domain.write_text('export class Order extends AggregateRoot {}')
            workflow = project / '.github/workflows/ci.yml'
            workflow.parent.mkdir(parents=True)
            workflow.write_text('name: CI\njobs: {}\n')
            (project / 'Dockerfile').write_text('FROM node:24\n')
            (project / '.env').write_text('DATABASE_URL=do-not-read\n')
            (project / 'package.json').write_text(json.dumps({'dependencies': {'nuxt': '^4.6.1', 'drizzle-orm': '^0.45.2'}, 'devDependencies': {'vitest': '^4.1.10', 'typescript': '^6.0.3'}}))
            (project / 'pnpm-lock.yaml').write_text('importers:\n  .:\n    devDependencies:\n      vitest:\n        version: 4.1.10\n')
            facts = r.inspect_project(project)
            self.assertTrue({'ddd', 'oop', 'github-actions', 'docker', 'nuxt', 'vue', 'drizzle', 'vitest', 'typescript'} <= set(facts['capabilities']))
            self.assertEqual(facts['capabilities']['vitest']['evidence'][0]['resolved'], {'pnpm-lock.yaml': '4.1.10'})
            self.assertEqual(facts['context_inventory']['deployment'][0]['target_hint'], 'container')
            self.assertNotIn('vercel', facts['capabilities'])
            self.assertNotIn('do-not-read', json.dumps(facts))
            self.assertEqual(facts['lifecycle']['observability']['status'], 'unknown')

    def test_directory_name_alone_does_not_prove_ddd(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            (project / 'domain').mkdir()
            (project / 'domain/data.ts').write_text('export const value = 1')
            self.assertNotIn('ddd', r.inspect_project(project)['capabilities'])

    def test_monorepo_versions_are_associated_with_the_correct_importer(self):
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            app = project / 'apps/web'
            app.mkdir(parents=True)
            (app / 'package.json').write_text(json.dumps({'devDependencies': {'vitest': '^4.1.10'}}))
            (project / 'pnpm-lock.yaml').write_text('importers:\n  apps/web:\n    devDependencies:\n      vitest:\n        version: 4.1.10\n  apps/legacy:\n    devDependencies:\n      vitest:\n        version: 3.2.0\n')
            evidence = r.inspect_project(project)['capabilities']['vitest']['evidence'][0]
            self.assertEqual(evidence['path'], 'apps/web/package.json')
            self.assertEqual(evidence['resolved'], {'pnpm-lock.yaml': '4.1.10'})

    def test_search_uses_local_catalog_entries_and_owner_filter(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for source_id, repository, name in [('autoskills', 'midudev/autoskills', 'accessibility'),
                                                ('personal', 'luckys/agent-skills', 'vue')]:
                library = root / source_id
                folder = library / name
                folder.mkdir(parents=True)
                (folder / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: {name} guidance\n---\nBody\n')
            registry = {'sources': [{'id': 'autoskills', 'path': str(root / 'autoskills'), 'repository': 'midudev/autoskills'},
                                    {'id': 'personal', 'path': str(root / 'personal'), 'repository': 'luckys/agent-skills'}]}
            result = r.search_resources(registry, 'guidance', 'luckys')
            self.assertEqual(result['matching'], 1)
            self.assertEqual(result['resources'][0]['repository'], 'luckys/agent-skills')
            self.assertEqual(r.search_resources(registry, 'guidance')['matching'], 2)
            self.assertFalse(hasattr(r, 'search_command'))


if __name__ == '__main__':
    unittest.main()
