#!/usr/bin/env python3
"""
JellyFish Theme Build System
Generates all platform themes from packages/core/palette.json

Usage:
  python3 scripts/build.py                  # build all platforms
  python3 scripts/build.py sublime          # build one platform
  python3 scripts/build.py --list           # list available builders
"""

import json
import sys
import os
import struct
import xml.etree.ElementTree as ET
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).parent.parent
PALETTE_PATH = ROOT / "packages" / "core" / "palette.json"

# ─── load palette ────────────────────────────────────────────────────────────

with open(PALETTE_PATH) as f:
    P = json.load(f)

ui   = P["ui"]
syn  = P["syntax"]
term = P["terminal"]
ansi = term["ansi"]
git  = P["git"]

# ─── helpers ─────────────────────────────────────────────────────────────────

def write(rel_path: str, content: str | dict):
    abs_path = ROOT / rel_path
    abs_path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, (dict, list)):
        text = json.dumps(content, indent=2) + "\n"
    else:
        text = content
    abs_path.write_text(text, encoding="utf-8")
    print(f"  ✅  {rel_path}")

def hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    """Convert #RRGGBB to (r, g, b) floats in [0, 1]."""
    h = hex_color.lstrip("#")[:6]   # strip alpha if present
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return r / 255.0, g / 255.0, b / 255.0

# ─── builders ────────────────────────────────────────────────────────────────

builders = {}

# ── Sublime Text ─────────────────────────────────────────────────────────────
def build_sublime():
    scheme = {
        "name": "JellyFish",
        "author": P["author"],
        "variables": {},
        "globals": {
            "background":               ui["bg"]["deep"],
            "foreground":               ui["fg"]["base"],
            "caret":                    ui["cursor"],
            "line_highlight":           ui["bg"]["widget"] + "66",
            "selection":                ui["selection"]["background"],
            "selection_highlight":      ui["selection"]["highlight"],
            "find_highlight":           ui["accent"]["yellow"],
            "find_highlight_foreground":ui["bg"]["deep"],
            "active_guide":             ui["accent"]["cyan"] + "80",
            "brackets_options":         "underline",
            "brackets_foreground":      ui["accent"]["cyan"],
            "gutter":                   ui["bg"]["darker"],
            "gutter_foreground":        "#868686",
            "gutter_foreground_highlight": ui["fg"]["base"],
            "rulers":                   ui["fg"]["muted"] + "33",
            "guide":                    ui["fg"]["muted"] + "1a",
            "indent_guide":             ui["fg"]["muted"] + "1a",
            "indent_guide_active":      ui["fg"]["muted"] + "4d",
        },
        "rules": [
            {"name": "Comment",          "scope": "comment, punctuation.definition.comment",                                          "foreground": syn["comment"],   "font_style": "italic"},
            {"name": "Variable",         "scope": "variable",                                                                         "foreground": syn["variable"]},
            {"name": "String",           "scope": "string",                                                                           "foreground": syn["string"]},
            {"name": "String Placeholder","scope": "string constant.other.placeholder",                                               "foreground": syn["special"]},
            {"name": "Number",           "scope": "constant.numeric",                                                                 "foreground": syn["number"]},
            {"name": "Constant",         "scope": "constant.language, support.constant, constant.character, constant.escape",         "foreground": syn["constant"]},
            {"name": "Keyword",          "scope": "keyword, storage.type, storage.modifier",                                         "foreground": syn["keyword"]},
            {"name": "Control keyword",  "scope": "keyword.control",                                                                  "foreground": syn["keyword"]},
            {"name": "Operator",         "scope": "keyword.operator",                                                                 "foreground": syn["operator"]},
            {"name": "Punctuation",      "scope": "punctuation",                                                                      "foreground": syn["operator"]},
            {"name": "Tag",              "scope": "entity.name.tag, meta.tag.sgml",                                                   "foreground": syn["tag"]},
            {"name": "Tag attribute",    "scope": "entity.other.attribute-name",                                                      "foreground": syn["attribute"]},
            {"name": "HTML attribute",   "scope": "text.html.basic entity.other.attribute-name",                                     "foreground": syn["class"],     "font_style": "italic"},
            {"name": "Function",         "scope": "entity.name.function, variable.function, support.function",                       "foreground": syn["function"]},
            {"name": "Function call",    "scope": "meta.function-call",                                                              "foreground": syn["call"]},
            {"name": "Method",           "scope": "entity.name.method.js",                                                           "foreground": syn["highlight"], "font_style": "italic"},
            {"name": "Class",            "scope": "entity.name, support.type, support.class",                                        "foreground": syn["class"]},
            {"name": "Type",             "scope": "support.type",                                                                     "foreground": syn["type"]},
            {"name": "CSS property",     "scope": "support.type.property-name",                                                      "foreground": ui["fg"]["base"]},
            {"name": "CSS class",        "scope": "entity.other.attribute-name.class",                                               "foreground": syn["class"]},
            {"name": "Parameter",        "scope": "variable.parameter, keyword.other.unit, keyword.other",                          "foreground": syn["parameter"]},
            {"name": "Language var",     "scope": "variable.language",                                                               "foreground": syn["invalid"],   "font_style": "italic"},
            {"name": "Invalid",          "scope": "invalid, invalid.illegal",                                                        "foreground": syn["invalid"]},
            {"name": "Regexp",           "scope": "string.regexp",                                                                   "foreground": syn["regexp"]},
            {"name": "Escape",           "scope": "constant.character.escape",                                                       "foreground": syn["escape"]},
            {"name": "JSON key L0",      "scope": "source.json meta.structure.dictionary.json support.type.property-name.json",     "foreground": syn["jsonL0"]},
            {"name": "JSON key L1",      "scope": "source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json", "foreground": syn["jsonL1"]},
            {"name": "JSON key L2",      "scope": "source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json", "foreground": syn["jsonL2"]},
            {"name": "JSON key L3+",     "scope": "source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json", "foreground": syn["jsonL3"]},
            {"name": "Markup heading",   "scope": "markup.heading",                                                                  "foreground": syn["keyword"],   "font_style": "bold"},
            {"name": "Markup bold",      "scope": "markup.bold",                                                                     "foreground": "#f49eff",        "font_style": "bold"},
            {"name": "Markup italic",    "scope": "markup.italic",                                                                   "foreground": syn["salmon"],    "font_style": "italic"},
            {"name": "Markup underline", "scope": "markup.underline",                                                                "foreground": "#F78C6C",        "font_style": "underline"},
            {"name": "Markup inserted",  "scope": "markup.inserted",                                                                 "foreground": "#C3E88D"},
            {"name": "Markup deleted",   "scope": "markup.deleted",                                                                  "foreground": syn["invalid"]},
            {"name": "Markup changed",   "scope": "markup.changed",                                                                  "foreground": syn["purple"]},
            {"name": "Decorator",        "scope": "tag.decorator.js entity.name.tag.js, tag.decorator.js punctuation.definition.tag.js", "foreground": syn["blue"], "font_style": "italic"},
        ]
    }
    write("packages/sublime/JellyFish.sublime-color-scheme", scheme)

builders["sublime"] = build_sublime


