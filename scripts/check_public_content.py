#!/usr/bin/env python3
"""Check tracked files and commit metadata of this public study repository.

Findings print file, line and category only; matched values are never shown.
This is a safety net, not a complete secret scanner.
"""
import argparse
import ipaddress
import re
import subprocess
from pathlib import Path

ALLOWED_ADDRESSES = {'127.0.0.1', '0.0.0.0', '10.244.0.0', '10.96.0.0'}
ALLOWED_EMAIL = re.compile(
    r'^(ggitechno@gmail\.com|noreply@github\.com|\d+\+[\w-]+@users\.noreply\.github\.com|[\w.-]+@example\.(com|org))$',
    re.I)
IPV4 = re.compile(r'(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])')
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
HOME_PATH = re.compile('/' + r'Users/[^/\s]+')
CREDENTIAL = re.compile(
    r'-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----'
    r'|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16})\b'
    r'|\b(?:client-certificate-data|client-key-data|certificate-authority-data):\s*[A-Za-z0-9+/=]{20,}')
PRIVATE_FILE = re.compile(r'(^|/)(kubeconfig[^/]*|[^/]*\.kubeconfig|\.env(\..*)?|[^/]*\.(pem|key|p12|pfx|crt))$', re.I)


def inspect(text, terms=()):
    """Return sorted (category, line) findings for one text."""
    found = set()

    def line(match):
        return text.count('\n', 0, match.start()) + 1
    for match in IPV4.finditer(text):
        try:
            address = str(ipaddress.ip_address(match.group()))
        except ValueError:
            continue
        if address not in ALLOWED_ADDRESSES:
            found.add(('unapproved-address', line(match)))
    for match in EMAIL.finditer(text):
        if not ALLOWED_EMAIL.match(match.group()):
            found.add(('unapproved-email', line(match)))
    for pattern, kind in ((CREDENTIAL, 'credential-marker'), (HOME_PATH, 'home-path')):
        for match in pattern.finditer(text):
            found.add((kind, line(match)))
    lowered = text.casefold()
    for term in terms:
        index = lowered.find(term.casefold())
        if index >= 0:
            found.add(('private-term', text.count('\n', 0, index) + 1))
    return sorted(found)


def git(root, *args):
    return subprocess.check_output(['git', *args], cwd=root).decode()


def check_files(root, terms):
    errors, checked = [], 0
    for name in filter(None, git(root, 'ls-files', '-z').split('\0')):
        if PRIVATE_FILE.search(name):
            errors.append(f'{name}: credential-style file name')
        if any(term.casefold() in name.casefold() for term in terms):
            errors.append(f'{name}: private-term in file name')
        path = Path(root) / name
        if not path.is_file():
            continue
        try:
            text = path.read_text()
        except UnicodeError:
            continue
        checked += 1
        errors += [f'{name}:{n}: {kind}' for kind, n in inspect(text, terms)]
    return errors, checked


def check_history(root, terms):
    errors = []
    log = git(root, 'log', '--all', '--format=%H%x1f%ae%x1f%ce%x1f%B%x1e')
    for entry in filter(str.strip, log.split('\x1e')):
        sha, author, committer, body = entry.strip('\n').split('\x1f', 3)
        for email in (author, committer):
            if not ALLOWED_EMAIL.match(email):
                errors.append(f'commit {sha[:7]}: unapproved-email in commit metadata')
        errors += [f'commit {sha[:7]} message:{n}: {kind}' for kind, n in inspect(body, terms)
                  ]
    return sorted(set(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument('--history', action='store_true', help='also check all commits')
    parser.add_argument('--terms-file', type=Path, help='private newline-separated terms kept outside the repository')
    args = parser.parse_args()
    terms = [t.strip() for t in args.terms_file.read_text().splitlines() if t.strip()] if args.terms_file else []
    errors, checked = check_files(args.root, terms)
    if args.history:
        errors += check_history(args.root, terms)
    if errors:
        for error in errors:
            print('FAIL', error)
        raise SystemExit(1)
    scope = 'files and commit metadata' if args.history else 'files'
    print(f'PASS {checked} tracked text files; {scope} checked')


if __name__ == '__main__':
    main()
