"""CodeStyle is the look of code in Cute IDE: the font and the colors."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QColor, QFont, QFontDatabase
from cutienator.QtGui import QFontMetricsF, QTextCharFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class CodeStyle:
  """
  The look of code in Cute IDE, the same in every editor: the fixed
  font of the system at a size the user zooms, the colors of the kinds
  of spans 'PythonLexer' finds, and the colors the editor draws its
  parts with. A color, a font or a format is made once and kept, as
  each is asked for at every paint; what is given is not to be changed.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getFont(cls) -> QFont:
    """Gives the font of code."""
    if cls.__made_font__ is None:
      font = QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont)
      font.setPointSizeF(cls.__font_size__)
      cls.__made_font__ = font
    return cls.__made_font__

  @classmethod
  def getAdvance(cls) -> float:
    """Gives how wide a character of the font of code is."""
    if cls.__made_advance__ is None:
      cls.__made_advance__ = QFontMetricsF(
          cls.getFont()).horizontalAdvance('M')
    return cls.__made_advance__

  @classmethod
  def getFontSize(cls) -> float:
    """Gives the size of the font of code, in points."""
    return cls.__font_size__

  @classmethod
  def setFontSize(cls, size: float) -> None:
    """Sets the size of the font of code, from 6 to 40 points."""
    cls.__font_size__ = max(6.0, min(40.0, float(size)))
    cls.__made_font__ = None
    cls.__made_advance__ = None

  @classmethod
  def getColor(cls, name: str, alpha: int = 255) -> QColor:
    """
    Gives a color of code or of the editor by its name.

    Raises
    ------

    KeyError
      There is no color of that name.
    """
    made = cls.__made_colors__.get((name, alpha))
    if made is not None:
      return made
    colors = cls.__code_colors__
    if name not in colors:
      infoSpec = """CodeStyle has no color named '%s'; it has: %s."""
      raise KeyError(infoSpec % (name, ', '.join(sorted(colors))))
    made = QColor(*colors[name], alpha)
    cls.__made_colors__[(name, alpha)] = made
    return made

  @classmethod
  def getFormat(cls, kind: str) -> QTextCharFormat:
    """Gives the format of a kind of span, as 'keyword', or of a kind of
    output, as 'error'."""
    made = cls.__made_formats__.get(kind)
    if made is not None:
      return made
    made = QTextCharFormat()
    made.setForeground(cls.getColor(kind))
    if kind in cls.__bold_kinds__:
      made.setFontWeight(QFont.Weight.Bold)
    if kind in cls.__italic_kinds__:
      made.setFontItalic(True)
    if kind == 'link':
      made.setFontUnderline(True)
    cls.__made_formats__[kind] = made
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __font_size__ = 10.5
  __made_font__ = None
  __made_advance__ = None
  __made_colors__ = {}
  __made_formats__ = {}
  __bold_kinds__ = frozenset(('definition',))
  __italic_kinds__ = frozenset(('comment', 'self', 'system'))
  __code_colors__ = {
      'keyword':        (226, 108, 154),
      'constant':       (236, 162, 86),
      'builtin':        (178, 136, 232),
      'self':           (204, 150, 196),
      'string':         (152, 200, 120),
      'comment':        (120, 122, 134),
      'number':         (112, 162, 240),
      'decorator':      (230, 204, 110),
      'definition':     (98, 198, 212),
      'magic':          (210, 170, 236),
      'text':           (224, 224, 228),
      'current line':   (47, 47, 55),
      'gutter':         (33, 33, 37),
      'number area':    (96, 96, 106),
      'current number': (206, 206, 214),
      'margin':         (58, 58, 66),
      'guide':          (54, 54, 62),
      'occurrence':     (80, 80, 112),
      'match':          (230, 204, 110),
      'current match':  (236, 162, 86),
      'bracket':        (136, 200, 120),
      'fold':           (132, 132, 142),
      'error':          (238, 98, 98),
      'warning':        (230, 204, 110),
      'weak':           (138, 138, 146),
      'output':         (214, 214, 220),
      'system':         (138, 138, 146),
      'echo':           (98, 198, 212),
      'link':           (112, 162, 240),
      'breakpoint':     (226, 84, 84),
      'execution':      (52, 70, 96),
      'execution mark': (236, 204, 96),
      'bookmark':       (98, 198, 212),
      'added':          (110, 176, 98),
      'changed':        (96, 140, 214),
      'deleted':        (150, 150, 160),
  }

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
