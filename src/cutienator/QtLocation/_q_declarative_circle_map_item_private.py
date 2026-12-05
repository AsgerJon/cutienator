"""
QDeclarativeCircleMapItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativecirclemapitem_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QDeclarativeCircleMapItemPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QQuickItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtPositioning import QDoubleVector2D, QGeoCoordinate
  from ..QtQuick import QSGNode
  from . import QDeclarativeCircleMapItem, QGeoProjectionWebMercator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDeclarativeCircleMapItem = WAIT['QDeclarativeCircleMapItem']
  QDoubleVector2D = WAIT['QDoubleVector2D']
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QGeoProjectionWebMercator = WAIT['QGeoProjectionWebMercator']
  QPointF = WAIT['QPointF']
  QSGNode = WAIT['QSGNode']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDeclarativeCircleMapItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDeclarativeCircleMapItemPrivate: a plain Python
  object standing in front of one C++ QDeclarativeCircleMapItemPrivate.

  What exists
  -----------

  Every function of Qt's QDeclarativeCircleMapItemPrivate that has a ritual
  and that Python can call so far, 14 names in all:
  'onLinePropertiesChanged', 'markSourceDirtyAndUpdate', 'onMapSet',
  'onGeoGeometryChanged', 'onItemGeometryChanged', 'updatePolish',
  'afterViewportChanged', 'updateMapItemPaintNode', 'contains',
  'updateCirclePath', 'crossEarthPole', 'includeOnePoleInPath',
  'calculatePeripheralPointsSimple', 'calculatePeripheralPointsGreatCircle'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QDeclarativeCircleMapItemPrivate that Python can read are attributes,
  2 in all: 'm_circle', 'm_circlePath'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QDeclarativeCircleMapItemPrivate::~QDeclarativeCircleMapItemPrivate()':
    the destructor: Python never removes a C++
    QDeclarativeCircleMapItemPrivate.

  What has no ritual
  ------------------

  4 of the 20 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QDeclarativeCircleMapItemPrivate is created at the first use, not
    by 'QDeclarativeCircleMapItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDeclarativeCircleMapItemPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGeoCoordinate, float)
  def crossEarthPole(center: QGeoCoordinate, distance: float) -> int:
    """
    Calls Qt's 'int QDeclarativeCircleMapItemPrivate::crossEarthPole(const
    QGeoCoordinate &center, qreal distance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html

    Parameters
    ----------

    center : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    distance : float
      Passed on as it is.
    """
    #  int QDeclarativeCircleMapItemPrivate::crossEarthPole(const
    #      QGeoCoordinate &center, qreal distance)
    return Rituals.callFrom(
        'QtLocation',
        'ritual_ZN32QDeclarativeCircleMapItemPrivate14crossEarthPoleERK14QG'
        'eoCoordinated',
        CuteMixin._valueOf(center), distance,
    )

  @staticmethod
  @overload(
      QList[QDoubleVector2D], QGeoCoordinate, float,
      QGeoProjectionWebMercator,
  )
  def includeOnePoleInPath(
      path: QList[QDoubleVector2D],
      center: QGeoCoordinate,
      distance: float,
      p: QGeoProjectionWebMercator,
  ) -> QList[QDoubleVector2D]:
    """
    Calls Qt's 'void QDeclarativeCircleMapItemPrivate::includeOnePoleInPath(
    QList<QDoubleVector2D> &path, const QGeoCoordinate &center, qreal
    distance, const QGeoProjectionWebMercator &p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html

    Parameters
    ----------

    path : QList[QDoubleVector2D]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    center : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    distance : float
      Passed on as it is.

    p : QGeoProjectionWebMercator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QList[QDoubleVector2D]
      What Qt left in 'path', in that order.
    """
    #  void QDeclarativeCircleMapItemPrivate::includeOnePoleInPath(
    #      QList<QDoubleVector2D> &path, const QGeoCoordinate &center, qreal
    #      distance, const QGeoProjectionWebMercator &p)
    Rituals.callFrom(
        'QtLocation',
        'ritual_ZN32QDeclarativeCircleMapItemPrivate20includeOnePoleInPathE'
        'R5QListI15QDoubleVector2DERK14QGeoCoordinatedRK25QGeoProjectionWeb'
        'Mercator',
        CuteMixin._valueOf(path), CuteMixin._valueOf(center), distance,
        CuteMixin._addressOf(p),
    )
    return path

  @staticmethod
  @overload(
      QList[QDoubleVector2D], QGeoCoordinate, float,
      QGeoProjectionWebMercator, int,
  )
  def calculatePeripheralPointsSimple(
      path: QList[QDoubleVector2D],
      center: QGeoCoordinate,
      distance: float,
      p: QGeoProjectionWebMercator,
      steps: int,
  ) -> QList[QDoubleVector2D]:
    """
    Calls Qt's 'void
    QDeclarativeCircleMapItemPrivate::calculatePeripheralPointsSimple(
    QList<QDoubleVector2D> &path, const QGeoCoordinate &center, qreal
    distance, const QGeoProjectionWebMercator &p, int steps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html

    Parameters
    ----------

    path : QList[QDoubleVector2D]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    center : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    distance : float
      Passed on as it is.

    p : QGeoProjectionWebMercator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    steps : int
      Passed on as it is.

    Returns
    -------

    QList[QDoubleVector2D]
      What Qt left in 'path', in that order.
    """
    #  void
    #      QDeclarativeCircleMapItemPrivate::calculatePeripheralPointsSimple(
    #      QList<QDoubleVector2D> &path, const QGeoCoordinate &center, qreal
    #      distance, const QGeoProjectionWebMercator &p, int steps)
    Rituals.callFrom(
        'QtLocation',
        'ritual_ZN32QDeclarativeCircleMapItemPrivate31calculatePeripheralPo'
        'intsSimpleER5QListI15QDoubleVector2DERK14QGeoCoordinatedRK25QGeoPr'
        'ojectionWebMercatori',
        CuteMixin._valueOf(path), CuteMixin._valueOf(center), distance,
        CuteMixin._addressOf(p), steps,
    )
    return path

  @staticmethod
  @overload(
      QList[QDoubleVector2D], QGeoCoordinate, float,
      QGeoProjectionWebMercator, int,
  )
  def calculatePeripheralPointsGreatCircle(
      path: QList[QDoubleVector2D],
      center: QGeoCoordinate,
      distance: float,
      p: QGeoProjectionWebMercator,
      steps: int,
  ) -> QList[QDoubleVector2D]:
    """
    Calls Qt's 'void
    QDeclarativeCircleMapItemPrivate::calculatePeripheralPointsGreatCircle(
    QList<QDoubleVector2D> &path, const QGeoCoordinate &center, qreal
    distance, const QGeoProjectionWebMercator &p, int steps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html

    Parameters
    ----------

    path : QList[QDoubleVector2D]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    center : QGeoCoordinate
      Passed on as a value: Qt reads the C++ QGeoCoordinate, which stays
      Python's own.

    distance : float
      Passed on as it is.

    p : QGeoProjectionWebMercator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    steps : int
      Passed on as it is.

    Returns
    -------

    QList[QDoubleVector2D]
      What Qt left in 'path', in that order.
    """
    #  void QDeclarativeCircleMapItemPrivate::
    #      calculatePeripheralPointsGreatCircle(QList<QDoubleVector2D> &path,
    #      const QGeoCoordinate &center, qreal distance, const
    #      QGeoProjectionWebMercator &p, int steps)
    Rituals.callFrom(
        'QtLocation',
        'ritual_ZN32QDeclarativeCircleMapItemPrivate36calculatePeripheralPo'
        'intsGreatCircleER5QListI15QDoubleVector2DERK14QGeoCoordinatedRK25Q'
        'GeoProjectionWebMercatori',
        CuteMixin._valueOf(path), CuteMixin._valueOf(center), distance,
        CuteMixin._addressOf(p), steps,
    )
    return path

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeclarativeCircleMapItemPrivate'

  #  What C++ makes a QDeclarativeCircleMapItemPrivate of, unasked, where a
  #  QDeclarativeCircleMapItemPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QDeclarativeCircleMapItemPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QDeclarativeCircleMapItem',)

  #  A C++ QDeclarativeCircleMapItemPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDeclarativeCircleMapItemPrivate'

  #  The functions Qt calls itself that QDeclarativeCircleMapItemPrivate is
  #  the first to declare. A class of a program built on it can write one
  #  anew, and Qt then calls that. For each name: the key C++ knows the
  #  function by, what it gives, and what it takes.
  __virtual_functions__ = {
      'onLinePropertiesChanged': (
          ('_ZN32QDeclarativeCircleMapItemPrivate23onLinePropertiesChangedE'
           'v',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'markSourceDirtyAndUpdate': (
          ('_ZN32QDeclarativeCircleMapItemPrivate24markSourceDirtyAndUpdate'
           'Ev',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'onMapSet': (
          ('_ZN32QDeclarativeCircleMapItemPrivate8onMapSetEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'onGeoGeometryChanged': (
          ('_ZN32QDeclarativeCircleMapItemPrivate20onGeoGeometryChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'onItemGeometryChanged': (
          ('_ZN32QDeclarativeCircleMapItemPrivate21onItemGeometryChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updatePolish': (
          ('_ZN32QDeclarativeCircleMapItemPrivate12updatePolishEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'afterViewportChanged': (
          ('_ZN32QDeclarativeCircleMapItemPrivate20afterViewportChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updateMapItemPaintNode': (
          ('_ZN32QDeclarativeCircleMapItemPrivate22updateMapItemPaintNodeEP'
           '7QSGNodePN10QQuickItem19UpdatePaintNodeDataE',
           ('address', 'address', 'QtQuick:QSGNode'),
           (
               ('address', 'address', 'QtQuick:QSGNode'),
               ('address', 'address',
                'QtQuick:QQuickItem.UpdatePaintNodeData'),
           )),
      ),
      'contains': (
          ('_ZNK32QDeclarativeCircleMapItemPrivate8containsERK7QPointF',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeclarativeCircleMapItemPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_circle = Field()
  m_circlePath = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_circle.GET
  def _getM_circle(self) -> Optional[QDeclarativeCircleMapItem]:
    """
    Reads Qt's data member 'QDeclarativeCircleMapItem &
    QDeclarativeCircleMapItemPrivate::m_circle'.
    """
    #  reads the data member QDeclarativeCircleMapItem &
    #      QDeclarativeCircleMapItemPrivate::m_circle
    address = self.uglySide.call(
        'ritual_get_32QDeclarativeCircleMapItemPrivate8m_circle',
    )
    from . import QDeclarativeCircleMapItem
    return QDeclarativeCircleMapItem._cuteAt(address)

  @m_circlePath.GET
  def _getM_circlePath(self) -> QList[QDoubleVector2D]:
    """
    Reads Qt's data member 'QList<QDoubleVector2D>
    QDeclarativeCircleMapItemPrivate::m_circlePath' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QDeclarativeCircleMapItemPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QDoubleVector2D>
    #      QDeclarativeCircleMapItemPrivate::m_circlePath
    address = self.uglySide.call(
        'ritual_get_32QDeclarativeCircleMapItemPrivate12m_circlePath',
    )
    from ..QtPositioning import QDoubleVector2D
    return QList[QDoubleVector2D]._cuteInside(address, self)

  @overload(QPointF)
  @abstract
  def contains(self, point: QPointF) -> bool:
    """
    Qt's 'bool QDeclarativeCircleMapItemPrivate::contains(const QPointF
    &point) const', an abstract method: a class built on
    QDeclarativeCircleMapItemPrivate writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html#contains

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_circlePath.SET
  def _setM_circlePath(self, value: QList[QDoubleVector2D]) -> None:
    """
    Writes Qt's data member 'QList<QDoubleVector2D>
    QDeclarativeCircleMapItemPrivate::m_circlePath'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QDoubleVector2D
    if isinstance(value, (list, tuple)):
      value = QList[QDoubleVector2D](value)
    if not isinstance(value, QList[QDoubleVector2D]):
      raise TypeException('m_circlePath', value, QList[QDoubleVector2D])
    #  writes the data member QList<QDoubleVector2D>
    #      QDeclarativeCircleMapItemPrivate::m_circlePath
    self.uglySide.call(
        'ritual_set_32QDeclarativeCircleMapItemPrivate12m_circlePath',
        self._valueOf(value),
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

  @overload(QDeclarativeCircleMapItem)
  def __init__(self, circle: QDeclarativeCircleMapItem) -> None:
    """
    Notes what was given, for Qt's
    'QDeclarativeCircleMapItemPrivate::QDeclarativeCircleMapItemPrivate(
    QDeclarativeCircleMapItem &circle)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html

    Parameters
    ----------

    circle : QDeclarativeCircleMapItem
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QDeclarativeCircleMapItemPrivate::
    #      QDeclarativeCircleMapItemPrivate(QDeclarativeCircleMapItem
    #      &circle)
    self._noteCreation(
        QDeclarativeCircleMapItemPrivate, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN32QDeclarativeCircleMapItemPrivateC1ER25QDeclarativeC'
            'ircleMapItem',
            self._addressOf(circle),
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

  @abstract
  def onLinePropertiesChanged(self) -> None:
    """
    Qt's 'void QDeclarativeCircleMapItemPrivate::onLinePropertiesChanged()',
    an abstract method: a class built on QDeclarativeCircleMapItemPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html
    """

  @abstract
  def markSourceDirtyAndUpdate(self) -> None:
    """
    Qt's 'void QDeclarativeCircleMapItemPrivate::markSourceDirtyAndUpdate()',
    an abstract method: a class built on QDeclarativeCircleMapItemPrivate
    writes it, and Qt calls what it wrote. worktoy's '@abstract' makes no
    object of a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html
    """

  @abstract
  def onMapSet(self) -> None:
    """
    Qt's 'void QDeclarativeCircleMapItemPrivate::onMapSet()', an abstract
    method: a class built on QDeclarativeCircleMapItemPrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html#onMapSet
    """

  @abstract
  def onGeoGeometryChanged(self) -> None:
    """
    Qt's 'void QDeclarativeCircleMapItemPrivate::onGeoGeometryChanged()', an
    abstract method: a class built on QDeclarativeCircleMapItemPrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html
    """

  @abstract
  def onItemGeometryChanged(self) -> None:
    """
    Qt's 'void QDeclarativeCircleMapItemPrivate::onItemGeometryChanged()', an
    abstract method: a class built on QDeclarativeCircleMapItemPrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html
    """

  @abstract
  def updatePolish(self) -> None:
    """
    Qt's 'void QDeclarativeCircleMapItemPrivate::updatePolish()', an abstract
    method: a class built on QDeclarativeCircleMapItemPrivate writes it, and
    Qt calls what it wrote. worktoy's '@abstract' makes no object of a class
    that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html#updatePolish
    """

  @abstract
  def afterViewportChanged(self) -> None:
    """
    Qt's 'void QDeclarativeCircleMapItemPrivate::afterViewportChanged()', an
    abstract method: a class built on QDeclarativeCircleMapItemPrivate writes
    it, and Qt calls what it wrote. worktoy's '@abstract' makes no object of
    a class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html
    """

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  @abstract
  def updateMapItemPaintNode(
      self,
      oldNode: Optional[QSGNode],
      data: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Qt's 'QSGNode
    *QDeclarativeCircleMapItemPrivate::updateMapItemPaintNode(QSGNode
    *oldNode, QQuickItem::UpdatePaintNodeData *data)', an abstract method: a
    class built on QDeclarativeCircleMapItemPrivate writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html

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

  def updateCirclePath(self) -> None:
    """
    Calls Qt's 'void QDeclarativeCircleMapItemPrivate::updateCirclePath()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativecirclemapitemprivate.html
    """
    #  void QDeclarativeCircleMapItemPrivate::updateCirclePath()
    self.uglySide.call(
        'ritual_ZN32QDeclarativeCircleMapItemPrivate16updateCirclePathEv',
    )
