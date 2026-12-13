"""PlotCanvas is the widget in the middle of RainWork: the plane, its
grid, and the plot of every line shown."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
import time
from collections import deque
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import QPointF, QRectF, QSize, Qt, QTimer
from cutienator.QtGui import QImage, QPainter, QPen
from cutienator.QtWidgets import QWidget

from ..cute_kit import Theme

from ._formula_error import FormulaError
from ._plane_look import PlaneLook
from ._plane_painter import PlanePainter
from ._sheet import Sheet
from ._view import View

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
  from cutienator.QtGui import QKeyEvent, QWheelEvent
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
  - Dragging with the right button draws a rectangle; on release, the
    plane is zoomed to it: its middle becomes the middle of the canvas,
    and the whole rectangle shows. As both axes keep the same scale, a
    rectangle of another shape than the canvas shows with room beside
    it. A rectangle smaller than 'ZOOM_LEAST' pixels does nothing; Esc
    drops it.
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
    if step < 1.0e6:
      digits = max(0, -int(math.floor(math.log10(step) + 1.0e-9)))
      return '%.*f' % (min(digits, 16), value)
    return '%.3g' % value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How far the mouse moves before a press is a drag, in pixels.
  DRAG_START = 4.0
  #  The fewest pixels a side of a rectangle of zoom spans.
  ZOOM_LEAST = 6.0
  #  The zoom of one step of the wheel.
  WHEEL_ZOOM = 1.2
  #  The milliseconds after the plane stops before it is drawn fine.
  SETTLE = 220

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
  #  Where a drag of the right button began and is now, or None.
  __zoom_from__ = None
  __zoom_to__ = None
  #  When the last frames were drawn, by 'time.perf_counter', and how
  #  long the last one took; see 'getFrameRate'.
  __frame_times__ = None
  __frame_cost__ = 0.0
  #  The picture shown instead of the plane, as a frame of 'Emma'.
  __shown_frame__ = None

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

  def getFrameRate(self) -> Tuple[int, float]:
    """Gives how many frames the canvas drew in the last second, and
    the seconds the last one took. A canvas at rest draws no frames, so
    its rate falls to 0 a second after it stops."""
    if self.__frame_times__ is None:
      return 0, 0.0
    since = time.perf_counter() - 1.0
    count = sum(1 for stamp in self.__frame_times__ if stamp > since)
    return count, self.__frame_cost__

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

  def drawPlane(self, painter: QPainter, view: View, fast: bool,
                values: Optional[Dict[str, float]] = None) -> None:
    """Draws the plane in a view, as the look of the sheet tells: the
    paper, the plots under the grid, the grid, the plots over it, and
    then the axes, the title and the legend; see 'PlanePainter'. The
    parameters have the values of the sheet, or the values given, as
    for a frame of 'Emma'."""
    sheet = self.getSheet()
    look = sheet.getLook()
    step = PlaneLook.chooseStep(look, view.getUnit())
    PlanePainter.fillPaper(painter, view, look)
    if values is None:
      values = sheet.getValues()
    drawn = []
    for entry, plot in self._getShown():
      try:
        data = plot.getData(view, values, fast, entry.getExtra())
      except FormulaError as error:
        sheet.noteDrawError(entry, str(error))
        continue
      sheet.noteDrawError(entry, None)
      drawn.append((entry, plot, data))
    for entry, plot, data in drawn:
      plot.drawUnder(painter, view, data, entry.getColor())
    PlanePainter.drawGrid(painter, view, look, step)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    for entry, plot, data in drawn:
      plot.drawOver(painter, view, data, entry.getColor())
    PlanePainter.drawAxes(painter, view, look, step)
    PlanePainter.drawTitle(painter, view, look)
    PlanePainter.drawLegend(painter, view, look,
                            self._findLegendRows(drawn, values))
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)

  @staticmethod
  def _findLegendRows(drawn: List[Tuple[Entry, Plot, Any]],
                      values: Dict[str, float]) -> List[Any]:
    """Gives a row of the legend for each plot drawn: its mark, its
    color, and its text with what it found, as an integral."""
    rows = []
    for entry, plot, _ in drawn:
      try:
        note = plot.getLegendNote(values)
      except FormulaError:
        note = ''
      text = entry.getText().strip()
      if note:
        text = '%s   %s' % (text, note)
      rows.append((plot.getLegendMark(), entry.getColor(), text))
    return rows

  def renderFrame(self, width: int, height: int,
                  values: Dict[str, float],
                  size: Optional[Tuple[int, int]] = None) -> QImage:
    """
    Gives the plane drawn fine as a canvas of a width and a height
    shows it, the same middle and unit, its parameters of values given,
    without touching the sheet: a frame of 'Emma'. The picture is of
    the size given, else of the width and height: the same plane with
    more pixels or fewer, text and lines as large as on the canvas, see
    'View.getDensity'. A picture of another shape shows all the canvas
    shows, and more of the plane at the sides, or above and below.

    Raises
    ------

    ValueError
      A size is not positive.
    """
    wide, high = (width, height) if size is None else size
    if min(width, height, wide, high) < 1:
      infoSpec = """A frame is at least a pixel wide and high, not %d
      x %d drawn as %d x %d."""
      raise ValueError(' '.join((infoSpec % (
          wide, high, width, height)).split()))
    density = min(wide / float(width), high / float(height))
    across = max(1, int(round(wide / density)))
    down = max(1, int(round(high / density)))
    x, y, unit = self.getSheet().getPlace()
    view = View(x, y, unit, across, down, density)
    image = QImage(wide, high, QImage.Format.Format_RGB32)
    painter = QPainter(image)
    painter.scale(wide / float(across), high / float(down))
    self.drawPlane(painter, view, False, values)
    painter.end()
    return image

  def _drawFrame(self, painter: QPainter, frame: QImage) -> None:
    """Draws a picture in the middle of the canvas, as large as the
    canvas holds it whole, on black."""
    painter.fillRect(QRectF(0.0, 0.0, float(self.width()),
                            float(self.height())), Qt.GlobalColor.black)
    scale = min(self.width() / frame.width(),
                self.height() / frame.height())
    width, height = frame.width() * scale, frame.height() * scale
    target = QRectF((self.width() - width) / 2.0,
                    (self.height() - height) / 2.0, width, height)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform,
                          scale != 1.0)
    painter.drawImage(target, frame)

  def setShownFrame(self, image: Optional[QImage]) -> None:
    """Shows a picture instead of the plane, as a frame 'Emma' plays,
    or the plane again where None is given."""
    self.__shown_frame__ = image
    self.update()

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

  def _getZoomRect(self) -> Optional[QRectF]:
    """Gives the rectangle of zoom being drawn, or None where none is,
    or it is smaller than 'ZOOM_LEAST' pixels."""
    if self.__zoom_from__ is None or self.__zoom_to__ is None:
      return None
    start, stop = self.__zoom_from__, self.__zoom_to__
    left, right = sorted((start.x(), stop.x()))
    top, bottom = sorted((start.y(), stop.y()))
    if min(right - left, bottom - top) < self.ZOOM_LEAST:
      return None
    return QRectF(left, top, right - left, bottom - top)

  def zoomTo(self, rectangle: QRectF) -> None:
    """Shows the part of the plane under a rectangle of the canvas, as
    large as the canvas holds it whole."""
    view = self.getView()
    middle = rectangle.center()
    factor = min(self.width() / rectangle.width(),
                 self.height() / rectangle.height())
    x, y = view.toMathX(middle.x()), view.toMathY(middle.y())
    self.setView(View(x, y, view.getUnit() * factor, self.width(),
                      self.height()))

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
    """Draws the plane, and notes when and how long, for the rate of
    frames."""
    began = time.perf_counter()
    painter = QPainter(self)
    frame = self.__shown_frame__
    if frame is not None:
      self._drawFrame(painter, frame)
    else:
      self.drawPlane(painter, self.getView(), self.isFast())
    rectangle = self._getZoomRect()
    if rectangle is not None:
      highlight = Theme.getColor('highlight')
      pen = QPen(highlight, 1.5)
      pen.setStyle(Qt.PenStyle.DashLine)
      painter.setPen(pen)
      painter.setBrush(Theme.getColor('highlight', 40))
      painter.drawRect(rectangle)
    painter.end()
    ended = time.perf_counter()
    if self.__frame_times__ is None:
      self.__frame_times__ = deque(maxlen=240)
    self.__frame_times__.append(ended)
    self.__frame_cost__ = ended - began

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """A press of the left button begins a drag or a click; of the
    right button, a rectangle of zoom."""
    point = event.position()
    if event.button() == Qt.MouseButton.RightButton:
      self.__zoom_from__ = self.__zoom_to__ = point
      self.setFocus()
      return
    if event.button() != Qt.MouseButton.LeftButton:
      return
    self.__press_at__ = (point.x(), point.y(), self.getView())
    self.__dragging__ = False

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Drags the plane with the left button held, and tells where the
    mouse is."""
    point = event.position()
    self.__pointer_at__ = point
    if self.__zoom_from__ is not None:
      self.__zoom_to__ = point
      self.update()
      self._noteStatus()
      return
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
    seed. The right button zooms to its rectangle."""
    if event.button() == Qt.MouseButton.RightButton:
      rectangle = self._getZoomRect()
      self.__zoom_from__ = self.__zoom_to__ = None
      self.update()
      if rectangle is not None:
        self.zoomTo(rectangle)
      return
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

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """Esc drops a rectangle of zoom being drawn."""
    if event.key() == Qt.Key.Key_Escape and self.__zoom_from__ is not None:
      self.__zoom_from__ = self.__zoom_to__ = None
      self.update()
      return
    super().keyPressEvent(event)

  def leaveEvent(self, event: QEvent) -> None:
    """The mouse left: the status bar shows no point."""
    self.__pointer_at__ = None
    self._noteStatus()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
