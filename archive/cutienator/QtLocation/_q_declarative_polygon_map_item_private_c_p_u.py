"""
QDeclarativePolygonMapItemPrivateCPU binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativepolygonmapitem_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QDeclarativePolygonMapItemPrivateCPU to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QQuickItem
from . import QDeclarativePolygonMapItemPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtQuick import QSGNode
  from . import QDeclarativePolygonMapItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeclarativePolygonMapItem = WAIT['QDeclarativePolygonMapItem']
  QPointF = WAIT['QPointF']
  QSGNode = WAIT['QSGNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDeclarativePolygonMapItemPrivateCPU(QDeclarativePolygonMapItemPrivate):
  """
  The cute side of Qt's QDeclarativePolygonMapItemPrivateCPU: a plain Python
  object standing in front of one C++ QDeclarativePolygonMapItemPrivateCPU.

  It is built on the cute 'QDeclarativePolygonMapItemPrivate', as Qt's
  QDeclarativePolygonMapItemPrivateCPU is built on Qt's
  QDeclarativePolygonMapItemPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDeclarativePolygonMapItemPrivateCPU that has a
  ritual and that Python can call so far, 12 names in all:
  'onLinePropertiesChanged', 'markSourceDirtyAndUpdate', 'regenerateCache',
  'updateCache', 'afterViewportChanged', 'onMapSet', 'onGeoGeometryChanged',
  'onGeoGeometryUpdated', 'onItemGeometryChanged', 'updatePolish',
  'updateMapItemPaintNode', 'contains'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's
  QDeclarativePolygonMapItemPrivateCPU that Python can read are attributes, 4
  in all: 'm_geopathProjected', 'm_shape', 'm_shapePath', 'm_painterPath';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDeclarativePolygonMapItemPrivateCPU::
    ~QDeclarativePolygonMapItemPrivateCPU()': the destructor: Python never
    removes a C++ QDeclarativePolygonMapItemPrivateCPU.

  What to expect
  --------------

  - The C++ QDeclarativePolygonMapItemPrivateCPU is created at the first use,
    not by 'QDeclarativePolygonMapItemPrivateCPU(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDeclarativePolygonMapItemPrivateCPU.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeclarativePolygonMapItemPrivateCPU'

  #  What C++ makes a QDeclarativePolygonMapItemPrivateCPU of, unasked, where
  #  a QDeclarativePolygonMapItemPrivateCPU is taken: the one argument of
  #  each constructor Qt does not declare 'explicit'. A call given one of
  #  these where a QDeclarativePolygonMapItemPrivateCPU is taken makes one of
  #  it; see 'CuteSpace'.
  __implicit_from__ = ('QDeclarativePolygonMapItem',)

  #  A C++ QDeclarativePolygonMapItemPrivateCPU Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDeclarativePolygonMapItemPrivateCPU'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeclarativePolygonMapItemPrivateCPU, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_geopathProjected = Field()
  m_shape = Field()
  m_shapePath = Field()
  m_painterPath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geopathProjected.GET
  def _getM_geopathProjected(self) -> QList[QList[QDoubleVector2D]]:
    """
    Reads Qt's data member 'QList<QList<QDoubleVector2D>>
    QDeclarativePolygonMapItemPrivateCPU::m_geopathProjected' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QDeclarativePolygonMapItemPrivateCPU. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QList<QDoubleVector2D>>
    #      QDeclarativePolygonMapItemPrivateCPU::m_geopathProjected
    address = self.uglySide.call(
        'ritual_get_36QDeclarativePolygonMapItemPrivateCPU18m_geopathProjec'
        'ted',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QList[QDoubleVector2D]]._cuteInside(address, self)

  @m_shape.GET
  def _getM_shape(self) -> Optional[QQuickShape]:
    """
    Reads Qt's data member 'QQuickShape *
    QDeclarativePolygonMapItemPrivateCPU::m_shape'.
    """
    #  reads the data member QQuickShape *
    #      QDeclarativePolygonMapItemPrivateCPU::m_shape
    address = self.uglySide.call(
        'ritual_get_36QDeclarativePolygonMapItemPrivateCPU7m_shape',
    )
    from ..QtQuickShapes import QQuickShape
    return QQuickShape._cuteAt(address)

  @m_shapePath.GET
  def _getM_shapePath(self) -> Optional[QQuickShapePath]:
    """
    Reads Qt's data member 'QQuickShapePath *
    QDeclarativePolygonMapItemPrivateCPU::m_shapePath'.
    """
    #  reads the data member QQuickShapePath *
    #      QDeclarativePolygonMapItemPrivateCPU::m_shapePath
    address = self.uglySide.call(
        'ritual_get_36QDeclarativePolygonMapItemPrivateCPU11m_shapePath',
    )
    from ..QtQuickShapes import QQuickShapePath
    return QQuickShapePath._cuteAt(address)

  @m_painterPath.GET
  def _getM_painterPath(self) -> Optional[QDeclarativeGeoMapPainterPath]:
    """
    Reads Qt's data member 'QDeclarativeGeoMapPainterPath *
    QDeclarativePolygonMapItemPrivateCPU::m_painterPath'.
    """
    #  reads the data member QDeclarativeGeoMapPainterPath *
    #      QDeclarativePolygonMapItemPrivateCPU::m_painterPath
    address = self.uglySide.call(
        'ritual_get_36QDeclarativePolygonMapItemPrivateCPU13m_painterPath',
    )
    from . import QDeclarativeGeoMapPainterPath
    return QDeclarativeGeoMapPainterPath._cuteAt(address)

  @overload(QPointF)
  def contains(self, point: QPointF) -> bool:
    """
    Calls Qt's 'bool QDeclarativePolygonMapItemPrivateCPU::contains(const
    QPointF &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html#contains

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QDeclarativePolygonMapItemPrivateCPU::contains(const QPointF
    #      &point) const
    ritual = (
        'ritual_ZNK36QDeclarativePolygonMapItemPrivateCPU8containsERK7QPoin'
        'tF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK36QDeclarativePolygonMapItemPrivateCPU8containsERK'
          '7QPointF')
    return self.uglySide.call(ritual, self._valueOf(point, 'QPointF'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_geopathProjected.SET
  def _setM_geopathProjected(
      self,
      value: QList[QList[QDoubleVector2D]],
  ) -> None:
    """
    Writes Qt's data member 'QList<QList<QDoubleVector2D>>
    QDeclarativePolygonMapItemPrivateCPU::m_geopathProjected'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector2D
    if isinstance(value, (list, tuple)):
      value = QList[QList[QDoubleVector2D]](value)
    if not isinstance(value, QList[QList[QDoubleVector2D]]):
      raise TypeException(
          'm_geopathProjected', value, QList[QList[QDoubleVector2D]])
    #  writes the data member QList<QList<QDoubleVector2D>>
    #      QDeclarativePolygonMapItemPrivateCPU::m_geopathProjected
    self.uglySide.call(
        'ritual_set_36QDeclarativePolygonMapItemPrivateCPU18m_geopathProjec'
        'ted',
        self._valueOf(value),
    )

  @m_shape.SET
  def _setM_shape(self, value: QQuickShape) -> None:
    """
    Writes Qt's data member 'QQuickShape *
    QDeclarativePolygonMapItemPrivateCPU::m_shape'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuickShapes import QQuickShape
    if not isinstance(value, (QQuickShape, NoneType)):
      raise TypeException('m_shape', value, QQuickShape, NoneType)
    #  writes the data member QQuickShape *
    #      QDeclarativePolygonMapItemPrivateCPU::m_shape
    self.uglySide.call(
        'ritual_set_36QDeclarativePolygonMapItemPrivateCPU7m_shape',
        self._addressOf(value),
    )

  @m_shapePath.SET
  def _setM_shapePath(self, value: QQuickShapePath) -> None:
    """
    Writes Qt's data member 'QQuickShapePath *
    QDeclarativePolygonMapItemPrivateCPU::m_shapePath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuickShapes import QQuickShapePath
    if not isinstance(value, (QQuickShapePath, NoneType)):
      raise TypeException('m_shapePath', value, QQuickShapePath, NoneType)
    #  writes the data member QQuickShapePath *
    #      QDeclarativePolygonMapItemPrivateCPU::m_shapePath
    self.uglySide.call(
        'ritual_set_36QDeclarativePolygonMapItemPrivateCPU11m_shapePath',
        self._addressOf(value),
    )

  @m_painterPath.SET
  def _setM_painterPath(self, value: QDeclarativeGeoMapPainterPath) -> None:
    """
    Writes Qt's data member 'QDeclarativeGeoMapPainterPath *
    QDeclarativePolygonMapItemPrivateCPU::m_painterPath'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QDeclarativeGeoMapPainterPath
    if not isinstance(value, (QDeclarativeGeoMapPainterPath, NoneType)):
      raise TypeException(
          'm_painterPath', value, QDeclarativeGeoMapPainterPath, NoneType)
    #  writes the data member QDeclarativeGeoMapPainterPath *
    #      QDeclarativePolygonMapItemPrivateCPU::m_painterPath
    self.uglySide.call(
        'ritual_set_36QDeclarativePolygonMapItemPrivateCPU13m_painterPath',
        self._addressOf(value),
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

  @overload(QDeclarativePolygonMapItem)
  def __init__(self, polygon: QDeclarativePolygonMapItem) -> None:
    """
    Notes what was given, for Qt's 'QDeclarativePolygonMapItemPrivateCPU::
    QDeclarativePolygonMapItemPrivateCPU(QDeclarativePolygonMapItem
    &polygon)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html

    Parameters
    ----------

    polygon : QDeclarativePolygonMapItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QDeclarativePolygonMapItemPrivateCPU::
    #      QDeclarativePolygonMapItemPrivateCPU(QDeclarativePolygonMapItem
    #      &polygon)
    self._noteCreation(
        QDeclarativePolygonMapItemPrivateCPU, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN36QDeclarativePolygonMapItemPrivateCPUC1ER26QDeclarat'
            'ivePolygonMapItem',
            self._addressOf(polygon),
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

  def onLinePropertiesChanged(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativePolygonMapItemPrivateCPU::onLinePropertiesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::onLinePropertiesChanged()
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU23onLinePropertiesC'
        'hangedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU23onLinePrope'
          'rtiesChangedEv')
    self.uglySide.call(ritual)

  def markSourceDirtyAndUpdate(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativePolygonMapItemPrivateCPU::markSourceDirtyAndUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::markSourceDirtyAndUpdate()
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU24markSourceDirtyAn'
        'dUpdateEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU24markSourceD'
          'irtyAndUpdateEv')
    self.uglySide.call(ritual)

  def regenerateCache(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativePolygonMapItemPrivateCPU::regenerateCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::regenerateCache()
    self.uglySide.call(
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU15regenerateCacheEv',
    )

  def updateCache(self) -> None:
    """
    Calls Qt's 'void QDeclarativePolygonMapItemPrivateCPU::updateCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::updateCache()
    self.uglySide.call(
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU11updateCacheEv',
    )

  def afterViewportChanged(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativePolygonMapItemPrivateCPU::afterViewportChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::afterViewportChanged()
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU20afterViewportChan'
        'gedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU20afterViewpo'
          'rtChangedEv')
    self.uglySide.call(ritual)

  def onMapSet(self) -> None:
    """
    Calls Qt's 'void QDeclarativePolygonMapItemPrivateCPU::onMapSet()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html#onMapSet
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::onMapSet()
    ritual = 'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU8onMapSetEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU8onMapSetEv')
    self.uglySide.call(ritual)

  def onGeoGeometryChanged(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryChanged()
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU20onGeoGeometryChan'
        'gedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU20onGeoGeomet'
          'ryChangedEv')
    self.uglySide.call(ritual)

  def onGeoGeometryUpdated(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryUpdated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::onGeoGeometryUpdated()
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU20onGeoGeometryUpda'
        'tedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU20onGeoGeomet'
          'ryUpdatedEv')
    self.uglySide.call(ritual)

  def onItemGeometryChanged(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativePolygonMapItemPrivateCPU::onItemGeometryChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::onItemGeometryChanged()
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU21onItemGeometryCha'
        'ngedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU21onItemGeome'
          'tryChangedEv')
    self.uglySide.call(ritual)

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QDeclarativePolygonMapItemPrivateCPU::updatePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html
    """
    #  void QDeclarativePolygonMapItemPrivateCPU::updatePolish()
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU12updatePolishEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU12updatePolis'
          'hEv')
    self.uglySide.call(ritual)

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
    *QDeclarativePolygonMapItemPrivateCPU::updateMapItemPaintNode(QSGNode
    *oldNode, QQuickItem::UpdatePaintNodeData *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativepolygonmapitemprivatecpu.html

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
    #  QSGNode *QDeclarativePolygonMapItemPrivateCPU::updateMapItemPaintNode(
    #      QSGNode *oldNode, QQuickItem::UpdatePaintNodeData *data)
    ritual = (
        'ritual_ZN36QDeclarativePolygonMapItemPrivateCPU22updateMapItemPain'
        'tNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QDeclarativePolygonMapItemPrivateCPU22updateMapIt'
          'emPaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE')
    address = self.uglySide.call(
        ritual, self._addressOf(oldNode, 'QSGNode'), self._addressOf(data),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)
