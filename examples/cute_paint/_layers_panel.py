"""LayersPanel is the panel of layers of Cute Paint: the opacity of the
current layer, the list of layers, and the buttons under it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtWidgets import QFrame, QScrollArea, QVBoxLayout, QWidget

from ..cute_kit import IconStrip, ScaleBar

from ._document import Document
from ._icons import Icons
from ._layer_list import LayerList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class LayersPanel(QWidget):
  """
  The panel of layers: a 'ScaleBar' setting the opacity of the current
  layer, the 'LayerList' in a scroll area, and an 'IconStrip' of
  buttons: a new layer, a copy, raise, lower, merge down and delete.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __panel_document__ = None
  __opacity_bar__ = None
  __layer_list__ = None
  __layer_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getDocument(self) -> Document:
    """
    Gives the document whose layers the panel shows.

    Raises
    ------

    MissingVariable
      'setDocument' has not been called.
    """
    if self.__panel_document__ is None:
      raise MissingVariable(self, '__panel_document__', Document)
    return self.__panel_document__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setDocument(self, document: Document) -> None:
    """
    Shows the layers of a document, and is told when they change.

    Raises
    ------

    TypeException
      It is not a 'Document'.
    """
    if not isinstance(document, Document):
      raise TypeException('document', document, Document)
    self.__panel_document__ = document
    self.__layer_list__.setDocument(document)
    self.__opacity_bar__.setBeginAction(
        lambda: document.beginChange('Layer Opacity'))
    self.__opacity_bar__.setAction(self._setOpacity)
    strip = self.__layer_buttons__
    strip.addButton(Icons.drawNewLayer, 'New layer  (Shift+Ctrl+N)',
                    lambda: document.addLayer())
    strip.addButton(Icons.drawDuplicate, 'Duplicate layer  (Shift+Ctrl+D)',
                    document.duplicateLayer)
    strip.addButton(Icons.drawRaise, 'Raise layer',
                    lambda: document.moveLayer(1))
    strip.addButton(Icons.drawLower, 'Lower layer',
                    lambda: document.moveLayer(-1))
    strip.addButton(Icons.drawMerge, 'Merge down', document.mergeDown)
    strip.addButton(Icons.drawDelete, 'Delete layer', document.removeLayer)
    document.addLayerListener(self._noteLayers)
    self._noteLayers()

  def _setOpacity(self, value: float) -> None:
    """Sets the opacity of the current layer, from the bar's percent."""
    document = self.getDocument()
    document.getCurrentLayer().setOpacity(value / 100.0)
    document.noteLayers()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteLayers(self) -> None:
    """The layers changed: the bar shows the opacity of the current
    layer."""
    layer = self.getDocument().getCurrentLayer()
    self.__opacity_bar__.setValue(layer.getOpacity() * 100.0)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The bar, the list and the buttons, laid out; 'setDocument' gives
    them the layers."""
    super().__init__(parent)
    self.__opacity_bar__ = ScaleBar()
    self.__opacity_bar__.setName('Opacity')
    self.__opacity_bar__.setRange(0.0, 100.0, 1, ' %')
    self.__layer_list__ = LayerList()
    scroll = QScrollArea()
    scroll.setWidget(self.__layer_list__)
    scroll.setWidgetResizable(True)
    scroll.setFrameShape(QFrame.Shape.NoFrame)
    self.__layer_buttons__ = IconStrip()
    layout = QVBoxLayout(self)
    layout.setContentsMargins(6, 6, 6, 6)
    layout.setSpacing(6)
    layout.addWidget(self.__opacity_bar__)
    layout.addWidget(scroll)
    layout.addWidget(self.__layer_buttons__)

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
