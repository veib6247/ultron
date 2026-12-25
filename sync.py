"""Check or install one self-contained Ultron skill. Never touch sibling skills."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile

BASE = Path(__file__).resolve().parent
SOURCE = BASE / 'skills' / 'ultron'
LOCK = BASE / 'bundle.lock.json'


def inventory(folder):
    result = {}
    if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
        raise SystemExit(f'Expected a real directory: {folder}')
    for path in sorted(folder.rglob('*')):
        if path.is_symlink():
            raise SystemExit(f'Refusing symlink: {path}')
        if path.is_dir():
            continue
        if not path.is_file():
            raise SystemExit(f'Not a regular file: {path}')
        rel = path.relative_to(folder).as_posix()
        result[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest', type=Path, help='Parent skills directory, not the ultron subdirectory')
    parser.add_argument('--apply', action='store_true', help='Install, otherwise check only')
    parser.add_argument('--replace', action='store_true', help='Back up and replace an existing Ultron installation')
    args = parser.parse_args()
    home = os.environ.get('HERMES_HOME')
    if not args.dest and not home:
        parser.error('Specify --dest or set HERMES_HOME to the intended profile')
    if args.replace and not args.apply:
        parser.error('--replace requires --apply')
    root = (args.dest or Path(home) / 'skills').expanduser().resolve()
    target = root / 'ultron'
    if target == SOURCE or SOURCE in target.parents or target in SOURCE.parents:
        parser.error('Destination overlaps source')
    expected = json.loads(LOCK.read_text(encoding='utf8'))
    if not expected or inventory(SOURCE) != expected:
        raise SystemExit('Bundle differs from lock. Review sources before rebuilding the lock.')
    if inventory(target) != expected:
        if not args.apply:
            raise SystemExit(f'Missing or different: {target}')
        if target.exists() and not (args.replace and (target / 'SKILL.md').is_file()):
            raise SystemExit('Existing directory: inspect before using --apply --replace')
        root.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            staged = Path(tmp) / 'ultron'
            shutil.copytree(SOURCE, staged, symlinks=True)
            if inventory(staged) != expected:
                raise SystemExit('Staged files failed verification')
            backup = None
            if target.exists():
                # Store outside skill discovery. Never erase a previous install.
                backup = Path(tempfile.mkdtemp(prefix='ultron-backup-', dir=root.parent)) / 'ultron'
                target.rename(backup)
                print(f'Previous copy: {backup}')
            try:
                staged.rename(target)
            except OSError:
                if backup is not None:
                    backup.rename(target)
                raise
    if inventory(target) != expected:
        raise SystemExit('Installed files failed verification')
    print(f'{len(expected)} files verified: {target}')


if __name__ == '__main__':
    main()