# ── Windows Terminal ──────────────────────────────────────────────────────────
def build_windows_terminal():
    scheme = {
        "name":              "JellyFish",
        "background":        term["background"],
        "foreground":        term["foreground"],
        "cursorColor":       term["cursor"],
        "selectionBackground": "#8bb4be",
        "black":             ansi["black"],
        "red":               ansi["red"],
        "green":             ansi["green"],
        "yellow":            ansi["yellow"],
        "blue":              ansi["blue"],
        "purple":            ansi["magenta"],
        "cyan":              ansi["cyan"],
        "white":             ansi["white"],
        "brightBlack":       ansi["brightBlack"],
        "brightRed":         ansi["brightRed"],
        "brightGreen":       ansi["brightGreen"],
        "brightYellow":      ansi["brightYellow"],
        "brightBlue":        ansi["brightBlue"],
        "brightPurple":      ansi["brightMagenta"],
        "brightCyan":        ansi["brightCyan"],
        "brightWhite":       ansi["brightWhite"],
    }
    write("packages/terminal/windows-terminal.json", scheme)

builders["windows-terminal"] = build_windows_terminal


# ── iTerm2 ────────────────────────────────────────────────────────────────────
def build_iterm2():
    def plist_color(hex_color: str) -> str:
        r, g, b = hex_to_rgb(hex_color)
        return (
            "\t\t<dict>\n"
            f"\t\t\t<key>Red Component</key><real>{r:.6f}</real>\n"
            f"\t\t\t<key>Green Component</key><real>{g:.6f}</real>\n"
            f"\t\t\t<key>Blue Component</key><real>{b:.6f}</real>\n"
            "\t\t\t<key>Alpha Component</key><real>1</real>\n"
            "\t\t\t<key>Color Space</key><string>sRGB</string>\n"
            "\t\t</dict>"
        )

    color_map = {
        "Ansi 0 Color":   ansi["black"],
        "Ansi 1 Color":   ansi["red"],
        "Ansi 2 Color":   ansi["green"],
        "Ansi 3 Color":   ansi["yellow"],
        "Ansi 4 Color":   ansi["blue"],
        "Ansi 5 Color":   ansi["magenta"],
        "Ansi 6 Color":   ansi["cyan"],
        "Ansi 7 Color":   ansi["white"],
        "Ansi 8 Color":   ansi["brightBlack"],
        "Ansi 9 Color":   ansi["brightRed"],
        "Ansi 10 Color":  ansi["brightGreen"],
        "Ansi 11 Color":  ansi["brightYellow"],
        "Ansi 12 Color":  ansi["brightBlue"],
        "Ansi 13 Color":  ansi["brightMagenta"],
        "Ansi 14 Color":  ansi["brightCyan"],
        "Ansi 15 Color":  ansi["brightWhite"],
        "Background Color":   term["background"],
        "Foreground Color":   term["foreground"],
        "Cursor Color":       term["cursor"],
        "Cursor Text Color":  term["background"],
        "Selection Color":    "#8bb4be",
        "Bold Color":         ansi["brightWhite"],
        "Link Color":         ui["accent"]["cyanLink"],
    }

    entries = "\n".join(
        f"\t<key>{k}</key>\n{plist_color(v)}"
        for k, v in color_map.items()
    )

    plist = dedent(f"""\
        <?xml version="1.0" encoding="UTF-8"?>
        <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
        <plist version="1.0">
        <dict>
        {entries}
        </dict>
        </plist>
    """)
    write("packages/terminal/JellyFish.itermcolors", plist)

builders["iterm2"] = build_iterm2


# ── Alacritty ────────────────────────────────────────────────────────────────
def build_alacritty():
    content = f"""\
# JellyFish Theme for Alacritty
# Author: {P['author']}
# Repository: {P['repository']}
# Paste this into your alacritty.toml, or import it with:
#   [general]
#   import = ["~/.config/alacritty/themes/jellyfish.toml"]

[colors.primary]
background = "{term['background']}"
foreground = "{term['foreground']}"

[colors.cursor]
text   = "{term['background']}"
cursor = "{term['cursor']}"

[colors.selection]
text       = "{term['background']}"
background = "#8bb4be"

[colors.normal]
black   = "{ansi['black']}"
red     = "{ansi['red']}"
green   = "{ansi['green']}"
yellow  = "{ansi['yellow']}"
blue    = "{ansi['blue']}"
magenta = "{ansi['magenta']}"
cyan    = "{ansi['cyan']}"
white   = "{ansi['white']}"

[colors.bright]
black   = "{ansi['brightBlack']}"
red     = "{ansi['brightRed']}"
green   = "{ansi['brightGreen']}"
yellow  = "{ansi['brightYellow']}"
blue    = "{ansi['brightBlue']}"
magenta = "{ansi['brightMagenta']}"
cyan    = "{ansi['brightCyan']}"
white   = "{ansi['brightWhite']}"
"""
    write("packages/terminal/alacritty.toml", content)

builders["alacritty"] = build_alacritty


# ── Kitty ─────────────────────────────────────────────────────────────────────
def build_kitty():
    content = f"""\
# JellyFish Theme for Kitty
# Author: {P['author']}
# Repository: {P['repository']}
# Installation: copy to ~/.config/kitty/jellyfish.conf
# Then add to kitty.conf: include jellyfish.conf

background              {term['background']}
foreground              {term['foreground']}
cursor                  {term['cursor']}
cursor_text_color       {term['background']}
selection_background    #8bb4be
selection_foreground    {term['background']}
url_color               {ui['accent']['cyanLink']}

# black
color0  {ansi['black']}
color8  {ansi['brightBlack']}

# red
color1  {ansi['red']}
color9  {ansi['brightRed']}

# green
color2  {ansi['green']}
color10 {ansi['brightGreen']}

# yellow
color3  {ansi['yellow']}
color11 {ansi['brightYellow']}

# blue
color4  {ansi['blue']}
color12 {ansi['brightBlue']}

# magenta
color5  {ansi['magenta']}
color13 {ansi['brightMagenta']}

# cyan
color6  {ansi['cyan']}
color14 {ansi['brightCyan']}

# white
color7  {ansi['white']}
color15 {ansi['brightWhite']}
"""
    write("packages/terminal/kitty.conf", content)

builders["kitty"] = build_kitty


# ── WezTerm ───────────────────────────────────────────────────────────────────
def build_wezterm():
    content = f"""\
-- JellyFish Theme for WezTerm
-- Author: {P['author']}
-- Repository: {P['repository']}
-- Usage in wezterm.lua:
--   local jellyfish = require("jellyfish")
--   config.colors = jellyfish.colors

local M = {{}}

M.colors = {{
  foreground    = "{term['foreground']}",
  background    = "{term['background']}",
  cursor_bg     = "{term['cursor']}",
  cursor_border = "{term['cursor']}",
  cursor_fg     = "{term['background']}",
  selection_bg  = "#8bb4be",
  selection_fg  = "{term['background']}",

  ansi = {{
    "{ansi['black']}",
    "{ansi['red']}",
    "{ansi['green']}",
    "{ansi['yellow']}",
    "{ansi['blue']}",
    "{ansi['magenta']}",
    "{ansi['cyan']}",
    "{ansi['white']}",
  }},
  brights = {{
    "{ansi['brightBlack']}",
    "{ansi['brightRed']}",
    "{ansi['brightGreen']}",
    "{ansi['brightYellow']}",
    "{ansi['brightBlue']}",
    "{ansi['brightMagenta']}",
    "{ansi['brightCyan']}",
    "{ansi['brightWhite']}",
  }},
}}

M.window_frame = {{
  active_titlebar_bg   = "{ui['bg']['dark']}",
  inactive_titlebar_bg = "{ui['bg']['deeper'] if 'deeper' in ui['bg'] else ui['bg']['deep']}",
}}

return M
"""
    write("packages/terminal/wezterm.lua", content)

