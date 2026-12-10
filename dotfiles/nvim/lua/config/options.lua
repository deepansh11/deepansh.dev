-- Options are automatically loaded before lazy.nvim startup
-- Default options that are always set: https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/options.lua
-- Add any additional options here

-- Visible modes and command line help while learning; no hidden UI tricks.
vim.opt.number = true
vim.opt.relativenumber = true
vim.opt.scrolloff = 8
vim.opt.cmdheight = 1
vim.opt.timeoutlen = 500
vim.opt.undofile = true
vim.opt.clipboard = "unnamedplus" -- macOS clipboard; keep LazyVim's provider
