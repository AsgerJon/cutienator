"""
QGeoMapPolylineGeometry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativepolylinemapitem_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGeoMapPolylineGeometry to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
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


class QGeoMapPolylineGeometry(QGeoMapItemGeometry):
  """
  The cute side of Qt's QGeoMapPolylineGeometry: a plain Python object
  standing in front of one C++ QGeoMapPolylineGeometry.

  It is built on the cute 'QGeoMapItemGeometry', as Qt's
  QGeoMapPolylineGeometry is built on Qt's QGeoMapItemGeometry, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoMapPolylineGeometry that has a ritual and that
  Python can call so far, 2 names in all: 'updateSourcePoints', 'srcPath'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QGeoMapPolylineGeometry that Python can read are attributes, 2 in all:
  'srcPath_', 'maxCoord_'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QGeoMapPolylineGeometry is created at the first use, not by
    'QGeoMapPolylineGeometry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoMapPolylineGeometry.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoMapPolylineGeometry'

  #  A C++ QGeoMapPolylineGeometry Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGeoMapPolylineGeometry'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoMapPolylineGeometry, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  srcPath_ = Field()
  maxCoord_ = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @srcPath_.GET
  def _getSrcPath_(self) -> QPainterPath:
    """
    Reads Qt's data member 'QPainterPath QGeoMapPolylineGeometry::srcPath_'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoMapPolylineGeometry. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPainterPath QGeoMapPolylineGeometry::srcPath_
    address = self.uglySide.call(
        'ritual_get_23QGeoMapPolylineGeometry8srcPath_',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteInside(address, self)

  @maxCoord_.GET
  def _getMaxCoord_(self) -> float:
    """
    Reads Qt's data member 'qreal QGeoMapPolylineGeometry::maxCoord_'.
    """
    #  reads the data member qreal QGeoMapPolylineGeometry::maxCoord_
    return self.uglySide.call(
        'ritual_get_23QGeoMapPolylineGeometry9maxCoord_',
    )

  def srcPath(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QGeoMapPolylineGeometry::srcPath() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolylinegeometry.html#srcPath

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QGeoMapPolylineGeometry::srcPath() const
    address = self.uglySide.call(
        'ritual_ZNK23QGeoMapPolylineGeometry7srcPathEv',
    )
    from ..QtGui import QPainterPath
    return QPainterPath._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @srcPath_.SET
  def _setSrcPath_(self, value: QPainterPath) -> None:
    """
    Writes Qt's data member 'QPainterPath QGeoMapPolylineGeometry::srcPath_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPainterPath
    if not isinstance(value, QPainterPath):
      raise TypeException('srcPath_', value, QPainterPath)
    #  writes the data member QPainterPath QGeoMapPolylineGeometry::srcPath_
    self.uglySide.call(
        'ritual_set_23QGeoMapPolylineGeometry8srcPath_',
        self._valueOf(value),
    )

  @maxCoord_.SET
  def _setMaxCoord_(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGeoMapPolylineGeometry::maxCoord_'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('maxCoord_', value, int, float)
    #  writes the data member qreal QGeoMapPolylineGeometry::maxCoord_
    self.uglySide.call(
        'ritual_set_23QGeoMapPolylineGeometry9maxCoord_', value,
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
    'QGeoMapPolylineGeometry::QGeoMapPolylineGeometry()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolylinegeometry.html
    """
    #  QGeoMapPolylineGeometry::QGeoMapPolylineGeometry()
    self._noteCreation(QGeoMapPolylineGeometry, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN23QGeoMapPolylineGeometryC1Ev',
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

  @overload(QGeoMap, QList[QDoubleVector2D])
  def updateSourcePoints(
      self,
      map: QGeoMap,
      basePath: QList[QDoubleVector2D],
  ) -> None:
    """
    Calls Qt's 'void QGeoMapPolylineGeometry::updateSourcePoints(const
    QGeoMap &map, const QList<QDoubleVector2D> &basePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeomappolylinegeometry.html#updateSourcePoints

    Parameters
    ----------

    map : QGeoMap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    basePath : QList[QDoubleVector2D]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoMapPolylineGeometry::updateSourcePoints(const QGeoMap &map,
    #      const QList<QDoubleVector2D> &basePath)
    self.uglySide.call(
        'ritual_ZN23QGeoMapPolylineGeometry18updateSourcePointsERK7QGeoMapR'
        'K5QListI15QDoubleVector2DE',
        self._addressOf(map), self._valueOf(basePath),
    )
