"""
QGeoRoutePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeoroute_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGeoRoutePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QMap, QSharedData
from . import QGeoRouteRequest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QVariant
  from ..QtPositioning import QGeoCoordinate, QGeoRectangle
  from . import QGeoRoute, QGeoRouteSegment
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGeoCoordinate = WAIT['QGeoCoordinate']
  QGeoRectangle = WAIT['QGeoRectangle']
  QGeoRoute = WAIT['QGeoRoute']
  QGeoRouteSegment = WAIT['QGeoRouteSegment']
  QVariant = WAIT['QVariant']


class QGeoRoutePrivate(QSharedData):
  """
  The cute side of Qt's QGeoRoutePrivate: a plain Python object standing in
  front of one C++ QGeoRoutePrivate.

  It is built on the cute 'QSharedData', as Qt's QGeoRoutePrivate is built on
  Qt's QSharedData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QGeoRoutePrivate that has a ritual and that Python
  can call so far, 28 names in all: '__eq__', 'equals', 'setId', 'id',
  'setRequest', 'request', 'setBounds', 'bounds', 'setTravelTime',
  'travelTime', 'setDistance', 'distance', 'setTravelMode', 'travelMode',
  'setPath', 'path', 'setFirstSegment', 'firstSegment', 'segmentsCount',
  'segments', 'setRouteLegs', 'routeLegs', 'setExtendedAttributes',
  'extendedAttributes', 'setLegIndex', 'legIndex', 'setContainingRoute',
  'containingRoute'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QGeoRoutePrivate that Python can read are
  attributes, 13 in all: 'm_id', 'm_request', 'm_bounds', 'm_routeSegments',
  'm_travelTime', 'm_distance', 'm_travelMode', 'm_path', 'm_legs',
  'm_firstSegment', 'm_numSegments', 'm_extendedAttributes', 'm_legIndex';
  see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 30 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QGeoRoutePrivate is created at the first use, not by
    'QGeoRoutePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QGeoRoutePrivate.
  - Each name of Qt's QGeoRoutePrivate that has no cute function yet,
    'forEachSegment', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoRoutePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoRoutePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_id = Field()
  m_request = Field()
  m_bounds = Field()
  m_routeSegments = Field()
  m_travelTime = Field()
  m_distance = Field()
  m_travelMode = Field()
  m_path = Field()
  m_legs = Field()
  m_firstSegment = Field()
  m_numSegments = Field()
  m_extendedAttributes = Field()
  m_legIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> str:
    """
    Reads Qt's data member 'QString QGeoRoutePrivate::m_id'.
    """
    #  reads the data member QString QGeoRoutePrivate::m_id
    return self.uglySide.call('ritual_get_16QGeoRoutePrivate4m_id')

  @m_request.GET
  def _getM_request(self) -> QGeoRouteRequest:
    """
    Reads Qt's data member 'QGeoRouteRequest QGeoRoutePrivate::m_request' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRoutePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoRouteRequest QGeoRoutePrivate::m_request
    address = self.uglySide.call('ritual_get_16QGeoRoutePrivate9m_request')
    return QGeoRouteRequest._cuteInside(address, self)

  @m_bounds.GET
  def _getM_bounds(self) -> QGeoRectangle:
    """
    Reads Qt's data member 'QGeoRectangle QGeoRoutePrivate::m_bounds' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRoutePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoRectangle QGeoRoutePrivate::m_bounds
    address = self.uglySide.call('ritual_get_16QGeoRoutePrivate8m_bounds')
    from ..QtPositioning import QGeoRectangle
    return QGeoRectangle._cuteInside(address, self)

  @m_routeSegments.GET
  def _getM_routeSegments(self) -> QList[QGeoRouteSegment]:
    """
    Reads Qt's data member 'QList<QGeoRouteSegment>
    QGeoRoutePrivate::m_routeSegments' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoRoutePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoRouteSegment>
    #      QGeoRoutePrivate::m_routeSegments
    address = self.uglySide.call(
        'ritual_get_16QGeoRoutePrivate15m_routeSegments',
    )
    from . import QGeoRouteSegment
    return QList[QGeoRouteSegment]._cuteInside(address, self)

  @m_travelTime.GET
  def _getM_travelTime(self) -> int:
    """
    Reads Qt's data member 'int QGeoRoutePrivate::m_travelTime'.
    """
    #  reads the data member int QGeoRoutePrivate::m_travelTime
    return self.uglySide.call('ritual_get_16QGeoRoutePrivate12m_travelTime')

  @m_distance.GET
  def _getM_distance(self) -> float:
    """
    Reads Qt's data member 'qreal QGeoRoutePrivate::m_distance'.
    """
    #  reads the data member qreal QGeoRoutePrivate::m_distance
    return self.uglySide.call('ritual_get_16QGeoRoutePrivate10m_distance')

  @m_travelMode.GET
  def _getM_travelMode(self) -> QGeoRouteRequest.TravelMode:
    """
    Reads Qt's data member 'QGeoRouteRequest::TravelMode
    QGeoRoutePrivate::m_travelMode'.
    """
    #  reads the data member QGeoRouteRequest::TravelMode
    #      QGeoRoutePrivate::m_travelMode
    return QGeoRouteRequest.TravelMode(self.uglySide.call(
        'ritual_get_16QGeoRoutePrivate12m_travelMode',
    ))

  @m_path.GET
  def _getM_path(self) -> QList[QGeoCoordinate]:
    """
    Reads Qt's data member 'QList<QGeoCoordinate> QGeoRoutePrivate::m_path'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRoutePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QGeoCoordinate> QGeoRoutePrivate::m_path
    address = self.uglySide.call('ritual_get_16QGeoRoutePrivate6m_path')
    from ..QtPositioning import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteInside(address, self)

  @m_legs.GET
  def _getM_legs(self) -> QList[QGeoRoute]:
    """
    Reads Qt's data member 'QList<QGeoRoute> QGeoRoutePrivate::m_legs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRoutePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QGeoRoute> QGeoRoutePrivate::m_legs
    address = self.uglySide.call('ritual_get_16QGeoRoutePrivate6m_legs')
    from . import QGeoRoute
    return QList[QGeoRoute]._cuteInside(address, self)

  @m_firstSegment.GET
  def _getM_firstSegment(self) -> QGeoRouteSegment:
    """
    Reads Qt's data member 'QGeoRouteSegment
    QGeoRoutePrivate::m_firstSegment' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGeoRoutePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QGeoRouteSegment
    #      QGeoRoutePrivate::m_firstSegment
    address = self.uglySide.call(
        'ritual_get_16QGeoRoutePrivate14m_firstSegment',
    )
    from . import QGeoRouteSegment
    return QGeoRouteSegment._cuteInside(address, self)

  @m_numSegments.GET
  def _getM_numSegments(self) -> int:
    """
    Reads Qt's data member 'int QGeoRoutePrivate::m_numSegments'.
    """
    #  reads the data member int QGeoRoutePrivate::m_numSegments
    return self.uglySide.call('ritual_get_16QGeoRoutePrivate13m_numSegments')

  @m_extendedAttributes.GET
  def _getM_extendedAttributes(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QGeoRoutePrivate::m_extendedAttributes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoRoutePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QGeoRoutePrivate::m_extendedAttributes
    address = self.uglySide.call(
        'ritual_get_16QGeoRoutePrivate20m_extendedAttributes',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  @m_legIndex.GET
  def _getM_legIndex(self) -> int:
    """
    Reads Qt's data member 'int QGeoRoutePrivate::m_legIndex'.
    """
    #  reads the data member int QGeoRoutePrivate::m_legIndex
    return self.uglySide.call('ritual_get_16QGeoRoutePrivate10m_legIndex')

  @overload(THIS)
  def equals(self, other: QGeoRoutePrivate) -> bool:
    """
    Calls Qt's 'bool QGeoRoutePrivate::equals(const QGeoRoutePrivate &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#equals

    Parameters
    ----------

    other : QGeoRoutePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QGeoRoutePrivate::equals(const QGeoRoutePrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK16QGeoRoutePrivate6equalsERKS_', self._addressOf(other),
    )

  def id(self) -> str:
    """
    Calls Qt's 'QString QGeoRoutePrivate::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#id

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QGeoRoutePrivate::id() const
    return self.uglySide.call('ritual_ZNK16QGeoRoutePrivate2idEv')

  def request(self) -> QGeoRouteRequest:
    """
    Calls Qt's 'QGeoRouteRequest QGeoRoutePrivate::request() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#request

    Returns
    -------

    QGeoRouteRequest
      A new cute QGeoRouteRequest around the copy Qt gave back. Python owns
      it.
    """
    #  QGeoRouteRequest QGeoRoutePrivate::request() const
    address = self.uglySide.call('ritual_ZNK16QGeoRoutePrivate7requestEv')
    return QGeoRouteRequest._cuteOwning(address)

  def bounds(self) -> QGeoRectangle:
    """
    Calls Qt's 'QGeoRectangle QGeoRoutePrivate::bounds() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#bounds

    Returns
    -------

    QGeoRectangle
      A new cute QGeoRectangle around the copy Qt gave back. Python owns it.
    """
    #  QGeoRectangle QGeoRoutePrivate::bounds() const
    address = self.uglySide.call('ritual_ZNK16QGeoRoutePrivate6boundsEv')
    from ..QtPositioning import QGeoRectangle
    return QGeoRectangle._cuteOwning(address)

  def travelTime(self) -> int:
    """
    Calls Qt's 'int QGeoRoutePrivate::travelTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#travelTime
    """
    #  int QGeoRoutePrivate::travelTime() const
    return self.uglySide.call('ritual_ZNK16QGeoRoutePrivate10travelTimeEv')

  def distance(self) -> float:
    """
    Calls Qt's 'qreal QGeoRoutePrivate::distance() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#distance
    """
    #  qreal QGeoRoutePrivate::distance() const
    return self.uglySide.call('ritual_ZNK16QGeoRoutePrivate8distanceEv')

  def travelMode(self) -> QGeoRouteRequest.TravelMode:
    """
    Calls Qt's 'QGeoRouteRequest::TravelMode QGeoRoutePrivate::travelMode()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#travelMode

    Returns
    -------

    QGeoRouteRequest.TravelMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QGeoRouteRequest.TravelMode(number)' gives.
    """
    #  QGeoRouteRequest::TravelMode QGeoRoutePrivate::travelMode() const
    return QGeoRouteRequest.TravelMode(self.uglySide.call(
        'ritual_ZNK16QGeoRoutePrivate10travelModeEv',
    ))

  def path(self) -> QList[QGeoCoordinate]:
    """
    Calls Qt's 'QList<QGeoCoordinate> QGeoRoutePrivate::path() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#path

    Returns
    -------

    QList[QGeoCoordinate]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoCoordinate> QGeoRoutePrivate::path() const
    address = self.uglySide.call('ritual_ZNK16QGeoRoutePrivate4pathEv')
    from ..QtPositioning import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteOwning(address)

  def firstSegment(self) -> QGeoRouteSegment:
    """
    Calls Qt's 'QGeoRouteSegment QGeoRoutePrivate::firstSegment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#firstSegment

    Returns
    -------

    QGeoRouteSegment
      A new cute QGeoRouteSegment around the copy Qt gave back. Python owns
      it.
    """
    #  QGeoRouteSegment QGeoRoutePrivate::firstSegment() const
    address = self.uglySide.call(
        'ritual_ZNK16QGeoRoutePrivate12firstSegmentEv',
    )
    from . import QGeoRouteSegment
    return QGeoRouteSegment._cuteOwning(address)

  def segmentsCount(self) -> int:
    """
    Calls Qt's 'int QGeoRoutePrivate::segmentsCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#segmentsCount
    """
    #  int QGeoRoutePrivate::segmentsCount() const
    return self.uglySide.call(
        'ritual_ZNK16QGeoRoutePrivate13segmentsCountEv',
    )

  def segments(self) -> QList[QGeoRouteSegment]:
    """
    Calls Qt's 'QList<QGeoRouteSegment> QGeoRoutePrivate::segments() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#segments

    Returns
    -------

    QList[QGeoRouteSegment]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoRouteSegment> QGeoRoutePrivate::segments() const
    address = self.uglySide.call('ritual_ZNK16QGeoRoutePrivate8segmentsEv')
    from . import QGeoRouteSegment
    return QList[QGeoRouteSegment]._cuteOwning(address)

  def routeLegs(self) -> QList[QGeoRoute]:
    """
    Calls Qt's 'QList<QGeoRoute> QGeoRoutePrivate::routeLegs() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#routeLegs

    Returns
    -------

    QList[QGeoRoute]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QGeoRoute> QGeoRoutePrivate::routeLegs() const
    address = self.uglySide.call('ritual_ZNK16QGeoRoutePrivate9routeLegsEv')
    from . import QGeoRoute
    return QList[QGeoRoute]._cuteOwning(address)

  def extendedAttributes(self) -> QMap[str, QVariant]:
    """
    Calls Qt's 'QVariantMap QGeoRoutePrivate::extendedAttributes() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#extendedAttributes

    Returns
    -------

    QMap[str, QVariant]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QVariantMap QGeoRoutePrivate::extendedAttributes() const
    address = self.uglySide.call(
        'ritual_ZNK16QGeoRoutePrivate18extendedAttributesEv',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteOwning(address)

  def legIndex(self) -> int:
    """
    Calls Qt's 'int QGeoRoutePrivate::legIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#legIndex
    """
    #  int QGeoRoutePrivate::legIndex() const
    return self.uglySide.call('ritual_ZNK16QGeoRoutePrivate8legIndexEv')

  def containingRoute(self) -> QGeoRoute:
    """
    Calls Qt's 'QGeoRoute QGeoRoutePrivate::containingRoute() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#containingRoute

    Returns
    -------

    QGeoRoute
      A new cute QGeoRoute around the copy Qt gave back. Python owns it.
    """
    #  QGeoRoute QGeoRoutePrivate::containingRoute() const
    address = self.uglySide.call(
        'ritual_ZNK16QGeoRoutePrivate15containingRouteEv',
    )
    from . import QGeoRoute
    return QGeoRoute._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QGeoRoutePrivate::m_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_id', value, str)
    #  writes the data member QString QGeoRoutePrivate::m_id
    self.uglySide.call('ritual_set_16QGeoRoutePrivate4m_id', value)

  @m_request.SET
  def _setM_request(self, value: QGeoRouteRequest) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest QGeoRoutePrivate::m_request'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest):
      raise TypeException('m_request', value, QGeoRouteRequest)
    #  writes the data member QGeoRouteRequest QGeoRoutePrivate::m_request
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate9m_request', self._valueOf(value),
    )

  @m_bounds.SET
  def _setM_bounds(self, value: QGeoRectangle) -> None:
    """
    Writes Qt's data member 'QGeoRectangle QGeoRoutePrivate::m_bounds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoRectangle
    if not isinstance(value, QGeoRectangle):
      raise TypeException('m_bounds', value, QGeoRectangle)
    #  writes the data member QGeoRectangle QGeoRoutePrivate::m_bounds
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate8m_bounds', self._valueOf(value),
    )

  @m_routeSegments.SET
  def _setM_routeSegments(self, value: QList[QGeoRouteSegment]) -> None:
    """
    Writes Qt's data member 'QList<QGeoRouteSegment>
    QGeoRoutePrivate::m_routeSegments'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoRouteSegment
    if isinstance(value, (list, tuple)):
      value = QList[QGeoRouteSegment](value)
    if not isinstance(value, QList[QGeoRouteSegment]):
      raise TypeException('m_routeSegments', value, QList[QGeoRouteSegment])
    #  writes the data member QList<QGeoRouteSegment>
    #      QGeoRoutePrivate::m_routeSegments
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate15m_routeSegments',
        self._valueOf(value),
    )

  @m_travelTime.SET
  def _setM_travelTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoRoutePrivate::m_travelTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_travelTime', value, int)
    #  writes the data member int QGeoRoutePrivate::m_travelTime
    self.uglySide.call('ritual_set_16QGeoRoutePrivate12m_travelTime', value)

  @m_distance.SET
  def _setM_distance(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGeoRoutePrivate::m_distance'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distance', value, int, float)
    #  writes the data member qreal QGeoRoutePrivate::m_distance
    self.uglySide.call('ritual_set_16QGeoRoutePrivate10m_distance', value)

  @m_travelMode.SET
  def _setM_travelMode(self, value: QGeoRouteRequest.TravelMode) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::TravelMode
    QGeoRoutePrivate::m_travelMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.TravelMode):
      raise TypeException('m_travelMode', value, QGeoRouteRequest.TravelMode)
    #  writes the data member QGeoRouteRequest::TravelMode
    #      QGeoRoutePrivate::m_travelMode
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate12m_travelMode', value.value,
    )

  @m_path.SET
  def _setM_path(self, value: QList[QGeoCoordinate]) -> None:
    """
    Writes Qt's data member 'QList<QGeoCoordinate> QGeoRoutePrivate::m_path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoCoordinate
    if isinstance(value, (list, tuple)):
      value = QList[QGeoCoordinate](value)
    if not isinstance(value, QList[QGeoCoordinate]):
      raise TypeException('m_path', value, QList[QGeoCoordinate])
    #  writes the data member QList<QGeoCoordinate> QGeoRoutePrivate::m_path
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate6m_path', self._valueOf(value),
    )

  @m_legs.SET
  def _setM_legs(self, value: QList[QGeoRoute]) -> None:
    """
    Writes Qt's data member 'QList<QGeoRoute> QGeoRoutePrivate::m_legs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoRoute
    if isinstance(value, (list, tuple)):
      value = QList[QGeoRoute](value)
    if not isinstance(value, QList[QGeoRoute]):
      raise TypeException('m_legs', value, QList[QGeoRoute])
    #  writes the data member QList<QGeoRoute> QGeoRoutePrivate::m_legs
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate6m_legs', self._valueOf(value),
    )

  @m_firstSegment.SET
  def _setM_firstSegment(self, value: QGeoRouteSegment) -> None:
    """
    Writes Qt's data member 'QGeoRouteSegment
    QGeoRoutePrivate::m_firstSegment'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoRouteSegment
    if not isinstance(value, QGeoRouteSegment):
      raise TypeException('m_firstSegment', value, QGeoRouteSegment)
    #  writes the data member QGeoRouteSegment
    #      QGeoRoutePrivate::m_firstSegment
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate14m_firstSegment',
        self._valueOf(value),
    )

  @m_numSegments.SET
  def _setM_numSegments(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoRoutePrivate::m_numSegments'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_numSegments', value, int)
    #  writes the data member int QGeoRoutePrivate::m_numSegments
    self.uglySide.call('ritual_set_16QGeoRoutePrivate13m_numSegments', value)

  @m_extendedAttributes.SET
  def _setM_extendedAttributes(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QGeoRoutePrivate::m_extendedAttributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('m_extendedAttributes', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QGeoRoutePrivate::m_extendedAttributes
    self.uglySide.call(
        'ritual_set_16QGeoRoutePrivate20m_extendedAttributes',
        self._valueOf(value),
    )

  @m_legIndex.SET
  def _setM_legIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGeoRoutePrivate::m_legIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_legIndex', value, int)
    #  writes the data member int QGeoRoutePrivate::m_legIndex
    self.uglySide.call('ritual_set_16QGeoRoutePrivate10m_legIndex', value)

  @overload(str)
  def setId(self, id: str) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setId(const QString &id)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#setId

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QGeoRoutePrivate::setId(const QString &id)
    self.uglySide.call('ritual_ZN16QGeoRoutePrivate5setIdERK7QString', id)

  @overload(QGeoRouteRequest)
  def setRequest(self, request: QGeoRouteRequest) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setRequest(const QGeoRouteRequest
    &request)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#setRequest

    Parameters
    ----------

    request : QGeoRouteRequest
      Passed on as a value: Qt reads the C++ QGeoRouteRequest, which stays
      Python's own.
    """
    #  void QGeoRoutePrivate::setRequest(const QGeoRouteRequest &request)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate10setRequestERK16QGeoRouteRequest',
        self._valueOf(request),
    )

  @overload(QGeoRectangle)
  def setBounds(self, bounds: QGeoRectangle) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setBounds(const QGeoRectangle
    &bounds)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#setBounds

    Parameters
    ----------

    bounds : QGeoRectangle
      Passed on as a value: Qt reads the C++ QGeoRectangle, which stays
      Python's own.
    """
    #  void QGeoRoutePrivate::setBounds(const QGeoRectangle &bounds)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate9setBoundsERK13QGeoRectangle',
        self._valueOf(bounds),
    )

  @overload(int)
  def setTravelTime(self, travelTime: int) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setTravelTime(int travelTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#setTravelTime

    Parameters
    ----------

    travelTime : int
      Passed on as it is.
    """
    #  void QGeoRoutePrivate::setTravelTime(int travelTime)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate13setTravelTimeEi', travelTime,
    )

  @overload(float)
  def setDistance(self, distance: float) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setDistance(qreal distance)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#setDistance

    Parameters
    ----------

    distance : float
      Passed on as it is.
    """
    #  void QGeoRoutePrivate::setDistance(qreal distance)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate11setDistanceEd', distance,
    )

  @overload(QGeoRouteRequest.TravelMode)
  def setTravelMode(self, mode: QGeoRouteRequest.TravelMode) -> None:
    """
    Calls Qt's 'void
    QGeoRoutePrivate::setTravelMode(QGeoRouteRequest::TravelMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#setTravelMode

    Parameters
    ----------

    mode : QGeoRouteRequest.TravelMode
      Passed on as its number.
    """
    #  void QGeoRoutePrivate::setTravelMode(QGeoRouteRequest::TravelMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate13setTravelModeEN16QGeoRouteRequest10Tr'
        'avelModeE',
        mode.value,
    )

  @overload(QList[QGeoCoordinate])
  def setPath(self, path: QList[QGeoCoordinate]) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setPath(const QList<QGeoCoordinate>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#setPath

    Parameters
    ----------

    path : QList[QGeoCoordinate]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoRoutePrivate::setPath(const QList<QGeoCoordinate> &path)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate7setPathERK5QListI14QGeoCoordinateE',
        self._valueOf(path),
    )

  @overload(QGeoRouteSegment)
  def setFirstSegment(self, firstSegment: QGeoRouteSegment) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setFirstSegment(const QGeoRouteSegment
    &firstSegment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#setFirstSegment

    Parameters
    ----------

    firstSegment : QGeoRouteSegment
      Passed on as a value: Qt reads the C++ QGeoRouteSegment, which stays
      Python's own.
    """
    #  void QGeoRoutePrivate::setFirstSegment(const QGeoRouteSegment
    #      &firstSegment)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate15setFirstSegmentERK16QGeoRouteSegment',
        self._valueOf(firstSegment),
    )

  @overload(QList[QGeoRoute])
  def setRouteLegs(self, legs: QList[QGeoRoute]) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setRouteLegs(const QList<QGeoRoute>
    &legs)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#setRouteLegs

    Parameters
    ----------

    legs : QList[QGeoRoute]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QGeoRoutePrivate::setRouteLegs(const QList<QGeoRoute> &legs)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate12setRouteLegsERK5QListI9QGeoRouteE',
        self._valueOf(legs),
    )

  @overload(QMap[str, QVariant])
  def setExtendedAttributes(
      self,
      extendedAttributes: QMap[str, QVariant],
  ) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setExtendedAttributes(const
    QVariantMap &extendedAttributes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#setExtendedAttributes

    Parameters
    ----------

    extendedAttributes : QMap[str, QVariant]
      Passed on as a map of Qt: Qt reads the C++ map, which stays Python's
      own. A dict of Python is made into one first, and refused when a key or
      a value does not fit.
    """
    #  void QGeoRoutePrivate::setExtendedAttributes(const QVariantMap
    #      &extendedAttributes)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate21setExtendedAttributesERK4QMapI7QStrin'
        'g8QVariantE',
        self._valueOf(extendedAttributes),
    )

  @overload(int)
  def setLegIndex(self, idx: int) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setLegIndex(int idx)'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#setLegIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  void QGeoRoutePrivate::setLegIndex(int idx)
    self.uglySide.call('ritual_ZN16QGeoRoutePrivate11setLegIndexEi', idx)

  @overload(QGeoRoute)
  def setContainingRoute(self, route: QGeoRoute) -> None:
    """
    Calls Qt's 'void QGeoRoutePrivate::setContainingRoute(const QGeoRoute
    &route)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#setContainingRoute

    Parameters
    ----------

    route : QGeoRoute
      Passed on as a value: Qt reads the C++ QGeoRoute, which stays Python's
      own.
    """
    #  void QGeoRoutePrivate::setContainingRoute(const QGeoRoute &route)
    self.uglySide.call(
        'ritual_ZN16QGeoRoutePrivate18setContainingRouteERK9QGeoRoute',
        self._valueOf(route),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __eq__(self, other: QGeoRoutePrivate) -> bool:
    """
    Calls Qt's 'bool QGeoRoutePrivate::operator==(const QGeoRoutePrivate
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeorouteprivate.html#operator==

    Parameters
    ----------

    other : QGeoRoutePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QGeoRoutePrivate::operator==(const QGeoRoutePrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK16QGeoRoutePrivateeqERKS_', self._addressOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QGeoRoutePrivate::QGeoRoutePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouteprivate.html#QGeoRoutePrivate
    """
    #  QGeoRoutePrivate::QGeoRoutePrivate()
    self._noteCreation(QGeoRoutePrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN16QGeoRoutePrivateC1Ev',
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
  def forEachSegment(*__, **_) -> Never:
    """
    Qt's 'QGeoRoutePrivate::forEachSegment': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QGeoRoutePrivate.forEachSegment' has no cute function yet. Qt's "
        "'QGeoRoutePrivate::forEachSegment': a template: a pattern and no "
        "single function.")
