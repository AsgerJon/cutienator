"""
QGeoMapPolygonGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativepolygonmapitem_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGeoMapPolygonGeometry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QGeoMapItemGeometry

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtGui import QPainterPath
  from ..QtPositioning import QDoubleVector2D
  from . import QGeoMap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDoubleVector2D = WAIT['QDoubleVector2D']
  QGeoMap = WAIT['QGeoMap']


class QGeoMapPolygonGeometry(QGeoMapItemGeometry):
  """
  The cute side of Qt's QGeoMapPolygonGeometry: a plain Python object
  standing in front of one C++ QGeoMapPolygonGeometry.

  It is built on the cute 'QGeoMapItemGeometry', as Qt's
  QGeoMapPolygonGeometry is built on Qt's QGeoMapItemGeometry, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoMapPolygonGeometry that has a ritual and that
  Python can call so far, 4 names in all: 'setAssumeSimple',
  'updateSourcePoints', 'srcPath', 'maxCoord'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's QGeoMapPolygonGeometry that
  Python can read are attributes, 3 in all: 'srcPath_', 'maxCoord_',
  'assumeSimple_'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QGeoMapPolygonGeometry is created at the first use, not by
    'QGeoMapPolygonGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoMapPolygonGeometry.
  """

  #  The enums Qt writes inside QGeoMapPolygonGeometry, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class MapBorderBehaviour(CuteNum):
    """
    The enum 'QGeoMapPolygonGeometry::MapBorderBehaviour' of Qt, with the 3
    names Qt gives in it.
    """

    DrawOnce = Kee[int](0)
    Duplicate = Kee[int](1)
    WrapAround = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMapPolygonGeometry'

  #  A C++ QGeoMapPolygonGeometry Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoMapPolygonGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoMapPolygonGeometry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  srcPath_ = Field()
  maxCoord_ = Field()
  assumeSimple_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @srcPath_.GET
  def _getSrcPath_(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QGeoMapPolygonGeometry::srcPath_' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapPolygonGeometry. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPainterPath QGeoMapPolygonGeometry::srcPath_
    address = self.uglySide.call(
        'ritual_get_22QGeoMapPolygonGeometry8srcPath_',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @maxCoord_.GET
  def _getMaxCoord_(self) -> float:
    """
    Reads Qt's data member 'qreal QGeoMapPolygonGeometry::maxCoord_'.
    """
    #  reads the data member qreal QGeoMapPolygonGeometry::maxCoord_
    return self.uglySide.call(
        'ritual_get_22QGeoMapPolygonGeometry9maxCoord_',
    )

  @assumeSimple_.GET
  def _getAssumeSimple_(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoMapPolygonGeometry::assumeSimple_'.
    """
    #  reads the data member bool QGeoMapPolygonGeometry::assumeSimple_
    return self.uglySide.call(
        'ritual_get_22QGeoMapPolygonGeometry13assumeSimple_',
    )

  def srcPath(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QGeoMapPolygonGeometry::srcPath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolygongeometry.html#srcPath

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QGeoMapPolygonGeometry::srcPath() const
    address = self.uglySide.call(
        'ritual_ZNK22QGeoMapPolygonGeometry7srcPathEv',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  def maxCoord(self) -> float:
    """
    Calls Qt's 'qreal QGeoMapPolygonGeometry::maxCoord() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolygongeometry.html#maxCoord
    """
    #  qreal QGeoMapPolygonGeometry::maxCoord() const
    return self.uglySide.call(
        'ritual_ZNK22QGeoMapPolygonGeometry8maxCoordEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @srcPath_.SET
  def _setSrcPath_(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QGeoMapPolygonGeometry::srcPath_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('srcPath_', value, QPainterPath)
    #  writes the data member QPainterPath QGeoMapPolygonGeometry::srcPath_
    self.uglySide.call(
        'ritual_set_22QGeoMapPolygonGeometry8srcPath_', self._valueOf(value),
    )

  @maxCoord_.SET
  def _setMaxCoord_(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGeoMapPolygonGeometry::maxCoord_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxCoord_', value, int, float)
    #  writes the data member qreal QGeoMapPolygonGeometry::maxCoord_
    self.uglySide.call(
        'ritual_set_22QGeoMapPolygonGeometry9maxCoord_', value,
    )

  @assumeSimple_.SET
  def _setAssumeSimple_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoMapPolygonGeometry::assumeSimple_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('assumeSimple_', value, bool)
    #  writes the data member bool QGeoMapPolygonGeometry::assumeSimple_
    self.uglySide.call(
        'ritual_set_22QGeoMapPolygonGeometry13assumeSimple_', value,
    )

  @overload(bool)
  def setAssumeSimple(self, value: bool) -> None:
    """
    Calls Qt's 'void QGeoMapPolygonGeometry::setAssumeSimple(bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolygongeometry.html#setAssumeSimple

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void QGeoMapPolygonGeometry::setAssumeSimple(bool value)
    self.uglySide.call(
        'ritual_ZN22QGeoMapPolygonGeometry15setAssumeSimpleEb', value,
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
    'QGeoMapPolygonGeometry::QGeoMapPolygonGeometry()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolygongeometry.html#QGeoMapPolygonGeometry
    """
    #  QGeoMapPolygonGeometry::QGeoMapPolygonGeometry()
    self._noteCreation(QGeoMapPolygonGeometry, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN22QGeoMapPolygonGeometryC1Ev',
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

  @overload(QGeoMap, QList[QList[QDoubleVector2D]])
  @overload(QGeoMap, QList[QList[QDoubleVector2D]], MapBorderBehaviour)
  def updateSourcePoints(
      self,
      map: QGeoMap,
      path: QList[QList[QDoubleVector2D]],
      wrapping: MapBorderBehaviour = MapBorderBehaviour.Duplicate,
  ) -> None:
    """
    Calls Qt's 'void QGeoMapPolygonGeometry::updateSourcePoints(const QGeoMap
    &map, const QList<QList<QDoubleVector2D>> &path, MapBorderBehaviour
    wrapping)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolygongeometry.html#updateSourcePoints

    Parameters
    ----------

    map : QGeoMap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    path : QList[QList[QDoubleVector2D]]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    wrapping : MapBorderBehaviour
      Passed on as its number. May be left out, as in Qt: it is then
      MapBorderBehaviour.Duplicate.
    """
    #  void QGeoMapPolygonGeometry::updateSourcePoints(const QGeoMap &map,
    #      const QList<QList<QDoubleVector2D>> &path, MapBorderBehaviour
    #      wrapping)
    self.uglySide.call(
        'ritual_ZN22QGeoMapPolygonGeometry18updateSourcePointsERK7QGeoMapRK'
        '5QListIS3_I15QDoubleVector2DEENS_18MapBorderBehaviourE',
        self._addressOf(map), self._valueOf(path), wrapping.value,
    )
