#!/usr/bin/env python3
"""Your terminal handbook + daily Neovim practice. Python 3.9+, no dependencies.

daily [all|vim|tmux|ghostty|shell|git|practice|quiz|search QUERY|scratch]
Only `scratch` writes a file; it never replaces an existing practice file.
"""

import argparse
from datetime import date
import os
from pathlib import Path
import random
import sys

# (keys, mode/context, explanation). These match this setup and installed LazyVim.
# This is the learning reference, not an exhaustive listing of every plugin map.
BINDINGS = {
    "ghostty": {
        "OS windows and tabs": [
            ("Cmd+t", "Ghostty", "New tab; use tmux for project panes"),
            ("Cmd+w", "Ghostty", "Close surface; closing a tab can stop its shell"),
            ("Cmd+Shift+Left / Right", "Ghostty", "Previous / next tab"),
            ("Cmd+Shift+c / v", "Ghostty", "Copy selection / paste clipboard"),
            ("Cmd+Shift+r", "Ghostty", "Reload Ghostty configuration"),
            ("Cmd+= / Cmd+- / Cmd+0", "Ghostty", "Larger / smaller / reset font"),
        ],
    },
    "tmux": {
        "Sessions — a persistent project workspace": [
            ("tmux new -As work", "shell", "Create or attach to the work session"),
            ("tmux ls", "shell", "List sessions"),
            ("tmux attach -t work", "shell", "Reconnect to work"),
            ("prefix d", "tmux", "Detach; processes keep running"),
            ("prefix s", "tmux", "Choose a session"),
            ("prefix $", "tmux", "Rename session"),
            ("prefix Ctrl+a", "tmux", "Send literal Ctrl+a to the program"),
            ("prefix ?", "tmux", "Show every current tmux binding"),
            ("prefix r", "tmux", "Reload ~/.tmux.conf"),
        ],
        "Windows and panes": [
            ("prefix c", "tmux", "New window in current directory"),
            ("prefix ,", "tmux", "Rename window"),
            ("prefix n / p", "tmux", "Next / previous window"),
            ("prefix 1–9", "tmux", "Select numbered window (starts at 1)"),
            ("prefix w", "tmux", "Choose a window"),
            ("prefix |", "tmux", "Split left/right in current directory"),
            ("prefix -", "tmux", "Split top/bottom in current directory"),
            ("prefix h / j / k / l", "tmux", "Focus left / down / up / right pane"),
            ("prefix H / J / K / L", "tmux", "Resize pane; repeat without prefix briefly"),
            ("prefix z", "tmux", "Zoom or unzoom current pane"),
            ("prefix Space", "tmux", "Cycle pane layouts"),
            ("prefix x", "tmux", "Close pane after confirmation — stops its process"),
            ("prefix &", "tmux", "Close window after confirmation"),
        ],
        "Scroll, search and copy": [
            ("prefix [", "tmux", "Enter vi copy mode; mouse wheel also scrolls"),
            ("h j k l / Ctrl+u / Ctrl+d", "copy mode", "Move / half-page up / half-page down"),
            ("/ then Enter; n / N", "copy mode", "Search forward; next / previous match"),
            ("v then y", "copy mode", "Select, then copy to macOS clipboard and exit"),
            ("q", "copy mode", "Exit without copying"),
            ("prefix ]", "tmux", "Paste tmux buffer (Cmd+v pastes macOS clipboard)"),
        ],
    },
    "vim": {
        "Start here — modes, save, escape": [
            ("nvim .", "shell", "Open project; Neo-tree opens automatically in your config"),
            ("i / a", "Normal", "Insert before / after cursor"),
            ("I / A", "Normal", "Insert at first nonblank / end of line"),
            ("o / O", "Normal", "Open line below / above and enter Insert"),
            ("Esc", "Insert / Visual", "Return to Normal mode; also clears search highlights"),
            ("v / V / Ctrl+v", "Normal", "Character / line / block Visual selection"),
            (":w then Enter", "Normal", "Save file (Ctrl+s also works in LazyVim)"),
            (":q then Enter", "Normal", "Close window; refuses unsaved changes"),
            (":wq then Enter", "Normal", "Save and close"),
            (":q! then Enter", "Normal", "Discard unsaved changes in this window — be careful"),
            ("Space b s", "Normal", "Save file — custom beginner shortcut"),
        ],
        "Move without arrow-key marathons": [
            ("h / j / k / l", "Normal", "Left / down / up / right; arrows are fine while learning"),
            ("w / b / e", "Normal", "Next word / previous word / word end"),
            ("0 / ^ / $", "Normal", "Line start / first nonblank / line end"),
            ("gg / G", "Normal", "First / last line"),
            ("5j / 12G", "Normal", "Move 5 lines down / jump to line 12"),
            ("Ctrl+u / Ctrl+d", "Normal", "Half-page up / down"),
            ("f<char> / ; / ,", "Normal", "Find character on line / repeat / reverse"),
            ("%", "Normal", "Jump to matching bracket"),
            ("Ctrl+o / Ctrl+i", "Normal", "Older / newer jump location"),
        ],
        "Editing grammar — operator + count + motion": [
            ("u / Ctrl+r", "Normal", "Undo / redo"),
            ("x", "Normal", "Delete character under cursor"),
            ("dd / yy / p / P", "Normal", "Delete line / yank line / paste after / before"),
            ("dw / d2w / d$", "Normal", "Delete word / 2 words / to end of line"),
            ("ciw", "Normal", "Change inside word; type replacement, then Esc"),
            ('ci" / ci( / ci{', "Normal", "Change inside quotes / parentheses / braces"),
            ("diw / daw", "Normal", "Delete inner word / a word including whitespace"),
            (".", "Normal", "Repeat last change"),
            (">> / << / ==", "Normal", "Indent / unindent / auto-indent line"),
            ("gcc / gc", "Normal / Visual", "Toggle line comment / selected lines (filetype required)"),
            ('"+y / "+p', "Visual / Normal", "Copy selection to / paste from macOS clipboard"),
        ],
        "Find files, search and buffers": [
            ("Space e", "Normal", "Toggle your Neo-tree explorer"),
            ("Space Space / Space f f", "Normal", "Find project files"),
            ("Space /", "Normal", "Search text across project (ripgrep required)"),
            ("Space f b", "Normal", "Pick open buffers"),
            ("Space f r", "Normal", "Recent files"),
            ("H / L", "Normal", "Previous / next buffer — NOT line start/end in LazyVim"),
            ("Space b b", "Normal", "Switch to alternate buffer"),
            ("Space b d", "Normal", "Close current buffer; prompts for unsaved work"),
            ("/pattern then Enter; n / N", "Normal", "Search buffer; next / previous match"),
            ("*", "Normal", "Search word under cursor"),
            (":%s/old/new/gc", "Normal", "Replace across file with confirmation for each match"),
            ("Space s r", "Normal", "Project search/replace; review matches before applying"),
            ("Enter / h / l / a / r / ?", "Neo-tree", "Open / collapse / expand / add / rename / help"),
        ],
        "Code intelligence — only with an attached language server": [
            ("gd / gr / gI", "Normal + LSP", "Definition / references / implementation"),
            ("K", "Normal + LSP", "Hover documentation"),
            ("Space c r", "Normal + LSP", "Rename symbol across its references"),
            ("Space c a", "Normal + LSP", "Code actions"),
            ("Space c d", "Normal", "Line diagnostics"),
            ("]d / [d", "Normal", "Next / previous diagnostic"),
            ("Space c f", "Normal / Visual", "Format file / selection (formatter required)"),
            (":LspInfo / :Mason", "Normal", "Inspect servers / install language tools"),
        ],
        "Completion — Blink, in Insert mode": [
            ("Ctrl+Space", "Insert", "Show completion / documentation; macOS input-source shortcut may intercept"),
            ("Ctrl+n / Ctrl+p", "Insert + menu", "Next / previous completion item"),
            ("Enter / Ctrl+y", "Insert + menu", "Accept selected completion / select and accept"),
            ("Ctrl+e", "Insert + menu", "Cancel completion"),
            ("Tab / Shift+Tab", "Insert + snippet", "Next / previous snippet field, otherwise normal Tab"),
            ("Ctrl+b / Ctrl+f", "Insert + menu", "Scroll completion documentation up / down"),
        ],
        "Editor splits, Git and help": [
            ("Space - / Space |", "Normal", "Split editor below / to the right"),
            ("Ctrl+h / j / k / l", "Normal", "Move among Neovim splits, NOT tmux panes"),
            ("Space w d", "Normal", "Close editor split (guards unsaved changes)"),
            ("Space g g", "Normal", "Open lazygit in repository root"),
            ("]h / [h", "Normal", "Next / previous Git hunk"),
            ("Space g h p", "Normal", "Preview Git hunk"),
            ("Space g h s", "Normal", "Stage Git hunk"),
            ("Space g h r", "Normal", "Reset Git hunk — discards that hunk's changes"),
            ("Space g h b", "Normal", "Blame current line"),
            ("Space then pause", "Normal", "Discover leader bindings with which-key"),
            ("Space b h / Space b P", "Normal", "Open this handbook / daily practice in a terminal"),
            ("Ctrl+\\ then Ctrl+n", "Terminal", "Leave terminal input mode, then :q to close handbook"),
            (":Tutor", "Normal", "Built-in interactive Neovim tutorial"),
            (":map / :verbose nmap <Space>e", "Normal", "List actual mappings / inspect one mapping's source"),
            (":checkhealth / :Lazy", "Normal", "Diagnostics / plugin manager"),
        ],
    },
    "shell": {
        "Your existing shell + tools (no new shell remaps)": [
            ("daily / daily practice", "zsh", "Reference / today's 5-minute exercise"),
            ("daily quiz --count 5", "zsh", "Recall 5 random bindings, then reveal answers"),
            ("daily search clipboard", "zsh", "Search keys, modes and descriptions"),
            ("daily scratch", "zsh", "Create a safe practice file, without overwriting one"),
            ("Ctrl+r", "zsh default", "Search shell history; fzf shell integration not enabled"),
            ("Ctrl+e / Ctrl+u / Ctrl+w", "zsh default", "End of line / erase to start / erase previous word"),
            ("Ctrl+c / Ctrl+d", "shell", "Interrupt / send EOF (may exit shell)"),
            ("fzf", "shell", "Fuzzy-pick a file path; prints it, does not open it"),
            ("lazygit", "shell", "Open interactive Git UI in current repository"),
            ("java17 / java21 / java23", "your zsh", "Existing Java version aliases are preserved"),
        ],
    },
    "git": {
        "lazygit basics — always review before committing": [
            ("1–5 / Tab", "lazygit", "Focus a panel / cycle panels"),
            ("j / k", "lazygit", "Move down / up"),
            ("Space", "files panel", "Stage or unstage selected file"),
            ("Enter", "files panel", "Inspect file diff / select individual lines"),
            ("c", "files panel", "Commit staged changes; review staged diff first"),
            ("p / P", "lazygit", "Pull / push — network operations; not part of drills"),
            ("? / q", "lazygit", "Context-sensitive bindings / quit or go back"),
        ],
    },
}

