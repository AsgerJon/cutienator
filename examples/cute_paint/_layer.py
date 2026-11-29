"""Layer is one layer of a picture in Cute Paint: an image as large as the
picture, its name, whether it is shown, and how opaque it is drawn."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable, TypeException

from cutienator.QtCore import Qt
from cutienator.QtGui import QColor, QImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple


class Layer:
  """
  One layer of a picture. Its image is always as large as the picture
  and of the format 'Layer.FORMAT', so the layers are drawn over one
  another at the same place. Only the move tool shifts one, through
  'setOffset', for as long as it drags it, and then draws it shifted
  into its own image.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def createImage(width: int, height: int,
                  color: Optional[QColor] = None) -> QImage:
    """Gives an image of the format of every layer, filled with a color,
    or transparent when none is given."""
    image = QImage(width, height, Layer.FORMAT)
    if color is None:
      image.fill(Qt.GlobalColor.transparent)
    else:
      image.fill(color)
    return image

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The format of the image of every layer: with an alpha channel, and
  #  premultiplied, which is the format QPainter draws fastest in.
  FORMAT = QImage.Format.Format_ARGB32_Premultiplied

  #  Fallback Variables
  __fallback_opacity__ = 1.0

  #  Private Variables
  __layer_name__ = None
  __layer_image__ = None
  __layer_hidden__ = False
  __layer_opacity__ = None
  #  How far the move tool has dragged the layer, in pixels.
  __layer_offset__ = (0, 0)

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getName(self) -> str:
    """
    Gives the name of the layer, as the list of layers shows it.

    Raises
    ------

    MissingVariable
      'setName' has not been called.
    """
    if self.__layer_name__ is None:
      raise MissingVariable(self, '__layer_name__', str)
    return self.__layer_name__

  def getImage(self) -> QImage:
    """
    Gives the image of the layer. Tools paint into it directly.

    Raises
    ------

    MissingVariable
      'setImage' has not been called.
    """
    if self.__layer_image__ is None:
      raise MissingVariable(self, '__layer_image__', QImage)
    return self.__layer_image__

  def isVisible(self) -> bool:
    """Says whether the layer is shown and drawn into the picture."""
    return not self.__layer_hidden__

  def getOpacity(self) -> float:
    """Gives how opaque the layer is drawn, from 0.0 to 1.0."""
    if self.__layer_opacity__ is None:
      return self.__fallback_opacity__
    return self.__layer_opacity__

  def getOffset(self) -> Tuple[int, int]:
    """Gives how far the move tool has dragged the layer, in pixels,
    across and down."""
    return self.__layer_offset__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setName(self, name: str) -> None:
    """
    Names the layer.

    Raises
    ------

    TypeException
      The name is not a 'str'.
    """
    if not isinstance(name, str):
      raise TypeException('name', name, str)
    self.__layer_name__ = name

  def setImage(self, image: QImage) -> None:
    """
    Gives the layer an image, which it holds in the format of every
    layer.

    Raises
    ------

    TypeException
      The image is not a 'QImage'.
    """
    if not isinstance(image, QImage):
      raise TypeException('image', image, QImage)
    if image.format() != self.FORMAT:
      image = image.convertToFormat(self.FORMAT)
    self.__layer_image__ = image

  def setVisible(self, visible: bool) -> None:
    """Shows the layer, or hides it."""
    self.__layer_hidden__ = not visible

  def setOpacity(self, opacity: float) -> None:
    """Sets how opaque the layer is drawn; the number is kept within 0.0
    and 1.0."""
    self.__layer_opacity__ = min(1.0, max(0.0, float(opacity)))

  def setOffset(self, across: int, down: int) -> None:
    """Shifts the layer as it is drawn, while the move tool drags it."""
    self.__layer_offset__ = (int(across), int(down))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Names the layer and its size."""
    image = self.getImage()
    infoSpec = """<Layer '%s', %d x %d>"""
    return infoSpec % (self.getName(), image.width(), image.height())

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def createBlank(cls, name: str, width: int, height: int,
                  color: Optional[QColor] = None) -> Layer:
    """Gives a new layer of a name and size, filled with a color, or
    transparent when none is given."""
    layer = cls()
    layer.setName(name)
    layer.setImage(cls.createImage(width, height, color))
    return layer

  def copy(self) -> Layer:
    """Gives a layer like this one, with a copy of its image."""
    layer = type(self)()
    layer.setName(self.getName())
    layer.setImage(self.getImage().copy())
    layer.setVisible(self.isVisible())
    layer.setOpacity(self.getOpacity())
    return layer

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
