"""
QQuickContext2DCommandBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickcontext2dcommandbuffer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickContext2DCommandBuffer to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtGui import QPainter
from . import QQuickContext2D

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRectF
  from ..QtGui import QBrush, QColor, QImage, QPainterPath, QPen, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrush = WAIT['QBrush']
  QColor = WAIT['QColor']
  QImage = WAIT['QImage']
  QPainterPath = WAIT['QPainterPath']
  QPen = WAIT['QPen']
  QRectF = WAIT['QRectF']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickContext2DCommandBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickContext2DCommandBuffer: a plain Python object
  standing in front of one C++ QQuickContext2DCommandBuffer.

  What exists
  -----------

  Every function of Qt's QQuickContext2DCommandBuffer that has a ritual and
  that Python can call so far, 51 names in all: 'reset', 'clear', 'size',
  'isEmpty', 'hasNext', 'takeNextCommand', 'takeGlobalAlpha',
  'takeGlobalCompositeOperation', 'takeStrokeStyle', 'takeFillStyle',
  'takeLineWidth', 'takeLineCap', 'takeLineJoin', 'takeMiterLimit',
  'setGlobalAlpha', 'setGlobalCompositeOperation', 'setStrokeStyle',
  'drawImage', 'takeShadowOffsetX', 'takeShadowOffsetY', 'takeShadowBlur',
  'takeShadowColor', 'updateMatrix', 'clearRect', 'fillRect', 'strokeRect',
  'fill', 'stroke', 'clip', 'setFillStyle', 'setLineWidth', 'setLineCap',
  'setLineJoin', 'setLineDash', 'setLineDashOffset', 'setMiterLimit',
  'setShadowOffsetX', 'setShadowOffsetY', 'setShadowBlur', 'setShadowColor',
  'takeMatrix', 'takeRect', 'takePath', 'takeImage', 'takeInt', 'takeBool',
  'takeReal', 'takeColor', 'takeBrush', 'makePen', 'setPainterState'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickContext2DCommandBuffer that Python can read are attributes, 21 in
  all: 'cmdIdx', 'intIdx', 'boolIdx', 'realIdx', 'rectIdx', 'colorIdx',
  'matrixIdx', 'brushIdx', 'pathIdx', 'imageIdx', 'pixmapIdx', 'commands',
  'ints', 'bools', 'reals', 'rects', 'colors', 'matrixes', 'brushes',
  'pathes', 'images'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickContext2DCommandBuffer::~QQuickContext2DCommandBuffer()': the
    destructor: Python never removes a C++ QQuickContext2DCommandBuffer.
  - Qt's 'void QQuickContext2DCommandBuffer::drawPixmap(
    QQmlRefPointer<QQuickCanvasPixmap> pixmap, const QRectF &sr, const QRectF
    &dr)': takes a type Python has no way to hand over yet.
  - Qt's 'QQmlRefPointer<QQuickCanvasPixmap>
    QQuickContext2DCommandBuffer::takePixmap()': gives a type Python has no
    way to take yet.

  What has no ritual
  ------------------

  1 of the 56 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickContext2DCommandBuffer is created at the first use, not by
    'QQuickContext2DCommandBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickContext2DCommandBuffer.
  - Each name of Qt's QQuickContext2DCommandBuffer that has no cute function
    yet, 'drawPixmap', 'replay', 'takePixmap', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickContext2D.State)
  def makePen(state: QQuickContext2D.State) -> QPen:
    """
    Calls Qt's 'QPen QQuickContext2DCommandBuffer::makePen(const
    QQuickContext2D::State &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#makePen

    Parameters
    ----------

    state : QQuickContext2D.State
      Passed on as a value: Qt reads the C++ QQuickContext2D::State, which
      stays Python's own.

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen QQuickContext2DCommandBuffer::makePen(const
    #      QQuickContext2D::State &state)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN28QQuickContext2DCommandBuffer7makePenERKN15QQuickContext'
        '2D5StateE',
        CuteMixin._valueOf(state),
    )
    from ..QtGui import QPen
    return QPen._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickContext2DCommandBuffer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickContext2DCommandBuffer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  cmdIdx = Field()
  intIdx = Field()
  boolIdx = Field()
  realIdx = Field()
  rectIdx = Field()
  colorIdx = Field()
  matrixIdx = Field()
  brushIdx = Field()
  pathIdx = Field()
  imageIdx = Field()
  pixmapIdx = Field()
  commands = Field()
  ints = Field()
  bools = Field()
  reals = Field()
  rects = Field()
  colors = Field()
  matrixes = Field()
  brushes = Field()
  pathes = Field()
  images = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cmdIdx.GET
  def _getCmdIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::cmdIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::cmdIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer6cmdIdx',
    )

  @intIdx.GET
  def _getIntIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::intIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::intIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer6intIdx',
    )

  @boolIdx.GET
  def _getBoolIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::boolIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::boolIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer7boolIdx',
    )

  @realIdx.GET
  def _getRealIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::realIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::realIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer7realIdx',
    )

  @rectIdx.GET
  def _getRectIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::rectIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::rectIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer7rectIdx',
    )

  @colorIdx.GET
  def _getColorIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::colorIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::colorIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer8colorIdx',
    )

  @matrixIdx.GET
  def _getMatrixIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::matrixIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::matrixIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer9matrixIdx',
    )

  @brushIdx.GET
  def _getBrushIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::brushIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::brushIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer8brushIdx',
    )

  @pathIdx.GET
  def _getPathIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::pathIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::pathIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer7pathIdx',
    )

  @imageIdx.GET
  def _getImageIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::imageIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::imageIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer8imageIdx',
    )

  @pixmapIdx.GET
  def _getPixmapIdx(self) -> int:
    """
    Reads Qt's data member 'int QQuickContext2DCommandBuffer::pixmapIdx'.
    """
    #  reads the data member int QQuickContext2DCommandBuffer::pixmapIdx
    return self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer9pixmapIdx',
    )

  @commands.GET
  def _getCommands(self) -> QList[QQuickContext2D.PaintCommand]:
    """
    Reads Qt's data member 'QList<QQuickContext2D::PaintCommand>
    QQuickContext2DCommandBuffer::commands' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickContext2DCommandBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QQuickContext2D::PaintCommand>
    #      QQuickContext2DCommandBuffer::commands
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer8commands',
    )
    return QList[QQuickContext2D.PaintCommand]._cuteInside(address, self)

  @ints.GET
  def _getInts(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QQuickContext2DCommandBuffer::ints' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickContext2DCommandBuffer. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<int> QQuickContext2DCommandBuffer::ints
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer4ints',
    )
    return QList[int]._cuteInside(address, self)

  @bools.GET
  def _getBools(self) -> QList['bool']:
    """
    Reads Qt's data member 'QList<bool> QQuickContext2DCommandBuffer::bools'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickContext2DCommandBuffer. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<bool> QQuickContext2DCommandBuffer::bools
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer5bools',
    )
    return QList['bool']._cuteInside(address, self)

  @reals.GET
  def _getReals(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal> QQuickContext2DCommandBuffer::reals'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickContext2DCommandBuffer. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<qreal> QQuickContext2DCommandBuffer::reals
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer5reals',
    )
    return QList[float]._cuteInside(address, self)

  @rects.GET
  def _getRects(self) -> QList[QRectF]:
    """
    Reads Qt's data member 'QList<QRectF>
    QQuickContext2DCommandBuffer::rects' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickContext2DCommandBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QRectF>
    #      QQuickContext2DCommandBuffer::rects
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer5rects',
    )
    from ..QtCore import QRectF
    return QList[QRectF]._cuteInside(address, self)

  @colors.GET
  def _getColors(self) -> QList[QColor]:
    """
    Reads Qt's data member 'QList<QColor>
    QQuickContext2DCommandBuffer::colors' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickContext2DCommandBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QColor>
    #      QQuickContext2DCommandBuffer::colors
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer6colors',
    )
    from ..QtGui import QColor
    return QList[QColor]._cuteInside(address, self)

  @matrixes.GET
  def _getMatrixes(self) -> QList[QTransform]:
    """
    Reads Qt's data member 'QList<QTransform>
    QQuickContext2DCommandBuffer::matrixes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickContext2DCommandBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QTransform>
    #      QQuickContext2DCommandBuffer::matrixes
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer8matrixes',
    )
    from ..QtGui import QTransform
    return QList[QTransform]._cuteInside(address, self)

  @brushes.GET
  def _getBrushes(self) -> QList[QBrush]:
    """
    Reads Qt's data member 'QList<QBrush>
    QQuickContext2DCommandBuffer::brushes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickContext2DCommandBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QBrush>
    #      QQuickContext2DCommandBuffer::brushes
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer7brushes',
    )
    from ..QtGui import QBrush
    return QList[QBrush]._cuteInside(address, self)

  @pathes.GET
  def _getPathes(self) -> QList[QPainterPath]:
    """
    Reads Qt's data member 'QList<QPainterPath>
    QQuickContext2DCommandBuffer::pathes' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickContext2DCommandBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QPainterPath>
    #      QQuickContext2DCommandBuffer::pathes
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer6pathes',
    )
    from ..QtGui import QPainterPath
    return QList[QPainterPath]._cuteInside(address, self)

  @images.GET
  def _getImages(self) -> QList[QImage]:
    """
    Reads Qt's data member 'QList<QImage>
    QQuickContext2DCommandBuffer::images' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickContext2DCommandBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QImage>
    #      QQuickContext2DCommandBuffer::images
    address = self.uglySide.call(
        'ritual_get_28QQuickContext2DCommandBuffer6images',
    )
    from ..QtGui import QImage
    return QList[QImage]._cuteInside(address, self)

  def size(self) -> int:
    """
    Calls Qt's 'int QQuickContext2DCommandBuffer::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#size
    """
    #  int QQuickContext2DCommandBuffer::size() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickContext2DCommandBuffer4sizeEv',
    )

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QQuickContext2DCommandBuffer::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#isEmpty
    """
    #  bool QQuickContext2DCommandBuffer::isEmpty() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickContext2DCommandBuffer7isEmptyEv',
    )

  def hasNext(self) -> bool:
    """
    Calls Qt's 'bool QQuickContext2DCommandBuffer::hasNext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#hasNext
    """
    #  bool QQuickContext2DCommandBuffer::hasNext() const
    return self.uglySide.call(
        'ritual_ZNK28QQuickContext2DCommandBuffer7hasNextEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cmdIdx.SET
  def _setCmdIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::cmdIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cmdIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::cmdIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer6cmdIdx', value,
    )

  @intIdx.SET
  def _setIntIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::intIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('intIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::intIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer6intIdx', value,
    )

  @boolIdx.SET
  def _setBoolIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::boolIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('boolIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::boolIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer7boolIdx', value,
    )

  @realIdx.SET
  def _setRealIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::realIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('realIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::realIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer7realIdx', value,
    )

  @rectIdx.SET
  def _setRectIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::rectIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rectIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::rectIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer7rectIdx', value,
    )

  @colorIdx.SET
  def _setColorIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::colorIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('colorIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::colorIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer8colorIdx', value,
    )

  @matrixIdx.SET
  def _setMatrixIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::matrixIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('matrixIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::matrixIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer9matrixIdx', value,
    )

  @brushIdx.SET
  def _setBrushIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::brushIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('brushIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::brushIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer8brushIdx', value,
    )

  @pathIdx.SET
  def _setPathIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::pathIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pathIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::pathIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer7pathIdx', value,
    )

  @imageIdx.SET
  def _setImageIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::imageIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('imageIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::imageIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer8imageIdx', value,
    )

  @pixmapIdx.SET
  def _setPixmapIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickContext2DCommandBuffer::pixmapIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pixmapIdx', value, int)
    #  writes the data member int QQuickContext2DCommandBuffer::pixmapIdx
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer9pixmapIdx', value,
    )

  @commands.SET
  def _setCommands(self, value: QList[QQuickContext2D.PaintCommand]) -> None:
    """
    Writes Qt's data member 'QList<QQuickContext2D::PaintCommand>
    QQuickContext2DCommandBuffer::commands'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickContext2D.PaintCommand](value)
    if not isinstance(value, QList[QQuickContext2D.PaintCommand]):
      raise TypeException(
          'commands', value, QList[QQuickContext2D.PaintCommand])
    #  writes the data member QList<QQuickContext2D::PaintCommand>
    #      QQuickContext2DCommandBuffer::commands
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer8commands',
        self._valueOf(value),
    )

  @ints.SET
  def _setInts(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QQuickContext2DCommandBuffer::ints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('ints', value, QList[int])
    #  writes the data member QList<int> QQuickContext2DCommandBuffer::ints
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer4ints',
        self._valueOf(value),
    )

  @bools.SET
  def _setBools(self, value: QList['bool']) -> None:
    """
    Writes Qt's data member 'QList<bool>
    QQuickContext2DCommandBuffer::bools'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['bool'](value)
    if not isinstance(value, QList['bool']):
      raise TypeException('bools', value, QList['bool'])
    #  writes the data member QList<bool> QQuickContext2DCommandBuffer::bools
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer5bools',
        self._valueOf(value),
    )

  @reals.SET
  def _setReals(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    QQuickContext2DCommandBuffer::reals'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('reals', value, QList[float])
    #  writes the data member QList<qreal>
    #      QQuickContext2DCommandBuffer::reals
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer5reals',
        self._valueOf(value),
    )

  @rects.SET
  def _setRects(self, value: QList[QRectF]) -> None:
    """
    Writes Qt's data member 'QList<QRectF>
    QQuickContext2DCommandBuffer::rects'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if isinstance(value, (list, tuple)):
      value = QList[QRectF](value)
    if not isinstance(value, QList[QRectF]):
      raise TypeException('rects', value, QList[QRectF])
    #  writes the data member QList<QRectF>
    #      QQuickContext2DCommandBuffer::rects
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer5rects',
        self._valueOf(value),
    )

  @colors.SET
  def _setColors(self, value: QList[QColor]) -> None:
    """
    Writes Qt's data member 'QList<QColor>
    QQuickContext2DCommandBuffer::colors'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if isinstance(value, (list, tuple)):
      value = QList[QColor](value)
    if not isinstance(value, QList[QColor]):
      raise TypeException('colors', value, QList[QColor])
    #  writes the data member QList<QColor>
    #      QQuickContext2DCommandBuffer::colors
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer6colors',
        self._valueOf(value),
    )

  @matrixes.SET
  def _setMatrixes(self, value: QList[QTransform]) -> None:
    """
    Writes Qt's data member 'QList<QTransform>
    QQuickContext2DCommandBuffer::matrixes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if isinstance(value, (list, tuple)):
      value = QList[QTransform](value)
    if not isinstance(value, QList[QTransform]):
      raise TypeException('matrixes', value, QList[QTransform])
    #  writes the data member QList<QTransform>
    #      QQuickContext2DCommandBuffer::matrixes
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer8matrixes',
        self._valueOf(value),
    )

  @brushes.SET
  def _setBrushes(self, value: QList[QBrush]) -> None:
    """
    Writes Qt's data member 'QList<QBrush>
    QQuickContext2DCommandBuffer::brushes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if isinstance(value, (list, tuple)):
      value = QList[QBrush](value)
    if not isinstance(value, QList[QBrush]):
      raise TypeException('brushes', value, QList[QBrush])
    #  writes the data member QList<QBrush>
    #      QQuickContext2DCommandBuffer::brushes
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer7brushes',
        self._valueOf(value),
    )

  @pathes.SET
  def _setPathes(self, value: QList[QPainterPath]) -> None:
    """
    Writes Qt's data member 'QList<QPainterPath>
    QQuickContext2DCommandBuffer::pathes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if isinstance(value, (list, tuple)):
      value = QList[QPainterPath](value)
    if not isinstance(value, QList[QPainterPath]):
      raise TypeException('pathes', value, QList[QPainterPath])
    #  writes the data member QList<QPainterPath>
    #      QQuickContext2DCommandBuffer::pathes
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer6pathes',
        self._valueOf(value),
    )

  @images.SET
  def _setImages(self, value: QList[QImage]) -> None:
    """
    Writes Qt's data member 'QList<QImage>
    QQuickContext2DCommandBuffer::images'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if isinstance(value, (list, tuple)):
      value = QList[QImage](value)
    if not isinstance(value, QList[QImage]):
      raise TypeException('images', value, QList[QImage])
    #  writes the data member QList<QImage>
    #      QQuickContext2DCommandBuffer::images
    self.uglySide.call(
        'ritual_set_28QQuickContext2DCommandBuffer6images',
        self._valueOf(value),
    )

  @overload(float)
  def setGlobalAlpha(self, alpha: float) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setGlobalAlpha(qreal
    alpha)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setGlobalAlpha

    Parameters
    ----------

    alpha : float
      Passed on as it is.
    """
    #  void QQuickContext2DCommandBuffer::setGlobalAlpha(qreal alpha)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer14setGlobalAlphaEd', alpha,
    )

  @overload(QPainter.CompositionMode)
  def setGlobalCompositeOperation(
      self,
      cm: QPainter.CompositionMode,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickContext2DCommandBuffer::setGlobalCompositeOperation(QPainter::
    CompositionMode cm)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html

    Parameters
    ----------

    cm : QPainter.CompositionMode
      Passed on as its number.
    """
    #  void QQuickContext2DCommandBuffer::setGlobalCompositeOperation(
    #      QPainter::CompositionMode cm)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer27setGlobalCompositeOperati'
        'onEN8QPainter15CompositionModeE',
        cm.value,
    )

  @overload(QBrush)
  @overload(QBrush, bool)
  @overload(QBrush, bool, bool)
  def setStrokeStyle(
      self,
      style: QBrush,
      repeatX: bool = False,
      repeatY: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setStrokeStyle(const
    QBrush &style, bool repeatX, bool repeatY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setStrokeStyle

    Parameters
    ----------

    style : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    repeatX : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    repeatY : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickContext2DCommandBuffer::setStrokeStyle(const QBrush &style,
    #      bool repeatX, bool repeatY)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer14setStrokeStyleERK6QBrushb'
        'b',
        self._valueOf(style), repeatX, repeatY,
    )

  @overload(QBrush)
  @overload(QBrush, bool)
  @overload(QBrush, bool, bool)
  def setFillStyle(
      self,
      style: QBrush,
      repeatX: bool = False,
      repeatY: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setFillStyle(const QBrush
    &style, bool repeatX, bool repeatY)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setFillStyle

    Parameters
    ----------

    style : QBrush
      Passed on as a value: Qt reads the C++ QBrush, which stays Python's
      own.

    repeatX : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    repeatY : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickContext2DCommandBuffer::setFillStyle(const QBrush &style,
    #      bool repeatX, bool repeatY)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer12setFillStyleERK6QBrushbb',
        self._valueOf(style), repeatX, repeatY,
    )

  @overload(float)
  def setLineWidth(self, w: float) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setLineWidth(qreal w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setLineWidth

    Parameters
    ----------

    w : float
      Passed on as it is.
    """
    #  void QQuickContext2DCommandBuffer::setLineWidth(qreal w)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer12setLineWidthEd', w,
    )

  @overload(Qt.PenCapStyle)
  def setLineCap(self, cap: Qt.PenCapStyle) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setLineCap(Qt::PenCapStyle
    cap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setLineCap

    Parameters
    ----------

    cap : Qt.PenCapStyle
      Passed on as its number.
    """
    #  void QQuickContext2DCommandBuffer::setLineCap(Qt::PenCapStyle cap)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer10setLineCapEN2Qt11PenCapSt'
        'yleE',
        cap.value,
    )

  @overload(Qt.PenJoinStyle)
  def setLineJoin(self, join: Qt.PenJoinStyle) -> None:
    """
    Calls Qt's 'void
    QQuickContext2DCommandBuffer::setLineJoin(Qt::PenJoinStyle join)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setLineJoin

    Parameters
    ----------

    join : Qt.PenJoinStyle
      Passed on as its number.
    """
    #  void QQuickContext2DCommandBuffer::setLineJoin(Qt::PenJoinStyle join)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer11setLineJoinEN2Qt12PenJoin'
        'StyleE',
        join.value,
    )

  @overload(QList[float])
  def setLineDash(self, pattern: QList[float]) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setLineDash(const
    QList<qreal> &pattern)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setLineDash

    Parameters
    ----------

    pattern : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuickContext2DCommandBuffer::setLineDash(const QList<qreal>
    #      &pattern)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer11setLineDashERK5QListIdE',
        self._valueOf(pattern),
    )

  @overload(float)
  def setLineDashOffset(self, offset: float) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setLineDashOffset(qreal
    offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html

    Parameters
    ----------

    offset : float
      Passed on as it is.
    """
    #  void QQuickContext2DCommandBuffer::setLineDashOffset(qreal offset)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer17setLineDashOffsetEd',
        offset,
    )

  @overload(float)
  def setMiterLimit(self, limit: float) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setMiterLimit(qreal
    limit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setMiterLimit

    Parameters
    ----------

    limit : float
      Passed on as it is.
    """
    #  void QQuickContext2DCommandBuffer::setMiterLimit(qreal limit)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer13setMiterLimitEd', limit,
    )

  @overload(float)
  def setShadowOffsetX(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setShadowOffsetX(qreal
    x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setShadowOffsetX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickContext2DCommandBuffer::setShadowOffsetX(qreal x)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer16setShadowOffsetXEd', x,
    )

  @overload(float)
  def setShadowOffsetY(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setShadowOffsetY(qreal
    y)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setShadowOffsetY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickContext2DCommandBuffer::setShadowOffsetY(qreal y)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer16setShadowOffsetYEd', y,
    )

  @overload(float)
  def setShadowBlur(self, b: float) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setShadowBlur(qreal b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setShadowBlur

    Parameters
    ----------

    b : float
      Passed on as it is.
    """
    #  void QQuickContext2DCommandBuffer::setShadowBlur(qreal b)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer13setShadowBlurEd', b,
    )

  @overload(QColor)
  def setShadowColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setShadowColor(const
    QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setShadowColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QQuickContext2DCommandBuffer::setShadowColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer14setShadowColorERK6QColor',
        self._valueOf(color),
    )

  @overload(QPainter, QQuickContext2D.State, QPen)
  @overload(NoneType, QQuickContext2D.State, QPen)
  def setPainterState(
      self,
      painter: Optional[QPainter],
      state: QQuickContext2D.State,
      pen: QPen,
  ) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::setPainterState(QPainter
    *painter, const QQuickContext2D::State &state, const QPen &pen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#setPainterState

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    state : QQuickContext2D.State
      Passed on as a value: Qt reads the C++ QQuickContext2D::State, which
      stays Python's own.

    pen : QPen
      Passed on as a value: Qt reads the C++ QPen, which stays Python's own.
    """
    #  void QQuickContext2DCommandBuffer::setPainterState(QPainter *painter,
    #      const QQuickContext2D::State &state, const QPen &pen)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer15setPainterStateEP8QPainte'
        'rRKN15QQuickContext2D5StateERK4QPen',
        self._addressOf(painter), self._valueOf(state), self._valueOf(pen),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickContext2DCommandBuffer::QQuickContext2DCommandBuffer()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html
    """
    #  QQuickContext2DCommandBuffer::QQuickContext2DCommandBuffer()
    self._noteCreation(
        QQuickContext2DCommandBuffer, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN28QQuickContext2DCommandBufferC1Ev',
        ))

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

  def reset(self) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#reset
    """
    #  void QQuickContext2DCommandBuffer::reset()
    self.uglySide.call('ritual_ZN28QQuickContext2DCommandBuffer5resetEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#clear
    """
    #  void QQuickContext2DCommandBuffer::clear()
    self.uglySide.call('ritual_ZN28QQuickContext2DCommandBuffer5clearEv')

  def takeNextCommand(self) -> QQuickContext2D.PaintCommand:
    """
    Calls Qt's 'QQuickContext2D::PaintCommand
    QQuickContext2DCommandBuffer::takeNextCommand()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeNextCommand

    Returns
    -------

    QQuickContext2D.PaintCommand
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickContext2D.PaintCommand(number)' gives.
    """
    #  QQuickContext2D::PaintCommand
    #      QQuickContext2DCommandBuffer::takeNextCommand()
    return QQuickContext2D.PaintCommand(self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer15takeNextCommandEv',
    ))

  def takeGlobalAlpha(self) -> float:
    """
    Calls Qt's 'qreal QQuickContext2DCommandBuffer::takeGlobalAlpha()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeGlobalAlpha
    """
    #  qreal QQuickContext2DCommandBuffer::takeGlobalAlpha()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer15takeGlobalAlphaEv',
    )

  def takeGlobalCompositeOperation(self) -> QPainter.CompositionMode:
    """
    Calls Qt's 'QPainter::CompositionMode
    QQuickContext2DCommandBuffer::takeGlobalCompositeOperation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html

    Returns
    -------

    QPainter.CompositionMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPainter.CompositionMode(number)' gives.
    """
    #  QPainter::CompositionMode
    #      QQuickContext2DCommandBuffer::takeGlobalCompositeOperation()
    return QPainter.CompositionMode(self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer28takeGlobalCompositeOperat'
        'ionEv',
    ))

  def takeStrokeStyle(self) -> QBrush:
    """
    Calls Qt's 'QBrush QQuickContext2DCommandBuffer::takeStrokeStyle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeStrokeStyle

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QQuickContext2DCommandBuffer::takeStrokeStyle()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer15takeStrokeStyleEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def takeFillStyle(self) -> QBrush:
    """
    Calls Qt's 'QBrush QQuickContext2DCommandBuffer::takeFillStyle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeFillStyle

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QQuickContext2DCommandBuffer::takeFillStyle()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer13takeFillStyleEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  def takeLineWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickContext2DCommandBuffer::takeLineWidth()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeLineWidth
    """
    #  qreal QQuickContext2DCommandBuffer::takeLineWidth()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer13takeLineWidthEv',
    )

  def takeLineCap(self) -> Qt.PenCapStyle:
    """
    Calls Qt's 'Qt::PenCapStyle QQuickContext2DCommandBuffer::takeLineCap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeLineCap

    Returns
    -------

    Qt.PenCapStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.PenCapStyle(number)'
      gives.
    """
    #  Qt::PenCapStyle QQuickContext2DCommandBuffer::takeLineCap()
    return Qt.PenCapStyle(self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer11takeLineCapEv',
    ))

  def takeLineJoin(self) -> Qt.PenJoinStyle:
    """
    Calls Qt's 'Qt::PenJoinStyle
    QQuickContext2DCommandBuffer::takeLineJoin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeLineJoin

    Returns
    -------

    Qt.PenJoinStyle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.PenJoinStyle(number)'
      gives.
    """
    #  Qt::PenJoinStyle QQuickContext2DCommandBuffer::takeLineJoin()
    return Qt.PenJoinStyle(self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer12takeLineJoinEv',
    ))

  def takeMiterLimit(self) -> float:
    """
    Calls Qt's 'qreal QQuickContext2DCommandBuffer::takeMiterLimit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeMiterLimit
    """
    #  qreal QQuickContext2DCommandBuffer::takeMiterLimit()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer14takeMiterLimitEv',
    )

  @overload(QImage, QRectF, QRectF)
  def drawImage(self, image: QImage, sr: QRectF, dr: QRectF) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::drawImage(const QImage
    &image, const QRectF &sr, const QRectF &dr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#drawImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    sr : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    dr : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickContext2DCommandBuffer::drawImage(const QImage &image,
    #      const QRectF &sr, const QRectF &dr)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer9drawImageERK6QImageRK6QRec'
        'tFS5_',
        self._valueOf(image), self._valueOf(sr), self._valueOf(dr),
    )

  def takeShadowOffsetX(self) -> float:
    """
    Calls Qt's 'qreal QQuickContext2DCommandBuffer::takeShadowOffsetX()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html
    """
    #  qreal QQuickContext2DCommandBuffer::takeShadowOffsetX()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer17takeShadowOffsetXEv',
    )

  def takeShadowOffsetY(self) -> float:
    """
    Calls Qt's 'qreal QQuickContext2DCommandBuffer::takeShadowOffsetY()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html
    """
    #  qreal QQuickContext2DCommandBuffer::takeShadowOffsetY()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer17takeShadowOffsetYEv',
    )

  def takeShadowBlur(self) -> float:
    """
    Calls Qt's 'qreal QQuickContext2DCommandBuffer::takeShadowBlur()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeShadowBlur
    """
    #  qreal QQuickContext2DCommandBuffer::takeShadowBlur()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer14takeShadowBlurEv',
    )

  def takeShadowColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickContext2DCommandBuffer::takeShadowColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeShadowColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickContext2DCommandBuffer::takeShadowColor()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer15takeShadowColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @overload(QTransform)
  def updateMatrix(self, matrix: QTransform) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::updateMatrix(const
    QTransform &matrix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#updateMatrix

    Parameters
    ----------

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QQuickContext2DCommandBuffer::updateMatrix(const QTransform
    #      &matrix)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer12updateMatrixERK10QTransfo'
        'rm',
        self._valueOf(matrix),
    )

  @overload(QRectF)
  def clearRect(self, r: QRectF) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::clearRect(const QRectF
    &r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#clearRect

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickContext2DCommandBuffer::clearRect(const QRectF &r)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer9clearRectERK6QRectF',
        self._valueOf(r),
    )

  @overload(QRectF)
  def fillRect(self, r: QRectF) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::fillRect(const QRectF
    &r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#fillRect

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickContext2DCommandBuffer::fillRect(const QRectF &r)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer8fillRectERK6QRectF',
        self._valueOf(r),
    )

  @overload(QRectF)
  def strokeRect(self, r: QRectF) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::strokeRect(const QRectF
    &r)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#strokeRect

    Parameters
    ----------

    r : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickContext2DCommandBuffer::strokeRect(const QRectF &r)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer10strokeRectERK6QRectF',
        self._valueOf(r),
    )

  @overload(QPainterPath)
  def fill(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::fill(const QPainterPath
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#fill

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QQuickContext2DCommandBuffer::fill(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer4fillERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(QPainterPath)
  def stroke(self, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::stroke(const QPainterPath
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#stroke

    Parameters
    ----------

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QQuickContext2DCommandBuffer::stroke(const QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer6strokeERK12QPainterPath',
        self._valueOf(path),
    )

  @overload(bool, QPainterPath)
  def clip(self, enabled: bool, path: QPainterPath) -> None:
    """
    Calls Qt's 'void QQuickContext2DCommandBuffer::clip(bool enabled, const
    QPainterPath &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#clip

    Parameters
    ----------

    enabled : bool
      Passed on as it is.

    path : QPainterPath
      Passed on as a value: Qt reads the C++ QPainterPath, which stays
      Python's own.
    """
    #  void QQuickContext2DCommandBuffer::clip(bool enabled, const
    #      QPainterPath &path)
    self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer4clipEbRK12QPainterPath',
        enabled, self._valueOf(path),
    )

  def takeMatrix(self) -> QTransform:
    """
    Calls Qt's 'QTransform QQuickContext2DCommandBuffer::takeMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeMatrix

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QQuickContext2DCommandBuffer::takeMatrix()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer10takeMatrixEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def takeRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickContext2DCommandBuffer::takeRect()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickContext2DCommandBuffer::takeRect()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer8takeRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def takePath(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QQuickContext2DCommandBuffer::takePath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takePath

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QQuickContext2DCommandBuffer::takePath()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer8takePathEv',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def takeImage(self) -> QImage:
    """
    Calls Qt's 'const QImage &QQuickContext2DCommandBuffer::takeImage()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  const QImage &QQuickContext2DCommandBuffer::takeImage()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer9takeImageEv',
    )
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def takeInt(self) -> int:
    """
    Calls Qt's 'int QQuickContext2DCommandBuffer::takeInt()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeInt
    """
    #  int QQuickContext2DCommandBuffer::takeInt()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer7takeIntEv',
    )

  def takeBool(self) -> bool:
    """
    Calls Qt's 'bool QQuickContext2DCommandBuffer::takeBool()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeBool
    """
    #  bool QQuickContext2DCommandBuffer::takeBool()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer8takeBoolEv',
    )

  def takeReal(self) -> float:
    """
    Calls Qt's 'qreal QQuickContext2DCommandBuffer::takeReal()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeReal
    """
    #  qreal QQuickContext2DCommandBuffer::takeReal()
    return self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer8takeRealEv',
    )

  def takeColor(self) -> QColor:
    """
    Calls Qt's 'QColor QQuickContext2DCommandBuffer::takeColor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QQuickContext2DCommandBuffer::takeColor()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer9takeColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def takeBrush(self) -> QBrush:
    """
    Calls Qt's 'QBrush QQuickContext2DCommandBuffer::takeBrush()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickcontext2dcommandbuffer.html#takeBrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QQuickContext2DCommandBuffer::takeBrush()
    address = self.uglySide.call(
        'ritual_ZN28QQuickContext2DCommandBuffer9takeBrushEv',
    )
    from ..QtGui import QBrush
    return QBrush._cuteOwning(address)

  @staticmethod
  def drawPixmap(*__, **_) -> Never:
    """
    Qt's 'void QQuickContext2DCommandBuffer::drawPixmap(
    QQmlRefPointer<QQuickCanvasPixmap> pixmap, const QRectF &sr, const QRectF
    &dr)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQuickContext2DCommandBuffer.drawPixmap' has no cute function "
        "yet. Qt's 'void "
        "QQuickContext2DCommandBuffer::drawPixmap(QQmlRefPointer<QQuickCanva"
        "sPixmap> pixmap, const QRectF &sr, const QRectF &dr)': takes a "
        "type Python has no way to hand over yet.")

  @staticmethod
  def replay(*__, **_) -> Never:
    """
    Qt's 'void QQuickContext2DCommandBuffer::replay(QPainter *painter,
    QQuickContext2D::State &state, const QVector2D &scaleFactor)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'fillRectShadow'.
    """
    raise NotImplementedError(
        "'QQuickContext2DCommandBuffer.replay' has no cute function yet. "
        "Qt's 'void QQuickContext2DCommandBuffer::replay(QPainter *painter, "
        "QQuickContext2D::State &state, const QVector2D &scaleFactor)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'fillRectShadow'.")

  @staticmethod
  def takePixmap(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQuickCanvasPixmap>
    QQuickContext2DCommandBuffer::takePixmap()': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQuickContext2DCommandBuffer.takePixmap' has no cute function "
        "yet. Qt's 'QQmlRefPointer<QQuickCanvasPixmap> "
        "QQuickContext2DCommandBuffer::takePixmap()': gives a type Python "
        "has no way to take yet.")
