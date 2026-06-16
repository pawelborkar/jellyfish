#!/usr/bin/env node
/**
 * JellyFish Theme Build System
 * Generates all platform themes from packages/core/palette.json
 *
 * Usage:
 *   node scripts/build.js              # build all platforms
 *   node scripts/build.js sublime      # build one platform
 *   node scripts/build.js --list       # list available builders
 */

import { readFileSync, writeFileSync, mkdirSync } from 'fs';
import { join, dirname } from 'path';
import { fileURLToPath } from 'url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = join(__dirname, '..');
const PALETTE = JSON.parse(readFileSync(join(ROOT, 'packages/core/palette.json'), 'utf8'));

// ─── helpers ────────────────────────────────────────────────────────────────

function write(relPath, content) {
  const abs = join(ROOT, relPath);
  mkdirSync(dirname(abs), { recursive: true });
  const data = typeof content === 'string' ? content : JSON.stringify(content, null, 2);
  writeFileSync(abs, data + '\n', 'utf8');
  console.log(`  ✅  ${relPath}`);
}

function alpha(hex, pct) {
  // append AA opacity byte to a 6-char hex
  const a = Math.round(pct * 255).toString(16).padStart(2, '0');
  return hex + a;
}

const p = PALETTE;
const ui = p.ui;
const syn = p.syntax;
const term = p.terminal;

// ─── builders ───────────────────────────────────────────────────────────────

const builders = {};

// ── Sublime Text ──────────────────────────────────────────────────────────
builders.sublime = () => {
  const scheme = {
    name: "JellyFish",
    author: p.author,
    variables: {},
    globals: {
      background:              ui.bg.deep,
      foreground:              ui.fg.base,
      caret:                   ui.cursor,
      line_highlight:          alpha(ui.bg.widget, 0.4),
      selection:               ui.selection.background,
      selection_highlight:     ui.selection.highlight,
      find_highlight:          ui.accent.yellow,
      find_highlight_foreground: ui.bg.deep,
      active_guide:            alpha(ui.accent.cyan, 0.5),
      brackets_options:        "underline",
      brackets_foreground:     ui.accent.cyan,
      gutter:                  ui.bg.darker,
      gutter_foreground:       ui.line.number,
      gutter_foreground_highlight: ui.line.numberActive,
      rulers:                  alpha(ui.fg.muted, 0.2),
      guide:                   alpha(ui.fg.muted, 0.1),
      indent_guide:            alpha(ui.fg.muted, 0.1),
      indent_guide_active:     alpha(ui.fg.muted, 0.3),
    },
    rules: [
      { name: "Comment",           scope: "comment, punctuation.definition.comment",                                 foreground: syn.comment, font_style: "italic" },
      { name: "Variable",          scope: "variable",                                                                foreground: syn.variable },
      { name: "String",            scope: "string",                                                                  foreground: syn.string },
      { name: "String placeholder",scope: "string constant.other.placeholder",                                       foreground: syn.special },
      { name: "Number",            scope: "constant.numeric",                                                        foreground: syn.number },
      { name: "Constant",          scope: "constant.language, support.constant, constant.character, constant.escape",foreground: syn.constant },
      { name: "Keyword",           scope: "keyword, storage.type, storage.modifier",                                 foreground: syn.keyword },
      { name: "Control keyword",   scope: "keyword.control",                                                         foreground: syn.keyword },
      { name: "Operator",          scope: "keyword.operator",                                                        foreground: syn.operator },
      { name: "Punctuation",       scope: "punctuation",                                                             foreground: syn.operator },
      { name: "Tag",               scope: "entity.name.tag, meta.tag.sgml",                                          foreground: syn.tag },
      { name: "Tag attribute",     scope: "entity.other.attribute-name",                                             foreground: syn.attribute },
      { name: "HTML attribute",    scope: "text.html.basic entity.other.attribute-name",                             foreground: syn.class, font_style: "italic" },
      { name: "Function",          scope: "entity.name.function, variable.function, support.function",               foreground: syn.function },
      { name: "Function call",     scope: "meta.function-call",                                                      foreground: syn.call },
      { name: "Method",            scope: "entity.name.method.js",                                                   foreground: syn.highlight, font_style: "italic" },
      { name: "Class",             scope: "entity.name, support.type, support.class",                                foreground: syn.class },
      { name: "Type",              scope: "support.type",                                                            foreground: syn.type },
      { name: "CSS property",      scope: "support.type.property-name",                                              foreground: ui.fg.base },
      { name: "CSS class",         scope: "entity.other.attribute-name.class",                                       foreground: syn.class },
      { name: "Invalid",           scope: "invalid, invalid.illegal",                                                foreground: syn.invalid },
      { name: "Regexp",            scope: "string.regexp",                                                           foreground: syn.regexp },
      { name: "Escape",            scope: "constant.character.escape",                                               foreground: syn.escape },
      { name: "Parameter",         scope: "variable.parameter",                                                      foreground: syn.parameter },
      { name: "Language var",      scope: "variable.language",                                                       foreground: syn.invalid, font_style: "italic" },
      { name: "Decorator",         scope: "tag.decorator.js entity.name.tag.js, tag.decorator.js punctuation.definition.tag.js", foreground: syn.blue, font_style: "italic" },
      { name: "Markup heading",    scope: "markup.heading",                                                          foreground: syn.keyword },
      { name: "Markup bold",       scope: "markup.bold",                                                             foreground: "#f49eff", font_style: "bold" },
      { name: "Markup italic",     scope: "markup.italic",                                                           foreground: syn.salmon, font_style: "italic" },
      { name: "Markup underline",  scope: "markup.underline",                                                        foreground: "#F78C6C", font_style: "underline" },
      { name: "Markup inserted",   scope: "markup.inserted",                                                         foreground: "#C3E88D" },
      { name: "Markup deleted",    scope: "markup.deleted",                                                          foreground: syn.invalid },
      { name: "Markup changed",    scope: "markup.changed",                                                          foreground: syn.purple },
      { name: "JSON key L0",       scope: "source.json meta.structure.dictionary.json support.type.property-name.json", foreground: syn.jsonL0 },
      { name: "JSON key L1",       scope: "source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json", foreground: syn.jsonL1 },
      { name: "JSON key L2",       scope: "source.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json meta.structure.dictionary.value.json meta.structure.dictionary.json support.type.property-name.json", foreground: syn.jsonL2 },
    ]
  };
  write('packages/sublime/JellyFish.sublime-color-scheme', scheme);
};