builders["wezterm"] = build_wezterm


# ── Helix ─────────────────────────────────────────────────────────────────────
def build_helix():
    content = f"""\
# JellyFish Theme for Helix
# Author: {P['author']}
# Repository: {P['repository']}
# Installation: copy to ~/.config/helix/themes/jellyfish.toml
# Then set in config.toml: theme = "jellyfish"

"ui.background"            = {{ bg = "{ui['bg']['deep']}" }}
"ui.text"                  = {{ fg = "{ui['fg']['base']}" }}
"ui.text.focus"            = {{ fg = "{ui['accent']['yellow']}", modifiers = ["bold"] }}
"ui.linenr"                = {{ fg = "#868686" }}
"ui.linenr.selected"       = {{ fg = "{ui['fg']['base']}", modifiers = ["bold"] }}
"ui.statusline"            = {{ fg = "{ui['fg']['subtle']}", bg = "{ui['bg']['darker']}" }}
"ui.statusline.active"     = {{ fg = "{ui['fg']['base']}", bg = "{ui['bg']['dark']}" }}
"ui.statusline.inactive"   = {{ fg = "{ui['fg']['muted']}", bg = "{ui['bg']['dark']}" }}
"ui.cursor"                = {{ bg = "{ui['cursor']}", fg = "{ui['bg']['deep']}" }}
"ui.cursor.match"          = {{ bg = "{ui['selection']['highlight']}" }}
"ui.selection"             = {{ bg = "{ui['selection']['background']}" }}
"ui.menu"                  = {{ fg = "{ui['fg']['base']}", bg = "{ui['bg']['widget']}" }}
"ui.menu.selected"         = {{ fg = "{ui['accent']['yellow']}", bg = "{ui['bg']['dark']}", modifiers = ["bold"] }}
"ui.popup"                 = {{ bg = "{ui['bg']['widget']}" }}
"ui.window"                = {{ fg = "{ui['accent']['pink']}" }}
"ui.help"                  = {{ fg = "{ui['fg']['base']}", bg = "{ui['bg']['widget']}" }}

"diagnostic.error"         = {{ underline = {{ color = "{syn['invalid']}", style = "curl" }} }}
"diagnostic.warning"       = {{ underline = {{ color = "{ui['accent']['orange']}", style = "curl" }} }}
"diagnostic.info"          = {{ underline = {{ color = "{ui['accent']['cyan']}", style = "curl" }} }}

"comment"                  = {{ fg = "{syn['comment']}", modifiers = ["italic"] }}
"variable"                 = {{ fg = "{syn['variable']}" }}
"variable.builtin"         = {{ fg = "{syn['invalid']}", modifiers = ["italic"] }}
"variable.parameter"       = {{ fg = "{syn['number']}" }}
"constant"                 = {{ fg = "{syn['constant']}" }}
"constant.numeric"         = {{ fg = "{syn['number']}" }}
"constant.builtin"         = {{ fg = "{syn['constant']}" }}
"string"                   = {{ fg = "{syn['string']}" }}
"string.special"           = {{ fg = "{syn['special']}" }}
"string.regexp"            = {{ fg = "{syn['regexp']}" }}
"escape"                   = {{ fg = "{syn['escape']}" }}
"attribute"                = {{ fg = "{syn['attribute']}" }}
"type"                     = {{ fg = "{syn['class']}" }}
"type.builtin"             = {{ fg = "{syn['type']}" }}
"constructor"              = {{ fg = "{syn['class']}" }}
"function"                 = {{ fg = "{syn['function']}" }}
"function.builtin"         = {{ fg = "{syn['function']}" }}
"function.method"          = {{ fg = "{syn['method']}" }}
"function.macro"           = {{ fg = "{syn['special']}" }}
"keyword"                  = {{ fg = "{syn['keyword']}" }}
"keyword.control"          = {{ fg = "{syn['keyword']}" }}
"keyword.operator"         = {{ fg = "{syn['operator']}" }}
"operator"                 = {{ fg = "{syn['operator']}" }}
"punctuation"              = {{ fg = "{syn['operator']}" }}
"punctuation.delimiter"    = {{ fg = "{syn['operator']}" }}
"punctuation.bracket"      = {{ fg = "{syn['operator']}" }}
"tag"                      = {{ fg = "{syn['tag']}" }}
"namespace"                = {{ fg = "{syn['class']}" }}
"label"                    = {{ fg = "{syn['pink']}" }}
"invalid"                  = {{ fg = "{syn['invalid']}" }}
"special"                  = {{ fg = "{syn['special']}" }}

"markup.heading"           = {{ fg = "{syn['keyword']}", modifiers = ["bold"] }}
"markup.bold"              = {{ modifiers = ["bold"] }}
"markup.italic"            = {{ modifiers = ["italic"] }}
"markup.link.url"          = {{ fg = "{ui['accent']['cyanLink']}", modifiers = ["underlined"] }}
"markup.link.text"         = {{ fg = "{syn['pink']}" }}
"markup.raw"               = {{ fg = "{syn['string']}" }}
"markup.list"              = {{ fg = "{syn['variable']}" }}

"diff.plus"                = {{ fg = "{git['added']}" }}
"diff.minus"               = {{ fg = "{git['deleted']}" }}
"diff.delta"               = {{ fg = "{git['modified']}" }}
"""
    write("packages/helix/jellyfish.toml", content)

builders["helix"] = build_helix


# ── Starship ──────────────────────────────────────────────────────────────────
def build_starship():
    content = f"""\
# JellyFish Starship Prompt
# Author: {P['author']}
# Repository: {P['repository']}
# Installation: copy to ~/.config/starship.toml
# Or apply as preset: starship preset jellyfish -o ~/.config/starship.toml

[character]
success_symbol = "[❯](bold {ui['accent']['cyan']})"
error_symbol   = "[❯](bold {ui['accent']['red']})"
vimcmd_symbol  = "[❮](bold {ui['accent']['yellow']})"

[directory]
style             = "bold {ui['accent']['pink']}"
truncation_length = 3
truncate_to_repo  = true

[git_branch]
symbol = " "
style  = "bold {ui['accent']['yellow']}"

[git_status]
style     = "{ui['accent']['cyan']}"
ahead     = "⇡${{count}}"
behind    = "⇣${{count}}"
diverged  = "⇕⇡${{ahead_count}}⇣${{behind_count}}"
modified  = "!${{count}}"
untracked = "?${{count}}"
staged    = "+${{count}}"
deleted   = "✘${{count}}"

[nodejs]
symbol = " "
style  = "bold {ui['accent']['green']}"

[python]
symbol = " "
style  = "bold {ui['accent']['yellow']}"

[rust]
symbol = " "
style  = "bold {ui['accent']['orange']}"

[golang]
symbol = " "
style  = "bold {ui['accent']['cyan']}"

[cmd_duration]
style    = "{ui['fg']['muted']}"
min_time = 2000
format   = "took [$duration]($style) "

[time]
disabled = false
style    = "{ui['fg']['muted']}"
format   = "\\[[$time]($style)\\] "
"""
    write("packages/starship/jellyfish.toml", content)

