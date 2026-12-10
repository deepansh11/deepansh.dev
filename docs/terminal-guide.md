# Your engineering desk

## Activate safely

The files are already installed. No work repository files were changed.

1. **Ghostty:** press `Cmd+Shift+r`. A new tab/window may be needed for the newly installed font. The Mocha background is deliberately opaque for readability.
2. **Starship:** open a fresh shell/tab. Your `.zshrc` already initializes Starship and defines `daily`.
3. **Neovim:** save your work and restart Neovim. Catppuccin Mocha and which-key are configured. Your Neo-tree and Fugitive customizations remain.
   **lazygit:** reopen it for the matching Mocha theme; default bindings were kept. Its original empty config is backed up too.
4. **tmux:** new servers read the configuration automatically. If you already have a server running, run the following from its shell when you are ready for the prefix change:

   ```sh
   tmux source-file ~/.tmux.conf
   ```

   Existing sessions and processes are not restarted. **After sourcing, the prefix is Ctrl+a, not Ctrl+b.** Window numbering starts at 1 for the new configuration; older windows may retain their original indexes. A separate disposable server was used for validation so your live sessions were not disturbed.

## The model: three layers, three jobs

| Layer | What it owns | Binding pattern |
| --- | --- | --- |
| Ghostty | Mac tabs, font, system clipboard | `Cmd+…` |
| tmux | Project session, terminal windows and panes | `Ctrl+a`, release, then a key |
| Neovim | Files, editing, code navigation, editor splits | `Space`, release, then keys |

**Do not press every key at the same time.** `Space c r` means Space, then c, then r, from Neovim Normal mode. `prefix |` means Ctrl+a, release, then Shift+\ on a US keyboard. `Ctrl+h/j/k/l` means hold Ctrl and choose one of those keys, not type all four.

Keep arrow keys while you learn. There is no need to uninstall your current IDE or force yourself to memorize everything at once.

## First session

```sh
daily scratch
daily practice --day 1
tmux new -As learn
nvim ~/nvim-practice.txt
```

- `i` starts typing; `Esc` returns to Normal mode.
- `:w` then Enter saves. `:q` then Enter closes a window if safe.
- `u` undoes. `Ctrl+r` redoes. `:q!` throws away unsaved edits; avoid it unless intended.
- `Ctrl+a d` detaches the terminal session without stopping it.

Do not run practice edits on a production/work file. The scratch command creates `~/nvim-practice.txt` once and never overwrites it.

## A seven-lesson loop

| Lesson | Focus | Goal |
| --- | --- | --- |
| 1 | Modes, save, undo | Get in and out safely |
| 2 | Motions and search | Move by intent, not individual characters |
| 3 | Operators and text objects | Understand `ciw`, `ci"`, and `.` |
| 4 | Files and buffers | Find files and switch between them |
| 5 | Splits at two levels | Distinguish tmux panes from editor splits |
| 6 | Search and LSP | Find text and inspect attached language tools |
| 7 | Selection and review | Copy, inspect diffs, recall a few bindings |

`daily practice` rotates deterministically with the calendar, with no tracking or stored scores. To start at lesson 1, use `daily practice --day 1`; advance manually at your own pace. `daily quiz --count 5` asks you to recall bindings and then reveals the answer. It is not an exact-match exam: alternative valid bindings are fine. It does not execute your answer.

## The bindings to learn first

| Keys | Context | Action |
| --- | --- | --- |
| `Cmd+Shift+r` | Ghostty | Reload terminal config |
| `Ctrl+a ?` | tmux | Discover actual tmux bindings |
| `Ctrl+a |` / `Ctrl+a -` | tmux | Split right / below |
| `Ctrl+a h/j/k/l` | tmux | Focus a terminal pane |
| `Ctrl+a z` | tmux | Zoom/unzoom a terminal pane |
| `Ctrl+a [` then `v`, `y` | tmux | Enter copy mode, select, copy to macOS clipboard |
| `Space Space` | Neovim Normal | Find a project file |
| `Space /` | Neovim Normal | Search project text |
| `Space e` | Neovim Normal | Toggle your Neo-tree explorer |
| `H` / `L` | Neovim Normal | Previous/next buffer (kept LazyVim defaults) |
| `ciw` | Neovim Normal | Replace the word under the cursor |
| `gd`, `K`, `Space c r` | Neovim + LSP | Definition, documentation, rename |
| `Space |` / `Space -` | Neovim Normal | Editor split right / below |
| `Ctrl+h/j/k/l` | Neovim Normal | Focus an editor split |
| `Space g g` | Neovim Normal | Open lazygit |
| `Space b h` | Neovim Normal | Open `daily vim` inside Neovim |
| `Space b P` | Neovim Normal | Open daily practice inside Neovim |
| `Space b s` | Neovim Normal | Save current file |

