"""WelcomeView is what Cute IDE shows where the editors are, when no file
is open."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, Qt
from cutienator.QtGui import QFont, QPainter
from cutienator.QtWidgets import QWidget

from ..cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  from cutienator.QtGui import QPaintEvent


class WelcomeView(QWidget):
  """
  The place of the editors when no file is open: the name of the
  program and the keys that open files and find things, drawn in the
  middle.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  HINTS = (
      ('Go to File', 'Ctrl+Shift+N'),
      ('Find Action', 'Ctrl+Shift+A'),
      ('Recent Files', 'Ctrl+E'),
      ('New File', 'Ctrl+N'),
      ('Open Folder', 'File, Open Folder...'),
      ('Find in Files', 'Ctrl+Shift+F'),
  )

  #  Fallback Variables

  #  Private Variables
  __welcome_hints__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getHints(self) -> List[Tuple[str, str]]:
    """Gives the hints, each a name and its keys."""
    return list(self.__welcome_hints__ or self.HINTS)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setHints(self, hints: List[Tuple[str, str]]) -> None:
    """Sets the hints shown."""
    self.__welcome_hints__ = list(hints)
    self.update()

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
    """The view, with the hints of 'HINTS'."""
    super().__init__(parent)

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

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the name and the hints in the middle."""
    painter = QPainter(self)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.fillRect(QRectF(0, 0, self.width(), self.height()),
                     Theme.getColor('base'))
    hints = self.getHints()
    rows = 30.0
    top = (self.height() - rows * (len(hints) + 2)) / 2
    title = QFont(self.font())
    title.setPointSizeF(self.font().pointSizeF() * 2.2)
    title.setBold(True)
    painter.setFont(title)
    painter.setPen(Theme.getColor('muted'))
    painter.drawText(QRectF(0, top, self.width(), rows * 1.6),
                     Qt.AlignmentFlag.AlignCenter, 'Cute IDE')
    painter.setFont(self.font())
    middle = self.width() / 2
    for number, (name, keys) in enumerate(hints):
      down = top + rows * (number + 2)
      painter.setPen(Theme.getColor('muted'))
      painter.drawText(QRectF(0, down, middle - 10, rows),
                       Qt.AlignmentFlag.AlignRight
                       | Qt.AlignmentFlag.AlignVCenter, name)
      painter.setPen(Theme.getColor('highlight'))
      painter.drawText(QRectF(middle + 10, down, middle - 10, rows),
                       Qt.AlignmentFlag.AlignLeft
                       | Qt.AlignmentFlag.AlignVCenter, keys)
    painter.end()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
