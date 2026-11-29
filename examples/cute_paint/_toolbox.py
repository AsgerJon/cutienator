"""Toolbox is the grid of tools of Cute Paint, with the foreground and the
background color under it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import QPointF, QRectF, QSize, Qt
from cutienator.QtGui import QPainter
from cutienator.QtWidgets import QColorDialog, QWidget

from ..cute_kit import Theme

from ._icons import Icons
from ._tool_settings import ToolSettings

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional

  from cutienator.QtCore import QEvent
  from cutienator.QtGui import QMouseEvent, QPaintEvent


class Toolbox(QWidget):
  """
  The grid of tools, drawn by itself: each tool draws its own icon in a
  cell, and the cell of the tool chosen is lit. Under the grid are the
  foreground color over the background color; clicking one opens Qt's
  color dialog for it, and the two small icons beside them swap them and
  make them black on white again.

  A click reaches it through 'mousePressEvent', a function Qt calls
  itself, which it writes anew; it needs no signal.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  CELL = 36
  COLUMNS = 5
  PAD = 6
  #  The height of the part with the colors, under the grid.
  COLORS_HEIGHT = 66

  #  Fallback Variables

  #  Private Variables
  __toolbox_settings__ = None
  #  The index of the cell the mouse is over, or None.
  __hovered_cell__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSettings(self) -> ToolSettings:
    """
    Gives the settings whose tool and colors the toolbox shows.

    Raises
    ------

    MissingVariable
      'setSettings' has not been called.
    """
    if self.__toolbox_settings__ is None:
      raise MissingVariable(self, '__toolbox_settings__', ToolSettings)
    return self.__toolbox_settings__

  def _getRows(self) -> int:
    """Gives how many rows of cells the tools take."""
    count = len(self.getSettings().getTools())
    return (count + self.COLUMNS - 1) // self.COLUMNS

  def _findCell(self, index: int) -> QRectF:
    """Gives the cell of the tool at an index."""
    row, column = divmod(index, self.COLUMNS)
    return QRectF(self.PAD + column * self.CELL, self.PAD + row * self.CELL,
                  self.CELL, self.CELL)

  def _findColorParts(self) -> Dict[str, QRectF]:
    """Gives where the foreground color, the background color and the
    icons of swapping and resetting them are."""
    top = self.PAD + self._getRows() * self.CELL + 10.0
    left = self.PAD + 6.0
    side = 32.0
    return {
        'foreground': QRectF(left, top, side, side),
        'background': QRectF(left + 18.0, top + 18.0, side, side),
        'swap': QRectF(left + side + 2.0, top - 2.0, 16.0, 16.0),
        'reset': QRectF(left - 2.0, top + side + 2.0, 16.0, 16.0),
    }

  def _findPart(self, point: QPointF) -> Optional[str]:
    """Gives which part of the colors is at a point: 'foreground',
    'background', 'swap' or 'reset', or None."""
    parts = self._findColorParts()
    for name in ('swap', 'reset', 'foreground', 'background'):
      if parts[name].contains(point):
        return name
    return None

  def _findTool(self, point: QPointF) -> Optional[int]:
    """Gives the index of the tool whose cell is at a point, or None."""
    for index in range(len(self.getSettings().getTools())):
      if self._findCell(index).contains(point):
        return index
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSettings(self, settings: ToolSettings) -> None:
    """
    Shows the tools and colors of settings, and is told when they
    change.

    Raises
    ------

    TypeException
      They are not 'ToolSettings'.
    """
    if not isinstance(settings, ToolSettings):
      raise TypeException('settings', settings, ToolSettings)
    self.__toolbox_settings__ = settings
    settings.addListener(self.update)
    self.setFixedSize(self.sizeHint())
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
    """A toolbox that follows the mouse, to light the cell it is over."""
    super().__init__(parent)
    self.setMouseTracking(True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _askColor(self, part: str) -> None:
    """Opens Qt's color dialog for the foreground or the background
    color, and sets what is chosen there."""
    settings = self.getSettings()
    if part == 'foreground':
      start, title = settings.getForeground(), 'Foreground Color'
    else:
      start, title = settings.getBackground(), 'Background Color'
    chosen = QColorDialog.getColor(start, self, title)
    if not chosen.isValid():
      return
    if part == 'foreground':
      settings.setForeground(chosen)
    else:
      settings.setBackground(chosen)

  def _drawColors(self, painter: QPainter) -> None:
    """Draws the two colors, the icons beside them, and their names."""
    settings = self.getSettings()
    parts = self._findColorParts()
    painter.setPen(Theme.getColor('frame'))
    for name, color in (('background', settings.getBackground()),
                        ('foreground', settings.getForeground())):
      painter.setBrush(color)
      painter.drawRect(parts[name])
    Icons.drawSwap(painter, parts['swap'])
    Icons.drawReset(painter, parts['reset'])
    text = QRectF(parts['background'].right() + 12.0,
                  parts['foreground'].top(), 120.0,
                  parts['background'].bottom() - parts['foreground'].top())
    painter.setPen(Theme.getColor('muted'))
    painter.drawText(text, Qt.AlignmentFlag.AlignLeft
                     | Qt.AlignmentFlag.AlignVCenter, '%s\n%s' % (
                         settings.getForeground().name(),
                         settings.getBackground().name()))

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
    """The grid of cells and the colors under it."""
    rows = self._getRows() if self.__toolbox_settings__ else 2
    return QSize(2 * self.PAD + self.COLUMNS * self.CELL,
                 2 * self.PAD + rows * self.CELL + self.COLORS_HEIGHT)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the cells, each tool's icon in its own, and the colors."""
    settings = self.getSettings()
    chosen = settings.getTool()
    painter = QPainter(self)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    for index, tool in enumerate(settings.getTools()):
      cell = self._findCell(index).adjusted(2.0, 2.0, -2.0, -2.0)
      if tool is chosen:
        painter.setPen(Theme.getColor('highlight'))
        painter.setBrush(Theme.getColor('highlight', 70))
        painter.drawRoundedRect(cell, 5.0, 5.0)
      elif index == self.__hovered_cell__:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(Theme.getColor('button'))
        painter.drawRoundedRect(cell, 5.0, 5.0)
      tool.drawIcon(painter, cell.adjusted(5.0, 5.0, -5.0, -5.0), settings)
    self._drawColors(painter)
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Chooses the tool clicked, or acts on the part of the colors
    clicked."""
    if event.button() != Qt.MouseButton.LeftButton:
      return
    point = event.position()
    settings = self.getSettings()
    index = self._findTool(point)
    if index is not None:
      settings.setTool(settings.getTools()[index])
      return
    part = self._findPart(point)
    if part == 'swap':
      settings.swapColors()
    elif part == 'reset':
      settings.resetColors()
    elif part is not None:
      self._askColor(part)

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Lights the cell the mouse is over, and names what is there."""
    point = event.position()
    index = self._findTool(point)
    if index is not None:
      tool = self.getSettings().getTools()[index]
      self.setToolTip('%s  (%s)' % (tool.getName(), tool.getKey()))
    else:
      tips = {
          'foreground': 'Foreground color: click to choose',
          'background': 'Background color: click to choose',
          'swap': 'Swap the colors  (X)',
          'reset': 'Black on white  (D)',
      }
      self.setToolTip(tips.get(self._findPart(point), ''))
    if index != self.__hovered_cell__:
      self.__hovered_cell__ = index
      self.update()

  def leaveEvent(self, event: QEvent) -> None:
    """The mouse left: no cell is lit."""
    self.__hovered_cell__ = None
    self.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
