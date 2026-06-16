" JellyFish colorscheme for Vim
" Author: Pawel Borkar
" Repository: https://github.com/pawelborkar/vscode-jellyfish
" Installation: copy to ~/.vim/colors/jellyfish.vim
" Then add to .vimrc: colorscheme jellyfish

set background=dark
hi clear
if exists("syntax_on")
  syntax reset
endif
let g:colors_name = "jellyfish"

" ── Helper: hi <group> <guifg> <guibg> [<attr>]
" ─────────────────────────────────────────────────
" Editor
hi Normal          guifg=#ffffff        guibg=#00002c
hi LineNr          guifg=#868686
hi CursorLine      guibg=#160021  cterm=none
hi CursorLineNr    guifg=#ffffff         guibg=#160021
hi Visual          guibg=#ff008857
hi Search          guifg=#00002c         guibg=#ffd900
hi IncSearch       guifg=#00002c         guibg=#00ffff
hi StatusLine      guifg=#9b9b9b        guibg=#0f0021
hi StatusLineNC    guifg=#9b9b9b        guibg=#0a0025
hi VertSplit       guifg=#ff0080
hi Pmenu           guifg=#ffffff         guibg=#28002b
hi PmenuSel        guifg=#ffd900   guibg=#0f0021     gui=bold
hi PmenuSbar       guibg=#0f0021
hi PmenuThumb      guibg=#00ffff
hi TabLine         guifg=#9b9b9b        guibg=#001621
hi TabLineSel      guifg=#ffffff         guibg=#160021                gui=bold
hi TabLineFill     guibg=#00002c
hi Folded          guifg=#838383           guibg=#0f0021
hi FoldColumn      guifg=#838383           guibg=#00002c
hi MatchParen      guifg=#00ffff                                  gui=bold,underline
hi Directory       guifg=#00ffff
hi Title           guifg=#ff0080                                  gui=bold
hi ErrorMsg        guifg=#FF5370
hi WarningMsg      guifg=#ff7e34

" ── Syntax
hi Comment         guifg=#838383   gui=italic
hi String          guifg=#eeff00
hi Number          guifg=#ff7e34
hi Float           guifg=#ff7e34
hi Boolean         guifg=#ff7e34
hi Constant        guifg=#ff7e34
hi Identifier      guifg=#EEFFFF
hi Function        guifg=#00ffff
hi Keyword         guifg=#ff0062
hi Conditional     guifg=#ff0062
hi Repeat          guifg=#ff0062
hi Exception       guifg=#ff0062
hi Statement       guifg=#ff0062
hi Operator        guifg=#ffffff
hi Type            guifg=#FFCB6B
hi StorageClass    guifg=#ff0062
hi Structure       guifg=#FFCB6B
hi Typedef         guifg=#FFCB6B
hi PreProc         guifg=#fa71ff
hi Include         guifg=#ff0062
hi Define          guifg=#ff0062
hi Macro           guifg=#fa71ff
hi Special         guifg=#fa71ff
hi SpecialChar     guifg=#89DDFF
hi Tag             guifg=#ff0077
hi Delimiter       guifg=#ffffff
hi Error           guifg=#FF5370
hi Todo            guifg=#ffd900    gui=bold
hi Underlined      guifg=#00d9ff  gui=underline

" ── Diff
hi DiffAdd         guifg=#00ff22
hi DiffChange      guifg=#fbff02
hi DiffDelete      guifg=#ff0000
hi DiffText        guifg=#fbff02           gui=bold