builders["starship"] = build_starship


# ── Neovim ────────────────────────────────────────────────────────────────────
def build_neovim():
    lua = f"""\
-- JellyFish colorscheme for Neovim (Lua)
-- Author: {P['author']}
-- Repository: {P['repository']}
--
-- Installation (lazy.nvim):
--   {{
--     "pawelborkar/jellyfish.nvim",
--     config = function() vim.cmd("colorscheme jellyfish") end
--   }}

local M = {{}}

M.palette = {{
  bg_deep    = "{ui['bg']['deep']}",
  bg_darker  = "{ui['bg']['darker']}",
  bg_dark    = "{ui['bg']['dark']}",
  bg_widget  = "{ui['bg']['widget']}",
  fg         = "{ui['fg']['base']}",
  fg_muted   = "{ui['fg']['muted']}",
  fg_subtle  = "{ui['fg']['subtle']}",

  cyan       = "{ui['accent']['cyan']}",
  cyan_alt   = "{ui['accent']['cyanAlt']}",
  cyan_link  = "{ui['accent']['cyanLink']}",
  pink       = "{ui['accent']['pink']}",
  pink_alt   = "{ui['accent']['pinkAlt']}",
  yellow     = "{ui['accent']['yellow']}",
  yellow_alt = "{ui['accent']['yellowAlt']}",
  orange     = "{ui['accent']['orange']}",
  green      = "{ui['accent']['green']}",
  red        = "{ui['accent']['red']}",
  purple     = "{ui['accent']['purple']}",

  comment    = "{syn['comment']}",
  string_c   = "{syn['string']}",
  number     = "{syn['number']}",
  keyword    = "{syn['keyword']}",
  func       = "{syn['function']}",
  class_c    = "{syn['class']}",
  type_c     = "{syn['type']}",
  variable   = "{syn['variable']}",
  attribute  = "{syn['attribute']}",
  invalid    = "{syn['invalid']}",
  regexp     = "{syn['regexp']}",
  salmon     = "{syn['salmon']}",
  blue       = "{syn['blue']}",
  special    = "{syn['special']}",
  highlight  = "{syn['highlight']}",
  call       = "{syn['call']}",
  pink_syn   = "{syn['pink']}",
}}

function M.setup()
  local c = M.palette
  vim.cmd("highlight clear")
  if vim.fn.exists("syntax_on") == 1 then vim.cmd("syntax reset") end
  vim.g.colors_name = "jellyfish"
  vim.o.background  = "dark"

  local hl = vim.api.nvim_set_hl

  -- ── Editor chrome ─────────────────────────────────────────────────────────
  hl(0, "Normal",          {{ fg = c.fg,        bg = c.bg_deep }})
  hl(0, "NormalFloat",     {{ fg = c.fg,        bg = c.bg_widget }})
  hl(0, "NormalNC",        {{ fg = c.fg_muted,  bg = c.bg_deep }})
  hl(0, "Cursor",          {{ fg = c.bg_deep,   bg = c.cyan_alt }})
  hl(0, "CursorLine",      {{ bg = "#160021" }})
  hl(0, "CursorLineNr",    {{ fg = c.fg,        bold = true }})
  hl(0, "LineNr",          {{ fg = "#868686" }})
  hl(0, "SignColumn",      {{ bg = c.bg_deep }})
  hl(0, "ColorColumn",     {{ bg = c.bg_dark }})
  hl(0, "Visual",          {{ bg = "#ff008857" }})
  hl(0, "Search",          {{ fg = c.bg_deep,   bg = c.yellow }})
  hl(0, "IncSearch",       {{ fg = c.bg_deep,   bg = c.cyan }})
  hl(0, "StatusLine",      {{ fg = c.fg_muted,  bg = c.bg_dark }})
  hl(0, "StatusLineNC",    {{ fg = c.fg_muted,  bg = c.bg_darker }})
  hl(0, "VertSplit",       {{ fg = c.pink }})
  hl(0, "WinSeparator",    {{ fg = c.pink }})
  hl(0, "Pmenu",           {{ fg = c.fg,        bg = c.bg_widget }})
  hl(0, "PmenuSel",        {{ fg = c.yellow,    bg = c.bg_dark,   bold = true }})
  hl(0, "PmenuSbar",       {{ bg = c.bg_dark }})
  hl(0, "PmenuThumb",      {{ bg = c.cyan }})
  hl(0, "TabLine",         {{ fg = c.fg_muted,  bg = "#001621" }})
  hl(0, "TabLineSel",      {{ fg = c.fg,        bg = "#160021",   bold = true }})
  hl(0, "TabLineFill",     {{ bg = c.bg_deep }})
  hl(0, "Folded",          {{ fg = c.comment,   bg = c.bg_dark }})
  hl(0, "FoldColumn",      {{ fg = c.comment,   bg = c.bg_deep }})
  hl(0, "MatchParen",      {{ fg = c.cyan,      bold = true,      underline = true }})
  hl(0, "NonText",         {{ fg = c.bg_widget }})
  hl(0, "SpecialKey",      {{ fg = c.bg_widget }})
  hl(0, "Directory",       {{ fg = c.cyan }})
  hl(0, "Title",           {{ fg = c.pink,      bold = true }})
  hl(0, "ErrorMsg",        {{ fg = c.invalid }})
  hl(0, "WarningMsg",      {{ fg = c.orange }})
  hl(0, "Question",        {{ fg = c.cyan }})
  hl(0, "MoreMsg",         {{ fg = c.green }})
  hl(0, "ModeMsg",         {{ fg = c.yellow,    bold = true }})
  hl(0, "WildMenu",        {{ fg = c.yellow,    bg = c.bg_dark }})

  -- ── Syntax ────────────────────────────────────────────────────────────────
  hl(0, "Comment",         {{ fg = c.comment,   italic = true }})
  hl(0, "String",          {{ fg = c.string_c }})
  hl(0, "Number",          {{ fg = c.number }})
  hl(0, "Float",           {{ fg = c.number }})
  hl(0, "Boolean",         {{ fg = c.number }})
  hl(0, "Constant",        {{ fg = c.number }})
  hl(0, "Identifier",      {{ fg = c.variable }})
  hl(0, "Function",        {{ fg = c.func }})
  hl(0, "Keyword",         {{ fg = c.keyword }})
  hl(0, "Conditional",     {{ fg = c.keyword }})
  hl(0, "Repeat",          {{ fg = c.keyword }})
  hl(0, "Exception",       {{ fg = c.keyword }})
  hl(0, "Operator",        {{ fg = c.fg }})
  hl(0, "Statement",       {{ fg = c.keyword }})
  hl(0, "Type",            {{ fg = c.class_c }})
  hl(0, "StorageClass",    {{ fg = c.keyword }})
  hl(0, "Structure",       {{ fg = c.class_c }})
  hl(0, "Typedef",         {{ fg = c.class_c }})
  hl(0, "PreProc",         {{ fg = c.special }})
  hl(0, "Include",         {{ fg = c.keyword }})
  hl(0, "Define",          {{ fg = c.keyword }})
  hl(0, "Macro",           {{ fg = c.special }})
  hl(0, "Special",         {{ fg = c.special }})
  hl(0, "SpecialChar",     {{ fg = c.regexp }})
  hl(0, "Tag",             {{ fg = c.pink }})
  hl(0, "Delimiter",       {{ fg = c.fg }})
  hl(0, "Error",           {{ fg = c.invalid }})
  hl(0, "Todo",            {{ fg = c.yellow,    bold = true }})
  hl(0, "Underlined",      {{ fg = c.cyan_link, underline = true }})

  -- ── Treesitter ────────────────────────────────────────────────────────────
  hl(0, "@comment",                  {{ link = "Comment" }})
  hl(0, "@string",                   {{ link = "String" }})
  hl(0, "@string.escape",            {{ fg = c.regexp }})
  hl(0, "@string.special",           {{ fg = c.special }})
  hl(0, "@string.regexp",            {{ fg = c.regexp }})
  hl(0, "@number",                   {{ link = "Number" }})
  hl(0, "@float",                    {{ link = "Number" }})
  hl(0, "@boolean",                  {{ link = "Boolean" }})
  hl(0, "@constant",                 {{ link = "Constant" }})
  hl(0, "@constant.builtin",         {{ fg = c.number }})
  hl(0, "@variable",                 {{ fg = c.variable }})
  hl(0, "@variable.builtin",         {{ fg = c.invalid,  italic = true }})
  hl(0, "@variable.parameter",       {{ fg = c.number }})
  hl(0, "@function",                 {{ fg = c.func }})
  hl(0, "@function.call",            {{ fg = c.call }})
  hl(0, "@function.builtin",         {{ fg = c.func }})
  hl(0, "@function.method",          {{ fg = c.func }})
  hl(0, "@function.method.call",     {{ fg = c.call }})
  hl(0, "@constructor",              {{ fg = c.blue }})
  hl(0, "@keyword",                  {{ fg = c.keyword }})
  hl(0, "@keyword.return",           {{ fg = c.keyword }})
  hl(0, "@keyword.function",         {{ fg = c.keyword }})
  hl(0, "@keyword.operator",         {{ fg = c.fg }})
  hl(0, "@operator",                 {{ fg = c.fg }})
  hl(0, "@punctuation",              {{ fg = c.fg }})
  hl(0, "@punctuation.delimiter",    {{ fg = c.fg }})
  hl(0, "@punctuation.bracket",      {{ fg = c.fg }})
  hl(0, "@type",                     {{ fg = c.class_c }})
  hl(0, "@type.builtin",             {{ fg = c.type_c }})
  hl(0, "@type.qualifier",           {{ fg = c.keyword }})
  hl(0, "@property",                 {{ fg = c.attribute }})
  hl(0, "@attribute",                {{ fg = c.attribute }})
  hl(0, "@tag",                      {{ fg = c.pink }})
  hl(0, "@tag.attribute",            {{ fg = c.attribute, italic = true }})
  hl(0, "@tag.delimiter",            {{ fg = c.fg }})
  hl(0, "@namespace",                {{ fg = c.class_c }})
  hl(0, "@label",                    {{ fg = c.pink_syn }})
  hl(0, "@text",                     {{ fg = c.variable }})
  hl(0, "@text.title",               {{ fg = c.keyword,   bold = true }})
  hl(0, "@text.uri",                 {{ fg = c.cyan_link, underline = true }})
  hl(0, "@text.strong",              {{ fg = "#f49eff",   bold = true }})
  hl(0, "@text.emphasis",            {{ fg = c.salmon,    italic = true }})
  hl(0, "@text.strike",              {{ strikethrough = true }})
  hl(0, "@text.literal",             {{ fg = c.string_c }})
  hl(0, "@text.reference",           {{ fg = c.pink_syn }})

  -- ── LSP / Diagnostics ─────────────────────────────────────────────────────
  hl(0, "DiagnosticError",            {{ fg = c.invalid }})
  hl(0, "DiagnosticWarn",             {{ fg = c.orange }})
  hl(0, "DiagnosticInfo",             {{ fg = c.cyan }})
  hl(0, "DiagnosticHint",             {{ fg = c.comment }})
  hl(0, "DiagnosticUnderlineError",   {{ sp = c.invalid, undercurl = true }})
  hl(0, "DiagnosticUnderlineWarn",    {{ sp = c.orange,  undercurl = true }})
  hl(0, "DiagnosticUnderlineInfo",    {{ sp = c.cyan,    undercurl = true }})
  hl(0, "DiagnosticUnderlineHint",    {{ sp = c.comment, undercurl = true }})
  hl(0, "LspReferenceText",           {{ bg = "#68686809" }})
  hl(0, "LspReferenceRead",           {{ bg = "#68686809" }})
  hl(0, "LspReferenceWrite",          {{ bg = "#DA009330" }})

  -- ── Git ───────────────────────────────────────────────────────────────────
  hl(0, "GitSignsAdd",     {{ fg = c.green }})
  hl(0, "GitSignsChange",  {{ fg = c.yellow }})
  hl(0, "GitSignsDelete",  {{ fg = c.red }})
  hl(0, "DiffAdd",         {{ fg = c.green,  bg = "#20a5842d" }})
  hl(0, "DiffChange",      {{ fg = c.yellow }})
  hl(0, "DiffDelete",      {{ fg = c.red }})
  hl(0, "DiffText",        {{ fg = c.yellow, bold = true }})

  -- ── Telescope ─────────────────────────────────────────────────────────────
  hl(0, "TelescopeBorder",        {{ fg = c.pink }})
  hl(0, "TelescopePromptBorder",  {{ fg = c.cyan }})
  hl(0, "TelescopeResultsBorder", {{ fg = c.pink }})
  hl(0, "TelescopePreviewBorder", {{ fg = c.yellow }})
  hl(0, "TelescopeSelection",     {{ fg = c.yellow, bg = c.bg_dark }})
  hl(0, "TelescopeMatching",      {{ fg = c.cyan,   bold = true }})

  -- ── NvimTree ──────────────────────────────────────────────────────────────
  hl(0, "NvimTreeNormal",            {{ fg = c.fg_muted, bg = c.bg_darker }})
  hl(0, "NvimTreeFolderName",        {{ fg = c.cyan }})
  hl(0, "NvimTreeOpenedFolderName",  {{ fg = c.cyan,    bold = true }})
  hl(0, "NvimTreeRootFolder",        {{ fg = c.pink,    bold = true }})
  hl(0, "NvimTreeGitNew",            {{ fg = c.green }})
  hl(0, "NvimTreeGitDirty",          {{ fg = c.yellow }})
  hl(0, "NvimTreeGitDeleted",        {{ fg = c.red }})

  -- ── Which-key ─────────────────────────────────────────────────────────────
  hl(0, "WhichKey",         {{ fg = c.cyan }})
  hl(0, "WhichKeyGroup",    {{ fg = c.pink }})
  hl(0, "WhichKeyDesc",     {{ fg = c.yellow }})
  hl(0, "WhichKeyBorder",   {{ fg = c.pink }})

  -- ── Indent blankline ──────────────────────────────────────────────────────
  hl(0, "IndentBlanklineChar",        {{ fg = "#1a1a3a" }})
  hl(0, "IndentBlanklineContextChar", {{ fg = c.pink }})
  hl(0, "IblIndent",                  {{ fg = "#1a1a3a" }})
  hl(0, "IblScope",                   {{ fg = c.pink }})
end

return M
"""
    write("packages/neovim/lua/jellyfish/init.lua", lua)
    entry = "-- JellyFish for Neovim — entry point\nrequire('jellyfish').setup()\n"
    write("packages/neovim/colors/jellyfish.lua", entry)