LESSONS = [
    ("Modes + safe exits", "nvim ~/nvim-practice.txt", [
        "Press i, type a sentence, then Esc. Notice the mode indicator.",
        "Use :w then Enter to save; :q then Enter to close. Reopen the file.",
        "Try o to add a line, Esc, then u to undo and Ctrl+r to redo.",
    ]),
    ("Move with intent", "nvim ~/nvim-practice.txt", [
        "Use w, b and e to move between words. Use 0, ^ and $ on a line.",
        "Try gg, G, 3j and 5G. Relative numbers help count movements.",
        "Search /buffer then Enter. Try n, N, and Esc to clear highlighting.",
    ]),
    ("Vim's editing grammar", "nvim ~/nvim-practice.txt", [
        "Put cursor in a word. Type ciw, write a replacement, then Esc.",
        "Move to another word and press . to repeat. Undo with u.",
        'Try ci" inside the quoted text; then dd, p, yy and p. Undo freely.',
    ]),
    ("Files + buffers", "nvim ~/Projects/deepansh.dev", [
        "Space Space opens file search. Find README.md and press Enter.",
        "Open another file; use H and L to switch, Space b b to go back.",
        "Space e toggles Neo-tree. Press ? there for its own bindings.",
    ]),
    ("Splits at two levels", "tmux new -As learn", [
        "Ctrl+a, then | creates a terminal pane. Ctrl+a, then h/l moves focus.",
        "Open nvim ~/nvim-practice.txt; Space | makes an EDITOR split.",
        "Ctrl+h/l moves editor splits. Ctrl+a z zooms the TERMINAL pane.",
        "Ctrl+a d detaches safely. tmux attach -t learn reconnects.",
    ]),
    ("Search + code intelligence", "nvim ~/Projects/deepansh.dev", [
        "Space / searches project text. Search for 'engineering'.",
        "Open a code file; try K, gd and Ctrl+o if an LSP is attached.",
        "Use :LspInfo if nothing happens; these actions require a server.",
        "Space then pause reveals available commands. Explore one group.",
    ]),
    ("Selection + review", "nvim ~/nvim-practice.txt", [
        'Use V then j to select lines; use "+y to copy to macOS clipboard.',
        "In a personal Git repo, Space g g opens lazygit; Enter inspects a diff.",
        "Use ? to learn panel bindings and q to leave. Do not reset or push.",
        "Recall five bindings: daily quiz --count 5. Repeat the weakest lesson.",
    ]),
]

