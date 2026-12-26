#!/usr/bin/env python3
"""Validate skill frontmatter and selected repository references (not full spec)."""
import argparse
import re
import unicodedata
from urllib.parse import unquote, urlsplit
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ('skills/language-and-writing/farhanglex-farhanggrammar-release-maintenance/SKILL.md', 'skills/platforms/arena-agent-mode/SKILL.md', 'skills/prompt-engineering/prompt-engineering-for-vibecoders/SKILL.md')
PATH = re.compile(r'`((?:skills/prompt-engineering/prompt-engineering-for-vibecoders/|skills/platforms/arena-agent-mode/)[^`\s*]+\.md)`')
RELATIVE_MD = re.compile(r'`(\.\./[^`\s*]+\.md)`')
REQUIRED_DOCS = ('README.md', 'docs/architecture/ARCHITECTURE.md', 'docs/development/AUTONOMOUS_DEVELOPMENT_STATE.md', 'docs/decisions/DECISIONS.md', 'docs/development/DEVELOPMENT_CHANGELOG.md', 'docs/development/KNOWN_ISSUES.md', 'docs/research/RESEARCH_LEDGER.md')

class UniqueLoader(yaml.SafeLoader):
    pass

def unique_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if not isinstance(key, str) or key in result:
            raise ValueError('duplicate or non-string mapping key')
        result[key] = loader.construct_object(value_node, deep=deep)
    return result

UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)

def validate_skill(path, root):
    label = str(path.relative_to(root))
    lines = path.read_text(encoding='utf-8').splitlines()
    if not lines or lines[0] != '---' or '---' not in lines[1:]:
        return [f'{label}: missing frontmatter']
    end = lines.index('---', 1)
    try:
        fields = yaml.load('\n'.join(lines[1:end]), Loader=UniqueLoader)
    except (yaml.YAMLError, ValueError) as exc:
        return [f'{label}: invalid YAML ({type(exc).__name__})']
    if not isinstance(fields, dict):
        return [f'{label}: frontmatter must be a mapping']
    name, description = fields.get('name'), fields.get('description')
    issues = []
    allowed = {'name', 'description', 'license', 'allowed-tools', 'metadata', 'compatibility'}
    for key in sorted(set(fields) - allowed):
        issues.append(f'{label}: unexpected field {key}')
    normalized = unicodedata.normalize('NFKC', name) if isinstance(name, str) else ''
    valid_name = (bool(normalized) and len(normalized) <= 64 and
                  normalized == normalized.lower() and
                  not normalized.startswith('-') and not normalized.endswith('-') and
                  '--' not in normalized and
                  all(ch.isalnum() or ch == '-' for ch in normalized))
    if not valid_name:
        issues.append(f'{label}: invalid name')
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        issues.append(f'{label}: invalid description')
    if normalized != unicodedata.normalize('NFKC', path.parent.name):
        issues.append(f'{label}: name does not match parent directory')
    for key in ('license', 'allowed-tools'):
        if key in fields and (not isinstance(fields[key], str) or not fields[key].strip()):
            issues.append(f'{label}: invalid {key}')
    compatibility = fields.get('compatibility')
    if 'compatibility' in fields and (not isinstance(compatibility, str) or not compatibility.strip() or len(compatibility) > 500):
        issues.append(f'{label}: invalid compatibility')
    metadata = fields.get('metadata')
    if 'metadata' in fields and (not isinstance(metadata, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in metadata.items())):
        issues.append(f'{label}: metadata must map strings to strings')
    return issues

def validate_references(path, root):
    issues = []
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        for match in PATH.finditer(line):
            if not (root / match.group(1)).is_file():
                issues.append(f'{path.relative_to(root)}:{number}: missing {match.group(1)}')
        for match in RELATIVE_MD.finditer(line):
            target = (path.parent / match.group(1)).resolve()
            if not target.is_relative_to(root.resolve()) or not target.is_file():
                issues.append(f'{path.relative_to(root)}:{number}: missing {match.group(1)}')
    return issues

MARKDOWN_LINK = re.compile(r'\[[^]\n]+\]\(([^)\s]+)(?:\s+[^)]*)?\)')
ACTIVE_LINK_DOCS = ('README.md', 'docs/architecture/ARCHITECTURE.md', 'docs/evaluation/EVALUATION.md', 'docs/security/THREAT_MODEL.md', 'docs/development/KNOWN_ISSUES.md')

def validate_markdown_links(path, root):
    """Check ordinary local inline links, ignoring fenced examples and anchors.

    This is intentionally not a full Markdown parser and does not validate
    reference-style links, nested parentheses, anchors, or remote websites.
    """
    issues = []
    fence = None
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        match = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is not None:
            continue
        for match in MARKDOWN_LINK.finditer(line):
            raw = match.group(1)
            try:
                parsed = urlsplit(raw)
            except ValueError:
                issues.append(f'{path.relative_to(root)}:{number}: invalid link')
                continue
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            relative = unquote(parsed.path)
            target = (path.parent / relative).resolve()
            if not target.is_relative_to(root.resolve()):
                issues.append(f'{path.relative_to(root)}:{number}: link outside root: {raw}')
            elif not target.is_file():
                issues.append(f'{path.relative_to(root)}:{number}: missing link: {raw}')
    return issues

def validate_repository(root):
    issues = []
    for name in REQUIRED_DOCS + SKILLS:
        if not (root / name).is_file():
            issues.append(f'{name}: missing required file')
    skills = sorted(p for p in root.rglob('SKILL.md') if not any(part.startswith('.') for part in p.relative_to(root).parts))
    names = {}
    for path in skills:
        issues.extend(validate_skill(path, root))
        lines = path.read_text(encoding='utf-8').splitlines()
        if lines and lines[0] == '---' and '---' in lines[1:]:
            try:
                fields = yaml.load('\n'.join(lines[1:lines.index('---', 1)]), Loader=UniqueLoader)
            except (yaml.YAMLError, ValueError):
                continue
            if isinstance(fields, dict) and isinstance(fields.get('name'), str):
                name = unicodedata.normalize('NFKC', fields['name'])
                if name in names:
                    issues.append(f'{path.relative_to(root)}: duplicate skill name {name} (also {names[name]})')
                else:
                    names[name] = path.relative_to(root)
    for path in (sorted(root.glob('*.md')) + sorted((root / 'docs').rglob('*.md'))
                 + sorted((root / 'skills/prompt-engineering/prompt-engineering-for-vibecoders').glob('*.md'))):
        issues.extend(validate_references(path, root))
    for name in ACTIVE_LINK_DOCS:
        path = root / name
        if path.is_file():
            issues.extend(validate_markdown_links(path, root))
    return issues

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    root = parser.parse_args().root.resolve()
    issues = validate_repository(root)
    for issue in issues:
        print('FAIL:', issue)
    print(f'{len(issues)} issue(s); YAML skill metadata, required files and selected root references checked; not full spec')
    return bool(issues)

if __name__ == '__main__':
    raise SystemExit(main())