// ── Windows Terminal ───────────────────────────────────────────────────────
builders['windows-terminal'] = () => {
  const scheme = {
    name: "JellyFish",
    background:      term.background,
    foreground:      term.foreground,
    cursorColor:     term.cursor,
    selectionBackground: "#8bb4be",
    black:           term.ansi.black,
    red:             term.ansi.red,
    green:           term.ansi.green,
    yellow:          term.ansi.yellow,
    blue:            term.ansi.blue,
    purple:          term.ansi.magenta,
    cyan:            term.ansi.cyan,
    white:           term.ansi.white,
    brightBlack:     term.ansi.brightBlack,
    brightRed:       term.ansi.brightRed,
    brightGreen:     term.ansi.brightGreen,
    brightYellow:    term.ansi.brightYellow,
    brightBlue:      term.ansi.brightBlue,
    brightPurple:    term.ansi.brightMagenta,
    brightCyan:      term.ansi.brightCyan,
    brightWhite:     term.ansi.brightWhite,
  };
  write('packages/terminal/windows-terminal.json', scheme);
};

// ── iTerm2 ────────────────────────────────────────────────────────────────
builders.iterm2 = () => {
  function plistColor(hex) {
    const r = parseInt(hex.slice(1, 3), 16) / 255;
    const g = parseInt(hex.slice(3, 5), 16) / 255;
    const b = parseInt(hex.slice(5, 7), 16) / 255;
    return `\t\t<dict>\n\t\t\t<key>Red Component</key><real>${r.toFixed(6)}</real>\n\t\t\t<key>Green Component</key><real>${g.toFixed(6)}</real>\n\t\t\t<key>Blue Component</key><real>${b.toFixed(6)}</real>\n\t\t\t<key>Alpha Component</key><real>1</real>\n\t\t\t<key>Color Space</key><string>sRGB</string>\n\t\t</dict>`;
  }

  const colors = {
    'Ansi 0 Color':  term.ansi.black,
    'Ansi 1 Color':  term.ansi.red,
    'Ansi 2 Color':  term.ansi.green,
    'Ansi 3 Color':  term.ansi.yellow,
    'Ansi 4 Color':  term.ansi.blue,
    'Ansi 5 Color':  term.ansi.magenta,
    'Ansi 6 Color':  term.ansi.cyan,
    'Ansi 7 Color':  term.ansi.white,
    'Ansi 8 Color':  term.ansi.brightBlack,
    'Ansi 9 Color':  term.ansi.brightRed,
    'Ansi 10 Color': term.ansi.brightGreen,
    'Ansi 11 Color': term.ansi.brightYellow,
    'Ansi 12 Color': term.ansi.brightBlue,
    'Ansi 13 Color': term.ansi.brightMagenta,
    'Ansi 14 Color': term.ansi.brightCyan,
    'Ansi 15 Color': term.ansi.brightWhite,
    'Background Color':    term.background,
    'Foreground Color':    term.foreground,
    'Cursor Color':        term.cursor,
    'Cursor Text Color':   term.background,
    'Selection Color':     '#8bb4be',
    'Bold Color':          term.ansi.brightWhite,
    'Link Color':          ui.accent.cyanLink,
  };

  const entries = Object.entries(colors)
    .map(([k, v]) => `\t<key>${k}</key>\n${plistColor(v)}`)
    .join('\n');

  const plist = `<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
${entries}
</dict>
</plist>`;
  write('packages/terminal/JellyFish.itermcolors', plist);
};

