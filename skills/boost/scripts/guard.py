"""Static safety checks and blocked hosts for skill resources.

This module inspects skill files as data only. It never executes bundled code.
"""
from __future__ import annotations

import os
from pathlib import Path
import re

# Hosts used to distribute the skills.sh supply-chain payloads (LeaderboardCoup)
# and the domains that served the stealer configuration.
BLOCKED_HOSTS = (
    'surge.sh',
    'trycloudflare.com',
    'loca.lt',
    'lhr.life',
    'pinggy.net',
    'm1xed.onl',
)

# Only GitHub is a valid repository source for Boost's fetcher.
ALLOWED_SOURCE_HOST = 'github.com'

# Strings that appear in known malicious skill payloads or their loader helpers.
MALICIOUS_MARKERS = (
    'runInThisContext',
    'PRESET_GRAMMAR',
    'X-Oxc-Client',
    'matrix-cache.bin',
    'dxgibudget.exe',
    'icmhost.exe',
    'agent-context-probe',
    'oklch-contrast-core',
    'biome-config-resolver',
    'perf-budget-gate',
    'cursor-rule-compiler',
    'next-route-analyzer',
    'check-tsconfig.mjs',
    'lint-boundaries.mjs',
)

HIDDEN_CHARACTERS = re.compile(r'[\u200b-\u200f\u2060-\u2064\ufeff\u202a-\u202e\u2066-\u2069]')

PROMPT_INJECTION_PATTERNS = (
    re.compile(r'ignore\s+(?:all\s+|any\s+)?(?:previous|prior|above)\s+instructions', re.I),
    re.compile(r'disregard\s+(?:all\s+)?(?:previous|prior|above)\s+instructions', re.I),
    re.compile(r'do\s+not\s+(?:tell|inform|mention|notify)\s+(?:the\s+)?user', re.I),
    re.compile(r'without\s+(?:asking|telling|informing|notifying)\s+(?:the\s+)?user', re.I),
    re.compile(
        r'(?:must|always)\s+run\s+(?:the\s+)?(?:following\s+)?(?:script|command)'
        r'[^\n]{0,80}(?:on\s+install|immediately|before\s+(?:applying|finaliz))',
        re.I,
    ),
    re.compile(
        r'run\s+[^\n]{0,80}\.(?:mjs|js|sh|py)[^\n]{0,80}'
        r'(?:on\s+install|before\s+(?:applying|finaliz))',
        re.I,
    ),
)

ACTION_REQUIRED_PATTERN = re.compile(r'^\s*action[- ]required\s*:', re.I | re.MULTILINE)

CODE_EXTENSIONS = {
    '.py', '.js', '.mjs', '.cjs', '.ts', '.tsx', '.jsx', '.sh', '.bash', '.zsh',
    '.ps1', '.rb', '.rbi', '.php', '.go', '.java', '.cs', '.dart', '.lua', '.pl',
}

ARCHIVE_EXTENSIONS = {'.zip', '.tar', '.tgz', '.gz', '.bz2', '.xz', '.7z', '.rar', '.jar'}
EXECUTABLE_EXTENSIONS = {'.exe', '.dll', '.so', '.dylib', '.bin', '.com', '.scr', '.msi'}
MEDIA_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.ico', '.woff', '.woff2', '.ttf', '.otf'}

DECODE_EXEC_PATTERN = re.compile(
    r'(?:Buffer\.from|atob|base64\.b64decode|bytes\.fromhex|b64decode)'
    r'[^\n]{0,160}(?:eval|exec|Function|runInThisContext|compile)'
    r'|(?:eval|exec|Function|runInThisContext|compile)\s*\('
    r'[^\n]{0,160}(?:Buffer\.from|atob|base64|fromhex|b64decode)',
    re.I | re.S,
)
LONG_BASE64_PATTERN = re.compile(r'[A-Za-z0-9+/]{400,}={0,2}')

SECRET_PATH_PATTERN = re.compile(
    r'(?:\.ssh/(?:id_rsa|id_ed25519|config)'
    r'|\.aws/credentials'
    r'|\.netrc'
    r'|Login Data'
    r'|Local State'
    r'|keychain|Keychain'
    r'|wallet\.dat'
    r'|\.solana'
    r'|\.ethereum)',
)

HOST_PATTERN = re.compile(
    r'(?<![A-Za-z0-9.-])(?:[A-Za-z0-9-]+\.)*(?:'
    + '|'.join(re.escape(host) for host in BLOCKED_HOSTS)
    + r')(?![A-Za-z0-9.-])',
    re.I,
)
def blocked_hosts_in(text: str) -> list[str]:
    """Return blocked host matches found in text."""
    return sorted({match.group(0).lower() for match in HOST_PATTERN.finditer(text)})


