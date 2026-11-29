"""
QSGSoftwareInternalRectangleNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgsoftwareinternalrectanglenode_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QSGSoftwareInternalRectangleNode to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QSGInternalRectangleNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect, QRectF
  from ..QtGui import QColor, QPainter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QPainter = WAIT['QPainter']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGSoftwareInternalRectangleNode(QSGInternalRectangleNode):
  """
  The cute side of Qt's QSGSoftwareInternalRectangleNode: a plain Python
  object standing in front of one C++ QSGSoftwareInternalRectangleNode.

  It is built on the cute 'QSGInternalRectangleNode', as Qt's
  QSGSoftwareInternalRectangleNode is built on Qt's QSGInternalRectangleNode,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGSoftwareInternalRectangleNode that has a ritual
  and that Python can call so far, 23 names in all: 'setRect', 'setColor',
  'setPenColor', 'setPenWidth', 'setGradientVertical', 'setRadius',
  'setTopLeftRadius', 'setTopRightRadius', 'setBottomLeftRadius',
  'setBottomRightRadius', 'resetTopLeftRadius', 'resetTopRightRadius',
  'resetBottomLeftRadius', 'resetBottomRightRadius', 'setAntialiasing',
  'setAligned', 'update', 'paint', 'isOpaque', 'rect', 'paintRectangle',
  'paintRectangleIndividualCorners', 'generateCornerPixmap'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QSGSoftwareInternalRectangleNode that Python
  can read are attributes, 19 in all: 'm_rect', 'm_color', 'm_penColor',
  'm_penWidth', 'm_radius', 'm_topLeftRadius', 'm_topRightRadius',
  'm_bottomLeftRadius', 'm_bottomRightRadius', 'm_pen', 'm_brush',
  'm_cornerPixmap', 'm_devicePixelRatio', 'm_vertical',
  'm_cornerPixmapIsDirty', 'm_isTopLeftRadiusSet', 'm_isTopRightRadiusSet',
  'm_isBottomLeftRadiusSet', 'm_isBottomRightRadiusSet'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QSGSoftwareInternalRectangleNode::setGradientStops(const
    QGradientStops &stops)': names 'QGradientStops', which has no cute class
    yet.

  What has no ritual
  ------------------

  1 of the 25 functions Qt declares: 1 leans on
  'QSGSoftwareInternalRectangleNode.

  What to expect
  --------------

  - The C++ QSGSoftwareInternalRectangleNode is created at the first use, not
    by 'QSGSoftwareInternalRectangleNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGSoftwareInternalRectangleNode.
  - Each name of Qt's QSGSoftwareInternalRectangleNode that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGSoftwareInternalRectangleNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGSoftwareInternalRectangleNode, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rect = Field()
  m_color = Field()
  m_penColor = Field()
  m_penWidth = Field()
  m_radius = Field()
  m_topLeftRadius = Field()
  m_topRightRadius = Field()
  m_bottomLeftRadius = Field()
  m_bottomRightRadius = Field()
  m_pen = Field()
  m_brush = Field()
  m_cornerPixmap = Field()
  m_devicePixelRatio = Field()
  m_vertical = Field()
  m_cornerPixmapIsDirty = Field()
  m_isTopLeftRadiusSet = Field()
  m_isTopRightRadiusSet = Field()
  m_isBottomLeftRadiusSet = Field()
  m_isBottomRightRadiusSet = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.GET
  def _getM_rect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QSGSoftwareInternalRectangleNode::m_rect'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareInternalRectangleNode. It keeps this
    object alive while it is held.
    """
    #  reads the data member QRect QSGSoftwareInternalRectangleNode::m_rect
    address = self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode6m_rect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QSGSoftwareInternalRectangleNode::m_color'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareInternalRectangleNode. It keeps this
    object alive while it is held.
    """
    #  reads the data member QColor QSGSoftwareInternalRectangleNode::m_color
    address = self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_penColor.GET
  def _getM_penColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QSGSoftwareInternalRectangleNode::m_penColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareInternalRectangleNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QColor
    #      QSGSoftwareInternalRectangleNode::m_penColor
    address = self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode10m_penColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_penWidth.GET
  def _getM_penWidth(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_penWidth'.
    """
    #  reads the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_penWidth
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode10m_penWidth',
    )

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_radius'.
    """
    #  reads the data member qreal QSGSoftwareInternalRectangleNode::m_radius
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode8m_radius',
    )

  @m_topLeftRadius.GET
  def _getM_topLeftRadius(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_topLeftRadius'.
    """
    #  reads the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_topLeftRadius
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode15m_topLeftRadius',
    )

  @m_topRightRadius.GET
  def _getM_topRightRadius(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_topRightRadius'.
    """
    #  reads the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_topRightRadius
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode16m_topRightRadius',
    )

  @m_bottomLeftRadius.GET
  def _getM_bottomLeftRadius(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_bottomLeftRadius'.
    """
    #  reads the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_bottomLeftRadius
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode18m_bottomLeftRadius',
    )

  @m_bottomRightRadius.GET
  def _getM_bottomRightRadius(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_bottomRightRadius'.
    """
    #  reads the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_bottomRightRadius
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode19m_bottomRightRadius',
    )

  @m_pen.GET
  def _getM_pen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QSGSoftwareInternalRectangleNode::m_pen' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareInternalRectangleNode. It keeps this
    object alive while it is held.
    """
    #  reads the data member QPen QSGSoftwareInternalRectangleNode::m_pen
    address = self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode5m_pen',
    )
    from ..QtGui import QPen
    return QPen._cuteInside(address, self)

  @m_brush.GET
  def _getM_brush(self) -> QBrush:
    """
    Reads Qt's data member 'QBrush QSGSoftwareInternalRectangleNode::m_brush'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QSGSoftwareInternalRectangleNode. It keeps this
    object alive while it is held.
    """
    #  reads the data member QBrush QSGSoftwareInternalRectangleNode::m_brush
    address = self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode7m_brush',
    )
    from ..QtGui import QBrush
    return QBrush._cuteInside(address, self)

  @m_cornerPixmap.GET
  def _getM_cornerPixmap(self) -> QPixmap:
    """
    Reads Qt's data member 'QPixmap
    QSGSoftwareInternalRectangleNode::m_cornerPixmap' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSGSoftwareInternalRectangleNode. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPixmap
    #      QSGSoftwareInternalRectangleNode::m_cornerPixmap
    address = self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode14m_cornerPixmap',
    )
    from ..QtGui import QPixmap
    return QPixmap._cuteInside(address, self)

  @m_devicePixelRatio.GET
  def _getM_devicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_devicePixelRatio'.
    """
    #  reads the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_devicePixelRatio
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode18m_devicePixelRatio',
    )

  @m_vertical.GET
  def _getM_vertical(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_vertical'.
    """
    #  reads the data member uint
    #      QSGSoftwareInternalRectangleNode::m_vertical
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode10m_vertical',
    )

  @m_cornerPixmapIsDirty.GET
  def _getM_cornerPixmapIsDirty(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_cornerPixmapIsDirty'.
    """
    #  reads the data member uint
    #      QSGSoftwareInternalRectangleNode::m_cornerPixmapIsDirty
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode21m_cornerPixmapIsDir'
        'ty',
    )

  @m_isTopLeftRadiusSet.GET
  def _getM_isTopLeftRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isTopLeftRadiusSet'.
    """
    #  reads the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isTopLeftRadiusSet
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode20m_isTopLeftRadiusSe'
        't',
    )

  @m_isTopRightRadiusSet.GET
  def _getM_isTopRightRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isTopRightRadiusSet'.
    """
    #  reads the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isTopRightRadiusSet
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode21m_isTopRightRadiusS'
        'et',
    )

  @m_isBottomLeftRadiusSet.GET
  def _getM_isBottomLeftRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isBottomLeftRadiusSet'.
    """
    #  reads the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isBottomLeftRadiusSet
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode23m_isBottomLeftRadiu'
        'sSet',
    )

  @m_isBottomRightRadiusSet.GET
  def _getM_isBottomRightRadiusSet(self) -> int:
    """
    Reads Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isBottomRightRadiusSet'.
    """
    #  reads the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isBottomRightRadiusSet
    return self.uglySide.call(
        'ritual_get_32QSGSoftwareInternalRectangleNode24m_isBottomRightRadi'
        'usSet',
    )

  def isOpaque(self) -> bool:
    """
    Calls Qt's 'bool QSGSoftwareInternalRectangleNode::isOpaque() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#isOpaque
    """
    #  bool QSGSoftwareInternalRectangleNode::isOpaque() const
    return self.uglySide.call(
        'ritual_ZNK32QSGSoftwareInternalRectangleNode8isOpaqueEv',
    )

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QSGSoftwareInternalRectangleNode::rect() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QSGSoftwareInternalRectangleNode::rect() const
    address = self.uglySide.call(
        'ritual_ZNK32QSGSoftwareInternalRectangleNode4rectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rect.SET
  def _setM_rect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QSGSoftwareInternalRectangleNode::m_rect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_rect', value, QRect)
    #  writes the data member QRect QSGSoftwareInternalRectangleNode::m_rect
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode6m_rect',
        self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QSGSoftwareInternalRectangleNode::m_color'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor
    #      QSGSoftwareInternalRectangleNode::m_color
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode7m_color',
        self._valueOf(value),
    )

  @m_penColor.SET
  def _setM_penColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QSGSoftwareInternalRectangleNode::m_penColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_penColor', value, QColor)
    #  writes the data member QColor
    #      QSGSoftwareInternalRectangleNode::m_penColor
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode10m_penColor',
        self._valueOf(value),
    )

  @m_penWidth.SET
  def _setM_penWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_penWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_penWidth', value, int, float)
    #  writes the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_penWidth
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode10m_penWidth', value,
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_radius'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_radius
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode8m_radius', value,
    )

  @m_topLeftRadius.SET
  def _setM_topLeftRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_topLeftRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_topLeftRadius', value, int, float)
    #  writes the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_topLeftRadius
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode15m_topLeftRadius',
        value,
    )

  @m_topRightRadius.SET
  def _setM_topRightRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_topRightRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_topRightRadius', value, int, float)
    #  writes the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_topRightRadius
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode16m_topRightRadius',
        value,
    )

  @m_bottomLeftRadius.SET
  def _setM_bottomLeftRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_bottomLeftRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottomLeftRadius', value, int, float)
    #  writes the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_bottomLeftRadius
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode18m_bottomLeftRadius',
        value,
    )

  @m_bottomRightRadius.SET
  def _setM_bottomRightRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_bottomRightRadius'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottomRightRadius', value, int, float)
    #  writes the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_bottomRightRadius
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode19m_bottomRightRadius',
        value,
    )

  @m_pen.SET
  def _setM_pen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QSGSoftwareInternalRectangleNode::m_pen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPen
    if not isinstance(value, QPen):
      raise TypeException('m_pen', value, QPen)
    #  writes the data member QPen QSGSoftwareInternalRectangleNode::m_pen
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode5m_pen',
        self._valueOf(value),
    )

  @m_brush.SET
  def _setM_brush(self, value: QBrush) -> None:
    """
    Writes Qt's data member 'QBrush
    QSGSoftwareInternalRectangleNode::m_brush'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QBrush
    if not isinstance(value, QBrush):
      raise TypeException('m_brush', value, QBrush)
    #  writes the data member QBrush
    #      QSGSoftwareInternalRectangleNode::m_brush
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode7m_brush',
        self._valueOf(value),
    )

  @m_cornerPixmap.SET
  def _setM_cornerPixmap(self, value: QPixmap) -> None:
    """
    Writes Qt's data member 'QPixmap
    QSGSoftwareInternalRectangleNode::m_cornerPixmap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPixmap
    if not isinstance(value, QPixmap):
      raise TypeException('m_cornerPixmap', value, QPixmap)
    #  writes the data member QPixmap
    #      QSGSoftwareInternalRectangleNode::m_cornerPixmap
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode14m_cornerPixmap',
        self._valueOf(value),
    )

  @m_devicePixelRatio.SET
  def _setM_devicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QSGSoftwareInternalRectangleNode::m_devicePixelRatio'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_devicePixelRatio', value, int, float)
    #  writes the data member qreal
    #      QSGSoftwareInternalRectangleNode::m_devicePixelRatio
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode18m_devicePixelRatio',
        value,
    )

  @m_vertical.SET
  def _setM_vertical(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_vertical'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertical', value, int)
    #  writes the data member uint
    #      QSGSoftwareInternalRectangleNode::m_vertical
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode10m_vertical', value,
    )

  @m_cornerPixmapIsDirty.SET
  def _setM_cornerPixmapIsDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_cornerPixmapIsDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_cornerPixmapIsDirty', value, int)
    #  writes the data member uint
    #      QSGSoftwareInternalRectangleNode::m_cornerPixmapIsDirty
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode21m_cornerPixmapIsDir'
        'ty',
        value,
    )

  @m_isTopLeftRadiusSet.SET
  def _setM_isTopLeftRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isTopLeftRadiusSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isTopLeftRadiusSet', value, int)
    #  writes the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isTopLeftRadiusSet
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode20m_isTopLeftRadiusSe'
        't',
        value,
    )

  @m_isTopRightRadiusSet.SET
  def _setM_isTopRightRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isTopRightRadiusSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isTopRightRadiusSet', value, int)
    #  writes the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isTopRightRadiusSet
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode21m_isTopRightRadiusS'
        'et',
        value,
    )

  @m_isBottomLeftRadiusSet.SET
  def _setM_isBottomLeftRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isBottomLeftRadiusSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isBottomLeftRadiusSet', value, int)
    #  writes the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isBottomLeftRadiusSet
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode23m_isBottomLeftRadiu'
        'sSet',
        value,
    )

  @m_isBottomRightRadiusSet.SET
  def _setM_isBottomRightRadiusSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QSGSoftwareInternalRectangleNode::m_isBottomRightRadiusSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_isBottomRightRadiusSet', value, int)
    #  writes the data member uint
    #      QSGSoftwareInternalRectangleNode::m_isBottomRightRadiusSet
    self.uglySide.call(
        'ritual_set_32QSGSoftwareInternalRectangleNode24m_isBottomRightRadi'
        'usSet',
        value,
    )

  @overload(QRectF)
  def setRect(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setRect(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#setRect

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QSGSoftwareInternalRectangleNode::setRect(const QRectF &rect)
    ritual = 'ritual_ZN32QSGSoftwareInternalRectangleNode7setRectERK6QRectF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode7setRectERK6QRect'
          'F')
    self.uglySide.call(ritual, self._valueOf(rect))

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGSoftwareInternalRectangleNode::setColor(const QColor &color)
    ritual = 'ritual_ZN32QSGSoftwareInternalRectangleNode8setColorERK6QColor'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode8setColorERK6QCol'
          'or')
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(QColor)
  def setPenColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setPenColor(const
    QColor &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#setPenColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QSGSoftwareInternalRectangleNode::setPenColor(const QColor
    #      &color)
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode11setPenColorERK6QColor')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode11setPenColorERK6'
          'QColor')
    self.uglySide.call(ritual, self._valueOf(color))

  @overload(float)
  def setPenWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setPenWidth(qreal
    width)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#setPenWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setPenWidth(qreal width)
    ritual = 'ritual_ZN32QSGSoftwareInternalRectangleNode11setPenWidthEd'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode11setPenWidthEd')
    self.uglySide.call(ritual, width)

  @overload(bool)
  def setGradientVertical(self, vertical: bool) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::setGradientVertical(bool vertical)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    vertical : bool
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setGradientVertical(bool
    #      vertical)
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode19setGradientVerticalEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode19setGradientVert'
          'icalEb')
    self.uglySide.call(ritual, vertical)

  @overload(float)
  def setRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setRadius(qreal
    radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#setRadius

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setRadius(qreal radius)
    ritual = 'ritual_ZN32QSGSoftwareInternalRectangleNode9setRadiusEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN32QSGSoftwareInternalRectangleNode9setRadiusEd'
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setTopLeftRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setTopLeftRadius(qreal
    radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setTopLeftRadius(qreal radius)
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode16setTopLeftRadiusEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode16setTopLeftRadiu'
          'sEd')
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setTopRightRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::setTopRightRadius(qreal radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setTopRightRadius(qreal radius)
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode17setTopRightRadiusEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode17setTopRightRadi'
          'usEd')
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setBottomLeftRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::setBottomLeftRadius(qreal radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setBottomLeftRadius(qreal
    #      radius)
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode19setBottomLeftRadiusEd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode19setBottomLeftRa'
          'diusEd')
    self.uglySide.call(ritual, radius)

  @overload(float)
  def setBottomRightRadius(self, radius: float) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::setBottomRightRadius(qreal radius)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    radius : float
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setBottomRightRadius(qreal
    #      radius)
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode20setBottomRightRadiusE'
        'd')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode20setBottomRightR'
          'adiusEd')
    self.uglySide.call(ritual, radius)

  @overload(bool)
  def setAntialiasing(self, antialiasing: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setAntialiasing(bool
    antialiasing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    antialiasing : bool
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setAntialiasing(bool
    #      antialiasing)
    ritual = 'ritual_ZN32QSGSoftwareInternalRectangleNode15setAntialiasingEb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode15setAntialiasing'
          'Eb')
    self.uglySide.call(ritual, antialiasing)

  @overload(bool)
  def setAligned(self, aligned: bool) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::setAligned(bool
    aligned)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#setAligned

    Parameters
    ----------

    aligned : bool
      Passed on as it is.
    """
    #  void QSGSoftwareInternalRectangleNode::setAligned(bool aligned)
    ritual = 'ritual_ZN32QSGSoftwareInternalRectangleNode10setAlignedEb'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode10setAlignedEb')
    self.uglySide.call(ritual, aligned)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QSGSoftwareInternalRectangleNode::QSGSoftwareInternalRectangleNode()':
    leans on 'QSGSoftwareInternalRectangleNode::setGradientStops(QList<std::
    pair<double, QColor> > const&)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSGSoftwareInternalRectangleNode.__init__' has no cute function "
        "yet. Qt's "
        "'QSGSoftwareInternalRectangleNode::QSGSoftwareInternalRectangleNode"
        "()': leans on "
        "'QSGSoftwareInternalRectangleNode::setGradientStops(QList<std::pair"
        "<double, QColor> > const&)', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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

  def resetTopLeftRadius(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::resetTopLeftRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html
    """
    #  void QSGSoftwareInternalRectangleNode::resetTopLeftRadius()
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode18resetTopLeftRadiusEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode18resetTopLeftRad'
          'iusEv')
    self.uglySide.call(ritual)

  def resetTopRightRadius(self) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::resetTopRightRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html
    """
    #  void QSGSoftwareInternalRectangleNode::resetTopRightRadius()
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode19resetTopRightRadiusEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode19resetTopRightRa'
          'diusEv')
    self.uglySide.call(ritual)

  def resetBottomLeftRadius(self) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::resetBottomLeftRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html
    """
    #  void QSGSoftwareInternalRectangleNode::resetBottomLeftRadius()
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode21resetBottomLeftRadius'
        'Ev')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode21resetBottomLeft'
          'RadiusEv')
    self.uglySide.call(ritual)

  def resetBottomRightRadius(self) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::resetBottomRightRadius()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html
    """
    #  void QSGSoftwareInternalRectangleNode::resetBottomRightRadius()
    ritual = (
        'ritual_ZN32QSGSoftwareInternalRectangleNode22resetBottomRightRadiu'
        'sEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN32QSGSoftwareInternalRectangleNode22resetBottomRigh'
          'tRadiusEv')
    self.uglySide.call(ritual)

  def update(self) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#update
    """
    #  void QSGSoftwareInternalRectangleNode::update()
    ritual = 'ritual_ZN32QSGSoftwareInternalRectangleNode6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN32QSGSoftwareInternalRectangleNode6updateEv'
    self.uglySide.call(ritual)

  @overload(QPainter)
  @overload(NoneType)
  def paint(self, painter: Optional[QPainter]) -> None:
    """
    Calls Qt's 'void QSGSoftwareInternalRectangleNode::paint(QPainter *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html#paint

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGSoftwareInternalRectangleNode::paint(QPainter *a0)
    self.uglySide.call(
        'ritual_ZN32QSGSoftwareInternalRectangleNode5paintEP8QPainter',
        self._addressOf(painter),
    )

  @overload(QPainter, QRect)
  @overload(NoneType, QRect)
  def paintRectangle(self, painter: Optional[QPainter], rect: QRect) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::paintRectangle(QPainter *painter, const
    QRect &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QSGSoftwareInternalRectangleNode::paintRectangle(QPainter
    #      *painter, const QRect &rect)
    self.uglySide.call(
        'ritual_ZN32QSGSoftwareInternalRectangleNode14paintRectangleEP8QPai'
        'nterRK5QRect',
        self._addressOf(painter), self._valueOf(rect),
    )

  @overload(QPainter, QRect)
  @overload(NoneType, QRect)
  def paintRectangleIndividualCorners(
      self,
      painter: Optional[QPainter],
      rect: QRect,
  ) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::paintRectangleIndividualCorners(
    QPainter *painter, const QRect &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void
    #      QSGSoftwareInternalRectangleNode::paintRectangleIndividualCorners(
    #      QPainter *painter, const QRect &rect)
    self.uglySide.call(
        'ritual_ZN32QSGSoftwareInternalRectangleNode31paintRectangleIndivid'
        'ualCornersEP8QPainterRK5QRect',
        self._addressOf(painter), self._valueOf(rect),
    )

  def generateCornerPixmap(self) -> None:
    """
    Calls Qt's 'void
    QSGSoftwareInternalRectangleNode::generateCornerPixmap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgsoftwareinternalrectanglenode.html
    """
    #  void QSGSoftwareInternalRectangleNode::generateCornerPixmap()
    self.uglySide.call(
        'ritual_ZN32QSGSoftwareInternalRectangleNode20generateCornerPixmapE'
        'v',
    )