// ── Alacritty ─────────────────────────────────────────────────────────────
builders.alacritty = () => {
  const toml = `# JellyFish Theme for Alacritty
# Author: ${p.author}
# Repository: ${p.repository}

[colors.primary]
background = "${term.background}"
foreground = "${term.foreground}"

[colors.cursor]
text   = "${term.background}"
cursor = "${term.cursor}"

[colors.normal]
black   = "${term.ansi.black}"
red     = "${term.ansi.red}"
green   = "${term.ansi.green}"
yellow  = "${term.ansi.yellow}"
blue    = "${term.ansi.blue}"
magenta = "${term.ansi.magenta}"
cyan    = "${term.ansi.cyan}"
white   = "${term.ansi.white}"

[colors.bright]
black   = "${term.ansi.brightBlack}"
red     = "${term.ansi.brightRed}"
green   = "${term.ansi.brightGreen}"
yellow  = "${term.ansi.brightYellow}"
blue    = "${term.ansi.brightBlue}"
magenta = "${term.ansi.brightMagenta}"
cyan    = "${term.ansi.brightCyan}"
white   = "${term.ansi.brightWhite}"
`;
  write('packages/terminal/alacritty.toml', toml);
};

// ── Kitty ─────────────────────────────────────────────────────────────────
builders.kitty = () => {
  const conf = `# JellyFish Theme for Kitty
# Author: ${p.author}
# Repository: ${p.repository}

background              ${term.background}
foreground              ${term.foreground}
cursor                  ${term.cursor}
cursor_text_color       ${term.background}
selection_background    #8bb4be
selection_foreground    ${term.background}
url_color               ${ui.accent.cyanLink}

# black
color0  ${term.ansi.black}
color8  ${term.ansi.brightBlack}
# red
color1  ${term.ansi.red}
color9  ${term.ansi.brightRed}
# green
color2  ${term.ansi.green}
color10 ${term.ansi.brightGreen}
# yellow
color3  ${term.ansi.yellow}
color11 ${term.ansi.brightYellow}
# blue
color4  ${term.ansi.blue}
color12 ${term.ansi.brightBlue}
# magenta
color5  ${term.ansi.magenta}
color13 ${term.ansi.brightMagenta}
# cyan
color6  ${term.ansi.cyan}
color14 ${term.ansi.brightCyan}
# white
color7  ${term.ansi.white}
color15 ${term.ansi.brightWhite}
`;
  write('packages/terminal/kitty.conf', conf);
};

// ── WezTerm ───────────────────────────────────────────────────────────────
builders.wezterm = () => {
  const lua = `-- JellyFish Theme for WezTerm
-- Author: ${p.author}
-- Repository: ${p.repository}

local M = {}

M.colors = {
  foreground    = "${term.foreground}",
  background    = "${term.background}",
  cursor_bg     = "${term.cursor}",
  cursor_border = "${term.cursor}",
  cursor_fg     = "${term.background}",
  selection_bg  = "#8bb4be",
  selection_fg  = "${term.background}",

  ansi = {
    "${term.ansi.black}",
    "${term.ansi.red}",
    "${term.ansi.green}",
    "${term.ansi.yellow}",
    "${term.ansi.blue}",
    "${term.ansi.magenta}",
    "${term.ansi.cyan}",
    "${term.ansi.white}",
  },
  brights = {
    "${term.ansi.brightBlack}",
    "${term.ansi.brightRed}",
    "${term.ansi.brightGreen}",
    "${term.ansi.brightYellow}",
    "${term.ansi.brightBlue}",
    "${term.ansi.brightMagenta}",
    "${term.ansi.brightCyan}",
    "${term.ansi.brightWhite}",
  },
}

M.window_frame = {
  active_titlebar_bg   = "${ui.bg.dark}",
  inactive_titlebar_bg = "${ui.bg.deeper ?? ui.bg.deep}",
}

return M
`;
  write('packages/terminal/wezterm.lua', lua);
};

