"""Tests for the public content check, using throwaway repositories."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / 'check_public_content.py'


def run(root, *flags):
    return subprocess.run([sys.executable, str(SCRIPT), '--root', str(root), *flags],
                          capture_output=True, text=True)


def make_repo(files, email='ggitechno@gmail.com'):
    root = Path(tempfile.mkdtemp())
    for cmd in (['init', '-q'], ['config', 'user.name', 'Test'], ['config', 'user.email', email]):
        subprocess.run(['git', *cmd], cwd=root, check=True)
    for name, text in files.items():
        (root / name).write_text(text)
    subprocess.run(['git', 'add', '-A'], cwd=root, check=True)
    subprocess.run(['git', 'commit', '-q', '-m', 'docs: add notes'], cwd=root, check=True)
    return root


class PublicContentTests(unittest.TestCase):
    def assert_fails(self, files, category, *flags, email='ggitechno@gmail.com'):
        result = run(make_repo(files, email), *flags)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(category, result.stdout)

    def test_clean_repository_passes(self):
        root = make_repo({'a.md': 'kubectl get pods\nPod CIDR 10.244.0.0/16 on 127.0.0.1\n'})
        self.assertEqual(run(root, '--history').returncode, 0)

    def test_findings(self):
        self.assert_fails({'a.md': 'host ' + '192.168.' + '64.3\n'}, 'unapproved-address')
        self.assert_fails({'a.md': 'mail someone@' + 'example.net\n'}, 'unapproved-email')
        self.assert_fails({'a.md': 'path /' + 'Users/someone/work\n'}, 'home-path')
        self.assert_fails({'a.md': 'key: ' + 'ghp_' + 'a' * 30 + '\n'}, 'credential-marker')
        self.assert_fails({'a.md': 'client-key-data: ' + 'A' * 40 + '\n'}, 'credential-marker')
        self.assert_fails({'kubeconfig': 'x\n'}, 'credential-style file name')

    def test_commit_email_is_checked_only_with_history(self):
        self.assert_fails({'a.md': 'ok\n'}, 'unapproved-email in commit metadata', '--history',
                          email='someone@' + 'example.net')

    def test_private_terms_stay_out_of_the_output(self):
        root = make_repo({'a.md': 'a note about Acme Corp\n'})
        terms = root / 'terms.txt'
        terms.write_text('acme corp\n')
        result = run(root, '--terms-file', str(terms))
        self.assertEqual(result.returncode, 1)
        self.assertIn('private-term', result.stdout)
        self.assertNotIn('Acme', result.stdout)


if __name__ == '__main__':
    unittest.main()
