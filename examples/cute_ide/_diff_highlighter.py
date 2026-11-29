"""DiffHighlighter colors a unified diff shown in Cute IDE."""
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QSyntaxHighlighter

from ._code_style import CodeStyle
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class DiffHighlighter(QSyntaxHighlighter):
  """
  Colors a document holding a unified diff, as 'difflib.unified_diff'
  writes it: a line taken out red, a line put in green, the line saying
  where a change stands blue, the two lines naming the files gray. Qt
  calls 'highlightBlock' for each line, which is colored whole.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getKind(text: str) -> str:
    """Gives the kind of 'CodeStyle' a line of a diff is colored as."""
    if text.startswith('+++') or text.startswith('---'):
      return 'comment'
    if text.startswith('@@'):
      return 'number'
    if text.startswith('+'):
      return 'string'
    if text.startswith('-'):
      return 'error'
    return 'text'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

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

  def highlightBlock(self, text: str) -> None:
    """Colors one line of the diff whole, by its first letters."""
    kind = self.getKind(text)
    if kind == 'text':
      return
    #  Qt counts a letter beyond the 16 bits of Qt's own as two.
    length = len(text)
    if TextUnits.isWide(text):
      length = TextUnits.toUnits(text, len(text))
    self.setFormat(0, length, CodeStyle.getFormat(kind))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