// ── Ghostty ───────────────────────────────────────────────────────────────
builders.ghostty = () => {
  const conf = `# JellyFish Theme for Ghostty
# Author: ${p.author}
# Repository: ${p.repository}

palette = 0=${term.ansi.black}
palette = 1=${term.ansi.red}
palette = 2=${term.ansi.green}
palette = 3=${term.ansi.yellow}
palette = 4=${term.ansi.blue}
palette = 5=${term.ansi.magenta}
palette = 6=${term.ansi.cyan}
palette = 7=${term.ansi.white}
palette = 8=${term.ansi.brightBlack}
palette = 9=${term.ansi.brightRed}
palette = 10=${term.ansi.brightGreen}
palette = 11=${term.ansi.brightYellow}
palette = 12=${term.ansi.brightBlue}
palette = 13=${term.ansi.brightMagenta}
palette = 14=${term.ansi.brightCyan}
palette = 15=${term.ansi.brightWhite}

background = ${term.background}
foreground = ${term.foreground}
cursor-color = ${term.cursor}
cursor-text = ${term.background}
selection-background = #8bb4be
selection-foreground = ${term.background}
`;
  write('packages/terminal/ghostty', conf);
};

// ── Tmux ──────────────────────────────────────────────────────────────────
builders.tmux = () => {
  const conf = `# JellyFish Theme for Tmux
# Author: ${p.author}
# Repository: ${p.repository}

set -g status-style "bg=${ui.bg.darker},fg=${ui.fg.muted}"
set -g status-left "#[bg=${ui.accent.pink},fg=${ui.bg.deep},bold] 🪼 JellyFish #[bg=${ui.bg.darker},fg=${ui.accent.pink}]▶"
set -g status-right "#[fg=${ui.accent.cyan}]◀#[bg=${ui.accent.cyan},fg=${ui.bg.deep},bold] %Y-%m-%d ◁ %H:%M "

setw -g window-status-current-style "bg=${ui.accent.cyan},fg=${ui.bg.deep},bold"
setw -g window-status-current-format " #I:#W#F "
setw -g window-status-style "bg=${ui.bg.darker},fg=${ui.fg.muted}"
setw -g window-status-format " #I:#W#F "

set -g pane-border-style "fg=${ui.bg.darker}"
set -g pane-active-border-style "fg=${ui.accent.cyan}"

set -g message-style "bg=${ui.accent.pink},fg=${ui.bg.deep},bold"
`;
  write('packages/terminal/tmux.conf', conf);
};