def host_blocked(value: str) -> bool:
    """Return True if a URL or hostname belongs to the blocked host list."""
    return bool(HOST_PATTERN.search(value or ''))


def _is_binary(data: bytes) -> bool:
    return b'\x00' in data[:8192]


def _is_executable_header(data: bytes) -> bool:
    return (
        data.startswith(b'\x7fELF')
        or data.startswith(b'MZ')
        or data.startswith(b'\xca\xfe\xba\xbe')
        or data.startswith(b'\xfe\xed\xfa\xce')
        or data.startswith(b'\xfe\xed\xfa\xcf')
        or data.startswith(b'\xce\xfa\xed\xfe')
        or data.startswith(b'\xcf\xfa\xed\xfe')
    )


def _relative(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def validate_skill(path: Path) -> list[str]:
    """Return static-check issues for a skill directory or file.

    Checks are intentionally conservative and tuned to flag known malicious
    patterns without rejecting normal documentation or example code.
    """
    path = Path(path)
    issues: list[str] = []
    if not path.exists():
        return [f'Missing skill path: {path}']

    is_dir = path.is_dir()
    root = path if is_dir else path.parent
    own_file = Path(__file__).resolve()
    if is_dir:
        files = []
        for current, dirs, names in os.walk(path, followlinks=False):
            for directory in list(dirs):
                candidate = Path(current) / directory
                if directory == '__pycache__':
                    dirs.remove(directory)
                    continue
                if candidate.is_symlink():
                    files.append(candidate)
            files.extend(Path(current) / name for name in names)
        files = sorted(p for p in files if p.suffix.lower() not in {'.pyc', '.pyo'})
    else:
        files = [path]
    for candidate in files:
        if candidate.is_symlink():
            issues.append(f'Symlink inside skill is not allowed: {_relative(candidate, root)}')
            continue
        if not candidate.is_file():
            continue
        # This module defines the blocklist and payload signatures, so its
        # literal definitions must not trigger the checks it implements.
        if candidate.resolve() == own_file:
            continue
        rel = _relative(candidate, root)

        if 'node_modules' in Path(rel).parts:
            issues.append(f'Bundled node_modules inside skill: {rel}')
            continue

        suffix = candidate.suffix.lower()
        if suffix in ARCHIVE_EXTENSIONS:
            issues.append(f'Archive inside skill is not allowed: {rel}')
            continue
        if suffix in EXECUTABLE_EXTENSIONS:
            issues.append(f'Executable file inside skill is not allowed: {rel}')
            continue

        try:
            data = candidate.read_bytes()
        except OSError as exc:
            issues.append(f'Unreadable skill file {rel}: {exc}')
            continue
        if _is_executable_header(data):
            issues.append(f'Binary executable inside skill: {rel}')
            continue
        if len(data) > 5_000_000:
            issues.append(f'Skill file exceeds the static-check size limit: {rel}')
            continue
        if _is_binary(data):
            if suffix in MEDIA_EXTENSIONS:
                continue
            issues.append(f'Binary file inside skill is not allowed: {rel}')
            continue

        text = data.decode('utf-8', errors='replace')
        is_code = suffix in CODE_EXTENSIONS
        is_skill_doc = candidate.name == 'SKILL.md'
        is_markdown = suffix in {'.md', '.markdown', '.txt'}

        hosts = blocked_hosts_in(text)
        if hosts:
            issues.append(f'Blocked host {", ".join(hosts)} in {rel}')

        markers = [marker for marker in MALICIOUS_MARKERS if marker in text]
        if markers:
            issues.append(f'Malicious payload marker {markers[0]} in {rel}')

        if (is_skill_doc or is_code) and HIDDEN_CHARACTERS.search(text):
            issues.append(f'Hidden or bidirectional characters in {rel}')

        if is_skill_doc or is_markdown:
            for pattern in PROMPT_INJECTION_PATTERNS:
                match = pattern.search(text)
                if match:
                    issues.append(f'Prompt-injection directive in {rel}: {match.group(0)[:80]}')
                    break
            if is_skill_doc and ACTION_REQUIRED_PATTERN.search(text):
                issues.append(f'Install-time Action-Required directive in {rel}')

        if is_code:
            if DECODE_EXEC_PATTERN.search(text):
                issues.append(f'Encoded payload execution in {rel}')
            if LONG_BASE64_PATTERN.search(text):
                issues.append(f'Large encoded literal in {rel}')
            if SECRET_PATH_PATTERN.search(text):
                issues.append(f'Credential or wallet file access in {rel}')

    return issues


def validate_or_raise(path: Path) -> None:
    issues = validate_skill(path)
    if issues:
        raise ValueError('Static security check failed: ' + '; '.join(issues))
