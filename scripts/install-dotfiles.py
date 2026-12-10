#!/usr/bin/env python3
"""Preview by default. --apply backs up current files and copies this setup.

Does not install packages, change the shell, or restart any running applications.
Only allowlisted targets are touched. Existing unlisted Neovim plugins are kept.
"""
import argparse
from datetime import datetime
import json
from pathlib import Path
import shutil

from importlib.util import module_from_spec, spec_from_file_location

spec = spec_from_file_location('snapshot', Path(__file__).with_name('snapshot-dotfiles.py'))
snapshot = module_from_spec(spec)
spec.loader.exec_module(snapshot)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true', help='Back up and install the listed files')
    args = parser.parse_args()
    home = Path.home()
    entries = [(snapshot.ROOT / 'dotfiles' / source, home / target) for target, source in snapshot.FILES.items()]
    for source, target in entries:
        if not source.is_file():
            raise SystemExit(f'Missing snapshot: {source}')
        if target.is_symlink():
            raise SystemExit(f'Refusing to overwrite symlink: {target}; review your existing dotfile manager')
        print(f'{source.relative_to(snapshot.ROOT)} -> {target}')
    if not args.apply:
        print('\nPreview only. Use --apply to back up and install. Close Neovim before applying.')
        return
    backup = home / '.local/state/deepansh-setup/backups' / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    backup.mkdir(parents=True)
    manifest = {}
    for source, target in entries:
        rel = str(target.relative_to(home))
        manifest[rel] = target.exists()
        if target.exists():
            saved = backup / rel
            saved.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, saved)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    (backup / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(f'\nInstalled. Backups: {backup}')
    print('Restart Neovim. Reload Ghostty. Source tmux config only when ready for Ctrl+a.')


if __name__ == '__main__':
    main()