// ── Helix ─────────────────────────────────────────────────────────────────
builders.helix = () => {
  const toml = `# JellyFish Theme for Helix
# Author: ${p.author}
# Repository: ${p.repository}

"ui.background"           = { bg = "${ui.bg.deep}" }
"ui.text"                 = { fg = "${ui.fg.base}" }
"ui.text.focus"           = { fg = "${ui.accent.yellow}", modifiers = ["bold"] }
"ui.linenr"               = { fg = "${ui.line.number.replace('7c','').padEnd(7,'0')}" }
"ui.linenr.selected"      = { fg = "${ui.fg.base}", modifiers = ["bold"] }
"ui.statusline"           = { fg = "${ui.fg.subtle}", bg = "${ui.bg.darker}" }
"ui.statusline.active"    = { fg = "${ui.fg.base}", bg = "${ui.bg.dark}" }
"ui.statusline.inactive"  = { fg = "${ui.fg.muted}", bg = "${ui.bg.dark}" }
"ui.cursor"               = { bg = "${ui.cursor}", fg = "${ui.bg.deep}" }
"ui.cursor.match"         = { bg = "${ui.selection.highlight}" }
"ui.selection"            = { bg = "${ui.selection.background}" }
"ui.menu"                 = { fg = "${ui.fg.base}", bg = "${ui.bg.widget}" }
"ui.menu.selected"        = { fg = "${ui.accent.yellow}", bg = "${ui.bg.dark}", modifiers = ["bold"] }
"ui.popup"                = { bg = "${ui.bg.widget}" }
"ui.window"               = { fg = "${ui.accent.pink}" }
"ui.help"                 = { fg = "${ui.fg.base}", bg = "${ui.bg.widget}" }

"diagnostic.error"        = { underline = { color = "${syn.invalid}", style = "curl" } }
"diagnostic.warning"      = { underline = { color = "${ui.accent.orange}", style = "curl" } }

"comment"                 = { fg = "${syn.comment}", modifiers = ["italic"] }
"variable"                = { fg = "${syn.variable}" }
"variable.builtin"        = { fg = "${syn.invalid}", modifiers = ["italic"] }
"variable.parameter"      = { fg = "${syn.parameter}" }
"constant"                = { fg = "${syn.constant}" }
"constant.numeric"        = { fg = "${syn.number}" }
"constant.builtin"        = { fg = "${syn.constant}" }
"string"                  = { fg = "${syn.string}" }
"string.special"          = { fg = "${syn.special}" }
"string.regexp"           = { fg = "${syn.regexp}" }
"escape"                  = { fg = "${syn.escape}" }
"attribute"               = { fg = "${syn.attribute}" }
"type"                    = { fg = "${syn.class}" }
"type.builtin"            = { fg = "${syn.type}" }
"constructor"             = { fg = "${syn.class}" }
"function"                = { fg = "${syn.function}" }
"function.builtin"        = { fg = "${syn.function}" }
"function.method"         = { fg = "${syn.method}" }
"function.macro"          = { fg = "${syn.special}" }
"keyword"                 = { fg = "${syn.keyword}" }
"keyword.control"         = { fg = "${syn.keyword}" }
"keyword.operator"        = { fg = "${syn.operator}" }
"operator"                = { fg = "${syn.operator}" }
"punctuation"             = { fg = "${syn.operator}" }
"punctuation.delimiter"   = { fg = "${syn.operator}" }
"punctuation.bracket"     = { fg = "${syn.operator}" }
"tag"                     = { fg = "${syn.tag}" }
"namespace"               = { fg = "${syn.class}" }
"label"                   = { fg = "${syn.pink}" }
"invalid"                 = { fg = "${syn.invalid}" }

"markup.heading"          = { fg = "${syn.keyword}", modifiers = ["bold"] }
"markup.bold"             = { modifiers = ["bold"] }
"markup.italic"           = { modifiers = ["italic"] }
"markup.link.url"         = { fg = "${ui.accent.cyanLink}", modifiers = ["underlined"] }
"markup.link.text"        = { fg = "${syn.pink}" }
"markup.raw"              = { fg = "${syn.string}" }
"markup.list"             = { fg = "${syn.variable}" }

"diff.plus"               = { fg = "${p.git.added}" }
"diff.minus"              = { fg = "${p.git.deleted}" }
"diff.delta"              = { fg = "${p.git.modified}" }
`;
  write('packages/helix/jellyfish.toml', toml);
};

// ── Starship prompt ───────────────────────────────────────────────────────
builders.starship = () => {
  const toml = `# JellyFish Starship Prompt
# Author: ${p.author}
# Add to your starship.toml or source with:
#   starship preset jellyfish -o ~/.config/starship.toml

[character]
success_symbol = "[❯](bold #${ui.accent.cyan.slice(1)})"
error_symbol   = "[❯](bold #${ui.accent.red.slice(1)})"
vimcmd_symbol  = "[❮](bold #${ui.accent.yellow.slice(1)})"

[directory]
style = "bold #${ui.accent.pink.slice(1)}"
truncation_length = 3
truncate_to_repo = true

[git_branch]
symbol = " "
style  = "bold #${ui.accent.yellow.slice(1)}"

[git_status]
style    = "#${ui.accent.cyan.slice(1)}"
ahead    = "⇡\${count}"
behind   = "⇣\${count}"
diverged = "⇕⇡\${ahead_count}⇣\${behind_count}"
modified = "!\${count}"
untracked = "?\${count}"
staged    = "+\${count}"

[nodejs]
symbol = " "
style  = "bold #${ui.accent.green.slice(1)}"

[python]
symbol = " "
style  = "bold #${ui.accent.yellow.slice(1)}"

[rust]
symbol = " "
style  = "bold #${ui.accent.orange.slice(1)}"

[cmd_duration]
style = "#${ui.fg.muted.slice(1)}"
min_time = 2000

[time]
disabled = false
style    = "#${ui.fg.muted.slice(1)}"
format   = "\\[[$time]($style)\\] "
`;
  write('packages/starship/jellyfish.toml', toml);
};

