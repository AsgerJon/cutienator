"""OutputView shows what a program run by Cute IDE writes."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

from cutienator.QtGui import QTextCursor
from cutienator.QtWidgets import QFrame, QPlainTextEdit

from ._code_style import CodeStyle
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional

  from cutienator.QtGui import QMouseEvent
  from cutienator.QtWidgets import QWidget


class OutputView(QPlainTextEdit):
  """
  What a program wrote, to read and copy, not to edit: what it printed
  in the color of text, its errors red, the notes of Cute IDE gray, and
  what was typed to it in cyan. In a traceback each line that names a
  file and a line, as 'File "x.py", line 3', is a link: a click opens
  the file at the line. It keeps the last 'KEPT' lines, and follows the
  end while it is scrolled to the end.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  KEPT = 20000
  LINK = re.compile(r'File "([^"]+)", line (\d+)')

  #  Fallback Variables

  #  Private Variables
  __open_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setOpenAction(self, action: Callable[[str, int], None]) -> None:
    """Sets the function given the path and line of a link clicked."""
    self.__open_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty view."""
    super().__init__(parent)
    self.setReadOnly(True)
    self.setFrameShape(QFrame.Shape.NoFrame)
    self.setMaximumBlockCount(self.KEPT)
    self.applyStyle()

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

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """Opens the link clicked, when nothing was selected."""
    super().mouseReleaseEvent(event)
    if self.textCursor().hasSelection() or self.__open_action__ is None:
      return
    cursor = self.cursorForPosition(event.position().toPoint())
    text = cursor.block().text()
    column = TextUnits.fromUnits(text, cursor.positionInBlock())
    for match in self.LINK.finditer(text):
      if match.start() <= column <= match.end():
        self.__open_action__(match.group(1), int(match.group(2)))
        return

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def applyStyle(self) -> None:
    """Takes the font of code."""
    self.setFont(CodeStyle.getFont())

  def append(self, text: str, kind: str) -> None:
    """Puts text at the end in the color of its kind: 'output',
    'error', 'system' or 'echo'."""
    bar = self.verticalScrollBar()
    following = bar.value() >= bar.maximum() - 4
    cursor = QTextCursor(self.document())
    cursor.movePosition(QTextCursor.MoveOperation.End)
    style = CodeStyle.getFormat(kind)
    start = 0
    for match in self.LINK.finditer(text):
      if match.start() > start:
        cursor.insertText(text[start:match.start()], style)
      cursor.insertText(match.group(), CodeStyle.getFormat('link'))
      start = match.end()
    if start < len(text):
      cursor.insertText(text[start:], style)
    if following:
      bar.setValue(bar.maximum())
