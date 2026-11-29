"""Breadcrumbs is the bar under the editors of Cute IDE that names where
the cursor is: the file, and the classes and functions around it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QRectF, QSize, Qt
from cutienator.QtGui import QPainter
from cutienator.QtWidgets import QWidget

from ..cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Tuple

  from cutienator.QtGui import QMouseEvent, QPaintEvent

  from ._code_analysis import CodeAnalysis

  Crumb = Tuple[str, str, int]


class Breadcrumbs(QWidget):
  """
  A bar of crumbs, left to right: the name of the file, then each class
  and function the line of the cursor is in, outermost first, as
  'File.py > Window > build'. Each crumb has its kind, 'file', 'class'
  or 'function', drawn in its color, and its line; a click on a crumb
  calls the function of places with its line.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findCrumbs(title: str, analysis: Optional[CodeAnalysis],
                 line: int) -> List[Crumb]:
    """Gives the crumbs of a line, from 1, of a file: its title, and the
    classes and functions of the outline around the line."""
    crumbs = [(title, 'file', 1)]
    if analysis is None:
      return crumbs
    around = [entry for entry in analysis.getOutline()
              if entry.contains(line) and entry.getKind() != entry.VARIABLE]
    around.sort(key=lambda entry: entry.getDepth())
    for entry in around:
      kind = 'class' if entry.getKind() == entry.CLASS else 'function'
      crumbs.append((entry.getName(), kind, entry.getLine()))
    return crumbs

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  COLORS = {'file': 'text', 'class': 'cyan', 'function': 'blue'}
  SEPARATOR = '  ›  '

  #  Fallback Variables

  #  Private Variables
  __bar_crumbs__ = None
  __bar_spans__ = None
  __place_action__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getCrumbs(self) -> List[Crumb]:
    """Gives the crumbs shown: each its text, its kind and its line."""
    return list(self.__bar_crumbs__ or ())

  def getText(self) -> str:
    """Gives the crumbs as one text, as they read."""
    return self.SEPARATOR.strip().join(
        ' %s ' % text for text, _, _ in self.getCrumbs()).strip()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setCrumbs(self, crumbs: List[Crumb]) -> None:
    """Shows crumbs, if they changed."""
    if list(crumbs) != self.__bar_crumbs__:
      self.__bar_crumbs__ = list(crumbs)
      self.update()

  def setPlaceAction(self, action: Callable[[int], None]) -> None:
    """Sets the function given the line of a crumb clicked, from 1."""
    self.__place_action__ = action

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
    """A bar with no crumbs yet."""
    super().__init__(parent)
    self.__bar_crumbs__ = []
    self.__bar_spans__ = []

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

  def sizeHint(self) -> QSize:
    """As high as a line of text, with room round it."""
    return QSize(200, self.fontMetrics().height() + 8)

  def minimumSizeHint(self) -> QSize:
    """As high as the size it would have."""
    return self.sizeHint()

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the crumbs, and notes where each is, for clicks."""
    painter = QPainter(self)
    painter.fillRect(QRectF(0, 0, self.width(), self.height()),
                     Theme.getColor('base'))
    metrics = self.fontMetrics()
    left, spans = 8.0, []
    flags = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
    for index, (text, kind, line) in enumerate(self.getCrumbs()):
      if index:
        painter.setPen(Theme.getColor('muted'))
        width = metrics.horizontalAdvance(self.SEPARATOR)
        painter.drawText(QRectF(left, 0, width, self.height()), flags,
                         self.SEPARATOR)
        left += width
      width = metrics.horizontalAdvance(text)
      painter.setPen(Theme.getColor(self.COLORS[kind]))
      painter.drawText(QRectF(left, 0, width + 2, self.height()), flags,
                       text)
      spans.append((left, left + width, line))
      left += width
    painter.end()
    self.__bar_spans__ = spans

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Goes to the line of the crumb clicked."""
    across = event.position().x()
    for start, end, line in self.__bar_spans__:
      if start <= across <= end and self.__place_action__ is not None:
        self.__place_action__(line)
        return

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
