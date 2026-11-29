"""Canvas is the widget in the middle of Cute Paint: it shows the picture,
and hands the mouse on it to the tool chosen."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import QPointF, QRectF, QSize, Qt
from cutienator.QtGui import QBrush, QColor, QPainter, QPen
from cutienator.QtWidgets import QWidget

from ..cute_kit import Theme

from ._document import Document
from ._tool_settings import ToolSettings

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Optional, Tuple

  from cutienator.QtGui import QMouseEvent, QPaintEvent, QResizeEvent
  from cutienator.QtGui import QWheelEvent
  from cutienator.QtCore import QEvent

  StatusAction = Callable[[Optional[QPointF], float], None]


class Canvas(QWidget):
  """
  Shows the picture of a document over a pattern of gray squares, where
  it is transparent, zoomed and moved as the user likes, and hands each
  press, move and release of the mouse on it to the tool chosen, as a
  point of the picture.

  What reaches it from Qt
  -----------------------

  Every function below 'PARENT METHODS' is one Qt calls itself, from
  C++, which this class writes anew: cutienator hands Qt the Python
  function, and Qt calls it where it would call its own. That is all
  the canvas needs; it uses no signal.

  - The left or right button: the tool.
  - The middle button, or the wheel: moves the picture; the wheel with
    Ctrl held zooms where the mouse is.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The zooms 'zoomIn' and 'zoomOut' step through.
  ZOOM_STEPS = (0.0625, 0.125, 0.25, 1 / 3, 0.5, 2 / 3, 1.0, 1.5, 2.0,
                3.0, 4.0, 6.0, 8.0, 12.0, 16.0, 24.0, 32.0)
  #  The room kept around the picture, in pixels of the screen.
  MARGIN = 24
  #  How far one step of the wheel moves the picture.
  WHEEL_STEP = 60.0

  #  Fallback Variables
  __fallback_zoom__ = 1.0

  #  Private Variables
  __canvas_document__ = None
  __canvas_settings__ = None
  __canvas_zoom__ = None
  #  Where the top left corner of the picture is, on the widget.
  __canvas_origin__ = (0.0, 0.0)
  #  Whether the zoom still follows the size of the widget, as it does
  #  until the user picks one.
  __canvas_fitted__ = True
  #  The size of the picture the zoom was found for.
  __fitted_size__ = None
  #  Where the middle button went down, and the origin then.
  __pan_from__ = None
  #  Whether a button of the tool is down.
  __tool_held__ = False
  #  Where the mouse is on the widget, for the outline of the brush.
  __pointer_at__ = None
  __status_action__ = None
  __checker_brush__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDocument(self) -> Document:
    """
    Gives the document shown.

    Raises
    ------

    MissingVariable
      'setDocument' has not been called.
    """
    if self.__canvas_document__ is None:
      raise MissingVariable(self, '__canvas_document__', Document)
    return self.__canvas_document__

  def getSettings(self) -> ToolSettings:
    """
    Gives the settings of the tools.

    Raises
    ------

    MissingVariable
      'setSettings' has not been called.
    """
    if self.__canvas_settings__ is None:
      raise MissingVariable(self, '__canvas_settings__', ToolSettings)
    return self.__canvas_settings__

  def getZoom(self) -> float:
    """Gives how many pixels of the screen one pixel of the picture is."""
    if self.__canvas_zoom__ is None:
      return self.__fallback_zoom__
    return self.__canvas_zoom__

  def getOrigin(self) -> Tuple[float, float]:
    """Gives where the top left corner of the picture is, on the
    widget."""
    return self.__canvas_origin__

  def toPicture(self, point: QPointF) -> QPointF:
    """Gives the point of the picture at a point of the widget."""
    zoom, (left, top) = self.getZoom(), self.getOrigin()
    return QPointF((point.x() - left) / zoom, (point.y() - top) / zoom)

  def toWidget(self, point: QPointF) -> QPointF:
    """Gives the point of the widget at a point of the picture."""
    zoom, (left, top) = self.getZoom(), self.getOrigin()
    return QPointF(left + point.x() * zoom, top + point.y() * zoom)

  def _getChecker(self) -> QBrush:
    """Gives the pattern shown where the picture is transparent."""
    if self.__checker_brush__ is None:
      self.__checker_brush__ = Theme.createCheckerBrush()
    return self.__checker_brush__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDocument(self, document: Document) -> None:
    """
    Shows a document, and is told when it changes.

    Raises
    ------

    TypeException
      It is not a 'Document'.
    """
    if not isinstance(document, Document):
      raise TypeException('document', document, Document)
    self.__canvas_document__ = document
    document.addPixelListener(self._notePixels)
    document.addLayerListener(self._noteLayers)
    self._noteLayers()

  def setSettings(self, settings: ToolSettings) -> None:
    """
    Paints with the settings of the tools, and is told when they change.

    Raises
    ------

    TypeException
      They are not 'ToolSettings'.
    """
    if not isinstance(settings, ToolSettings):
      raise TypeException('settings', settings, ToolSettings)
    self.__canvas_settings__ = settings
    settings.addListener(self._noteSettings)
    self._noteSettings()

  def setStatusAction(self, action: StatusAction) -> None:
    """Has a function told where the mouse is on the picture, or None
    when it left, and the zoom, whenever either changes."""
    self.__status_action__ = action

  def setZoom(self, zoom: float, anchor: Optional[QPointF] = None) -> None:
    """Zooms, keeping the point of the picture at an anchor on the widget
    where it is, the middle of the widget when none is given. The zoom
    no longer follows the size of the widget."""
    low, high = self.ZOOM_STEPS[0], self.ZOOM_STEPS[-1]
    zoom = min(high, max(low, zoom))
    if anchor is None:
      anchor = QPointF(self.width() / 2.0, self.height() / 2.0)
    fixed = self.toPicture(anchor)
    self.__canvas_zoom__ = zoom
    self.__canvas_fitted__ = False
    self.__canvas_origin__ = (anchor.x() - fixed.x() * zoom,
                              anchor.y() - fixed.y() * zoom)
    self._place()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _notePixels(self) -> None:
    """Pixels of the picture changed."""
    self.update()

  def _noteLayers(self) -> None:
    """The layers changed: when the picture has another size, as after
    opening a file or turning it, the zoom fits it again."""
    document = self.getDocument()
    size = (document.getWidth(), document.getHeight())
    if size != self.__fitted_size__:
      self.__fitted_size__ = size
      self.__canvas_fitted__ = True
      self._fit(1.0)
    self.update()

  def _noteSettings(self) -> None:
    """The settings changed: the cursor and the outline of the brush
    follow the tool."""
    self.setCursor(self.getSettings().getTool().getCursorShape())
    self.update()

  def _noteStatus(self) -> None:
    """Tells the function of 'setStatusAction' where the mouse is."""
    if self.__status_action__ is None:
      return
    pointer = self.__pointer_at__
    point = None if pointer is None else self.toPicture(pointer)
    self.__status_action__(point, self.getZoom())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """A canvas that takes the keyboard when clicked, and follows the
    mouse even with no button down, for the outline of the brush."""
    super().__init__(parent)
    self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
    self.setMouseTracking(True)
    self.setMinimumSize(240, 200)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _fit(self, largest: Optional[float] = None) -> None:
    """Zooms so the whole picture fits the widget, no larger than a zoom
    when one is given, and puts it in the middle."""
    document = self.getDocument()
    room = max(1, self.width() - 2 * self.MARGIN)
    height = max(1, self.height() - 2 * self.MARGIN)
    zoom = min(room / document.getWidth(), height / document.getHeight())
    if largest is not None:
      zoom = min(zoom, largest)
    self.__canvas_zoom__ = max(self.ZOOM_STEPS[0], zoom)
    self.__canvas_origin__ = (-1.0e9, -1.0e9)
    self._place()
    self._noteStatus()

  def _place(self) -> None:
    """Keeps the picture in the middle of the widget along a side where
    it is smaller than the widget, and keeps no more than the margin of
    room beside it along a side where it is larger."""
    document = self.getDocument()
    zoom = self.getZoom()
    placed = []
    for origin, picture, widget in (
        (self.getOrigin()[0], document.getWidth() * zoom, self.width()),
        (self.getOrigin()[1], document.getHeight() * zoom, self.height())):
      if picture + 2 * self.MARGIN <= widget:
        placed.append((widget - picture) / 2.0)
      else:
        low = widget - self.MARGIN - picture
        placed.append(min(self.MARGIN, max(low, origin)))
    self.__canvas_origin__ = (placed[0], placed[1])
    self.update()
    self._noteStatus()

  def zoomIn(self, anchor: Optional[QPointF] = None) -> None:
    """Zooms to the next larger step."""
    zoom = self.getZoom() * 1.001
    larger = [step for step in self.ZOOM_STEPS if step > zoom]
    self.setZoom(larger[0] if larger else self.ZOOM_STEPS[-1], anchor)

  def zoomOut(self, anchor: Optional[QPointF] = None) -> None:
    """Zooms to the next smaller step."""
    zoom = self.getZoom() * 0.999
    smaller = [step for step in self.ZOOM_STEPS if step < zoom]
    self.setZoom(smaller[-1] if smaller else self.ZOOM_STEPS[0], anchor)

  def zoomToActual(self) -> None:
    """Shows one pixel of the picture as one pixel of the screen."""
    self.setZoom(1.0)

  def fitToWindow(self) -> None:
    """Zooms so the whole picture fits the widget, however large."""
    self._fit()
    self.__canvas_fitted__ = False

  def _drawBrush(self, painter: QPainter) -> None:
    """Draws the outline of the brush where the mouse is, black and
    white, so it shows on any color."""
    pointer = self.__pointer_at__
    if pointer is None or not self.getSettings().getTool().showsBrush():
      return
    radius = self.getSettings().getSize() * self.getZoom() / 2.0
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setBrush(Qt.BrushStyle.NoBrush)
    for color, shrink in ((QColor(0, 0, 0, 200), 0.0),
                          (QColor(255, 255, 255, 220), 1.0)):
      if radius - shrink < 1.0:
        continue
      painter.setPen(QPen(color, 1.0))
      painter.drawEllipse(pointer, radius - shrink, radius - shrink)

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
    """A canvas would like room for a picture of 800 by 600."""
    return QSize(840, 640)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the picture: the pattern where it is transparent, each
    visible layer over the one below it, what the tool would paint, and
    the outline of the brush."""
    document = self.getDocument()
    zoom, (left, top) = self.getZoom(), self.getOrigin()
    width, height = document.getWidth(), document.getHeight()
    shown = QRectF(left, top, width * zoom, height * zoom)
    painter = QPainter(self)
    painter.fillRect(self.rect(), Theme.getColor('canvas'))
    painter.fillRect(shown.adjusted(-1.0, -1.0, 1.0, 1.0),
                     Theme.getColor('frame'))
    painter.setBrushOrigin(QPointF(left, top))
    painter.fillRect(shown, self._getChecker())
    painter.save()
    painter.translate(left, top)
    painter.scale(zoom, zoom)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform,
                          zoom < 1.0)
    for layer in document.getLayers():
      if layer.isVisible():
        across, down = layer.getOffset()
        painter.setOpacity(layer.getOpacity())
        painter.drawImage(QPointF(across, down), layer.getImage())
    painter.setOpacity(1.0)
    painter.setClipRect(QRectF(0, 0, width, height))
    self.getSettings().getTool().drawPreview(self, painter)
    painter.restore()
    self._drawBrush(painter)
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """The middle button begins to move the picture; the left or the
    right one is handed to the tool."""
    point = event.position()
    button = event.button()
    if button == Qt.MouseButton.MiddleButton:
      left, top = self.getOrigin()
      self.__pan_from__ = (point.x(), point.y(), left, top)
      self.setCursor(Qt.CursorShape.ClosedHandCursor)
      return
    if button in (Qt.MouseButton.LeftButton, Qt.MouseButton.RightButton):
      self.__tool_held__ = True
      tool = self.getSettings().getTool()
      tool.press(self, self.toPicture(point), event)

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Moves the picture with the middle button, hands the move to the
    tool with its button, and moves the outline of the brush."""
    point = event.position()
    self.__pointer_at__ = point
    if self.__pan_from__ is not None:
      startX, startY, left, top = self.__pan_from__
      self.__canvas_origin__ = (left + point.x() - startX,
                                top + point.y() - startY)
      self._place()
      return
    if self.__tool_held__:
      tool = self.getSettings().getTool()
      tool.move(self, self.toPicture(point), event)
    self._noteStatus()
    self.update()

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """Ends moving the picture, or hands the release to the tool."""
    button = event.button()
    if button == Qt.MouseButton.MiddleButton and self.__pan_from__:
      self.__pan_from__ = None
      self._noteSettings()
      return
    if self.__tool_held__:
      self.__tool_held__ = False
      tool = self.getSettings().getTool()
      tool.release(self, self.toPicture(event.position()), event)
      self.update()

  def wheelEvent(self, event: QWheelEvent) -> None:
    """Zooms with Ctrl held, where the mouse is; else moves the picture
    up and down, or across with Shift held."""
    steps = event.angleDelta().y() / 120.0
    keys = event.modifiers()
    if keys & Qt.KeyboardModifier.ControlModifier:
      if steps > 0:
        self.zoomIn(event.position())
      elif steps < 0:
        self.zoomOut(event.position())
      return
    left, top = self.getOrigin()
    if keys & Qt.KeyboardModifier.ShiftModifier:
      left += steps * self.WHEEL_STEP
    else:
      top += steps * self.WHEEL_STEP
    self.__canvas_origin__ = (left, top)
    self._place()

  def resizeEvent(self, event: QResizeEvent) -> None:
    """Fits the picture again while the zoom follows the size of the
    widget, and keeps it placed otherwise."""
    if self.__canvas_document__ is None:
      return
    if self.__canvas_fitted__:
      self._fit(1.0)
    else:
      self._place()

  def leaveEvent(self, event: QEvent) -> None:
    """The mouse left: the outline of the brush goes."""
    self.__pointer_at__ = None
    self._noteStatus()
    self.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