// ── Neovim ─────────────────────────────────────────────────────────────────
builders.neovim = () => {
  const lua = `-- JellyFish colorscheme for Neovim (Lua)
-- Author: ${p.author}
-- Repository: ${p.repository}
-- Installation (lazy.nvim):
--   { "pawelborkar/jellyfish.nvim", config = function() vim.cmd("colorscheme jellyfish") end }

local M = {}

M.palette = {
  bg_deep    = "${ui.bg.deep}",
  bg_darker  = "${ui.bg.darker}",
  bg_dark    = "${ui.bg.dark}",
  bg_widget  = "${ui.bg.widget}",
  fg         = "${ui.fg.base}",
  fg_muted   = "${ui.fg.muted}",

  cyan       = "${ui.accent.cyan}",
  cyan_alt   = "${ui.accent.cyanAlt}",
  cyan_link  = "${ui.accent.cyanLink}",
  pink       = "${ui.accent.pink}",
  pink_alt   = "${ui.accent.pinkAlt}",
  yellow     = "${ui.accent.yellow}",
  yellow_alt = "${ui.accent.yellowAlt}",
  orange     = "${ui.accent.orange}",
  green      = "${ui.accent.green}",
  red        = "${ui.accent.red}",
  purple     = "${ui.accent.purple}",

  comment    = "${syn.comment}",
  string     = "${syn.string}",
  number     = "${syn.number}",
  keyword    = "${syn.keyword}",
  func       = "${syn.function}",
  class      = "${syn.class}",
  type       = "${syn.type}",
  variable   = "${syn.variable}",
  attribute  = "${syn.attribute}",
  invalid    = "${syn.invalid}",
  regexp     = "${syn.regexp}",
  salmon     = "${syn.salmon}",
  blue       = "${syn.blue}",
  special    = "${syn.special}",
  highlight  = "${syn.highlight}",
  call       = "${syn.call}",
}

function M.setup()
  local c = M.palette
  vim.cmd("highlight clear")
  if vim.fn.exists("syntax_on") then vim.cmd("syntax reset") end
  vim.g.colors_name = "jellyfish"
  vim.o.background  = "dark"

  local hl = vim.api.nvim_set_hl

  -- Editor
  hl(0, "Normal",          { fg = c.fg,        bg = c.bg_deep })
  hl(0, "NormalFloat",     { fg = c.fg,        bg = c.bg_widget })
  hl(0, "Cursor",          { fg = c.bg_deep,   bg = c.cyan_alt })
  hl(0, "CursorLine",      { bg = "#160021" })
  hl(0, "CursorLineNr",    { fg = c.fg })
  hl(0, "LineNr",          { fg = "#868686" })
  hl(0, "SignColumn",      { bg = c.bg_deep })
  hl(0, "ColorColumn",     { bg = c.bg_dark })
  hl(0, "Visual",          { bg = "#ff00885d" })
  hl(0, "Search",          { fg = c.bg_deep,   bg = c.yellow })
  hl(0, "IncSearch",       { fg = c.bg_deep,   bg = c.cyan })
  hl(0, "StatusLine",      { fg = c.fg_muted,  bg = c.bg_dark })
  hl(0, "StatusLineNC",    { fg = c.fg_muted,  bg = c.bg_darker })
  hl(0, "VertSplit",       { fg = c.pink })
  hl(0, "WinSeparator",    { fg = c.pink })
  hl(0, "Pmenu",           { fg = c.fg,        bg = c.bg_widget })
  hl(0, "PmenuSel",        { fg = c.yellow,    bg = c.bg_dark,  bold = true })
  hl(0, "PmenuSbar",       { bg = c.bg_dark })
  hl(0, "PmenuThumb",      { bg = c.cyan })
  hl(0, "TabLine",         { fg = c.fg_muted,  bg = "#001621" })
  hl(0, "TabLineSel",      { fg = c.fg,        bg = "#160021", bold = true })
  hl(0, "TabLineFill",     { bg = c.bg_deep })
  hl(0, "Folded",          { fg = c.comment,   bg = c.bg_dark })
  hl(0, "FoldColumn",      { fg = c.comment,   bg = c.bg_deep })
  hl(0, "MatchParen",      { fg = c.cyan,      bold = true, underline = true })
  hl(0, "NonText",         { fg = c.bg_widget })
  hl(0, "SpecialKey",      { fg = c.bg_widget })
  hl(0, "Directory",       { fg = c.cyan })
  hl(0, "Title",           { fg = c.pink,      bold = true })
  hl(0, "ErrorMsg",        { fg = c.invalid })
  hl(0, "WarningMsg",      { fg = c.orange })

  -- Syntax
  hl(0, "Comment",         { fg = c.comment,   italic = true })
  hl(0, "String",          { fg = c.string })
  hl(0, "Number",          { fg = c.number })
  hl(0, "Float",           { fg = c.number })
  hl(0, "Boolean",         { fg = c.number })
  hl(0, "Constant",        { fg = c.number })
  hl(0, "Identifier",      { fg = c.variable })
  hl(0, "Function",        { fg = c.func })
  hl(0, "Keyword",         { fg = c.keyword })
  hl(0, "Conditional",     { fg = c.keyword })
  hl(0, "Repeat",          { fg = c.keyword })
  hl(0, "Exception",       { fg = c.keyword })
  hl(0, "Operator",        { fg = c.fg })
  hl(0, "Statement",       { fg = c.keyword })
  hl(0, "Type",            { fg = c.class })
  hl(0, "StorageClass",    { fg = c.keyword })
  hl(0, "Structure",       { fg = c.class })
  hl(0, "Typedef",         { fg = c.class })
  hl(0, "PreProc",         { fg = c.special })
  hl(0, "Include",         { fg = c.keyword })
  hl(0, "Define",          { fg = c.keyword })
  hl(0, "Macro",           { fg = c.special })
  hl(0, "Special",         { fg = c.special })
  hl(0, "SpecialChar",     { fg = c.regexp })
  hl(0, "Tag",             { fg = c.pink })
  hl(0, "Delimiter",       { fg = c.fg })
  hl(0, "Error",           { fg = c.invalid })
  hl(0, "Todo",            { fg = c.yellow,    bold = true })
  hl(0, "Underlined",      { fg = c.cyan_link, underline = true })

  -- Treesitter (nvim 0.8+ @-prefixed groups)
  hl(0, "@comment",               { link = "Comment" })
  hl(0, "@string",                { link = "String" })
  hl(0, "@string.escape",         { fg = c.regexp })
  hl(0, "@string.special",        { fg = c.special })
  hl(0, "@string.regex",          { fg = c.regexp })
  hl(0, "@number",                { link = "Number" })
  hl(0, "@float",                 { link = "Number" })
  hl(0, "@boolean",               { link = "Boolean" })
  hl(0, "@constant",              { link = "Constant" })
  hl(0, "@constant.builtin",      { fg = c.number })
  hl(0, "@variable",              { fg = c.variable })
  hl(0, "@variable.builtin",      { fg = c.invalid, italic = true })
  hl(0, "@variable.parameter",    { fg = c.number })
  hl(0, "@function",              { fg = c.func })
  hl(0, "@function.call",         { fg = c.call })
  hl(0, "@function.builtin",      { fg = c.func })
  hl(0, "@function.method",       { fg = c.func })
  hl(0, "@function.method.call",  { fg = c.call })
  hl(0, "@constructor",           { fg = c.blue })
  hl(0, "@keyword",               { fg = c.keyword })
  hl(0, "@keyword.return",        { fg = c.keyword })
  hl(0, "@keyword.function",      { fg = c.keyword })
  hl(0, "@keyword.operator",      { fg = c.fg })
  hl(0, "@operator",              { fg = c.fg })
  hl(0, "@punctuation",           { fg = c.fg })
  hl(0, "@punctuation.delimiter", { fg = c.fg })
  hl(0, "@punctuation.bracket",   { fg = c.fg })
  hl(0, "@type",                  { fg = c.class })
  hl(0, "@type.builtin",          { fg = c.type })
  hl(0, "@type.qualifier",        { fg = c.keyword })
  hl(0, "@property",              { fg = c.attribute })
  hl(0, "@attribute",             { fg = c.attribute })
  hl(0, "@tag",                   { fg = c.pink })
  hl(0, "@tag.attribute",         { fg = c.attribute, italic = true })
  hl(0, "@tag.delimiter",         { fg = c.fg })
  hl(0, "@namespace",             { fg = c.class })
  hl(0, "@label",                 { fg = c.pink })
  hl(0, "@text",                  { fg = c.variable })
  hl(0, "@text.title",            { fg = c.keyword, bold = true })
  hl(0, "@text.uri",              { fg = c.cyan_link, underline = true })
  hl(0, "@text.strong",           { fg = "#f49eff", bold = true })
  hl(0, "@text.emphasis",         { fg = c.salmon, italic = true })
  hl(0, "@text.strike",           { strikethrough = true })

  -- Diagnostics
  hl(0, "DiagnosticError",       { fg = c.invalid })
  hl(0, "DiagnosticWarn",        { fg = c.orange })
  hl(0, "DiagnosticInfo",        { fg = c.cyan })
  hl(0, "DiagnosticHint",        { fg = c.comment })
  hl(0, "DiagnosticUnderlineError", { sp = c.invalid, undercurl = true })
  hl(0, "DiagnosticUnderlineWarn",  { sp = c.orange,  undercurl = true })

  -- Git (vim-gitgutter / gitsigns)
  hl(0, "GitSignsAdd",           { fg = c.green })
  hl(0, "GitSignsChange",        { fg = c.yellow })
  hl(0, "GitSignsDelete",        { fg = c.red })
  hl(0, "DiffAdd",               { fg = c.green })
  hl(0, "DiffChange",            { fg = c.yellow })
  hl(0, "DiffDelete",            { fg = c.red })
  hl(0, "DiffText",              { fg = c.yellow, bold = true })

  -- Telescope
  hl(0, "TelescopeBorder",       { fg = c.pink })
  hl(0, "TelescopePromptBorder", { fg = c.cyan })
  hl(0, "TelescopeResultsBorder",{ fg = c.pink })
  hl(0, "TelescopePreviewBorder",{ fg = c.yellow })
  hl(0, "TelescopeSelection",    { fg = c.yellow, bg = c.bg_dark })
  hl(0, "TelescopeMatching",     { fg = c.cyan, bold = true })

  -- NvimTree / Neo-tree
  hl(0, "NvimTreeNormal",        { fg = c.fg_muted, bg = c.bg_darker })
  hl(0, "NvimTreeFolderName",    { fg = c.cyan })
  hl(0, "NvimTreeOpenedFolderName", { fg = c.cyan, bold = true })
  hl(0, "NvimTreeRootFolder",    { fg = c.pink, bold = true })
  hl(0, "NvimTreeGitNew",        { fg = c.green })
  hl(0, "NvimTreeGitDirty",      { fg = c.yellow })
  hl(0, "NvimTreeGitDeleted",    { fg = c.red })

  -- Which-key
  hl(0, "WhichKey",              { fg = c.cyan })
  hl(0, "WhichKeyGroup",         { fg = c.pink })
  hl(0, "WhichKeyDesc",          { fg = c.yellow })
  hl(0, "WhichKeyBorder",        { fg = c.pink })

  -- Indent-blankline
  hl(0, "IndentBlanklineChar",         { fg = "#1a1a3a" })
  hl(0, "IndentBlanklineContextChar",  { fg = c.pink })
end

return M
`;
  write('packages/neovim/lua/jellyfish/init.lua', lua);

  // Also write a colors/jellyfish.lua entry point
  const entry = `-- JellyFish for Neovim — entry point
require("jellyfish").setup()
`;
  write('packages/neovim/colors/jellyfish.lua', entry);
};

// ─── CLI entry point ────────────────────────────────────────────────────────

const args = process.argv.slice(2);

if (args.includes('--list')) {
  console.log('Available builders:\n  ' + Object.keys(builders).join('\n  '));
  process.exit(0);
}

const targets = args.length ? args : Object.keys(builders);
console.log(`\n🪼  JellyFish Theme Builder\n`);

for (const name of targets) {
  if (!builders[name]) {
    console.error(`  ❌  Unknown builder: "${name}". Run with --list to see available builders.`);
    continue;
  }
  try {
    builders[name]();
  } catch (e) {
    console.error(`  ❌  Builder "${name}" failed:`, e.message);
  }
}

console.log(`\n✨  Done!\n`);
