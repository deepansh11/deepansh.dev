-- Keymaps are automatically loaded on the VeryLazy event
-- Default keymaps that are always set: https://github.com/LazyVim/LazyVim/blob/main/lua/lazyvim/config/keymaps.lua
-- Add any additional keymaps here

-- Keep LazyVim defaults (notably H/L for buffers). Only add learning helpers.
vim.keymap.set("n", "<leader>bh", "<cmd>terminal python3 ~/daily.py vim<cr>", { desc = "Bindings handbook" })
vim.keymap.set("n", "<leader>bP", "<cmd>terminal python3 ~/daily.py practice<cr>", { desc = "Bindings practice" })
vim.keymap.set("n", "<leader>bs", "<cmd>write<cr>", { desc = "Save current file" })