builders["neovim"] = build_neovim


# ── Vim ───────────────────────────────────────────────────────────────────────
def build_vim():
    content = f"""\
\" JellyFish colorscheme for Vim
\" Author: {P['author']}
\" Repository: {P['repository']}
\" Installation: copy to ~/.vim/colors/jellyfish.vim
\" Then add to .vimrc: colorscheme jellyfish

set background=dark
hi clear
if exists("syntax_on")
  syntax reset
endif
let g:colors_name = "jellyfish"

\" ── Helper: hi <group> <guifg> <guibg> [<attr>]
\" ─────────────────────────────────────────────────
\" Editor
hi Normal          guifg={ui['fg']['base']}        guibg={ui['bg']['deep']}
hi LineNr          guifg=#868686
hi CursorLine      guibg=#160021  cterm=none
hi CursorLineNr    guifg={ui['fg']['base']}         guibg=#160021
hi Visual          guibg=#ff008857
hi Search          guifg={ui['bg']['deep']}         guibg={ui['accent']['yellow']}
hi IncSearch       guifg={ui['bg']['deep']}         guibg={ui['accent']['cyan']}
hi StatusLine      guifg={ui['fg']['muted']}        guibg={ui['bg']['dark']}
hi StatusLineNC    guifg={ui['fg']['muted']}        guibg={ui['bg']['darker']}
hi VertSplit       guifg={ui['accent']['pink']}
hi Pmenu           guifg={ui['fg']['base']}         guibg={ui['bg']['widget']}
hi PmenuSel        guifg={ui['accent']['yellow']}   guibg={ui['bg']['dark']}     gui=bold
hi PmenuSbar       guibg={ui['bg']['dark']}
hi PmenuThumb      guibg={ui['accent']['cyan']}
hi TabLine         guifg={ui['fg']['muted']}        guibg=#001621
hi TabLineSel      guifg={ui['fg']['base']}         guibg=#160021                gui=bold
hi TabLineFill     guibg={ui['bg']['deep']}
hi Folded          guifg={syn['comment']}           guibg={ui['bg']['dark']}
hi FoldColumn      guifg={syn['comment']}           guibg={ui['bg']['deep']}
hi MatchParen      guifg={ui['accent']['cyan']}                                  gui=bold,underline
hi Directory       guifg={ui['accent']['cyan']}
hi Title           guifg={ui['accent']['pink']}                                  gui=bold
hi ErrorMsg        guifg={syn['invalid']}
hi WarningMsg      guifg={ui['accent']['orange']}

\" ── Syntax
hi Comment         guifg={syn['comment']}   gui=italic
hi String          guifg={syn['string']}
hi Number          guifg={syn['number']}
hi Float           guifg={syn['number']}
hi Boolean         guifg={syn['number']}
hi Constant        guifg={syn['constant']}
hi Identifier      guifg={syn['variable']}
hi Function        guifg={syn['function']}
hi Keyword         guifg={syn['keyword']}
hi Conditional     guifg={syn['keyword']}
hi Repeat          guifg={syn['keyword']}
hi Exception       guifg={syn['keyword']}
hi Statement       guifg={syn['keyword']}
hi Operator        guifg={ui['fg']['base']}
hi Type            guifg={syn['class']}
hi StorageClass    guifg={syn['keyword']}
hi Structure       guifg={syn['class']}
hi Typedef         guifg={syn['class']}
hi PreProc         guifg={syn['special']}
hi Include         guifg={syn['keyword']}
hi Define          guifg={syn['keyword']}
hi Macro           guifg={syn['special']}
hi Special         guifg={syn['special']}
hi SpecialChar     guifg={syn['regexp']}
hi Tag             guifg={syn['tag']}
hi Delimiter       guifg={ui['fg']['base']}
hi Error           guifg={syn['invalid']}
hi Todo            guifg={ui['accent']['yellow']}    gui=bold
hi Underlined      guifg={ui['accent']['cyanLink']}  gui=underline

\" ── Diff
hi DiffAdd         guifg={git['added']}
hi DiffChange      guifg={git['modified']}
hi DiffDelete      guifg={git['deleted']}
hi DiffText        guifg={git['modified']}           gui=bold
"""
    write("packages/vim/colors/jellyfish.vim", content)