The last three are custom shortcuts. The rest preserve existing/default behavior except the explicitly configured tmux and Ghostty shortcuts. The letter case matters: `b P` means uppercase P.

### Help without leaving the editor

Press Space and **pause**: which-key shows the available groups. `:Tutor` opens the interactive Neovim tutorial. `:map` lists current mappings; `:verbose nmap <Space>e` shows where a specific mapping came from. Plugin/filetype mappings can change when that plugin loads or an LSP attaches, so the live map is the source of truth.

Inside the handbook terminal buffer, press **Ctrl+\**, then **Ctrl+n** to leave terminal input mode, then `:q` to close it. `Ctrl+w p` can return focus to the previous editor window once in Normal mode.

### Complete and inspect code

Blink completion uses `Ctrl+n`/`Ctrl+p` to select items, Enter to accept a selected item, `Ctrl+y` to select-and-accept, and `Ctrl+e` to cancel. Tab moves through active snippet fields rather than being a universal “accept suggestion” key. macOS may intercept Ctrl+Space for input-source switching; use the automatic popup or adjust that OS shortcut yourself if necessary.

Language-server actions require an attached server, not just an installed Neovim. Check `:LspInfo`, `:Mason`, and `:checkhealth`. Use `:LazyExtras` to opt into `lang.java`, `lang.typescript`, and `lang.astro` for backend/website work. This setup did not silently add an AI completion provider, API keys, or a new systems language toolchain.

## A simple project layout

```sh
tmux new -As journal -c ~/Projects/deepansh.dev
```

In that session:

1. Run `nvim .` in the first pane.
2. Press Ctrl+a, then `|` to create a terminal beside it.
3. Run `npm run dev` in the second pane.
4. Ctrl+a, then `h` returns to the editor pane.
5. Ctrl+a, then `z` gives the focused pane the full terminal.

Use a third pane for tests or your existing coding assistant if needed. Avoid stacking multiple multiplexers or AI plugins until the basics feel natural.

## Full reference

```sh
daily
daily vim
daily tmux
daily ghostty
daily shell
daily git
daily search clipboard
daily search rename
```

The reference covers the configured custom keys and a broad beginner-to-working-developer set of LazyVim/Vim bindings. It is not a static copy of every possible plugin keymap. `:map`, tmux `prefix ?`, and lazygit `?` remain authoritative. fzf is available as a standalone picker; no fzf shell integration or history remaps were added.

## Backups and rollback

Initial backup directory:

```text
~/.local/state/deepansh-setup/backups/20261113-004010/
```

The local `SETUP-BACKUP.txt` points to it; this pointer is gitignored. The backup manifest records both existing and previously absent targets. Existing files were copied there **before editing**. Your original Ghostty theme was Cyberpunk. There was no prior tmux or Starship configuration at the installed paths.

To roll back, first save work and close Neovim. Copy back only the relevant backed-up files. For files recorded as previously absent, move the new file aside rather than deleting unrelated paths. Restore `daily.py`, Ghostty config, Neovim options/keymaps, and the lockfile as needed. Reload Ghostty afterward; changes to tmux defaults may require explicit option resets or a new server, so don't kill a live server just to reset its styling.

The Neovim dependency sync also updated plugin versions; the previous `lazy-lock.json` is backed up. If you choose to restore the previous plugin versions, restore that lockfile and run `:Lazy restore` (not `:Lazy update`) after restarting Neovim. Do not use blanket Git resets or delete your entire `~/.config/nvim` directory.

The installed font can remain even if you roll back configs. No personal site was deployed and no source-control commit was created.