SCRATCH = '''# A safe place to learn Neovim

The buffer is an open file, not a split or a tab.
Move by word, then by line, then by intent.
Change this word and repeat the change somewhere else.
message = "change only the words inside these quotes"
numbers = (1, 2, 3)

Practice: ciw, ci", dd, yy, p, u, Ctrl+r.
Search for buffer with /buffer then Enter.
You can edit everything here. This is not a work file.
'''


def heading(text):
    color = sys.stdout.isatty() and 'NO_COLOR' not in os.environ
    print(f'\n\033[1;38;2;203;166;247m{text}\033[0m' if color else f'\n{text}')


def rows(section=None):
    for tool, groups in BINDINGS.items():
        if section and tool != section:
            continue
        for group, bindings in groups.items():
            for keys, mode, description in bindings:
                yield tool, group, keys, mode, description


def reference(section):
    for tool, groups in BINDINGS.items():
        if section != 'all' and tool != section:
            continue
        heading(tool.upper())
        for group, bindings in groups.items():
            print(f'\n  {group}')
            for keys, mode, description in bindings:
                print(f'    {keys}\n      [{mode}] {description}')


def practice(day=None):
    day = day or (date.today().toordinal() % len(LESSONS) + 1)
    title, command, steps = LESSONS[day - 1]
    heading(f'Lesson {day}/7 — {title} · five minutes')
    print('Run `daily scratch` first if you need the practice file.')
    print(f'Open: {command}')
    for index, step in enumerate(steps, 1):
        print(f'  {index}. {step}')
    print('Finish by recalling three keys without looking. Pick any lesson: daily practice --day 1')


