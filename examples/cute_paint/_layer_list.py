"""LayerList is the list of the layers of the picture in Cute Paint, the
top one first, each with its eye, its thumbnail and its name."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import QPointF, QRectF, QSize, Qt
from cutienator.QtGui import QPainter
from cutienator.QtWidgets import QInputDialog, QWidget

from ._document import Document
from ._icons import Icons
from ..cute_kit import Theme

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from cutienator.QtGui import QMouseEvent, QPaintEvent

  from ._layer import Layer


class LayerList(QWidget):
  """
  The layers of the picture, the top one first, as they lie over one
  another. Each row shows an eye, open where the layer is shown, a
  thumbnail of the layer, and its name, with its opacity where it is not
  full; the row of the current layer is lit.

  - A click on the eye shows or hides the layer.
  - A click elsewhere on a row makes its layer the current one.
  - A double click on a row renames its layer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  ROW = 46
  EYE = 30
  THUMB = 38

  #  Fallback Variables

  #  Private Variables
  __list_document__ = None
  __list_checker__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDocument(self) -> Document:
    """
    Gives the document whose layers are listed.

    Raises
    ------

    MissingVariable
      'setDocument' has not been called.
    """
    if self.__list_document__ is None:
      raise MissingVariable(self, '__list_document__', Document)
    return self.__list_document__

  def _findIndex(self, point: QPointF) -> Optional[int]:
    """Gives the index of the layer whose row is at a point, counted
    from the bottom layer, or None."""
    count = len(self.getDocument().getLayers())
    row = int(point.y() // self.ROW)
    if 0 <= row < count:
      return count - 1 - row
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDocument(self, document: Document) -> None:
    """
    Lists the layers of a document, and is told when they change.

    Raises
    ------

    TypeException
      It is not a 'Document'.
    """
    if not isinstance(document, Document):
      raise TypeException('document', document, Document)
    self.__list_document__ = document
    document.addLayerListener(self._noteLayers)
    self._noteLayers()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteLayers(self) -> None:
    """The layers changed: the list is as high as its rows."""
    count = len(self.getDocument().getLayers())
    self.setMinimumHeight(count * self.ROW)
    self.updateGeometry()
    self.update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _drawThumbnail(self, painter: QPainter, box: QRectF,
                     layer: Layer) -> None:
    """Draws a layer shrunk into a box, over the pattern of gray squares
    where it is transparent."""
    image = layer.getImage()
    scale = min(box.width() / image.width(), box.height() / image.height())
    width, height = image.width() * scale, image.height() * scale
    shown = QRectF(box.x() + (box.width() - width) / 2.0,
                   box.y() + (box.height() - height) / 2.0, width, height)
    if self.__list_checker__ is None:
      self.__list_checker__ = Theme.createCheckerBrush(4)
    painter.setBrushOrigin(QPointF(shown.x(), shown.y()))
    painter.fillRect(shown, self.__list_checker__)
    small = image.scaled(max(1, int(round(width))),
                         max(1, int(round(height))),
                         Qt.AspectRatioMode.IgnoreAspectRatio,
                         Qt.TransformationMode.SmoothTransformation)
    painter.drawImage(shown, small)
    painter.setPen(Theme.getColor('frame'))
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.drawRect(shown.adjusted(-0.5, -0.5, 0.5, 0.5))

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
    """A row for each layer."""
    if self.__list_document__ is None:
      return QSize(220, self.ROW)
    return QSize(220, len(self.getDocument().getLayers()) * self.ROW)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws a row for each layer, the top one first."""
    document = self.getDocument()
    layers = document.getLayers()
    current = document.getCurrentIndex()
    painter = QPainter(self)
    painter.fillRect(self.rect(), Theme.getColor('base'))
    for row, index in enumerate(range(len(layers) - 1, -1, -1)):
      layer = layers[index]
      top = row * self.ROW
      whole = QRectF(0, top, self.width(), self.ROW)
      if index == current:
        painter.fillRect(whole, Theme.getColor('highlight', 70))
        painter.fillRect(QRectF(0, top, 3, self.ROW),
                         Theme.getColor('highlight'))
      elif row % 2:
        painter.fillRect(whole, Theme.getColor('alternate'))
      painter.setRenderHint(QPainter.RenderHint.Antialiasing)
      eye = QRectF(5, top + (self.ROW - 22) / 2.0, 22, 22)
      Icons.drawEye(painter, eye, layer.isVisible())
      painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)
      box = QRectF(self.EYE + 2, top + (self.ROW - self.THUMB) / 2.0,
                   self.THUMB, self.THUMB)
      self._drawThumbnail(painter, box, layer)
      name = layer.getName()
      if layer.getOpacity() < 1.0:
        name = '%s  (%d%%)' % (name, round(layer.getOpacity() * 100))
      text = QRectF(box.right() + 10, top, self.width() - box.right() - 14,
                    self.ROW)
      painter.setPen(Theme.getColor(
          'text' if layer.isVisible() else 'muted'))
      painter.drawText(text, Qt.AlignmentFlag.AlignLeft
                       | Qt.AlignmentFlag.AlignVCenter, name)
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Shows or hides the layer whose eye is clicked, or makes the layer
    clicked the current one."""
    if event.button() != Qt.MouseButton.LeftButton:
      return
    point = event.position()
    index = self._findIndex(point)
    if index is None:
      return
    document = self.getDocument()
    if point.x() < self.EYE:
      layer = document.getLayers()[index]
      document.setLayerVisible(index, not layer.isVisible())
    else:
      document.setCurrentIndex(index)

  def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
    """Renames the layer double clicked."""
    point = event.position()
    index = self._findIndex(point)
    if index is None or point.x() < self.EYE:
      return
    document = self.getDocument()
    document.setCurrentIndex(index)
    name, ok = QInputDialog.getText(
        self, 'Rename Layer', 'Name',
        text=document.getCurrentLayer().getName())
    if ok and name.strip():
      document.renameLayer(name.strip())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
