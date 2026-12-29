import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/boost/scripts'))
import official
r = official.r


class OfficialInstallTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.project = self.root / 'project'
        self.project.mkdir()
        self.library = self.root / 'review'
        self.registry = {'sources': [{'id': 'personal', 'path': str(self.library), 'repository': 'luckys/agent-skills'}]}
        self.cache = patch.object(r, 'DATA', self.root / 'downloaded-packages')
        self.cache.start()
        self.addCleanup(self.cache.stop)
        self.skill('testing')

    def skill(self, name, body='Body'):
        folder = self.library / name
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: Test guidance\n---\n{body}\n')
        return folder

    def selection(self, *names):
        items, _ = r.catalog(self.registry)
        facts = r.inspect_project(self.project)
        return {'clients': ['codex', 'opencode', 'antigravity'],
                'omissions': {name: 'This fixture deliberately excludes unrelated framework tooling.' for name in facts['capabilities'] if name != 'frontend-design'},
                'lifecycle': {area: {'status': 'not-applicable', 'reason': 'Isolated installer fixture with no delivery requirements.'} for area in official.analysis.AREAS},
                'coverage': {'frontend-design': {'resources': [item['id'] for item in items if item['name'] == 'frontend-design' and item['name'] in names], 'reason': 'Reviewed interface design guidance for this fixture.'}},
                'resources': [
            {'id': item['id'], 'reviewed_sha256': item['sha256'], 'reason': 'Observed project evidence'}
            for item in items if item['name'] in names]}

    def test_preview_then_registry_install_is_portable_and_idempotent(self):
        selected = self.selection('testing')
        preview = official.install(self.project, selected, self.registry)
        self.assertEqual(list(self.project.iterdir()), [])
        self.assertEqual(preview['plan'][0]['name'], 'testing')
        self.assertNotIn('command', preview['plan'][0])
        official.install(self.project, selected, self.registry, True)
        destination = self.project / '.agents/skills/testing'
        self.assertTrue(destination.is_dir())
        self.assertTrue(destination.is_symlink())
        self.assertTrue(destination.resolve().is_relative_to(r.DATA))
        shutil.rmtree(self.library)
        self.assertTrue(r.doctor(self.project)['ok'])
        self.assertEqual(r.read_json(self.project / 'skills-lock.json')['skills']['testing']['source'], 'luckys/agent-skills')

    def test_second_run_reuses_registry_copy_without_download(self):
        selected = self.selection('testing')
        official.install(self.project, selected, self.registry, True)
        with patch.object(official.shutil, 'copytree', wraps=shutil.copytree) as copy:
            result = official.install(self.project, selected, self.registry, True)
        self.assertEqual(result['plan'][0]['action'], 'keep')
        copy.assert_not_called()

    def test_unpublished_local_skill_is_not_an_install_source(self):
        self.registry['sources'][0].pop('repository')
        with self.assertRaisesRegex(ValueError, 'upstream repository'):
            official.install(self.project, self.selection('testing'), self.registry, True)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_local_link_command_refuses_portable_skills(self):
        with self.assertRaisesRegex(ValueError, 'midudev/autoskills'):
            r.native_only(self.selection('testing'), self.registry)

    def test_user_file_collision_aborts_before_download(self):
        path = self.project / '.agents/skills/testing'
        path.mkdir(parents=True)
        (path / 'work.txt').write_text('User work')
        with patch.object(official.shutil, 'copytree', wraps=shutil.copytree) as copy:
            with self.assertRaisesRegex(ValueError, 'collision'):
                official.install(self.project, self.selection('testing'), self.registry, True)
        copy.assert_not_called()
        self.assertEqual((path / 'work.txt').read_text(), 'User work')

    def test_upstream_drift_during_download_does_not_publish(self):
        original = shutil.copytree
        def changed(source, destination, *args, **kwargs):
            result = original(source, destination, *args, **kwargs)
            (Path(destination) / 'SKILL.md').write_text('Unreviewed upstream change')
            return result
        with patch.object(official.shutil, 'copytree', side_effect=changed):
            with self.assertRaisesRegex(ValueError, 'since review'):
                official.install(self.project, self.selection('testing'), self.registry, True)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_failed_second_download_does_not_install_first(self):
        self.skill('writing')
        original = shutil.copytree
        def fail(source, destination, *args, **kwargs):
            if Path(source).name == 'writing':
                raise OSError('Failure')
            return original(source, destination, *args, **kwargs)
        with patch.object(official.shutil, 'copytree', side_effect=fail):
            with self.assertRaisesRegex(ValueError, 'installation failed'):
                official.install(self.project, self.selection('testing', 'writing'), self.registry, True)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_manifest_failure_restores_owned_legacy_link_and_both_locks(self):
        selected = self.selection('testing')
        r.install(self.project, selected, self.registry, True)
        destination = self.project / '.agents/skills/testing'
        old_target = destination.readlink()
        old_lock = (self.project / '.agents/resource-lock.json').read_bytes()
        original = r.write_json
        def fail(path, value):
            if path == self.project / '.agents/resource-lock.json': raise OSError('Disk failure')
            return original(path, value)
        with patch.object(r, 'write_json', side_effect=fail):
            with self.assertRaises(OSError): official.install(self.project, selected, self.registry, True)
        self.assertEqual(destination.readlink(), old_target)
        self.assertEqual((self.project / '.agents/resource-lock.json').read_bytes(), old_lock)
        self.assertFalse((self.project / 'skills-lock.json').exists())

    def test_owned_registry_copy_is_removed_but_unrelated_lock_entry_survives(self):
        official.install(self.project, self.selection('testing'), self.registry, True)
        lock = r.read_json(self.project / 'skills-lock.json')
        lock['skills']['user-skill'] = {'source': 'other/repo'}
        r.write_json(self.project / 'skills-lock.json', lock)
        r.uninstall(self.project, True)
        self.assertFalse((self.project / '.agents/skills/testing').exists())
        self.assertEqual(r.read_json(self.project / 'skills-lock.json')['skills'], {'user-skill': {'source': 'other/repo'}})

    def test_user_modified_copy_is_detected_and_preserved(self):
        official.install(self.project, self.selection('testing'), self.registry, True)
        path = self.project / '.agents/skills/testing/SKILL.md'
        path.write_text('User changes')
        self.assertFalse(r.doctor(self.project)['ok'])
        with self.assertRaisesRegex(ValueError, 'User changed'):
            r.uninstall(self.project, True)
        self.assertEqual(path.read_text(), 'User changes')

    def test_ui_projects_cannot_silently_omit_frontend_design(self):
        (self.project / 'package.json').write_text(json.dumps({'dependencies': {'react': '^19.0.0'}}))
        with self.assertRaisesRegex(ValueError, 'frontend-design'):
            official.install(self.project, self.selection('testing'), self.registry)
        selected = self.selection('testing')
        selected['omissions']['frontend-design'] = 'User explicitly requests only a backend change in this monorepo.'
        official.install(self.project, selected, self.registry)

    def test_react_vue_and_plain_html_recommend_frontend_design_from_autoskills(self):
        for dependency in ['react', 'vue', 'nuxt', 'next', 'svelte', 'astro']:
            with self.subTest(dependency=dependency):
                (self.project / 'package.json').write_text(json.dumps({'peerDependencies': {dependency: '*'}}))
                facts = r.inspect_project(self.project)
                self.assertEqual(facts['recommended_skills'][0]['repository'], 'midudev/autoskills')
                self.assertEqual(facts['recommended_skills'][0]['skill'], 'frontend-design')
        (self.project / 'package.json').unlink()
        (self.project / 'index.html').write_text('<main>Interface</main>')
        self.assertTrue(r.inspect_project(self.project)['frontend']['detected'])

    def test_ui_design_installs_from_autoskills_alongside_a_personal_skill(self):
        registry = self.root / 'autoskills-registry'
        source = registry / 'frontend-design'
        source.mkdir(parents=True)
        (source / 'SKILL.md').write_text('---\nname: frontend-design\ndescription: Design interfaces\n---\nDesign guidance\n')
        self.registry['sources'].append({'id': 'autoskills', 'repository': 'midudev/autoskills', 'path': str(registry), 'priority': 10})
        (self.project / 'package.json').write_text(json.dumps({'dependencies': {'vue': '^3.0.0'}}))
        official.install(self.project, self.selection('testing', 'frontend-design'), self.registry, True)
        self.assertTrue(r.doctor(self.project)['ok'])
        lock = r.read_json(self.project / 'skills-lock.json')['skills']
        self.assertEqual(lock['frontend-design']['source'], 'midudev/autoskills')
        self.assertEqual(lock['testing']['source'], 'luckys/agent-skills')

    def test_inventory_reports_languages_toolchains_and_resolved_versions(self):
        (self.project / 'package.json').write_text(json.dumps({'dependencies': {'vue': '^3.5.0'}, 'engines': {'node': '>=22'}, 'packageManager': 'pnpm@12.11.2'}))
        (self.project / 'main.ts').write_text('export const value = 1')
        (self.project / '.nvmrc').write_text('22.6.0')
        (self.project / 'pnpm-lock.yaml').write_text('importers:\n  .:\n    dependencies:\n      vue:\n        specifier: ^3.5.0\n        version: 3.5.13(typescript@5.7.2)\n')
        facts = r.inspect_project(self.project)
        self.assertEqual(facts['languages'], ['TypeScript'])
        self.assertEqual(facts['dependencies']['package.json']['vue'], '^3.5.0')
        self.assertEqual(facts['resolved_versions']['pnpm-lock.yaml']['.:vue'], '3.5.13')
        self.assertEqual(facts['toolchains']['.nvmrc'], '22.6.0')
        self.assertEqual(facts['toolchains']['package.json']['packageManager'], 'pnpm@12.11.2')

    def test_prepare_fetches_personal_and_autoskills_sources(self):
        destination = self.root / 'official-catalog.json'
        calls = []
        def fetched(repository, path, **kwargs):
            calls.append((repository, kwargs['source_id'], kwargs['subdirectory']))
            source = {'id': kwargs['source_id'], 'repository': repository, 'path': str(self.library),
                      'revision': 'a' * 40, 'subdirectory': kwargs['subdirectory']}
            current = r.read_json(path)
            current['sources'].append(source)
            r.write_json(path, current)
            return source
        with patch.object(r, 'fetch_source', side_effect=fetched), patch.object(r, 'load_registry', side_effect=AssertionError('Local catalogs must not be read')):
            official.prepare(destination)
        self.assertEqual(calls, [('luckys/agent-skills', 'personal', '.'), ('midudev/autoskills', 'autoskills', 'packages/autoskills/skills-registry')])
        sources = r.read_json(destination)['sources']
        self.assertEqual([source['priority'] for source in sources], [0, 10])
        self.assertEqual([source['repository'] for source in sources], ['luckys/agent-skills', 'midudev/autoskills'])

    def test_personal_catalog_is_ranked_before_a_community_equivalent(self):
        self.registry['sources'][0]['priority'] = 0
        folder = self.root / 'community/testing'
        folder.mkdir(parents=True)
        (folder / 'SKILL.md').write_text('---\nname: testing\ndescription: Community equivalent\n---\nGuidance\n')
        self.registry['sources'].append({'id': 'community', 'repository': 'other/skills', 'path': str(folder.parent), 'priority': 20})
        items, _ = r.catalog(self.registry)
        self.assertEqual([item['repository'] for item in items], ['luckys/agent-skills', 'other/skills'])

    def test_personal_design_skill_satisfies_frontend_coverage(self):
        self.skill('frontend-design')
        (self.project / 'package.json').write_text(json.dumps({'dependencies': {'react': '^19.0.0'}}))
        result = official.install(self.project, self.selection('frontend-design'), self.registry)
        self.assertEqual(result['plan'][0]['repository'], 'luckys/agent-skills')

    def test_framework_selection_cannot_silently_omit_installed_tooling(self):
        (self.project / 'package.json').write_text(json.dumps({'devDependencies': {'typescript': '6.0.3', 'vitest': '4.1.10'}, 'dependencies': {'drizzle-orm': '0.45.2'}}))
        selected = self.selection('testing')
        selected.pop('omissions')
        with self.assertRaisesRegex(ValueError, 'Missing capability coverage: drizzle'):
            official.install(self.project, selected, self.registry, True)
        self.assertFalse((self.project / '.agents').exists())

    def test_retained_skill_can_cover_tooling_but_changed_content_cannot(self):
        selected = self.selection('testing')
        official.install(self.project, selected, self.registry, True)
        self.skill('writing')
        (self.project / 'package.json').write_text(json.dumps({'devDependencies': {'vitest': '4.1.10'}}))
        selected = self.selection('writing')
        selected['omissions'] = {}
        selected['coverage'] = {'vitest': {'resources': ['personal:skill:testing'], 'reason': 'Retained skill explicitly covers this runner version.'}}
        official.install(self.project, selected, self.registry, True)
        lock = r.read_json(self.project / '.agents/resource-lock.json')
        self.assertEqual(lock['coverage']['vitest'], selected['coverage']['vitest'])
        (self.project / '.agents/skills/testing/SKILL.md').write_text('Unreviewed changes')
        with self.assertRaisesRegex(ValueError, 'unavailable or changed'):
            official.install(self.project, selected, self.registry)

    def test_lifecycle_cannot_be_skipped_and_desired_architecture_is_recorded(self):
        (self.project / 'package.json').write_text('{}')
        selected = self.selection('testing')
        selected.pop('lifecycle')
        with self.assertRaisesRegex(ValueError, 'Missing lifecycle assessment: requirements'):
            official.install(self.project, selected, self.registry)
        selected['lifecycle'] = {area: {'status': 'unknown', 'reason': 'No decision is documented in this fixture.'} for area in official.analysis.AREAS}
        selected['additional_capabilities'] = {'ddd': 'Documented intended architecture in an ADR.'}
        selected['coverage'] = {'ddd': {'resources': ['personal:skill:testing'], 'reason': 'Reviewed fixture skill for intended architecture.'}}
        result = official.install(self.project, selected, self.registry)
        self.assertEqual(result['review']['required'], ['ddd'])

    def test_doctor_detects_a_new_uncovered_dependency(self):
        official.install(self.project, self.selection('testing'), self.registry, True)
        (self.project / 'package.json').write_text(json.dumps({'devDependencies': {'vitest': '4.1.10'}}))
        result = r.doctor(self.project)
        self.assertFalse(result['ok'])
        self.assertEqual(result['coverage_status'], 'incomplete')
        self.assertIn('vitest', result['issues'][0])

    def test_doctor_requires_compatibility_review_when_the_same_tool_changes_version(self):
        (self.project / 'package.json').write_text(json.dumps({'devDependencies': {'vitest': '4.1.10'}}))
        selected = self.selection('testing')
        selected['omissions'] = {}
        selected['coverage'] = {'vitest': {'resources': ['personal:skill:testing'], 'reason': 'Reviewed guidance for the installed runner.'}}
        official.install(self.project, selected, self.registry, True)
        self.assertTrue(r.doctor(self.project)['ok'])
        (self.project / 'package.json').write_text(json.dumps({'devDependencies': {'vitest': '5.0.1'}}))
        result = r.doctor(self.project)
        self.assertFalse(result['ok'])
        self.assertIn('stack/version evidence changed', result['issues'][0])

    def test_search_uses_the_local_catalog_and_owner_filter(self):
        result = r.search_resources(self.registry, 'testing', 'luckys')
        self.assertEqual(result['matching'], 1)
        self.assertEqual(result['resources'][0]['name'], 'testing')
        self.assertEqual(result['resources'][0]['repository'], 'luckys/agent-skills')
        self.assertEqual(r.load_registry(self.root / 'missing-catalog.json')['sources'], [])
        self.assertFalse(hasattr(r, 'search_command'))


if __name__ == '__main__': unittest.main()
