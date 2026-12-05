"""
QDeclarativeRectangleMapItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativerectanglemapitem_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QDeclarativeRectangleMapItem to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtQuick import QQuickItem
from . import QDeclarativeGeoMapItemBase

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QRectF
  from ..QtGui import QColor
  from ..QtPositioning import QGeoCoordinate, QGeoShape
  from ..QtQuick import QSGNode
  from . import QDeclarativeGeoMap, QDeclarativeMapLineProperties, QGeoMap
  from . import QGeoMapViewportChangeEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']
  QDeclarativeGeoMap = WAIT['QDeclarativeGeoMap']
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QGeoMap = WAIT['QGeoMap']
  QGeoMapViewportChangeEvent = WAIT['QGeoMapViewportChangeEvent']
  QGeoShape = WAIT['QGeoShape']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QSGNode = WAIT['QSGNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDeclarativeRectangleMapItem(QDeclarativeGeoMapItemBase):
  """
  The cute side of Qt's QDeclarativeRectangleMapItem: a plain Python object
  standing in front of one C++ QDeclarativeRectangleMapItem.

  It is built on the cute 'QDeclarativeGeoMapItemBase', as Qt's
  QDeclarativeRectangleMapItem is built on Qt's QDeclarativeGeoMapItemBase,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDeclarativeRectangleMapItem that has a ritual and
  that Python can call so far, 22 names in all: 'metaObject', 'tr', 'setMap',
  'updateMapItemPaintNode', 'topLeft', 'setTopLeft', 'bottomRight',
  'setBottomRight', 'color', 'setColor', 'border', 'contains', 'geoShape',
  'setGeoShape', 'topLeftChanged', 'bottomRightChanged', 'colorChanged',
  'geometryChange', 'updatePolish', 'markSourceDirtyAndUpdate',
  'onLinePropertiesChanged', 'afterViewportChanged'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QDeclarativeRectangleMapItem that Python can read are attributes, 3 in all:
  'm_rectangle', 'm_color', 'm_updatingGeometry'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDeclarativeRectangleMapItem::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QDeclarativeRectangleMapItem::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QDeclarativeRectangleMapItem::~QDeclarativeRectangleMapItem()': the
    destructor: Python never removes a C++ QDeclarativeRectangleMapItem.

  What has no ritual
  ------------------

  2 of the 28 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QDeclarativeRectangleMapItem is created at the first use, not by
    'QDeclarativeRectangleMapItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDeclarativeRectangleMapItem.
  - Qt tells when it has removed the C++ QDeclarativeRectangleMapItem. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QDeclarativeRectangleMapItem::tr(const char *s, const
    char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDeclarativeRectangleMapItem::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtLocation', 'ritual_ZN28QDeclarativeRectangleMapItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeclarativeRectangleMapItem'
  #  The signals Qt declares in QDeclarativeRectangleMapItem, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('topLeftChanged', 'bottomRightChanged', 'colorChanged')

  #  A C++ QDeclarativeRectangleMapItem Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDeclarativeRectangleMapItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeclarativeRectangleMapItem, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rectangle = Field()
  m_color = Field()
  m_updatingGeometry = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rectangle.GET
  def _getM_rectangle(self) -> QGeoRectangle:
    """
    Reads Qt's data member 'QGeoRectangle
    QDeclarativeRectangleMapItem::m_rectangle' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QDeclarativeRectangleMapItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QGeoRectangle
    #      QDeclarativeRectangleMapItem::m_rectangle
    address = self.uglySide.call(
        'ritual_get_28QDeclarativeRectangleMapItem11m_rectangle',
    )
    from ..QtPositioning import QGeoRectangle
    return QGeoRectangle._cuteInside(address, self)

  @m_color.GET
  def _getM_color(self) -> QColor:
    """
    Reads Qt's data member 'QColor QDeclarativeRectangleMapItem::m_color' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDeclarativeRectangleMapItem. It keeps this
    object alive while it is held.
    """
    #  reads the data member QColor QDeclarativeRectangleMapItem::m_color
    address = self.uglySide.call(
        'ritual_get_28QDeclarativeRectangleMapItem7m_color',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_updatingGeometry.GET
  def _getM_updatingGeometry(self) -> bool:
    """
    Reads Qt's data member 'bool
    QDeclarativeRectangleMapItem::m_updatingGeometry'.
    """
    #  reads the data member bool
    #      QDeclarativeRectangleMapItem::m_updatingGeometry
    return self.uglySide.call(
        'ritual_get_28QDeclarativeRectangleMapItem18m_updatingGeometry',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDeclarativeRectangleMapItem::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDeclarativeRectangleMapItem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK28QDeclarativeRectangleMapItem10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def color(self) -> QColor:
    """
    Calls Qt's 'QColor QDeclarativeRectangleMapItem::color() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#color

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QDeclarativeRectangleMapItem::color() const
    address = self.uglySide.call(
        'ritual_ZNK28QDeclarativeRectangleMapItem5colorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  @overload(QPointF)
  def contains(self, point: QPointF) -> bool:
    """
    Calls Qt's 'bool QDeclarativeRectangleMapItem::contains(const QPointF
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#contains

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QDeclarativeRectangleMapItem::contains(const QPointF &point)
    #      const
    ritual = 'ritual_ZNK28QDeclarativeRectangleMapItem8containsERK7QPointF'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK28QDeclarativeRectangleMapItem8containsERK7QPointF')
    return self.uglySide.call(ritual, self._valueOf(point, 'QPointF'))

  def geoShape(self) -> QGeoShape:
    """
    Calls Qt's 'const QGeoShape &QDeclarativeRectangleMapItem::geoShape()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#geoShape

    Returns
    -------

    QGeoShape
      A new cute QGeoShape around the copy Qt gave back. Python owns it.
    """
    #  const QGeoShape &QDeclarativeRectangleMapItem::geoShape() const
    ritual = 'ritual_ZNK28QDeclarativeRectangleMapItem8geoShapeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK28QDeclarativeRectangleMapItem8geoShapeEv'
    address = self.uglySide.call(ritual)
    from ..QtPositioning import QGeoShape
    return QGeoShape._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rectangle.SET
  def _setM_rectangle(self, value: QGeoRectangle) -> None:
    """
    Writes Qt's data member 'QGeoRectangle
    QDeclarativeRectangleMapItem::m_rectangle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoRectangle
    if not isinstance(value, QGeoRectangle):
      raise TypeException('m_rectangle', value, QGeoRectangle)
    #  writes the data member QGeoRectangle
    #      QDeclarativeRectangleMapItem::m_rectangle
    self.uglySide.call(
        'ritual_set_28QDeclarativeRectangleMapItem11m_rectangle',
        self._valueOf(value),
    )

  @m_color.SET
  def _setM_color(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor QDeclarativeRectangleMapItem::m_color'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_color', value, QColor)
    #  writes the data member QColor QDeclarativeRectangleMapItem::m_color
    self.uglySide.call(
        'ritual_set_28QDeclarativeRectangleMapItem7m_color',
        self._valueOf(value),
    )

  @m_updatingGeometry.SET
  def _setM_updatingGeometry(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QDeclarativeRectangleMapItem::m_updatingGeometry'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_updatingGeometry', value, bool)
    #  writes the data member bool
    #      QDeclarativeRectangleMapItem::m_updatingGeometry
    self.uglySide.call(
        'ritual_set_28QDeclarativeRectangleMapItem18m_updatingGeometry',
        value,
    )

  @overload(QDeclarativeGeoMap, QGeoMap)
  @overload(QDeclarativeGeoMap, NoneType)
  @overload(NoneType, QGeoMap)
  @overload(NoneType, NoneType)
  def setMap(
      self,
      quickMap: Optional[QDeclarativeGeoMap],
      map: Optional[QGeoMap],
  ) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::setMap(QDeclarativeGeoMap
    *quickMap, QGeoMap *map)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#setMap

    Parameters
    ----------

    quickMap : Optional[QDeclarativeGeoMap]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    map : Optional[QGeoMap]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDeclarativeRectangleMapItem::setMap(QDeclarativeGeoMap
    #      *quickMap, QGeoMap *map)
    ritual = (
        'ritual_ZN28QDeclarativeRectangleMapItem6setMapEP18QDeclarativeGeoM'
        'apP7QGeoMap')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QDeclarativeRectangleMapItem6setMapEP18QDeclarati'
          'veGeoMapP7QGeoMap')
    self.uglySide.call(
        ritual, self._addressOf(quickMap), self._addressOf(map),
    )

  @overload(QGeoCoordinate)
  def setTopLeft(self, center: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::setTopLeft(const
    QGeoCoordinate &center)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#setTopLeft

    Parameters
    ----------

    center : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QDeclarativeRectangleMapItem::setTopLeft(const QGeoCoordinate
    #      &center)
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem10setTopLeftERK14QGeoCoordi'
        'nate',
        self._valueOf(center),
    )

  @overload(QGeoCoordinate)
  def setBottomRight(self, center: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::setBottomRight(const
    QGeoCoordinate &center)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#setBottomRight

    Parameters
    ----------

    center : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QDeclarativeRectangleMapItem::setBottomRight(const QGeoCoordinate
    #      &center)
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem14setBottomRightERK14QGeoCo'
        'ordinate',
        self._valueOf(center),
    )

  @overload(QColor)
  def setColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::setColor(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#setColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QDeclarativeRectangleMapItem::setColor(const QColor &color)
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem8setColorERK6QColor',
        self._valueOf(color),
    )

  @overload(QGeoShape)
  def setGeoShape(self, shape: QGeoShape) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::setGeoShape(const
    QGeoShape &shape)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#setGeoShape

    Parameters
    ----------

    shape : QGeoShape
      Passed on as a value: Qt reads the C++ QGeoShape, which stays Python's
      own.
    """
    #  void QDeclarativeRectangleMapItem::setGeoShape(const QGeoShape &shape)
    ritual = (
        'ritual_ZN28QDeclarativeRectangleMapItem11setGeoShapeERK9QGeoShape')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QDeclarativeRectangleMapItem11setGeoShapeERK9QGeo'
          'Shape')
    self.uglySide.call(ritual, self._valueOf(shape))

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
  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, parent: Optional[QQuickItem] = None) -> None:
    """
    Notes what was given, for Qt's
    'QDeclarativeRectangleMapItem::QDeclarativeRectangleMapItem(QQuickItem
    *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDeclarativeRectangleMapItem::QDeclarativeRectangleMapItem(QQuickItem
    #      *parent)
    self._noteCreation(
        QDeclarativeRectangleMapItem, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN28QDeclarativeRectangleMapItemC1EP10QQuickItem',
            self._addressOf(parent),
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

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updateMapItemPaintNode(
      self,
      oldNode: Optional[QSGNode],
      data: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode
    *QDeclarativeRectangleMapItem::updateMapItemPaintNode(QSGNode *a0,
    UpdatePaintNodeData *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html

    Parameters
    ----------

    oldNode : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    data : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QDeclarativeRectangleMapItem::updateMapItemPaintNode(QSGNode
    #      *a0, UpdatePaintNodeData *a1)
    ritual = (
        'ritual_ZN28QDeclarativeRectangleMapItem22updateMapItemPaintNodeEP7'
        'QSGNodePN10QQuickItem19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QDeclarativeRectangleMapItem22updateMapItemPaintN'
          'odeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual, self._addressOf(oldNode, 'QSGNode'), self._addressOf(data),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  def topLeft(self) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QDeclarativeRectangleMapItem::topLeft()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#topLeft

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QDeclarativeRectangleMapItem::topLeft()
    address = self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem7topLeftEv',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def bottomRight(self) -> QGeoCoordinate:
    """
    Calls Qt's 'QGeoCoordinate QDeclarativeRectangleMapItem::bottomRight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#bottomRight

    Returns
    -------

    QGeoCoordinate
      A new cute QGeoCoordinate around the copy Qt gave back. Python owns it.
    """
    #  QGeoCoordinate QDeclarativeRectangleMapItem::bottomRight()
    address = self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem11bottomRightEv',
    )
    from ..QtPositioning import QGeoCoordinate
    return QGeoCoordinate._cuteOwning(address)

  def border(self) -> Optional[QDeclarativeMapLineProperties]:
    """
    Calls Qt's 'QDeclarativeMapLineProperties
    *QDeclarativeRectangleMapItem::border()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#border

    Returns
    -------

    Optional[QDeclarativeMapLineProperties]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDeclarativeMapLineProperties *QDeclarativeRectangleMapItem::border()
    address = self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem6borderEv',
    )
    from . import QDeclarativeMapLineProperties
    return QDeclarativeMapLineProperties._cuteAt(address)

  @overload(QGeoCoordinate)
  def topLeftChanged(self, topLeft: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::topLeftChanged(const
    QGeoCoordinate &topLeft)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#topLeftChanged

    Parameters
    ----------

    topLeft : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QDeclarativeRectangleMapItem::topLeftChanged(const QGeoCoordinate
    #      &topLeft)
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem14topLeftChangedERK14QGeoCo'
        'ordinate',
        self._valueOf(topLeft),
    )

  @overload(QGeoCoordinate)
  def bottomRightChanged(self, bottomRight: QGeoCoordinate) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::bottomRightChanged(const
    QGeoCoordinate &bottomRight)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html

    Parameters
    ----------

    bottomRight : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.
    """
    #  void QDeclarativeRectangleMapItem::bottomRightChanged(const
    #      QGeoCoordinate &bottomRight)
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem18bottomRightChangedERK14QG'
        'eoCoordinate',
        self._valueOf(bottomRight),
    )

  @overload(QColor)
  def colorChanged(self, color: QColor) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::colorChanged(const QColor
    &color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#colorChanged

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QDeclarativeRectangleMapItem::colorChanged(const QColor &color)
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem12colorChangedERK6QColor',
        self._valueOf(color),
    )

  @overload(QRectF, QRectF)
  def geometryChange(self, newGeometry: QRectF, oldGeometry: QRectF) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::geometryChange(const
    QRectF &newGeometry, const QRectF &oldGeometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#geometryChange

    Parameters
    ----------

    newGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    oldGeometry : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QDeclarativeRectangleMapItem::geometryChange(const QRectF
    #      &newGeometry, const QRectF &oldGeometry)
    ritual = (
        'ritual_ZN28QDeclarativeRectangleMapItem14geometryChangeERK6QRectFS'
        '2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QDeclarativeRectangleMapItem14geometryChangeERK6Q'
          'RectFS2_')
    self.uglySide.call(
        ritual, self._valueOf(newGeometry), self._valueOf(oldGeometry),
    )

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::updatePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html#updatePolish
    """
    #  void QDeclarativeRectangleMapItem::updatePolish()
    ritual = 'ritual_ZN28QDeclarativeRectangleMapItem12updatePolishEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN28QDeclarativeRectangleMapItem12updatePolishEv'
    self.uglySide.call(ritual)

  def markSourceDirtyAndUpdate(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeRectangleMapItem::markSourceDirtyAndUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html
    """
    #  void QDeclarativeRectangleMapItem::markSourceDirtyAndUpdate()
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem24markSourceDirtyAndUpdateE'
        'v',
    )

  def onLinePropertiesChanged(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeRectangleMapItem::onLinePropertiesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html
    """
    #  void QDeclarativeRectangleMapItem::onLinePropertiesChanged()
    self.uglySide.call(
        'ritual_ZN28QDeclarativeRectangleMapItem23onLinePropertiesChangedEv',
    )

  @overload(QGeoMapViewportChangeEvent)
  def afterViewportChanged(self, event: QGeoMapViewportChangeEvent) -> None:
    """
    Calls Qt's 'void QDeclarativeRectangleMapItem::afterViewportChanged(const
    QGeoMapViewportChangeEvent &event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativerectanglemapitem.html

    Parameters
    ----------

    event : QGeoMapViewportChangeEvent
      Passed on as a value: Qt reads the C++ QGeoMapViewportChangeEvent,
      which stays Python's own.
    """
    #  void QDeclarativeRectangleMapItem::afterViewportChanged(const
    #      QGeoMapViewportChangeEvent &event)
    ritual = (
        'ritual_ZN28QDeclarativeRectangleMapItem20afterViewportChangedERK26'
        'QGeoMapViewportChangeEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QDeclarativeRectangleMapItem20afterViewportChange'
          'dERK26QGeoMapViewportChangeEvent')
    self.uglySide.call(ritual, self._valueOf(event))