def quiz(count):
    pool = list(rows('vim')) + list(rows('tmux'))
    for number, (_, _, keys, mode, description) in enumerate(random.sample(pool, min(count, len(pool))), 1):
        heading(f'{number}. [{mode}] {description}')
        answer = input('Your binding (Enter to reveal, q to quit): ').strip()
        if answer.lower() == 'q':
            return
        print(f'Answer: {keys}')
    print('\nRecall practice only; no commands executed and no scores stored.')


def scratch():
    path = Path.home() / 'nvim-practice.txt'
    try:
        with path.open('x') as file:
            file.write(SCRATCH)
        print(f'Created {path}')
    except FileExistsError:
        print(f'Keeping your existing {path}')
    print(f'Open it with: nvim {path}')


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError('must be at least 1')
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', nargs='?', default='all', choices=[
        'all', 'vim', 'nvim', 'tmux', 'ghostty', 'shell', 'git', 'practice', 'quiz', 'search', 'scratch'])
    parser.add_argument('query', nargs='*')
    parser.add_argument('--day', type=int, choices=range(1, 8))
    parser.add_argument('--count', type=positive_int, default=5)
    args = parser.parse_args(argv)
    if args.command == 'search' and not args.query:
        parser.error('search requires a query, e.g. daily search clipboard')
    if args.query and args.command != 'search':
        parser.error('extra words are only supported by search')
    if args.command == 'quiz' and not sys.stdin.isatty():
        parser.error('quiz needs an interactive terminal')
    heading('DEEPANSH / engineering desk')
    print('prefix = Ctrl+a, release, then key · leader = Space, release, then keys')
    print('Uppercase means Shift. Unless noted, Neovim keys start in Normal mode (Esc).')
    print('Neovim Ctrl+h/j/k/l = editor splits; tmux prefix h/j/k/l = terminal panes.')
    if args.command == 'practice':
        practice(args.day)
    elif args.command == 'quiz':
        quiz(args.count)
    elif args.command == 'scratch':
        scratch()
    elif args.command == 'search':
        query = ' '.join(args.query).casefold()
        matches = [row for row in rows() if query in ' '.join(row).casefold()]
        for tool, group, keys, mode, description in matches:
            print(f'\n[{tool} / {group}] {keys}\n  [{mode}] {description}')
        if not matches:
            print('No matches. Try: daily search buffer')
    else:
        reference('vim' if args.command == 'nvim' else args.command)
    print('\nHelp: daily --help · daily practice · daily search <term>')
    print('Full live mappings: Neovim :map | tmux prefix ? | lazygit ?')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nPractice paused. Pick it up whenever you like.')
    except BrokenPipeError:
        pass
