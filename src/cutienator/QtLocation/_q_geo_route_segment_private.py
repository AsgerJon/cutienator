"""
QGeoRouteSegmentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeoroutesegment_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoRouteSegmentPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtPositioning import QGeoCoordinate
  from . import QGeoManeuver, QGeoRouteSegment
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QGeoManeuver = WAIT['QGeoManeuver']
  QGeoRouteSegment = WAIT['QGeoRouteSegment']


class QGeoRouteSegmentPrivate(QSharedData):
  """
  The cute side of Qt's QGeoRouteSegmentPrivate: a plain Python object
  standing in front of one C++ QGeoRouteSegmentPrivate.

  It is built on the cute 'QSharedData', as Qt's QGeoRouteSegmentPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QGeoRouteSegmentPrivate around as a copy, so every C++
  QGeoRouteSegmentPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoRouteSegmentPrivate that has a ritual and that
  Python can call so far, 13 names in all: 'get', 'valid', 'setValid',
  'isLegLastSegment', 'setLegLastSegment', 'travelTime', 'setTravelTime',
  'distance', 'setDistance', 'path', 'setPath', 'maneuver', 'setManeuver'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QGeoRouteSegmentPrivate that Python can read are attributes, 6 in all:
  'm_valid', 'm_legLastSegment', 'm_travelTime', 'm_distance', 'm_path',
  'm_maneuver'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate>
    QGeoRouteSegmentPrivate::nextRouteSegment() const': gives a type Python
    has no way to take yet.
  - Qt's 'void QGeoRouteSegmentPrivate::setNextRouteSegment(const
    QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> &next)': names
    'QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate>', which has no
    cute class yet.
  - Qt's 'QGeoRouteSegmentPrivate::~QGeoRouteSegmentPrivate()': the
    destructor: Python removes its C++ QGeoRouteSegmentPrivate by it, and has
    no other use for it.

  What has no ritual
  ------------------

  1 of the 19 functions Qt declares: 1 leans on
  'operator==(QGeoRouteSegmentPrivate const&, QGeoRouteSegmentPrivate
  const&)', which Qt's source does not mark for use from outside Qt and has
  no code for that could be taken.

  What to expect
  --------------

  - The C++ QGeoRouteSegmentPrivate is created at the first use, not by
    'QGeoRouteSegmentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoRouteSegmentPrivate back gives a copy the ritual
    made for Python, in a new cute QGeoRouteSegmentPrivate.
  - Each name of Qt's QGeoRouteSegmentPrivate that has no cute function yet,
    'nextRouteSegment', 'setNextRouteSegment', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QGeoRouteSegment)
  def get(segment: QGeoRouteSegment) -> Optional[QGeoRouteSegmentPrivate]:
    """
    Calls Qt's 'QGeoRouteSegmentPrivate
    *QGeoRouteSegmentPrivate::get(QGeoRouteSegment &segment)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#get

    Parameters
    ----------

    segment : QGeoRouteSegment
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QGeoRouteSegmentPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeoRouteSegmentPrivate *QGeoRouteSegmentPrivate::get(QGeoRouteSegment
    #      &segment)
    address = Rituals.callFrom(
        'QtLocation',
        'ritual_ZN23QGeoRouteSegmentPrivate3getER16QGeoRouteSegment',
        CuteMixin._addressOf(segment),
    )
    return QGeoRouteSegmentPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoRouteSegmentPrivate'

  #  Qt's '~QGeoRouteSegmentPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoRouteSegmentPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QGeoRouteSegmentPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoRouteSegmentPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_valid = Field()
  m_legLastSegment = Field()
  m_travelTime = Field()
  m_distance = Field()
  m_path = Field()
  m_maneuver = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_valid.GET
  def _getM_valid(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoRouteSegmentPrivate::m_valid'.
    """
    #  reads the data member bool QGeoRouteSegmentPrivate::m_valid
    return self.uglySide.call('ritual_get_23QGeoRouteSegmentPrivate7m_valid')

  @m_legLastSegment.GET
  def _getM_legLastSegment(self) -> bool:
    """
    Reads Qt's data member 'bool QGeoRouteSegmentPrivate::m_legLastSegment'.
    """
    #  reads the data member bool QGeoRouteSegmentPrivate::m_legLastSegment
    return self.uglySide.call(
        'ritual_get_23QGeoRouteSegmentPrivate16m_legLastSegment',
    )

  @m_travelTime.GET
  def _getM_travelTime(self) -> int:
    """
    Reads Qt's data member 'int QGeoRouteSegmentPrivate::m_travelTime'.
    """
    #  reads the data member int QGeoRouteSegmentPrivate::m_travelTime
    return self.uglySide.call(
        'ritual_get_23QGeoRouteSegmentPrivate12m_travelTime',
    )

  @m_distance.GET
  def _getM_distance(self) -> float:
    """
    Reads Qt's data member 'qreal QGeoRouteSegmentPrivate::m_distance'.
    """
    #  reads the data member qreal QGeoRouteSegmentPrivate::m_distance
    return self.uglySide.call(
        'ritual_get_23QGeoRouteSegmentPrivate10m_distance',
    )

  @m_path.GET
  def _getM_path(self) -> QList[QGeoCoordinate]:
    """
    Reads Qt's data member 'QList<QGeoCoordinate>
    QGeoRouteSegmentPrivate::m_path' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoRouteSegmentPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoCoordinate>
    #      QGeoRouteSegmentPrivate::m_path
    address = self.uglySide.call(
        'ritual_get_23QGeoRouteSegmentPrivate6m_path',
    )
    from ..QtPositioning import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteInside(address, self)

  @m_maneuver.GET
  def _getM_maneuver(self) -> QGeoManeuver:
    """
    Reads Qt's data member 'QGeoManeuver QGeoRouteSegmentPrivate::m_maneuver'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRouteSegmentPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QGeoManeuver QGeoRouteSegmentPrivate::m_maneuver
    address = self.uglySide.call(
        'ritual_get_23QGeoRouteSegmentPrivate10m_maneuver',
    )
    from . import QGeoManeuver
    return QGeoManeuver._cuteInside(address, self)

  def valid(self) -> bool:
    """
    Calls Qt's 'bool QGeoRouteSegmentPrivate::valid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#valid
    """
    #  bool QGeoRouteSegmentPrivate::valid() const
    return self.uglySide.call('ritual_ZNK23QGeoRouteSegmentPrivate5validEv')

  def isLegLastSegment(self) -> bool:
    """
    Calls Qt's 'bool QGeoRouteSegmentPrivate::isLegLastSegment() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#isLegLastSegment
    """
    #  bool QGeoRouteSegmentPrivate::isLegLastSegment() const
    return self.uglySide.call(
        'ritual_ZNK23QGeoRouteSegmentPrivate16isLegLastSegmentEv',
    )

  def travelTime(self) -> int:
    """
    Calls Qt's 'int QGeoRouteSegmentPrivate::travelTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#travelTime
    """
    #  int QGeoRouteSegmentPrivate::travelTime() const
    return self.uglySide.call(
        'ritual_ZNK23QGeoRouteSegmentPrivate10travelTimeEv',
    )

  def distance(self) -> float:
    """
    Calls Qt's 'qreal QGeoRouteSegmentPrivate::distance() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#distance
    """
    #  qreal QGeoRouteSegmentPrivate::distance() const
    return self.uglySide.call(
        'ritual_ZNK23QGeoRouteSegmentPrivate8distanceEv',
    )

  def path(self) -> QList[QGeoCoordinate]:
    """
    Calls Qt's 'QList<QGeoCoordinate> QGeoRouteSegmentPrivate::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#path

    Returns
    -------

    QList[QGeoCoordinate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoCoordinate> QGeoRouteSegmentPrivate::path() const
    address = self.uglySide.call(
        'ritual_ZNK23QGeoRouteSegmentPrivate4pathEv',
    )
    from ..QtPositioning import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteOwning(address)

  def maneuver(self) -> QGeoManeuver:
    """
    Calls Qt's 'QGeoManeuver QGeoRouteSegmentPrivate::maneuver() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#maneuver

    Returns
    -------

    QGeoManeuver
      A new cute QGeoManeuver around the copy Qt gave back. Python owns it.
    """
    #  QGeoManeuver QGeoRouteSegmentPrivate::maneuver() const
    address = self.uglySide.call(
        'ritual_ZNK23QGeoRouteSegmentPrivate8maneuverEv',
    )
    from . import QGeoManeuver
    return QGeoManeuver._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_valid.SET
  def _setM_valid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoRouteSegmentPrivate::m_valid'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_valid', value, bool)
    #  writes the data member bool QGeoRouteSegmentPrivate::m_valid
    self.uglySide.call('ritual_set_23QGeoRouteSegmentPrivate7m_valid', value)

  @m_legLastSegment.SET
  def _setM_legLastSegment(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QGeoRouteSegmentPrivate::m_legLastSegment'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_legLastSegment', value, bool)
    #  writes the data member bool QGeoRouteSegmentPrivate::m_legLastSegment
    self.uglySide.call(
        'ritual_set_23QGeoRouteSegmentPrivate16m_legLastSegment', value,
    )

  @m_travelTime.SET
  def _setM_travelTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoRouteSegmentPrivate::m_travelTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_travelTime', value, int)
    #  writes the data member int QGeoRouteSegmentPrivate::m_travelTime
    self.uglySide.call(
        'ritual_set_23QGeoRouteSegmentPrivate12m_travelTime', value,
    )

  @m_distance.SET
  def _setM_distance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGeoRouteSegmentPrivate::m_distance'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distance', value, int, float)
    #  writes the data member qreal QGeoRouteSegmentPrivate::m_distance
    self.uglySide.call(
        'ritual_set_23QGeoRouteSegmentPrivate10m_distance', value,
    )

  @m_path.SET
  def _setM_path(self, value: QList[QGeoCoordinate]) -> None:
    """
    Writes Qt's data member 'QList<QGeoCoordinate>
    QGeoRouteSegmentPrivate::m_path'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoCoordinate
    if isinstance(value, (list, tuple)):
      value = QList[QGeoCoordinate](value)
    if not isinstance(value, QList[QGeoCoordinate]):
      raise TypeException('m_path', value, QList[QGeoCoordinate])
    #  writes the data member QList<QGeoCoordinate>
    #      QGeoRouteSegmentPrivate::m_path
    self.uglySide.call(
        'ritual_set_23QGeoRouteSegmentPrivate6m_path', self._valueOf(value),
    )

  @m_maneuver.SET
  def _setM_maneuver(self, value: QGeoManeuver) -> None:
    """
    Writes Qt's data member 'QGeoManeuver
    QGeoRouteSegmentPrivate::m_maneuver'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGeoManeuver
    if not isinstance(value, QGeoManeuver):
      raise TypeException('m_maneuver', value, QGeoManeuver)
    #  writes the data member QGeoManeuver
    #      QGeoRouteSegmentPrivate::m_maneuver
    self.uglySide.call(
        'ritual_set_23QGeoRouteSegmentPrivate10m_maneuver',
        self._valueOf(value),
    )

  @overload(bool)
  def setValid(self, valid: bool) -> None:
    """
    Calls Qt's 'void QGeoRouteSegmentPrivate::setValid(bool valid)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#setValid

    Parameters
    ----------

    valid : bool
      Passed on as it is.
    """
    #  void QGeoRouteSegmentPrivate::setValid(bool valid)
    self.uglySide.call(
        'ritual_ZN23QGeoRouteSegmentPrivate8setValidEb', valid,
    )

  @overload(bool)
  def setLegLastSegment(self, lastSegment: bool) -> None:
    """
    Calls Qt's 'void QGeoRouteSegmentPrivate::setLegLastSegment(bool
    lastSegment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#setLegLastSegment

    Parameters
    ----------

    lastSegment : bool
      Passed on as it is.
    """
    #  void QGeoRouteSegmentPrivate::setLegLastSegment(bool lastSegment)
    self.uglySide.call(
        'ritual_ZN23QGeoRouteSegmentPrivate17setLegLastSegmentEb',
        lastSegment,
    )

  @overload(int)
  def setTravelTime(self, travelTime: int) -> None:
    """
    Calls Qt's 'void QGeoRouteSegmentPrivate::setTravelTime(int travelTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#setTravelTime

    Parameters
    ----------

    travelTime : int
      Passed on as it is.
    """
    #  void QGeoRouteSegmentPrivate::setTravelTime(int travelTime)
    self.uglySide.call(
        'ritual_ZN23QGeoRouteSegmentPrivate13setTravelTimeEi', travelTime,
    )

  @overload(float)
  def setDistance(self, distance: float) -> None:
    """
    Calls Qt's 'void QGeoRouteSegmentPrivate::setDistance(qreal distance)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#setDistance

    Parameters
    ----------

    distance : float
      Passed on as it is.
    """
    #  void QGeoRouteSegmentPrivate::setDistance(qreal distance)
    self.uglySide.call(
        'ritual_ZN23QGeoRouteSegmentPrivate11setDistanceEd', distance,
    )

  @overload(QList[QGeoCoordinate])
  def setPath(self, path: QList[QGeoCoordinate]) -> None:
    """
    Calls Qt's 'void QGeoRouteSegmentPrivate::setPath(const
    QList<QGeoCoordinate> &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#setPath

    Parameters
    ----------

    path : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoRouteSegmentPrivate::setPath(const QList<QGeoCoordinate>
    #      &path)
    self.uglySide.call(
        'ritual_ZN23QGeoRouteSegmentPrivate7setPathERK5QListI14QGeoCoordina'
        'teE',
        self._valueOf(path),
    )

  @overload(QGeoManeuver)
  def setManeuver(self, maneuver: QGeoManeuver) -> None:
    """
    Calls Qt's 'void QGeoRouteSegmentPrivate::setManeuver(const QGeoManeuver
    &maneuver)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html#setManeuver

    Parameters
    ----------

    maneuver : QGeoManeuver
      Passed on as a value: Qt reads the C++ QGeoManeuver, which stays
      Python's own.
    """
    #  void QGeoRouteSegmentPrivate::setManeuver(const QGeoManeuver
    #      &maneuver)
    self.uglySide.call(
        'ritual_ZN23QGeoRouteSegmentPrivate11setManeuverERK12QGeoManeuver',
        self._valueOf(maneuver),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoRouteSegmentPrivate:
    """
    Gives a new QGeoRouteSegmentPrivate made by Qt's copy constructor: a C++
    QGeoRouteSegmentPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGeoRouteSegmentPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoRouteSegmentPrivate:
    """As '__copy__': C++ copies a QGeoRouteSegmentPrivate whole."""
    return QGeoRouteSegmentPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoRouteSegmentPrivate::QGeoRouteSegmentPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html
    """
    #  QGeoRouteSegmentPrivate::QGeoRouteSegmentPrivate()
    self._noteCreation(QGeoRouteSegmentPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN23QGeoRouteSegmentPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoRouteSegmentPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoRouteSegmentPrivate::QGeoRouteSegmentPrivate(const
    QGeoRouteSegmentPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutesegmentprivate.html

    Parameters
    ----------

    other : QGeoRouteSegmentPrivate
      Passed on as a value: Qt reads the C++ QGeoRouteSegmentPrivate, which
      stays Python's own.
    """
    #  QGeoRouteSegmentPrivate::QGeoRouteSegmentPrivate(const
    #      QGeoRouteSegmentPrivate &other)
    self._noteCreation(QGeoRouteSegmentPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN23QGeoRouteSegmentPrivateC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def nextRouteSegment(*__, **_) -> Never:
    """
    Qt's 'QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate>
    QGeoRouteSegmentPrivate::nextRouteSegment() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QGeoRouteSegmentPrivate.nextRouteSegment' has no cute function "
        "yet. Qt's 'QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> "
        "QGeoRouteSegmentPrivate::nextRouteSegment() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def setNextRouteSegment(*__, **_) -> Never:
    """
    Qt's 'void QGeoRouteSegmentPrivate::setNextRouteSegment(const
    QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> &next)': names
    'QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate>', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QGeoRouteSegmentPrivate.setNextRouteSegment' has no cute function "
        "yet. Qt's 'void QGeoRouteSegmentPrivate::setNextRouteSegment(const "
        "QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate> &next)': "
        "names 'QExplicitlySharedDataPointer<QGeoRouteSegmentPrivate>', "
        "which has no cute class yet.")
