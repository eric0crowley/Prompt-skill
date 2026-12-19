"""Heuristic secret scan of tracked text and archive member names, not an audit."""
import re
import subprocess
import zipfile
from pathlib import Path

PATTERNS = [re.compile(r'\bgh[pousr]_[A-Za-z0-9]{20,}\b'),
            re.compile(r'\bAKIA[0-9A-Z]{16}\b'),
            re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
            re.compile(r'''(?i)\b(?:api[_-]?key|password|secret|token)\s*[:=]\s*["'][^"'\s]{12,}["']''')]
ARCHIVE_NAMES = re.compile(r'(^|/)(\.env|[^/]*\.(?:jks|keystore|pem|p12|pfx))$', re.I)

def scan_text(text):
    return sum(len(pattern.findall(text)) for pattern in PATTERNS)

def scan(root):
    paths = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root).decode().split('\0')
    hits, archives, binaries = [], 0, 0
    for name in filter(None, paths):
        path = root / name
        if not path.is_file():
            continue
        if zipfile.is_zipfile(path):
            archives += 1
            with zipfile.ZipFile(path) as archive:
                count = sum(bool(ARCHIVE_NAMES.search(info.filename)) for info in archive.infolist())
            if count: hits.append((name, 'sensitive archive member names', count))
            continue
        try:
            count = scan_text(path.read_text(encoding='utf-8'))
        except (UnicodeDecodeError, OSError):
            binaries += 1
            continue
        if count: hits.append((name, 'candidate matches', count))
    return hits, archives, binaries

if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    hits, archives, binaries = scan(root)
    for name, category, count in hits:
        print(f'{name}: {category}: {count}')
    print(f'{len(hits)} candidate files; {archives} archives (names only); {binaries} other binary files skipped')
    raise SystemExit(bool(hits))