builders["vim"] = build_vim


# ── Ghostty ───────────────────────────────────────────────────────────────────
def build_ghostty():
    content = f"""\
# JellyFish Theme for Ghostty
# Author: {P['author']}
# Repository: {P['repository']}

palette = 0={ansi['black']}
palette = 1={ansi['red']}
palette = 2={ansi['green']}
palette = 3={ansi['yellow']}
palette = 4={ansi['blue']}
palette = 5={ansi['magenta']}
palette = 6={ansi['cyan']}
palette = 7={ansi['white']}
palette = 8={ansi['brightBlack']}
palette = 9={ansi['brightRed']}
palette = 10={ansi['brightGreen']}
palette = 11={ansi['brightYellow']}
palette = 12={ansi['brightBlue']}
palette = 13={ansi['brightMagenta']}
palette = 14={ansi['brightCyan']}
palette = 15={ansi['brightWhite']}

background = {term['background']}
foreground = {term['foreground']}
cursor-color = {term['cursor']}
cursor-text = {term['background']}
selection-background = #8bb4be
selection-foreground = {term['background']}
"""
    write("packages/terminal/ghostty", content)

builders["ghostty"] = build_ghostty


# ── Tmux ──────────────────────────────────────────────────────────────────────
def build_tmux():
    content = f"""\
# JellyFish Theme for Tmux
# Author: {P['author']}
# Repository: {P['repository']}

# status bar config
set -g status-style "bg={ui['bg']['darker']},fg={ui['fg']['muted']}"
set -g status-left "#[bg={ui['accent']['pink']},fg={ui['bg']['deep']},bold] 🪼 JellyFish #[bg={ui['bg']['darker']},fg={ui['accent']['pink']}]\u25b6"
set -g status-right "#[fg={ui['accent']['cyan']}]\u25c0#[bg={ui['accent']['cyan']},fg={ui['bg']['deep']},bold] %Y-%m-%d \u25c1 %H:%M "

# window status config
setw -g window-status-current-style "bg={ui['accent']['cyan']},fg={ui['bg']['deep']},bold"
setw -g window-status-current-format " #I:#W#F "
setw -g window-status-style "bg={ui['bg']['darker']},fg={ui['fg']['muted']}"
setw -g window-status-format " #I:#W#F "

# pane border style
set -g pane-border-style "fg={ui['bg']['darker']}"
set -g pane-active-border-style "fg={ui['accent']['cyan']}"

# message box
set -g message-style "bg={ui['accent']['pink']},fg={ui['bg']['deep']},bold"
"""
    write("packages/terminal/tmux.conf", content)

