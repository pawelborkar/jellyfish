import palette from '../../../core/palette.json';

const ui = palette.ui;
const syn = palette.syntax;

export const jellyfishShikiTheme = {
  name: 'jellyfish',
  type: 'dark',
  colors: {
    'editor.background': ui.bg.deep,
    'editor.foreground': ui.fg.base,
    'editor.lineHighlightBackground': ui.bg.widget + '40',
    'editor.selectionBackground': ui.selection.background,
  },
  tokenColors: [
    {
      scope: ['comment', 'punctuation.definition.comment'],
      settings: {
        foreground: syn.comment,
        fontStyle: 'italic',
      },
    },
    {
      scope: ['variable'],
      settings: {
        foreground: syn.variable,
      },
    },
    {
      scope: ['string'],
      settings: {
        foreground: syn.string,
      },
    },
    {
      scope: ['constant.numeric'],
      settings: {
        foreground: syn.number,
      },
    },
    {
      scope: ['constant.language', 'support.constant', 'constant.character', 'constant.escape'],
      settings: {
        foreground: syn.constant,
      },
    },
    {
      scope: ['keyword', 'storage.type', 'storage.modifier'],
      settings: {
        foreground: syn.keyword,
      },
    },
    {
      scope: ['entity.name.function', 'variable.function', 'support.function', 'meta.function-call'],
      settings: {
        foreground: syn.function,
      },
    },
    {
      scope: ['entity.name.type', 'entity.name.class', 'support.class'],
      settings: {
        foreground: syn.class,
      },
    },
    {
      scope: ['support.type'],
      settings: {
        foreground: syn.type,
      },
    },
    {
      scope: ['keyword.operator', 'punctuation'],
      settings: {
        foreground: syn.operator,
      },
    },
    {
      scope: ['entity.name.tag'],
      settings: {
        foreground: syn.tag,
      },
    },
    {
      scope: ['entity.other.attribute-name'],
      settings: {
        foreground: syn.attribute,
      },
    },
    {
      scope: ['variable.parameter'],
      settings: {
        foreground: syn.parameter,
      },
    },
  ],
};
