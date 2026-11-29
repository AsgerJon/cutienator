"""Document is the picture Cute Paint edits: its layers, which of them is
painted on, the file it came from, and its history of steps."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QPointF, Qt
from cutienator.QtGui import QColor, QImage, QPainter

from ..cute_kit import History

from ._layer import Layer
from ._paint_file import PaintFile

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Optional, Tuple

  #  The picture as 'takeSnapshot' gives it: its width and height, its
  #  layers, bottom first, and the index of the current one.
  Snapshot = Tuple[int, int, Tuple[Layer, ...], int]
  Listener = Callable[[], None]
  ImageJob = Callable[[QImage], QImage]


class Document:
  """
  The picture Cute Paint edits: a stack of layers of one size, the
  bottom one first, and the index of the current one, which tools paint
  on.

  Changing it
  -----------

  Whatever changes the picture first calls 'beginChange' with the name
  of the step, which keeps the picture as it was for 'undo', and
  'endChange' when done, which tells the widgets. A tool paints into
  the image of the current layer between the two, and calls
  'notePixels' as it goes, so the canvas shows each stroke as it is
  made.

  Telling the widgets
  -------------------

  cutienator has no signals yet, so the widgets hand the document plain
  Python functions: 'addPixelListener' for those that only show pixels,
  as the canvas, and 'addLayerListener' for those that show the layers,
  their names or the history. 'noteLayers' tells both kinds.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables
  __fallback_title__ = 'Untitled'

  #  Private Variables
  __picture_width__ = None
  __picture_height__ = None
  #  The layers, the bottom one first.
  __picture_layers__ = None
  __current_index__ = None
  #  The file of Cute Paint the picture was opened from or saved to.
  __file_path__ = None
  #  The name of the image file the picture was made from, while it has
  #  no file of Cute Paint.
  __imported_name__ = None
  __picture_history__ = None
  __is_modified__ = False
  #  How many layers 'addLayer' has named, for the next name.
  __layers_named__ = 0
  __pixel_listeners__ = None
  __layer_listeners__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getWidth(self) -> int:
    """
    Gives the width of the picture, in pixels.

    Raises
    ------

    MissingVariable
      The document holds no picture yet; see 'reset'.
    """
    if self.__picture_width__ is None:
      raise MissingVariable(self, '__picture_width__', int)
    return self.__picture_width__

  def getHeight(self) -> int:
    """
    Gives the height of the picture, in pixels.

    Raises
    ------

    MissingVariable
      The document holds no picture yet; see 'reset'.
    """
    if self.__picture_height__ is None:
      raise MissingVariable(self, '__picture_height__', int)
    return self.__picture_height__

  def getLayers(self) -> Tuple[Layer, ...]:
    """
    Gives the layers, the bottom one first.

    Raises
    ------

    MissingVariable
      The document holds no picture yet; see 'reset'.
    """
    if self.__picture_layers__ is None:
      raise MissingVariable(self, '__picture_layers__', list)
    return (*self.__picture_layers__,)

  def getCurrentIndex(self) -> int:
    """Gives the index of the layer tools paint on, counted from the
    bottom one."""
    if self.__current_index__ is None:
      raise MissingVariable(self, '__current_index__', int)
    return self.__current_index__

  def getCurrentLayer(self) -> Layer:
    """Gives the layer tools paint on."""
    return self.getLayers()[self.getCurrentIndex()]

  def getFilePath(self) -> Optional[str]:
    """Gives the file the picture was opened from or saved to, or None
    when it has not been either."""
    return self.__file_path__

  def getTitle(self) -> str:
    """Gives the name of the file of Cute Paint of the picture, without
    its folder; else of the image file it was made from; else
    'Untitled'."""
    path = self.getFilePath()
    if path is not None:
      return os.path.basename(path)
    if self.__imported_name__ is not None:
      return self.__imported_name__
    return self.__fallback_title__

  def isModified(self) -> bool:
    """Says whether the picture changed since it was opened or saved."""
    return self.__is_modified__

  def getHistory(self) -> History:
    """Gives the steps that can be undone and redone."""
    if self.__picture_history__ is None:
      self.__picture_history__ = History()
    return self.__picture_history__

  def _getListeners(self, kind: str) -> List[Listener]:
    """Gives the listeners of a kind, 'pixel' or 'layer'."""
    name = '__%s_listeners__' % kind
    if getattr(self, name) is None:
      setattr(self, name, [])
    return getattr(self, name)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setCurrentIndex(self, index: int) -> None:
    """
    Makes the layer at an index, counted from the bottom one, the one
    tools paint on.

    Raises
    ------

    IndexError
      There is no layer at the index.
    """
    count = len(self.getLayers())
    if not 0 <= index < count:
      infoSpec = """There is no layer at %d: the picture has %d."""
      raise IndexError(infoSpec % (index, count))
    self.__current_index__ = index
    self.noteLayers()

  def setFilePath(self, path: Optional[str]) -> None:
    """Notes the file the picture belongs to."""
    self.__file_path__ = path

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def addPixelListener(self, listener: Listener) -> None:
    """Has a function called whenever pixels of the picture change."""
    self._getListeners('pixel').append(listener)

  def addLayerListener(self, listener: Listener) -> None:
    """Has a function called whenever the layers, their names, their
    order, the current one or the history change."""
    self._getListeners('layer').append(listener)

  def notePixels(self) -> None:
    """Tells the listeners of pixels that pixels changed."""
    for listener in self._getListeners('pixel'):
      listener()

  def noteLayers(self) -> None:
    """Tells every listener that the layers changed."""
    for listener in self._getListeners('layer'):
      listener()
    self.notePixels()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Names the picture, its size and how many layers it has."""
    infoSpec = """<Document '%s', %d x %d, %d layers>"""
    return infoSpec % (self.getTitle(), self.getWidth(), self.getHeight(),
                       len(self.getLayers()))

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def createBlank(cls, width: int, height: int,
                  color: Optional[QColor] = None) -> Document:
    """Gives a document of a new picture of one layer, filled with a
    color, white when none is given."""
    document = cls()
    document.reset(width, height, color or QColor(255, 255, 255))
    return document

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _takeName(self) -> str:
    """Gives the next name of a new layer: 'Layer 1', 'Layer 2' and on."""
    self.__layers_named__ += 1
    return 'Layer %d' % self.__layers_named__

  def _adopt(self, width: int, height: int, layers: List[Layer],
             index: int) -> None:
    """Holds a picture of a size, layers and current index."""
    self.__picture_width__ = width
    self.__picture_height__ = height
    self.__picture_layers__ = layers
    self.__current_index__ = index

  def reset(self, width: int, height: int,
            color: Optional[QColor] = None) -> None:
    """Holds a new picture of one layer, 'Background', filled with a
    color, or transparent when none is given. The history is forgotten.
    """
    layer = Layer.createBlank('Background', width, height, color)
    self._adopt(width, height, [layer], 0)
    self.__layers_named__ = 0
    self.__is_modified__ = False
    self.setFilePath(None)
    self.__imported_name__ = None
    self.getHistory().clear()
    self.noteLayers()

  def openFile(self, path: str) -> None:
    """
    Holds the picture of a file: every layer of a file of Cute Paint,
    ending in '.cutepaint'; or, of any other image file, its image as
    one layer named after the file, which is then saved as a new file of
    Cute Paint. The history is forgotten.

    Raises
    ------

    OSError
      The file cannot be read, or Qt cannot read it as an image.

    ValueError
      It ends in '.cutepaint' and is no file of Cute Paint, or a broken
      one.
    """
    if path.lower().endswith(PaintFile.SUFFIX):
      width, height, layers, index = PaintFile.read(path)
      filePath, imported = path, None
    else:
      image = QImage(path)
      if image.isNull():
        infoSpec = """Qt cannot read '%s' as an image."""
        raise OSError(infoSpec % path)
      layer = Layer()
      layer.setName(os.path.basename(path))
      layer.setImage(image)
      width, height = image.width(), image.height()
      layers, index = [layer], 0
      filePath, imported = None, os.path.basename(path)
    self._adopt(width, height, layers, index)
    names = (re.fullmatch(r'Layer (\d+)', one.getName()) for one in layers)
    numbers = [int(found.group(1)) for found in names if found]
    self.__layers_named__ = max([0, *numbers])
    self.__is_modified__ = False
    self.setFilePath(filePath)
    self.__imported_name__ = imported
    self.getHistory().clear()
    self.noteLayers()

  def saveFile(self, path: str) -> None:
    """
    Writes the picture to a file of Cute Paint, every layer as it is,
    and keeps the file as the picture's own.

    Raises
    ------

    OSError
      The file could not be written; the old one is as it was.
    """
    PaintFile.write(self, path)
    self.setFilePath(path)
    self.__imported_name__ = None
    self.__is_modified__ = False
    self.noteLayers()

  def exportFile(self, path: str) -> None:
    """
    Writes the picture, its visible layers drawn into one, to an image
    file of the kind its name ends in, as '.png'. The picture keeps its
    own file, and its changes count as not saved.

    Raises
    ------

    OSError
      Qt could not write the file.
    """
    if not self.flatten().save(path):
      infoSpec = """Qt could not write the picture to '%s'."""
      raise OSError(infoSpec % path)

  def flatten(self) -> QImage:
    """Gives the visible layers drawn into one image, as the canvas shows
    them, transparent where all of them are."""
    image = Layer.createImage(self.getWidth(), self.getHeight())
    painter = QPainter(image)
    for layer in self.getLayers():
      if layer.isVisible():
        across, down = layer.getOffset()
        painter.setOpacity(layer.getOpacity())
        painter.drawImage(QPointF(across, down), layer.getImage())
    painter.end()
    return image

  def takeSnapshot(self) -> Snapshot:
    """Gives the picture as it is now, with copies of its layers, which
    painting does not change."""
    layers = (*(layer.copy() for layer in self.getLayers()),)
    return (self.getWidth(), self.getHeight(), layers,
            self.getCurrentIndex())

  def beginChange(self, name: str) -> None:
    """Keeps the picture as it is for 'undo', under the name of the step
    about to change it, as 'Paintbrush'."""
    self.getHistory().record(name, self.takeSnapshot())
    self.__is_modified__ = True

  def endChange(self) -> None:
    """Tells the widgets that a step is done."""
    self.noteLayers()

  def _step(self, step: Optional[Tuple[str, Any]]) -> Optional[str]:
    """Holds the picture a step of the history gave, and gives the name
    of the step, or None when there was none."""
    if step is None:
      return None
    name, (width, height, layers, index) = step
    self._adopt(width, height, [*layers], index)
    self.__is_modified__ = True
    self.noteLayers()
    return name

  def undo(self) -> Optional[str]:
    """Undoes the latest step, and gives its name, or None when there was
    nothing to undo."""
    return self._step(self.getHistory().undo(self.takeSnapshot()))

  def redo(self) -> Optional[str]:
    """Redoes the step undone last, and gives its name, or None when
    there was nothing to redo."""
    return self._step(self.getHistory().redo(self.takeSnapshot()))

  def addLayer(self, color: Optional[QColor] = None) -> Layer:
    """Puts a new layer above the current one, filled with a color, or
    transparent when none is given, and makes it the current one."""
    self.beginChange('New Layer')
    layer = Layer.createBlank(
        self._takeName(), self.getWidth(), self.getHeight(), color)
    index = self.getCurrentIndex() + 1
    self.__picture_layers__.insert(index, layer)
    self.__current_index__ = index
    self.endChange()
    return layer

  def duplicateLayer(self) -> Layer:
    """Puts a copy of the current layer above it, and makes the copy the
    current one."""
    self.beginChange('Duplicate Layer')
    layer = self.getCurrentLayer().copy()
    layer.setName('%s copy' % layer.getName())
    index = self.getCurrentIndex() + 1
    self.__picture_layers__.insert(index, layer)
    self.__current_index__ = index
    self.endChange()
    return layer

  def removeLayer(self) -> bool:
    """Removes the current layer, and gives True, unless it is the only
    one, which stays, and False is given."""
    if len(self.getLayers()) < 2:
      return False
    self.beginChange('Delete Layer')
    index = self.getCurrentIndex()
    del self.__picture_layers__[index]
    self.__current_index__ = max(0, index - 1)
    self.endChange()
    return True

  def moveLayer(self, steps: int) -> bool:
    """Moves the current layer up, for a positive number of steps, or
    down, and gives whether it moved."""
    index = self.getCurrentIndex()
    target = min(len(self.getLayers()) - 1, max(0, index + steps))
    if target == index:
      return False
    self.beginChange('Raise Layer' if steps > 0 else 'Lower Layer')
    layers = self.__picture_layers__
    layers.insert(target, layers.pop(index))
    self.__current_index__ = target
    self.endChange()
    return True

  def mergeDown(self) -> bool:
    """Draws the current layer into the one below it, as the canvas
    shows them, removes it, and gives True; gives False for the bottom
    layer, which has nothing below it."""
    index = self.getCurrentIndex()
    if index < 1:
      return False
    self.beginChange('Merge Down')
    upper, lower = self.getLayers()[index], self.getLayers()[index - 1]
    if upper.isVisible():
      painter = QPainter(lower.getImage())
      painter.setOpacity(upper.getOpacity())
      painter.drawImage(QPointF(0, 0), upper.getImage())
      painter.end()
    del self.__picture_layers__[index]
    self.__current_index__ = index - 1
    self.endChange()
    return True

  def flattenLayers(self) -> None:
    """Draws the visible layers into one, which is then the only layer."""
    self.beginChange('Flatten Image')
    layer = Layer()
    layer.setName('Background')
    layer.setImage(self.flatten())
    self._adopt(self.getWidth(), self.getHeight(), [layer], 0)
    self.endChange()

  def renameLayer(self, name: str) -> None:
    """Gives the current layer another name."""
    self.beginChange('Rename Layer')
    self.getCurrentLayer().setName(name)
    self.endChange()

  def setLayerVisible(self, index: int, visible: bool) -> None:
    """Shows the layer at an index, or hides it."""
    self.beginChange('Show Layer' if visible else 'Hide Layer')
    self.getLayers()[index].setVisible(visible)
    self.endChange()

  def applyToCurrent(self, name: str, job: ImageJob) -> None:
    """Replaces the image of the current layer by what a function gives
    for it, as a filter, in a step of a name."""
    self.beginChange(name)
    layer = self.getCurrentLayer()
    layer.setImage(job(layer.getImage()))
    self.endChange()

  def applyToAll(self, name: str, job: ImageJob) -> None:
    """Replaces the image of every layer by what a function gives for
    it, in a step of a name. The function may change the size, as a
    turn does, but must give every layer the same size."""
    self.beginChange(name)
    images = [job(layer.getImage()) for layer in self.getLayers()]
    sizes = {(image.width(), image.height()) for image in images}
    if len(sizes) != 1:
      infoSpec = """'%s' gave the layers different sizes: %s."""
      raise ValueError(infoSpec % (name, sorted(sizes)))
    for layer, image in zip(self.getLayers(), images):
      layer.setImage(image)
    self.__picture_width__, self.__picture_height__ = sizes.pop()
    self.endChange()

  def fillCurrent(self, name: str, color: Optional[QColor]) -> None:
    """Fills the whole current layer with a color, or clears it when
    None is given."""
    self.beginChange(name)
    image = self.getCurrentLayer().getImage()
    if color is None:
      image.fill(Qt.GlobalColor.transparent)
    else:
      image.fill(color)
    self.endChange()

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
