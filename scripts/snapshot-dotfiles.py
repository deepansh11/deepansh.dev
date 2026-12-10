#!/usr/bin/env python3
"""Copy only reviewed, personal setup files into this repository. No shell secrets."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    'daily.py': 'daily.py',
    '.tmux.conf': 'tmux/tmux.conf',
    '.config/starship.toml': 'starship.toml',
    'Library/Application Support/com.mitchellh.ghostty/config.ghostty': 'ghostty/config.ghostty',
    'Library/Application Support/lazygit/config.yml': 'lazygit/config.yml',
    '.config/nvim/init.lua': 'nvim/init.lua',
    '.config/nvim/lazyvim.json': 'nvim/lazyvim.json',
    '.config/nvim/lazy-lock.json': 'nvim/lazy-lock.json',
    '.config/nvim/lua/config/lazy.lua': 'nvim/lua/config/lazy.lua',
    '.config/nvim/lua/config/options.lua': 'nvim/lua/config/options.lua',
    '.config/nvim/lua/config/keymaps.lua': 'nvim/lua/config/keymaps.lua',
    '.config/nvim/lua/config/autocmds.lua': 'nvim/lua/config/autocmds.lua',
    '.config/nvim/lua/plugins/deepansh.lua': 'nvim/lua/plugins/deepansh.lua',
    '.config/nvim/lua/plugins/neo-tree.lua': 'nvim/lua/plugins/neo-tree.lua',
    '.config/nvim/lua/plugins/fugitive.lua': 'nvim/lua/plugins/fugitive.lua',
}


def main():
    for source, target in FILES.items():
        path = Path.home() / source
        if not path.is_file():
            raise SystemExit(f'Missing expected config: {path}')
        dest = ROOT / 'dotfiles' / target
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)
        print(f'Snapshotted {target}')


if __name__ == '__main__':
    main()
