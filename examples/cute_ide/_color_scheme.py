"""ColorScheme holds the color schemes of the code in Cute IDE: those it
comes with and those the user saves."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Scheme = Dict[str, str]
  Look = Tuple[Tuple[int, int, int], bool, bool]

  from ._scheme_pack import SchemePack


class ColorScheme:
  """
  A color scheme gives each color of 'CodeStyle' by its name, as
  'keyword', a value as '#e26c9a', with ' bold' or ' italic' or both
  after it for a kind of code drawn so. The backgrounds of the kinds of
  lines, 'REGIONS', as the line of a class or a docstring, may be 'none'
  instead, for the ground of the editor; see 'LineRegions'. Cute IDE
  comes with the schemes of 'PRESETS'; the user's own, saved under names
  of their own, are kept in the settings, 'colorSchemes', and the one in
  use is named by 'colorScheme'. 'ENTRIES' gives each color a group and
  a title, for the page Color Scheme of the settings.

  What the settings keep of a scheme is what differs from the preset it
  was made from, named under 'BASE', 'Cute Dark' when none is: so a
  color a later Cute IDE adds comes from the preset. A preset changed
  by the user is kept so too, under its own name, without 'BASE'.

  Schemes in folders, as an artist makes them, 'SchemePack', are set
  by 'setPacks', and are chosen and built on as the presets are: they
  carry, besides their colors, pictures behind the kinds of lines. A
  scheme the user saves from one keeps its pictures, by 'BASE'; see
  'getPack'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readLook(name: str, value: str) -> Look:
    """
    Gives the red, green and blue of a value of a scheme, and whether it
    is bold and italic; None for 'none', which a background of a kind of
    line may be.

    Raises
    ------

    ValueError
      The value is not a color as '#e26c9a', with ' bold' or ' italic',
      nor 'none' for a background of a kind of line.
    """
    if value.strip() == 'none' and name in ColorScheme.REGIONS:
      return None, False, False
    found = re.fullmatch(r'#([0-9a-fA-F]{6})((?: (?:bold|italic))*)',
                         value.strip())
    if found is None:
      raise ValueError("The color '%s' is '#rrggbb', with ' bold' or "
                       "' italic' after it, not %r." % (name, value))
    digits, words = found.group(1), found.group(2).split()
    rgb = tuple(int(digits[index:index + 2], 16) for index in (0, 2, 4))
    return rgb, 'bold' in words, 'italic' in words

  @staticmethod
  def writeLook(rgb: Optional[Tuple[int, int, int]], bold: bool = False,
                italic: bool = False) -> str:
    """Gives the value of a scheme of a color, bold and italic; 'none'
    for no color."""
    if rgb is None:
      return 'none'
    value = '#%02x%02x%02x' % tuple(rgb)
    if bold:
      value += ' bold'
    if italic:
      value += ' italic'
    return value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  BASE = 'base'
  DEFAULT = 'Cute Dark'
  #  The kinds of code and of output that may be bold or italic.
  STYLED = ('keyword', 'constant', 'builtin', 'self', 'string', 'comment',
            'number', 'decorator', 'definition', 'magic', 'text', 'output',
            'system', 'echo', 'link')
  #  The kinds of lines with a background of their own; see 'LineRegions'.
  REGIONS = ('class background', 'def background', 'decorator background',
             'docstring background', 'comment background',
             'import background', 'code background')
  ENTRIES = (
      ('keyword', 'Code', 'Keyword, as def and return'),
      ('constant', 'Code', 'True, False and None'),
      ('builtin', 'Code', 'Built-in name, as print and len'),
      ('self', 'Code', 'self and cls'),
      ('string', 'Code', 'String'),
      ('comment', 'Code', 'Comment'),
      ('number', 'Code', 'Number'),
      ('decorator', 'Code', 'Decorator'),
      ('definition', 'Code', 'Name of a def or class where it is made'),
      ('magic', 'Code', 'Dunder name, as __init__'),
      ('text', 'Code', 'Any other code'),
      ('background', 'Editor', 'Background'),
      ('selection', 'Editor', 'Selection'),
      ('selected text', 'Editor', 'Text selected'),
      ('current line', 'Editor', 'Line of the cursor'),
      ('gutter', 'Editor', 'Gutter, left of the text'),
      ('number area', 'Editor', 'Line numbers'),
      ('current number', 'Editor', 'Number of the line of the cursor'),
      ('margin', 'Editor', 'Right margin'),
      ('guide', 'Editor', 'Guides of indentation'),
      ('occurrence', 'Editor', 'Other places of the name at the cursor'),
      ('match', 'Editor', 'Text found'),
      ('current match', 'Editor', 'Text found and chosen'),
      ('bracket', 'Editor', 'Partner of the bracket at the cursor'),
      ('fold', 'Editor', 'Box of lines folded'),
      ('class background', 'Backgrounds',
       'Behind a class line, as class SomeClass(object):'),
      ('def background', 'Backgrounds', 'Behind a def line'),
      ('decorator background', 'Backgrounds', 'Behind a decorator'),
      ('docstring background', 'Backgrounds', 'Behind a docstring'),
      ('comment background', 'Backgrounds',
       'Behind a line that is only a comment'),
      ('import background', 'Backgrounds', 'Behind an import'),
      ('code background', 'Backgrounds', 'Behind the rest of the code'),
      ('error', 'Problems', 'Error'),
      ('warning', 'Problems', 'Warning'),
      ('weak', 'Problems', 'Weak warning'),
      ('output', 'Console', 'What a program writes'),
      ('system', 'Console', 'What Cute IDE writes'),
      ('echo', 'Console', 'What was typed'),
      ('link', 'Console', 'Link to a file'),
      ('breakpoint', 'Debugger', 'Breakpoint'),
      ('execution', 'Debugger', 'Line the debugger stopped at'),
      ('execution mark', 'Debugger', 'Arrow of that line'),
      ('bookmark', 'Debugger', 'Bookmark'),
      ('added', 'Version Control', 'Lines added since the last commit'),
      ('changed', 'Version Control', 'Lines changed since then'),
      ('deleted', 'Version Control', 'Where lines were deleted'),
  )
  PRESETS = {
      'Cute Dark': {
          'keyword': '#e26c9a', 'constant': '#eca256',
          'builtin': '#b288e8', 'self': '#cc96c4 italic',
          'string': '#98c878', 'comment': '#787a86 italic',
          'number': '#70a2f0', 'decorator': '#e6cc6e',
          'definition': '#62c6d4 bold', 'magic': '#d2aaec',
          'text': '#e0e0e4', 'background': '#26262a',
          'selection': '#505070', 'selected text': '#e0e0e4',
          'current line': '#2f2f37', 'gutter': '#212125',
          'number area': '#60606a', 'current number': '#ceced6',
          'margin': '#3a3a42', 'guide': '#36363e',
          'occurrence': '#505070', 'match': '#e6cc6e',
          'current match': '#eca256', 'bracket': '#88c878',
          'fold': '#84848e', 'error': '#ee6262', 'warning': '#e6cc6e',
          'weak': '#8a8a92', 'output': '#d6d6dc',
          'system': '#8a8a92 italic', 'echo': '#62c6d4',
          'link': '#70a2f0', 'breakpoint': '#e25454',
          'execution': '#344660', 'execution mark': '#eccc60',
          'bookmark': '#62c6d4', 'added': '#6eb062',
          'changed': '#608cd6', 'deleted': '#9696a0',
          'class background': 'none', 'def background': 'none',
          'decorator background': 'none',
          'docstring background': 'none',
          'comment background': 'none', 'import background': 'none',
          'code background': 'none',
      },
      'Cute Light': {
          'keyword': '#0033b3 bold', 'constant': '#0033b3',
          'builtin': '#000080', 'self': '#94558d italic',
          'string': '#067d17', 'comment': '#8c8c8c italic',
          'number': '#1750eb', 'decorator': '#9e880d',
          'definition': '#00627a bold', 'magic': '#b200b2',
          'text': '#080808', 'background': '#ffffff',
          'selection': '#a6d2ff', 'selected text': '#000000',
          'current line': '#fcfaed', 'gutter': '#f5f5f5',
          'number area': '#adadad', 'current number': '#3c3c3c',
          'margin': '#e6e6e6', 'guide': '#e8e8e8',
          'occurrence': '#e0e0fa', 'match': '#f5d76e',
          'current match': '#f0a830', 'bracket': '#68b878',
          'fold': '#8c8c8c', 'error': '#d40000', 'warning': '#bf8f00',
          'weak': '#969696', 'output': '#1e1e1e',
          'system': '#787878 italic', 'echo': '#006e82',
          'link': '#285ac8', 'breakpoint': '#dc3c3c',
          'execution': '#d7e6fa', 'execution mark': '#dca000',
          'bookmark': '#00788c', 'added': '#64aa5a',
          'changed': '#5a82d2', 'deleted': '#a0a0aa',
          'class background': 'none', 'def background': 'none',
          'decorator background': 'none',
          'docstring background': 'none',
          'comment background': 'none', 'import background': 'none',
          'code background': 'none',
      },
  }

  #  Fallback Variables

  #  Private Variables
  #  The schemes in folders, by name; see 'setPacks'.
  __scheme_packs__ = {}

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getPacks(cls) -> Dict[str, SchemePack]:
    """Gives the schemes in folders, by name; see 'setPacks'."""
    return dict(cls.__scheme_packs__)

  @classmethod
  def setPacks(cls, packs: Dict[str, SchemePack]) -> None:
    """Sets the schemes in folders, by name. A name of a scheme Cute IDE
    comes with is refused.

    Raises
    ------

    ValueError
      A scheme in a folder has the name of one Cute IDE comes with.
    """
    for name in packs:
      if name in cls.PRESETS:
        raise ValueError("The scheme in %s has the name '%s', which a "
                         "scheme Cute IDE comes with has." % (
                             packs[name].getFolder(), name))
    cls.__scheme_packs__ = dict(packs)

  @classmethod
  def isBuiltIn(cls, name: str) -> bool:
    """Tells whether a scheme is no scheme the user saved: one Cute IDE
    comes with, or one in a folder."""
    return name in cls.PRESETS or name in cls.__scheme_packs__

  @classmethod
  def getBaseColors(cls, base: str) -> Scheme:
    """
    Gives the colors of a scheme others are made from: a preset, or a
    scheme in a folder.

    Raises
    ------

    KeyError
      There is no such scheme.
    """
    if base in cls.PRESETS:
      return dict(cls.PRESETS[base])
    if base in cls.__scheme_packs__:
      return cls.__scheme_packs__[base].getColors()
    raise KeyError("There is no color scheme '%s' to make one from." % base)

  @classmethod
  def getNames(cls, saved: Dict[str, Scheme]) -> List[str]:
    """Gives the names of the schemes: those Cute IDE comes with, those
    in folders, then those the user saved."""
    return list(cls.PRESETS) + sorted(cls.__scheme_packs__) + sorted(
        name for name in saved if not cls.isBuiltIn(name))

  @classmethod
  def getFonts(cls, name: str, saved: Dict[str, Scheme]
               ) -> Tuple[str, ...]:
    """Gives the families of the font of code a scheme names, the one
    preferred first: those of the scheme in a folder it is or is made
    from; none for the others, which have the fixed font of the
    system."""
    pack = cls.getPack(name, saved)
    return () if pack is None else pack.getFonts()

  @classmethod
  def getPack(cls, name: str, saved: Dict[str, Scheme]
              ) -> Optional[SchemePack]:
    """Gives the scheme in a folder whose pictures a scheme shows: its
    own, for a scheme in a folder, or that of the scheme it was made
    from; None for none."""
    base = cls.getBase(name, saved)
    return cls.__scheme_packs__.get(base)

  @classmethod
  def getScheme(cls, name: str, saved: Dict[str, Scheme]) -> Scheme:
    """
    Gives a scheme by its name, a color of every name of 'ENTRIES': a
    preset, with what the user changed of it, or one the user saved,
    over the preset it was made from.

    Raises
    ------

    KeyError
      There is no scheme of the name, or it is made from no preset.
    ValueError
      A color of the scheme is no color, or no color of 'ENTRIES'.
    """
    own = dict(saved.get(name, {}))
    if cls.isBuiltIn(name):
      base = own.pop(cls.BASE, name)
    elif name in saved:
      base = own.pop(cls.BASE, cls.DEFAULT)
    else:
      raise KeyError("There is no color scheme '%s'; there are: %s." % (
          name, ', '.join(cls.getNames(saved))))
    if not cls.isBuiltIn(base):
      raise KeyError("The color scheme '%s' is made from '%s', which is "
                     "no scheme Cute IDE comes with nor one in a folder."
                     % (name, base))
    scheme = cls.getBaseColors(base)
    for color, value in own.items():
      if color not in scheme:
        raise ValueError("The color scheme '%s' names a color there is "
                         "not: '%s'." % (name, color))
      cls.readLook(color, value)
      scheme[color] = value
    return scheme

  @classmethod
  def getBase(cls, name: str, saved: Dict[str, Scheme]) -> str:
    """Gives the scheme a scheme is made from: a preset or a scheme in a
    folder itself, or the one a scheme of the user names."""
    if cls.isBuiltIn(name):
      return name
    return saved.get(name, {}).get(cls.BASE, cls.DEFAULT)

  @classmethod
  def findChanges(cls, scheme: Scheme, base: str) -> Scheme:
    """Gives the colors of a scheme that differ from a preset or a scheme
    in a folder, as the settings keep them."""
    preset = cls.getBaseColors(base)
    return {color: value for color, value in scheme.items()
            if preset.get(color) != value}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
