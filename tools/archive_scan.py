"""Bounded, non-extracting ZIP text scan; heuristic, not a security audit.

Scans only selected text suffixes in first-level members. Does not inspect nested
archives, binary contents, images, encrypted/unreadable entries or Git history.
"""
import re
import subprocess
import zipfile
from pathlib import Path, PurePosixPath
from tools.secret_scan import scan_text, ARCHIVE_NAMES

TEXT_SUFFIXES = frozenset({'.txt', '.md', '.json', '.xml', '.yaml', '.yml',
                           '.properties', '.py', '.java', '.js', '.ts', '.html',
                           '.csv', '.sh', '.gradle', '.kt', '.cfg', '.ini'})
XP_NAME = re.compile(r'^xp-report(?:[.\-_]|$)', re.I)

def scan_archive(path, *, max_member=1024 * 1024, max_total=16 * 1024 * 1024,
                 max_members=10000, max_ratio=200):
    if min(max_member, max_total, max_members, max_ratio) < 0:
        raise ValueError('limits must be nonnegative')
    counts = dict(text_members=0, candidate_text_members=0, xp_report_names=0,
                  sensitive_names=0, skipped_limit=0, skipped_nontext=0,
                  skipped_unreadable=0, scanned_bytes=0)
    with zipfile.ZipFile(path) as archive:
        members = archive.infolist()
        for index, info in enumerate(members):
            if info.is_dir():
                continue
            if index >= max_members:
                counts['skipped_limit'] += 1
                continue
            name = info.filename.replace('\\', '/')
            if XP_NAME.match(PurePosixPath(name).name):
                counts['xp_report_names'] += 1
            if ARCHIVE_NAMES.search(name):
                counts['sensitive_names'] += 1
            if PurePosixPath(name).suffix.lower() not in TEXT_SUFFIXES:
                counts['skipped_nontext'] += 1
                continue
            if (info.file_size > max_member or counts['scanned_bytes'] + info.file_size > max_total
                    or info.file_size > max_ratio * max(1, info.compress_size)):
                counts['skipped_limit'] += 1
                continue
            try:
                with archive.open(info) as member:
                    data = member.read(max_member + 1)
                if len(data) > max_member:
                    counts['skipped_limit'] += 1
                    continue
                text = data.decode('utf-8')
            except (UnicodeDecodeError, RuntimeError, OSError, zipfile.BadZipFile, NotImplementedError):
                counts['skipped_unreadable'] += 1
                continue
            counts['scanned_bytes'] += len(data)
            counts['text_members'] += 1
            counts['candidate_text_members'] += bool(scan_text(text))
    return counts

def main():
    root = Path(__file__).resolve().parents[1]
    paths = subprocess.check_output(['git', 'ls-files', '-z'], cwd=root).decode().split('\0')
    totals = None
    archives = errors = 0
    for name in filter(None, paths):
        path = root / name
        if not path.is_file() or not zipfile.is_zipfile(path):
            continue
        archives += 1
        try:
            result = scan_archive(path)
        except (OSError, zipfile.BadZipFile, NotImplementedError):
            errors += 1
            continue
        if totals is None:
            totals = {key: 0 for key in result}
        for key, value in result.items():
            totals[key] += value
    print(f'archives={archives}, archive_errors={errors}, counts={totals or {}}')
    print('First-level text only; nested archives, binary, skipped entries and Git history are not scanned.')
    return int(errors > 0 or bool(totals and any(totals[k] for k in ('candidate_text_members', 'xp_report_names', 'sensitive_names'))))

if __name__ == '__main__':
    raise SystemExit(main())
