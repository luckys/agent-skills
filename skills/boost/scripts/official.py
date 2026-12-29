"""Install reviewed skills from pinned GitHub registry snapshots.

Community skills come from the midudev/autoskills registry. The user's
personal luckys/agent-skills source remains prioritized. Downloads are
verified against reviewed fingerprints and the static security checks in
guard.py before anything is published to a project.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True

import guard
import resources as r
import analysis

SOURCES = [
    ('personal', 'luckys/agent-skills', '.', 0),
    ('autoskills', 'midudev/autoskills', 'packages/autoskills/skills-registry', 10),
]
REPO = re.compile(r'^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$')


def prepare(registry_path):
    """Refresh pinned review checkouts for the personal and autoskills sources."""
    with tempfile.TemporaryDirectory(prefix='boost-catalog-') as temporary:
        path = Path(temporary) / 'sources.json'
        r.write_json(path, {'version': 1, 'sources': []})
        for source_id, repository, subdirectory, priority in SOURCES:
            r.fetch_source(repository, path, source_id=source_id, subdirectory=subdirectory)
            current = r.read_json(path)
            current['sources'][-1]['priority'] = priority
            r.write_json(path, current)
        result = r.read_json(path)
    r.write_json(registry_path, result)
    return {'registry': str(registry_path), 'sources': [s['id'] for s in result['sources']],
            'installation': 'verified registry snapshot'}


def cli_lock(project):
    path = project / 'skills-lock.json'
    r.check_parent(path, project)
    if path.is_symlink():
        raise ValueError('The skills lock must not be a symlink.')
    data = r.read_json(path) if path.exists() else {'version': 1, 'skills': {}}
    if data.get('version') != 1 or not isinstance(data.get('skills'), dict):
        raise ValueError('Unsupported skills lock; preserve it and reconcile manually.')
    return path, data


def package_path(item):
    return r.DATA / 'installed-skills' / item['repository'].replace('/', '--') / item['name'] / item['sha256']


def cache_package(item, stage):
    destination = package_path(item)
    if destination.exists():
        if r.fingerprint(destination, destination.parent) != item['sha256']:
            raise ValueError(f'Downloaded package was modified; preserve it and reconcile: {destination}')
        return
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.package-', dir=destination.parent) as temporary:
        prepared = Path(temporary) / 'bundle'
        shutil.copytree(stage / item['destination'], prepared, symlinks=True, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '*.pyo'))
        prepared.rename(destination)


def plan(project, selection, registry):
    clients = selection.get('clients', sorted(r.CLIENTS))
    if not clients or not set(clients) <= r.CLIENTS:
        raise ValueError('Select at least one known client.')
    candidates, warnings = r.catalog(registry)
    lookup = {item['id']: item for item in candidates}
    lock_path, previous = r.project_lock(project)
    _, official_lock = cli_lock(project)
    owned = {item['destination']: item for item in previous['resources']}
    requested = selection.get('resources', [])
    if not requested:
        raise ValueError('Selection is empty.')
    selected, names = [], set()
    for entry in requested:
        item = lookup.get(entry.get('id'))
        if item is None or item['kind'] != 'skill':
            raise ValueError('install accepts reviewed portable skills; use link separately for native profiles.')
        repository = item.get('repository')
        if not repository or not REPO.fullmatch(repository):
            raise ValueError(f'No upstream repository for {item["id"]}; refresh the official catalog instead of installing a local copy.')
        if entry.get('reviewed_sha256') != item['sha256'] or not str(entry.get('reason', '')).strip():
            raise ValueError(f'Content changed or not reviewed with a rationale: {item["id"]}')
        if item['name'] in names:
            raise ValueError('Resolve overlapping skill names before installation.')
        names.add(item['name'])
        destination = '.agents/skills/' + item['name']
        path = project / destination
        r.check_parent(path, project)
        old = owned.get(destination)
        action, is_owned = 'create', True
        if path.is_symlink():
            if not old or not old.get('owned') or str(path.resolve()) != str(Path(old['target']).resolve()):
                raise ValueError(f'Foreign symlink collision: {path}')
            if old.get('installation') in {'skills-cli', 'registry'} and str(path.resolve()) == str(package_path(item).resolve()) and r.fingerprint(path.resolve(), package_path(item).parent) == item['sha256']:
                action = 'keep'
            else:
                action = 'replace-owned'
        elif path.exists():
            if not path.is_dir():
                raise ValueError(f'Existing user file collision: {path}')
            actual = r.fingerprint(path, project)
            registered = official_lock['skills'].get(item['name'], {}).get('source') == repository
            managed = old and old.get('installation') in {'skills-cli', 'registry'}
            if managed and old.get('owned') and actual == old['sha256']:
                action = 'replace-owned'
            else:
                raise ValueError(f'Existing or user-modified skill collision: {path}')
        recorded_source = official_lock['skills'].get(item['name'], {}).get('source')
        if old and old.get('installation') in {'skills-cli', 'registry'} and recorded_source != old.get('repository'):
            raise ValueError(f'User changed the registry source record: {item["name"]}')
        if recorded_source and recorded_source != repository and not (old and old.get('owned')):
            raise ValueError(f'Registry lock source collision: {item["name"]}')
        selected.append({**item, 'destination': destination, 'target': str(package_path(item)), 'source_root': str(package_path(item).parent),
                         'review_source': item['path'], 'installation': 'registry', 'reason': entry['reason'],
                         'discovery': entry.get('discovery', {}),
                         'owned': is_owned, 'action': action})
    facts = r.inspect_project(project)
    review = analysis.validate_coverage(project, facts, selection, selected, previous, r.fingerprint)
    return {'project': str(project), 'plan': selected, 'review': review, 'warnings': warnings}, lock_path, previous


def download(item, stage):
    source = Path(item['review_source'])
    if not source.is_dir() or source.is_symlink():
        raise ValueError(f'Registry installation failed for {item["repository"]}:{item["name"]}: missing reviewed source.')
    destination = stage / item['destination']
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copytree(source, destination, symlinks=True, ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '*.pyo'))
    except OSError as exc:
        raise ValueError(f'Registry installation failed for {item["repository"]}:{item["name"]}: {exc}') from exc
    issues = guard.validate_skill(destination)
    if issues:
        raise ValueError(f'Static security check failed for {item["name"]}: {"; ".join(issues)}')
    if r.fingerprint(destination, stage) != item['sha256']:
        raise ValueError(f'Upstream content changed since review: {item["id"]}. Refresh and review before retrying.')
    _, metadata = cli_lock(stage)
    receipt = {
        'source': item['repository'],
        'sourceType': 'registry',
        'skillPath': item.get('upstream_skill_path') or f'{item["repository"]}/{item["name"]}',
        'revision': item['revision'],
        'computedHash': item['sha256'],
    }
    if item.get('upstream_repository'):
        receipt['upstreamSource'] = item['upstream_repository']
    if item.get('upstream_revision'):
        receipt['upstreamRevision'] = item['upstream_revision']
    metadata['skills'][item['name']] = receipt
    r.write_json(stage / 'skills-lock.json', metadata)
    return receipt


def install(project, selection, registry, apply=False):
    preview, _, _ = plan(project, selection, registry)
    if not apply:
        return {**preview, 'apply': False}
    with tempfile.TemporaryDirectory(prefix='boost-registry-') as temporary:
        stage = Path(temporary)
        receipts = {}
        for item in preview['plan']:
            if item['action'] != 'keep':
                receipts[item['name']] = download(item, stage)
                cache_package(item, stage)
        with r.locked_project(project):
            current, lock_path, previous = plan(project, selection, registry)
            official_path, official_lock = cli_lock(project)
            lock_bytes = lock_path.read_bytes() if lock_path.exists() else None
            official_bytes = official_path.read_bytes() if official_path.exists() else None
            journal = []
            with tempfile.TemporaryDirectory(prefix='.boost-publish-', dir=project / '.agents') as publishing:
                publishing = Path(publishing)
                try:
                    for item in current['plan']:
                        if item['action'] == 'keep':
                            continue
                        bundle = package_path(item)
                        if not bundle.is_dir() or r.fingerprint(bundle, bundle.parent) != item['sha256']:
                            raise ValueError('Project changed during download; retry from a fresh preview.')
                        (publishing / item['name']).symlink_to(bundle, target_is_directory=True)
                    for item in current['plan']:
                        if item['action'] == 'keep':
                            continue
                        dest = project / item['destination']
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        backup = publishing / ('old-' + item['name'])
                        if dest.exists() or dest.is_symlink():
                            dest.rename(backup)
                            journal.append((dest, backup))
                        else:
                            journal.append((dest, None))
                        (publishing / item['name']).rename(dest)
                    merged = {item['destination']: item for item in previous['resources']}
                    for item in current['plan']:
                        merged[item['destination']] = {k: v for k, v in item.items() if k not in {'action', 'path', 'description', 'priority', 'clients', 'format', 'review_source'}}
                        if item['name'] in receipts:
                            official_lock['skills'][item['name']] = receipts[item['name']]
                    r.write_json(official_path, official_lock)
                    r.write_json(lock_path, {'version': 1, 'clients': selection.get('clients', sorted(r.CLIENTS)),
                                            'resources': list(merged.values()), 'notes': selection.get('notes', []),
                                            **current['review']})
                except BaseException:
                    for dest, backup in reversed(journal):
                        if dest.is_symlink(): dest.unlink()
                        elif dest.exists(): shutil.rmtree(dest)
                        if backup is not None: backup.rename(dest)
                    for path, contents in [(official_path, official_bytes), (lock_path, lock_bytes)]:
                        if contents is None: path.unlink(missing_ok=True)
                        else: path.write_bytes(contents)
                    raise
    return {**current, 'apply': True}


def remove(project, lock_path, lock, apply=False):
    official_path, official_lock = cli_lock(project)
    planned = []
    for item in lock['resources']:
        if not item.get('owned'):
            continue
        path = project / item['destination']
        r.check_parent(path, project)
        if item.get('installation') in {'skills-cli', 'registry'}:
            if not path.is_symlink() or str(path.resolve()) != str(Path(item['target']).resolve()) or not path.is_dir() or r.fingerprint(path.resolve(), Path(item['source_root'])) != item['sha256']:
                raise ValueError(f'User changed upstream skill; will not remove it: {path}')
            if official_lock['skills'].get(item['name'], {}).get('source') != item['repository']:
                raise ValueError(f'Registry source changed; preserve it: {item["name"]}')
        elif not path.is_symlink() or str(path.resolve()) != str(Path(item['target']).resolve()):
            raise ValueError(f'User changed managed link; will not remove it: {path}')
        planned.append((path, item))
    if apply:
        original_lock = lock_path.read_bytes()
        original_official = official_path.read_bytes() if official_path.exists() else None
        moved = []
        with tempfile.TemporaryDirectory(prefix='.boost-remove-', dir=project / '.agents') as temporary:
            try:
                for index, (path, item) in enumerate(planned):
                    backup = Path(temporary) / str(index)
                    path.rename(backup)
                    moved.append((path, backup))
                    if item.get('installation') in {'skills-cli', 'registry'}:
                        official_lock['skills'].pop(item['name'], None)
                r.write_json(official_path, official_lock)
                updated = {**lock, 'resources': [item for item in lock['resources'] if not item.get('owned')]}
                r.write_json(lock_path, updated)
            except BaseException:
                for path, backup in reversed(moved): backup.rename(path)
                lock_path.write_bytes(original_lock)
                if original_official is None: official_path.unlink(missing_ok=True)
                else: official_path.write_bytes(original_official)
                raise
    return {'apply': apply, 'links': [str(path.relative_to(project)) for path, _ in planned]}
