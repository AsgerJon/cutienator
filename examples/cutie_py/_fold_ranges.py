"""FoldRanges finds what lines of code fold under a line, by their
indentation, and folds them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtGui import QTextBlock, QTextDocument

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class FoldRanges:
  """
  A line folds the lines after it that are indented deeper, up to the
  last of them before a line indented as deep or less; blank lines do
  not count, and those after the last line stay. So a 'def' folds its
  body, and a call over several lines its arguments.

  A line folded away is a block of the document Qt is told not to show:
  'QTextBlock.setVisible', and no lines of layout for it. A line is
  folded when the line after it is hidden; nothing else is kept.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def indentOf(text: str) -> Optional[int]:
    """Gives how deep a line is indented, a tab to the next eight
    columns, or None for a blank line."""
    expanded = text.expandtabs(8)
    stripped = expanded.lstrip()
    if not stripped:
      return None
    return len(expanded) - len(stripped)

  @classmethod
  def isFoldable(cls, block: QTextBlock) -> bool:
    """Tells whether a line has lines to fold."""
    own = cls.indentOf(block.text())
    if own is None:
      return False
    following = block.next()
    while following.isValid():
      indent = cls.indentOf(following.text())
      if indent is not None:
        return indent > own
      following = following.next()
    return False

  @staticmethod
  def isFolded(block: QTextBlock) -> bool:
    """Tells whether the lines after a line are folded away."""
    following = block.next()
    return following.isValid() and not following.isVisible()

  @classmethod
  def findLast(cls, block: QTextBlock) -> Optional[QTextBlock]:
    """Gives the last line a line folds, or None."""
    own = cls.indentOf(block.text())
    if own is None:
      return None
    last = None
    following = block.next()
    while following.isValid():
      indent = cls.indentOf(following.text())
      if indent is not None:
        if indent <= own:
          break
        last = following
      following = following.next()
    return last

  @classmethod
  def fold(cls, document: QTextDocument, block: QTextBlock) -> bool:
    """Folds the lines under a line, and tells whether there were
    any."""
    last = cls.findLast(block)
    if last is None:
      return False
    cls.show(document, block.next(), last, False)
    return True

  @classmethod
  def unfold(cls, document: QTextDocument, block: QTextBlock) -> bool:
    """Shows the lines folded under a line, and tells whether there
    were any."""
    last = None
    following = block.next()
    while following.isValid() and not following.isVisible():
      last = following
      following = following.next()
    if last is None:
      return False
    cls.show(document, block.next(), last, True)
    return True

  @staticmethod
  def show(document: QTextDocument, first: QTextBlock, last: QTextBlock,
           shown: bool) -> None:
    """Shows or hides the lines from one to another, and has Qt lay them
    out again."""
    end = last.blockNumber()
    block = first
    while block.isValid() and block.blockNumber() <= end:
      block.setVisible(shown)
      block.setLineCount(1 if shown else 0)
      block = block.next()
    start = first.position()
    document.markContentsDirty(start, last.position() + last.length()
                               - start)

  @classmethod
  def foldAll(cls, document: QTextDocument) -> None:
    """Folds every line that folds, the outermost first, so only the
    lines indented least are left."""
    indents = [cls.indentOf(t) for t in document.toPlainText().split('\n')]
    hidden = [False] * len(indents)
    index = 0
    while index < len(indents):
      own, last = indents[index], index
      if own is not None:
        for later in range(index + 1, len(indents)):
          if indents[later] is None:
            continue
          if indents[later] <= own:
            break
          last = later
      for inside in range(index + 1, last + 1):
        hidden[inside] = True
      index = last + 1
    cls._setHidden(document, hidden)

  @classmethod
  def unfoldAll(cls, document: QTextDocument) -> None:
    """Shows every line folded."""
    cls._setHidden(document, [False] * document.blockCount())

  @staticmethod
  def _setHidden(document: QTextDocument, hidden: list) -> None:
    """Hides the lines marked, shows the others, and has Qt lay out the
    document again."""
    block = document.firstBlock()
    while block.isValid():
      number = block.blockNumber()
      shown = not (number < len(hidden) and hidden[number])
      if block.isVisible() != shown:
        block.setVisible(shown)
        block.setLineCount(1 if shown else 0)
      block = block.next()
    document.markContentsDirty(0, document.characterCount())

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
