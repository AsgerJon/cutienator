"""PlotCanvas is the widget in the middle of RainWork: the plane, its
grid, and the plot of every line shown."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import QLineF, QPointF, QRectF, QSize, Qt, QTimer
from cutienator.QtGui import QImage, QPainter, QPen
from cutienator.QtWidgets import QWidget

from ..cute_kit import Theme

from ._formula_error import FormulaError
from ._sheet import Sheet
from ._view import View

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Tuple

  from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
  from cutienator.QtGui import QWheelEvent
  from cutienator.QtCore import QEvent

  from ._entry import Entry
  from ._plot import Plot

  StatusAction = Callable[[str], None]


class PlotCanvas(QWidget):
  """
  The plane, with the plot of every line of the sheet that is shown.

  The mouse
  ---------

  - Dragging moves the plane; the wheel zooms where the mouse is.
  - A click, without dragging, gives a direction field a seed: a
    solution curve through the point; see 'Sheet.findSeedEntry'.
  - Where the mouse is, the status bar shows 'x' and 'y', and what a
    complex map has there.

  Fast and fine
  -------------

  While the plane moves, or a parameter plays, the plots are computed
  with fewer points, so the canvas keeps up; 'SETTLE' milliseconds after
  the plane stops, they are computed fine again. A timer of Qt, whose
  signal 'timeout' is connected to '_settle', waits for that.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def formatTick(value: float, step: float) -> str:
    """Gives the number of a line of the grid, with the digits its step
    needs."""
    if abs(value) < step * 1.0e-9:
      return '0'
    if 1.0e-4 <= step < 1.0e6:
      digits = max(0, -int(math.floor(math.log10(step) + 1.0e-9)))
      return '%.*f' % (digits, value)
    return '%.3g' % value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How far the mouse moves before a press is a drag, in pixels.
  DRAG_START = 4.0
  #  The zoom of one step of the wheel.
  WHEEL_ZOOM = 1.2
  #  The milliseconds after the plane stops before it is drawn fine.
  SETTLE = 220
  #  How many lines of the fine grid each line of the grid holds.
  MINOR = 5

  #  Fallback Variables

  #  Private Variables
  __canvas_sheet__ = None
  __status_action__ = None
  __current_entry__ = None
  #  Where a press of the left button began, and the place then.
  __press_at__ = None
  __dragging__ = False
  #  Whether the plane moved lately, so the plots are drawn fast.
  __canvas_moving__ = False
  __settle_timer__ = None
  __pointer_at__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSheet(self) -> Sheet:
    """
    Gives the sheet shown.

    Raises
    ------

    MissingVariable
      'setSheet' has not been called.
    """
    if self.__canvas_sheet__ is None:
      raise MissingVariable(self, '__canvas_sheet__', Sheet)
    return self.__canvas_sheet__

  def getView(self) -> View:
    """Gives the view of the plane, as the canvas is now."""
    x, y, unit = self.getSheet().getPlace()
    return View(x, y, unit, self.width(), self.height())

  def isFast(self) -> bool:
    """Tells whether the plots are drawn fast: while the plane moves or
    a parameter plays."""
    return self.__canvas_moving__ or self.getSheet().isPlaying()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSheet(self, sheet: Sheet) -> None:
    """
    Shows a sheet, and is told when it changes.

    Raises
    ------

    TypeException
      It is not a 'Sheet'.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    self.__canvas_sheet__ = sheet
    sheet.addListener(self._noteSheet)
    self.update()

  def setStatusAction(self, action: StatusAction) -> None:
    """Has a function told what to show in the status bar of the point
    under the mouse, whenever it changes."""
    self.__status_action__ = action

  def setCurrentEntry(self, entry: Optional[Entry]) -> None:
    """Sets the line being edited, which a click gives a seed first."""
    self.__current_entry__ = entry

  def setView(self, view: View) -> None:
    """Shows the plane as a view shows it, drawn fast for a moment."""
    x, y = view.getCenter()
    self.getSheet().setPlace(x, y, view.getUnit())
    self._move()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteSheet(self, change: str) -> None:
    """The sheet changed: the canvas is drawn again."""
    self.update()
    if change in ('values', 'lines'):
      self._noteStatus()

  def _noteStatus(self) -> None:
    """Tells the function of 'setStatusAction' of the point under the
    mouse."""
    if self.__status_action__ is None:
      return
    if self.__pointer_at__ is None:
      self.__status_action__('')
      return
    self.__status_action__(self.describePoint(self.__pointer_at__))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A canvas that follows the mouse, and its timer of settling."""
    super().__init__(parent)
    self.setMouseTracking(True)
    self.setMinimumSize(320, 240)
    self.setCursor(Qt.CursorShape.CrossCursor)
    timer = QTimer(self)
    timer.setSingleShot(True)
    timer.setInterval(self.SETTLE)
    timer.timeout.connect(self._settle)
    self.__settle_timer__ = timer

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _move(self) -> None:
    """The plane moved: it is drawn fast until it settles."""
    self.__canvas_moving__ = True
    self.__settle_timer__.start()
    self.update()
    self._noteStatus()

  def _settle(self) -> None:
    """The plane stopped: it is drawn fine."""
    self.__canvas_moving__ = False
    self.update()

  def _getShown(self) -> List[Tuple[Entry, Plot]]:
    """Gives the lines shown that have a plot, with it."""
    found = []
    for entry in self.getSheet().getEntries():
      plot = entry.getPlot()
      if entry.isShown() and plot is not None:
        found.append((entry, plot))
    return found

  def describePoint(self, point: QPointF) -> str:
    """Gives what the status bar says of a point of the canvas: 'x' and
    'y', and what a shown complex map has there."""
    view = self.getView()
    x, y = view.toMathX(point.x()), view.toMathY(point.y())
    step = view.getGridStep() / 100.0
    text = 'x = %s   y = %s' % (self.formatTick(x, step),
                                 self.formatTick(y, step))
    values = self.getSheet().getValues()
    for entry, plot in reversed(self._getShown()):
      try:
        probed = plot.probe(x, y, values)
      except FormulaError:
        continue
      if probed is not None:
        return probed
    return text

  def drawPlane(self, painter: QPainter, view: View, fast: bool) -> None:
    """Draws the plane in a view: the plots under the grid, the grid,
    and the plots over it."""
    width, height = float(view.getWidth()), float(view.getHeight())
    painter.fillRect(QRectF(0.0, 0.0, width, height),
                     Theme.getColor('canvas'))
    values = self.getSheet().getValues()
    drawn = []
    for entry, plot in self._getShown():
      try:
        data = plot.getData(view, values, fast, entry.getExtra())
      except FormulaError:
        continue
      drawn.append((entry, plot, data))
    for entry, plot, data in drawn:
      plot.drawUnder(painter, view, data, entry.getColor())
    self._drawGrid(painter, view)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    for entry, plot, data in drawn:
      plot.drawOver(painter, view, data, entry.getColor())
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)

  def _drawGrid(self, painter: QPainter, view: View) -> None:
    """Draws the fine grid, the grid, the axes, and the numbers of the
    lines of the grid along the axes."""
    width, height = float(view.getWidth()), float(view.getHeight())
    step = view.getGridStep()
    for gap, color in ((step / self.MINOR, Theme.getColor('text', 14)),
                       (step, Theme.getColor('text', 34))):
      painter.setPen(QPen(color, 1.0))
      across, down = view.findGridLines(gap)
      for x in across:
        left = round(float(view.toScreenX(x))) + 0.5
        painter.drawLine(QLineF(left, 0.0, left, height))
      for y in down:
        top = round(float(view.toScreenY(y))) + 0.5
        painter.drawLine(QLineF(0.0, top, width, top))
    axisX = round(float(view.toScreenX(0.0))) + 0.5
    axisY = round(float(view.toScreenY(0.0))) + 0.5
    painter.setPen(QPen(Theme.getColor('text', 120), 1.0))
    if 0.0 <= axisX <= width:
      painter.drawLine(QLineF(axisX, 0.0, axisX, height))
    if 0.0 <= axisY <= height:
      painter.drawLine(QLineF(0.0, axisY, width, axisY))
    self._drawNumbers(painter, view, axisX, axisY)

  def _drawNumbers(self, painter: QPainter, view: View, axisX: float,
                   axisY: float) -> None:
    """Draws the numbers of the lines of the grid beside the axes, or
    at the edge where an axis is out of view."""
    width, height = float(view.getWidth()), float(view.getHeight())
    step = view.getGridStep()
    painter.setPen(Theme.getColor('muted'))
    metrics = painter.fontMetrics()
    rise = metrics.ascent()
    down = min(height - 4.0, max(rise + 2.0, axisY + rise + 3.0))
    across, upward = view.findGridLines(step)
    for x in across:
      if abs(x) < step * 1.0e-9:
        continue
      text = self.formatTick(x, step)
      left = float(view.toScreenX(x)) + 3.0
      painter.drawText(QPointF(left, down), text)
    for y in upward:
      if abs(y) < step * 1.0e-9:
        continue
      text = self.formatTick(y, step)
      wide = metrics.horizontalAdvance(text)
      left = min(width - wide - 4.0, max(4.0, axisX + 4.0))
      painter.drawText(QPointF(left, float(view.toScreenY(y)) - 3.0),
                       text)
    if 0.0 <= axisX <= width and 0.0 <= axisY <= height:
      painter.drawText(QPointF(axisX + 4.0, axisY + rise + 3.0), '0')

  def createImage(self, width: int, height: int) -> QImage:
    """Gives the plane as the canvas shows it, drawn fine into a picture
    of a size, the same middle and unit."""
    x, y, unit = self.getSheet().getPlace()
    view = View(x, y, unit, width, height)
    image = QImage(width, height, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    self.drawPlane(painter, view, False)
    painter.end()
    return image

  def resetView(self) -> None:
    """Shows the plane as a new sheet does."""
    self.setView(View(*Sheet.HOME, self.width(), self.height()))

  def zoomBy(self, factor: float,
             at: Optional[Tuple[float, float]] = None) -> None:
    """Zooms by a factor, keeping the point under a pixel, the middle
    where none is given."""
    if at is None:
      at = (self.width() / 2.0, self.height() / 2.0)
    self.setView(self.getView().zoomed(factor, at[0], at[1]))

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
    """A canvas would like room for a plane of 900 by 640."""
    return QSize(900, 640)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the plane."""
    painter = QPainter(self)
    self.drawPlane(painter, self.getView(), self.isFast())
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """A press of the left button begins a drag or a click."""
    if event.button() != Qt.MouseButton.LeftButton:
      return
    point = event.position()
    self.__press_at__ = (point.x(), point.y(), self.getView())
    self.__dragging__ = False

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Drags the plane with the left button held, and tells where the
    mouse is."""
    point = event.position()
    self.__pointer_at__ = point
    if self.__press_at__ is not None:
      startX, startY, view = self.__press_at__
      across, down = point.x() - startX, point.y() - startY
      if self.__dragging__ or math.hypot(across, down) > self.DRAG_START:
        if not self.__dragging__:
          self.setCursor(Qt.CursorShape.ClosedHandCursor)
        self.__dragging__ = True
        self.setView(view.moved(across, down))
        return
    self._noteStatus()

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """Ends a drag; a click without one gives a direction field a
    seed."""
    if event.button() != Qt.MouseButton.LeftButton:
      return
    pressed, dragged = self.__press_at__, self.__dragging__
    self.__press_at__, self.__dragging__ = None, False
    self.setCursor(Qt.CursorShape.CrossCursor)
    if pressed is None or dragged:
      return
    sheet = self.getSheet()
    entry = sheet.findSeedEntry(self.__current_entry__)
    if entry is None:
      return
    view = self.getView()
    point = event.position()
    sheet.addSeed(entry, view.toMathX(point.x()),
                  view.toMathY(point.y()))

  def wheelEvent(self, event: QWheelEvent) -> None:
    """Zooms where the mouse is."""
    steps = event.angleDelta().y() / 120.0
    if not steps:
      return
    point = event.position()
    self.zoomBy(self.WHEEL_ZOOM ** steps, (point.x(), point.y()))

  def resizeEvent(self, event: QResizeEvent) -> None:
    """The canvas changed size: drawn fast until it settles."""
    if self.__canvas_sheet__ is not None:
      self._move()

  def leaveEvent(self, event: QEvent) -> None:
    """The mouse left: the status bar shows no point."""
    self.__pointer_at__ = None
    self._noteStatus()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
