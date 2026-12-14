"""Publish reviewed public portfolio changes to the dedicated Git repository."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / 'public'

def git(*args, capture=False):
    return subprocess.run(['git', *args], cwd=ROOT, check=True,
                          text=True, capture_output=capture).stdout if capture else subprocess.run(['git', *args], cwd=ROOT, check=True)

def validate(path):
    if path.stat().st_size > 3_000_000:
        raise ValueError('JSON file exceeds 3 MB.')
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(data, dict) or not all(isinstance(data.get(k), list) for k in ('skills', 'posts', 'documents')):
        raise ValueError('Invalid portfolio JSON. Export it from the editor.')
    for doc in data['documents']:
        name = doc.get('file', '')
        if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,99}\.pdf', name):
            raise ValueError('Invalid PDF filename.')
        pdf = PUBLIC / 'documents' / name
        if not pdf.is_file() or pdf.is_symlink():
            raise ValueError(f'Missing or linked PDF: {name}')
    for file in PUBLIC.rglob('*'):
        if file.is_symlink():
            raise ValueError(f'Symbolic links are not permitted: {file.name}')
        if file.is_file() and file.relative_to(PUBLIC).parts[0] == 'documents' and file.name != '.gitkeep' and not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,99}\.pdf', file.name):
            raise ValueError(f'Unexpected public document: {file.name}')
    return data

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('export', nargs='?', type=Path, help='Optional exported data.json file')
    args = p.parse_args()
    if Path(git('rev-parse', '--show-toplevel', capture=True).strip()).resolve() != ROOT:
        raise ValueError('Run this only in its own dedicated Git repository.')
    if git('branch', '--show-current', capture=True).strip() != 'main':
        raise ValueError('Switch to the main branch first.')
    if git('diff', '--cached', '--name-only', capture=True).strip():
        raise ValueError('Staged files already exist. Review and commit or unstage them first.')
    remote = git('remote', 'get-url', 'origin', capture=True).strip()
    if not re.fullmatch(r'(?:https://github\.com/|git@github\.com:)[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/?', remote):
        raise ValueError('Configure origin as a normal GitHub HTTPS or SSH repository URL, without credentials in it.')
    source = args.export or PUBLIC / 'data.json'
    data = validate(source)
    if args.export:
        (PUBLIC / 'data.json').write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print('\nDestination:', remote)
    print('All new, changed or removed files under public/ will be included:')
    git('status', '--short', '--untracked-files=all', '--', 'public/')
    print('Public PDFs and old Git commits may remain accessible even after deletion. Review your content and remote history.')
    if input('Type PUBLISH to commit and push to main: ') != 'PUBLISH':
        print('Cancelled. No commit or push made. Any imported local JSON remains saved.')
        return
    git('add', '-A', '--', 'public/')
    if git('diff', '--cached', '--name-only', capture=True).strip():
        git('commit', '-m', 'Update public portfolio')
    else:
        print('No new public changes to commit; attempting push of existing main commits.')
    git('push', 'origin', 'main')
    print('Git push succeeded. Check the hosting dashboard for deployment status.')

if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'Publish stopped: {exc}')
        print('Check your local files, Git status, remote access, and any commits already created before retrying.')
        raise SystemExit(1)