builders["tmux"] = build_tmux


# ── JetBrains ─────────────────────────────────────────────────────────────────
def build_jetbrains():
    """Generate theme.json and JellyFish.xml from palette.
    The static plugin.xml, build.gradle.kts, etc. are hand-maintained in
    packages/jetbrains/ — only the color data files are generated.
    """
    # --- theme.json UI colors ---
    theme = {
        "name": "JellyFish",
        "author": P["author"],
        "dark": True,
        "editorScheme": "/themes/JellyFish.xml",
        "colors": {
            "bgDeep":      ui["bg"]["deep"],
            "bgDarker":    ui["bg"]["darker"],
            "bgDark":      ui["bg"]["dark"],
            "bgWidget":    ui["bg"]["widget"],
            "bgTab":       "#001621",
            "bgTabActive": "#160021",
            "fg":          ui["fg"]["base"],
            "fgMuted":     ui["fg"]["muted"],
            "fgSubtle":    ui["fg"]["subtle"],
            "cyan":        ui["accent"]["cyan"],
            "pink":        ui["accent"]["pink"],
            "pinkAlt":     ui["accent"]["pinkAlt"],
            "yellow":      ui["accent"]["yellow"],
            "yellowAlt":   ui["accent"]["yellowAlt"],
            "orange":      ui["accent"]["orange"],
            "green":       ui["accent"]["green"],
            "red":         ui["accent"]["red"],
            "selection":   "#5750504f",
            "border":      "#00000059",
            "borderMuted": "#bbbbbb46",
        },
        "ui": {
            "*": {
                "background":          "bgDeep",
                "foreground":          "fg",
                "selectionBackground": "selection",
                "selectionForeground": "fg",
                "borderColor":         "border",
            },
            "MainToolbar.background":               "bgDark",
            "MainToolbar.borderColor":              "border",
            "StatusBar.background":                 "bgDarker",
            "StatusBar.hoverBackground":            "bgWidget",
            "StatusBar.foreground":                 "fgSubtle",
            "StatusBar.borderColor":                "border",
            "EditorTabs.background":                "bgDeep",
            "EditorTabs.selectedBackground":        "bgTabActive",
            "EditorTabs.inactiveBackground":        "bgTab",
            "EditorTabs.underlineColor":            "yellowAlt",
            "EditorTabs.inactiveUnderlineColor":    "cyan",
            "EditorTabs.borderColor":               "border",
            "EditorTabs.selectedForeground":        "fg",
            "EditorTabs.inactiveForeground":        "fgMuted",
            "ToolWindow.background":                "bgDarker",
            "ToolWindow.Header.background":         "bgDarker",
            "ToolWindow.Stripe.background":         "bgDeep",
            "Tree.background":                      "bgDarker",
            "Tree.selectionBackground":             "selection",
            "Tree.selectionForeground":             "yellow",
            "Tree.textForeground":                  "fgMuted",
            "Panel.background":                     "bgDeep",
            "PopupMenu.background":                 "bgWidget",
            "PopupMenu.borderColor":                "borderMuted",
            "PopupMenu.selectionBackground":        "bgDark",
            "PopupMenu.selectionForeground":        "yellow",
            "List.background":                      "bgDeep",
            "List.selectionBackground":             "selection",
            "List.selectionForeground":             "yellow",
            "Component.focusColor":                 "pink",
            "Component.borderColor":                "border",
            "TextField.background":                 "bgWidget",
            "TextField.focusedBorderColor":         "cyan",
            "Button.background":                    "pinkAlt",
            "Button.foreground":                    "fg",
            "Button.default.background":            "pinkAlt",
            "Button.default.foreground":            "fg",
            "Button.hoverBackground":               "pink",
            "ProgressBar.progressColor":            "pinkAlt",
            "ScrollBar.thumbColor":                 "bgWidget",
            "ScrollBar.hoverThumbColor":            "cyan",
            "Badge.background":                     "yellow",
            "Badge.foreground":                     "bgDeep",
            "Link.activeForeground":                "cyan",
            "Link.hoverForeground":                 "cyan",
            "Notification.background":              "bgWidget",
            "Notification.errorBorderColor":        "red",
            "Notification.warningBorderColor":      "orange",
        }
    }
    write("packages/jetbrains/src/main/resources/themes/JellyFish.theme.json", theme)

    # --- editor color scheme XML ---
    def h(hex_val):
        """Strip # for XML value attributes."""
        return hex_val.lstrip("#")

    xml = f"""<scheme name="JellyFish" version="142" parent_scheme="Darcula">
  <metaInfo>
    <property name="ide">IntelliJIDEA</property>
    <property name="ideVersion">2024.1.0</property>
    <property name="originalScheme">JellyFish</property>
  </metaInfo>

  <colors>
    <option name="BACKGROUND"                          value="{h(ui['bg']['deep'])}"/>
    <option name="FOREGROUND"                          value="{h(ui['fg']['base'])}"/>
    <option name="CARET_COLOR"                         value="{h(ui['accent']['cyanAlt'])}"/>
    <option name="CARET_ROW_COLOR"                     value="160021"/>
    <option name="SELECTION_BACKGROUND"                value="ff008857"/>
    <option name="SELECTION_FOREGROUND"                value="{h(ui['fg']['base'])}"/>
    <option name="LINE_NUMBERS_COLOR"                  value="868686"/>
    <option name="LINE_NUMBER_ON_CARET_ROW_COLOR"      value="ffffffb2"/>
    <option name="RIGHT_MARGIN_COLOR"                  value="1a1a3a"/>
    <option name="GUTTER_BACKGROUND"                   value="{h(ui['bg']['darker'])}"/>
    <option name="INDENT_GUIDE"                        value="1a1a3a"/>
    <option name="SELECTED_INDENT_GUIDE"               value="ff008857"/>
    <option name="WHITESPACE"                          value="3a3a5c"/>
    <option name="TEARLINE_COLOR"                      value="00000059"/>
    <option name="CONSOLE_BACKGROUND_KEY"              value="{h(ui['bg']['deep'])}"/>
    <option name="ADDED_LINES_COLOR"                   value="{h(git['added'])}"/>
    <option name="MODIFIED_LINES_COLOR"                value="{h(git['modified'])}"/>
    <option name="DELETED_LINES_COLOR"                 value="{h(git['deleted'])}"/>
    <option name="BREADCRUMBS_CURRENT"                 value="{h(ui['accent']['pink'])}"/>
    <option name="BREADCRUMBS_DEFAULT"                 value="6e6e6e"/>
    <option name="BREADCRUMBS_HOVERED"                 value="{h(ui['accent']['yellow'])}"/>
  </colors>

  <attributes>
    <option name="TEXT"><value>
      <option name="FOREGROUND" value="{h(ui['fg']['base'])}"/>
      <option name="BACKGROUND" value="{h(ui['bg']['deep'])}"/>
    </value></option>

    <option name="DEFAULT_KEYWORD"><value>
      <option name="FOREGROUND" value="{h(syn['keyword'])}"/>
    </value></option>

    <option name="DEFAULT_STRING"><value>
      <option name="FOREGROUND" value="{h(syn['string'])}"/>
    </value></option>

    <option name="DEFAULT_NUMBER"><value>
      <option name="FOREGROUND" value="{h(syn['number'])}"/>
    </value></option>

    <option name="DEFAULT_LINE_COMMENT"><value>
      <option name="FOREGROUND" value="{h(syn['comment'])}"/>
      <option name="FONT_TYPE"  value="2"/>
    </value></option>

    <option name="DEFAULT_BLOCK_COMMENT"><value>
      <option name="FOREGROUND" value="{h(syn['comment'])}"/>
      <option name="FONT_TYPE"  value="2"/>
    </value></option>

    <option name="DEFAULT_DOC_COMMENT"><value>
      <option name="FOREGROUND" value="{h(syn['comment'])}"/>
      <option name="FONT_TYPE"  value="2"/>
    </value></option>

    <option name="DEFAULT_FUNCTION_DECLARATION"><value>
      <option name="FOREGROUND" value="{h(syn['function'])}"/>
    </value></option>

    <option name="DEFAULT_FUNCTION_CALL"><value>
      <option name="FOREGROUND" value="{h(syn['call'])}"/>
    </value></option>

    <option name="DEFAULT_CLASS_NAME"><value>
      <option name="FOREGROUND" value="{h(syn['class'])}"/>
    </value></option>

    <option name="DEFAULT_INTERFACE_NAME"><value>
      <option name="FOREGROUND" value="{h(syn['class'])}"/>
    </value></option>

    <option name="DEFAULT_IDENTIFIER"><value>
      <option name="FOREGROUND" value="{h(syn['variable'])}"/>
    </value></option>

    <option name="DEFAULT_CONSTANT"><value>
      <option name="FOREGROUND" value="{h(syn['constant'])}"/>
    </value></option>

    <option name="DEFAULT_INSTANCE_FIELD"><value>
      <option name="FOREGROUND" value="{h(syn['attribute'])}"/>
    </value></option>

    <option name="DEFAULT_STATIC_FIELD"><value>
      <option name="FOREGROUND" value="82fbff"/>
      <option name="FONT_TYPE"  value="2"/>
    </value></option>

    <option name="DEFAULT_PARAMETER"><value>
      <option name="FOREGROUND" value="{h(syn['parameter'])}"/>
    </value></option>

    <option name="DEFAULT_LABEL"><value>
      <option name="FOREGROUND" value="{h(syn['pink'])}"/>
    </value></option>

    <option name="DEFAULT_OPERATION_SIGN"><value>
      <option name="FOREGROUND" value="{h(syn['operator'])}"/>
    </value></option>

    <option name="DEFAULT_BRACES"><value>
      <option name="FOREGROUND" value="{h(ui['fg']['base'])}"/>
    </value></option>

    <option name="DEFAULT_BRACKETS"><value>
      <option name="FOREGROUND" value="{h(ui['fg']['base'])}"/>
    </value></option>

    <option name="DEFAULT_METADATA"><value>
      <option name="FOREGROUND" value="{h(syn['class'])}"/>
    </value></option>

    <option name="DEFAULT_TAG"><value>
      <option name="FOREGROUND" value="{h(syn['tag'])}"/>
    </value></option>

    <option name="DEFAULT_ATTRIBUTE"><value>
      <option name="FOREGROUND" value="{h(syn['attribute'])}"/>
    </value></option>

    <option name="SEARCH_RESULT_ATTRIBUTES"><value>
      <option name="BACKGROUND"  value="52525290"/>
    </value></option>

    <option name="WRITE_SEARCH_RESULT_ATTRIBUTES"><value>
      <option name="BACKGROUND"  value="DA009330"/>
    </value></option>

    <option name="BAD_CHARACTER"><value>
      <option name="FOREGROUND"   value="{h(ui['accent']['red'])}"/>
      <option name="EFFECT_TYPE"  value="4"/>
      <option name="EFFECT_COLOR" value="{h(ui['accent']['red'])}"/>
    </value></option>

    <option name="ERRORS_ATTRIBUTES"><value>
      <option name="EFFECT_TYPE"  value="4"/>
      <option name="EFFECT_COLOR" value="{h(ui['accent']['red'])}"/>
    </value></option>

    <option name="WARNING_ATTRIBUTES"><value>
      <option name="EFFECT_TYPE"  value="4"/>
      <option name="EFFECT_COLOR" value="{h(ui['accent']['orange'])}"/>
    </value></option>

    <option name="TODO_DEFAULT_ATTRIBUTES"><value>
      <option name="FOREGROUND"   value="{h(ui['accent']['yellow'])}"/>
      <option name="FONT_TYPE"    value="1"/>
      <option name="EFFECT_TYPE"  value="1"/>
      <option name="EFFECT_COLOR" value="{h(ui['accent']['yellow'])}"/>
    </value></option>

    <option name="DIFF_INSERTED"><value>
      <option name="BACKGROUND" value="20a5842d"/>
    </value></option>

    <option name="DIFF_DELETED"><value>
      <option name="BACKGROUND" value="ff000033"/>
    </value></option>

    <option name="HYPERLINK_ATTRIBUTES"><value>
      <option name="FOREGROUND"   value="{h(ui['accent']['cyanLink'])}"/>
      <option name="EFFECT_TYPE"  value="1"/>
      <option name="EFFECT_COLOR" value="{h(ui['accent']['cyanLink'])}"/>
    </value></option>

    <option name="CONSOLE_NORMAL_OUTPUT"><value>
      <option name="FOREGROUND" value="FF92A5"/>
    </value></option>

    <option name="CONSOLE_ERROR_OUTPUT"><value>
      <option name="FOREGROUND" value="{h(ui['accent']['red'])}"/>
    </value></option>

    <option name="CONSOLE_SYSTEM_OUTPUT"><value>
      <option name="FOREGROUND" value="{h(ui['accent']['cyan'])}"/>
    </value></option>

    <option name="JSON.PROPERTY_KEY"><value>
      <option name="FOREGROUND" value="{h(syn['jsonL0'])}"/>
    </value></option>

    <option name="XML_TAG_NAME"><value>
      <option name="FOREGROUND" value="{h(syn['tag'])}"/>
    </value></option>

    <option name="XML_ATTRIBUTE_NAME"><value>
      <option name="FOREGROUND" value="{h(syn['attribute'])}"/>
    </value></option>

    <option name="XML_ATTRIBUTE_VALUE"><value>
      <option name="FOREGROUND" value="{h(syn['string'])}"/>
    </value></option>
  </attributes>
</scheme>
"""
    write("packages/jetbrains/src/main/resources/themes/JellyFish.xml", xml)

builders["jetbrains"] = build_jetbrains


# ─── CLI entry ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    args = sys.argv[1:]

    if "--list" in args:
        print("Available builders:\n  " + "\n  ".join(builders.keys()))
        sys.exit(0)

    targets = args if args else list(builders.keys())
    print(f"\n🪼  JellyFish Theme Builder\n")

    for name in targets:
        if name not in builders:
            print(f"  ❌  Unknown builder: '{name}'. Run with --list to see available builders.")
            continue
        try:
            builders[name]()
        except Exception as e:
            print(f"  ❌  Builder '{name}' failed: {e}")

    print(f"\n✨  Done!\n")
