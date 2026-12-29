#!/usr/bin/env python3
"""Does every picture and link of the pages lead to a file that is in the repository? (Run before a push: a page made while a
case was still computing once named a picture that had not been committed.)

    tools/links.py [commit]      the commit to look at (HEAD by default)"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, check=True).stdout.decode()


def broken(ref='HEAD'):
    """[(page, link)] of the links that lead nowhere."""
    files = set(git('ls-tree', '-r', '--name-only', ref).split('\n'))
    folders = {f[:i] for f in files for i in range(len(f)) if f[i] == '/'}
    out = []
    for page in sorted(f for f in files if f.endswith('.md')):
        text = git('show', ref + ':' + page)
        for link in re.findall(r'\]\(([^)\s]+)\)', text) + re.findall(r'(?:src|href)="([^"]+)"', text):
            if not re.match(r'[a-z]+:|#', link):
                to = os.path.normpath(os.path.join(os.path.dirname(page), link.split('#')[0]))
                if to not in files and to not in folders:
                    out.append((page, link))
    return out


if __name__ == '__main__':
    bad = broken(*sys.argv[1:2])
    for page, link in bad:
        print('%s: %s is not there' % (page, link))
    print('%d broken links' % len(bad))
    sys.exit(1 if bad else 0)
