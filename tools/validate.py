#!/usr/bin/env python3
"""Small offline repository checks; not a full Agent Skills spec validator."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ('farhanglex-farhanggrammar-release-maintenance/SKILL.md', 'arena-agent-mode/SKILL.md', 'prompt-engineering-for-vibecoders/SKILL.md')
NAME = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
PATH = re.compile(r'`((?:prompt-engineering-for-vibecoders/|arena-agent-mode/)[^`\s*]+\.md)`')


def validate_skill(path, root):
    text = path.read_text(encoding='utf-8')
    parts = text.split('---', 2)
    if len(parts) < 3 or parts[0].strip():
        return [f'{path.relative_to(root)}: missing frontmatter']
    # This checks simple scalar fields only, not general YAML or multiline scalars.
    fields = dict(re.findall(r'(?m)^([a-z-]+):\s*([^\n]*)$', parts[1]))
    name = fields.get('name', '').strip().strip('"\'')
    description = fields.get('description', '').strip()
    issues = []
    if not NAME.fullmatch(name) or len(name) > 64:
        issues.append(f'{path.relative_to(root)}: invalid name')
    if not description or len(description) > 1024:
        issues.append(f'{path.relative_to(root)}: invalid or unsupported description')
    if name != path.parent.name:
        issues.append(f'{path.relative_to(root)}: name does not match parent directory')
    return issues


def validate_references(path, root):
    issues = []
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        for match in PATH.finditer(line):
            if not (root / match.group(1)).is_file():
                issues.append(f'{path.relative_to(root)}:{number}: missing {match.group(1)}')
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    root = args.root.resolve()
    issues = []
    for skill in SKILLS:
        path = root / skill
        if not path.is_file():
            issues.append(f'{skill}: missing skill')
        else:
            issues.extend(validate_skill(path, root))
    for path in sorted(root.glob('*.md')):
        issues.extend(validate_references(path, root))
    for issue in issues:
        print('FAIL:', issue)
    print(f'{len(issues)} issue(s); checks cover 3 legacy skills and root Markdown explicit references only')
    return bool(issues)

if __name__ == '__main__':
    raise SystemExit(main())
