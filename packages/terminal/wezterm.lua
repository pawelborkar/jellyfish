-- JellyFish Theme for WezTerm
-- Author: Pawel Borkar
-- Repository: https://github.com/pawelborkar/vscode-jellyfish
-- Usage in wezterm.lua:
--   local jellyfish = require("jellyfish")
--   config.colors = jellyfish.colors

local M = {}

M.colors = {
  foreground    = "#FF92A5",
  background    = "#00002c",
  cursor_bg     = "#00f7ff",
  cursor_border = "#00f7ff",
  cursor_fg     = "#00002c",
  selection_bg  = "#8bb4be",
  selection_fg  = "#00002c",

  ansi = {
    "#00002c",
    "#ff0062",
    "#00ff55",
    "#ffd900",
    "#829fff",
    "#FA1F6C",
    "#00ffff",
    "#9b9b9b",
  },
  brights = {
    "#3a3a5c",
    "#FF5370",
    "#00ffb3",
    "#eeff00",
    "#00d9ff",
    "#ff0080",
    "#00f7ff",
    "#ffffff",
  },
}

M.window_frame = {
  active_titlebar_bg   = "#0f0021",
  inactive_titlebar_bg = "#00002c",
}

return M
