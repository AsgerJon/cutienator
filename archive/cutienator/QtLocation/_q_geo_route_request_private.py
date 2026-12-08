"""
QGeoRouteRequestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeorouterequest_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoRouteRequestPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList, QMap, QSharedData
from . import QGeoRouteRequest


class QGeoRouteRequestPrivate(QSharedData):
  """
  The cute side of Qt's QGeoRouteRequestPrivate: a plain Python object
  standing in front of one C++ QGeoRouteRequestPrivate.

  It is built on the cute 'QSharedData', as Qt's QGeoRouteRequestPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QGeoRouteRequestPrivate around as a copy, so every C++
  QGeoRouteRequestPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoRouteRequestPrivate that has a ritual and that
  Python can call so far, 1 name in all: '__eq__'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QGeoRouteRequestPrivate that Python can read are attributes, 9 in all:
  'waypoints', 'excludeAreas', 'numberAlternativeRoutes', 'travelModes',
  'featureWeights', 'routeOptimization', 'segmentDetail', 'maneuverDetail',
  'departureTime'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoRouteRequestPrivate::~QGeoRouteRequestPrivate()': the
    destructor: Python removes its C++ QGeoRouteRequestPrivate by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ QGeoRouteRequestPrivate is created at the first use, not by
    'QGeoRouteRequestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoRouteRequestPrivate back gives a copy the ritual
    made for Python, in a new cute QGeoRouteRequestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoRouteRequestPrivate'

  #  Qt's '~QGeoRouteRequestPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoRouteRequestPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23QGeoRouteRequestPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoRouteRequestPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  waypoints = Field()
  excludeAreas = Field()
  numberAlternativeRoutes = Field()
  travelModes = Field()
  featureWeights = Field()
  routeOptimization = Field()
  segmentDetail = Field()
  maneuverDetail = Field()
  departureTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @waypoints.GET
  def _getWaypoints(self) -> QList[QGeoCoordinate]:
    """
    Reads Qt's data member 'QList<QGeoCoordinate>
    QGeoRouteRequestPrivate::waypoints' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoRouteRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoCoordinate>
    #      QGeoRouteRequestPrivate::waypoints
    address = self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate9waypoints',
    )
    from ..QtPositioning import QGeoCoordinate
    return QList[QGeoCoordinate]._cuteInside(address, self)

  @excludeAreas.GET
  def _getExcludeAreas(self) -> QList[QGeoRectangle]:
    """
    Reads Qt's data member 'QList<QGeoRectangle>
    QGeoRouteRequestPrivate::excludeAreas' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QGeoRouteRequestPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoRectangle>
    #      QGeoRouteRequestPrivate::excludeAreas
    address = self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate12excludeAreas',
    )
    from ..QtPositioning import QGeoRectangle
    return QList[QGeoRectangle]._cuteInside(address, self)

  @numberAlternativeRoutes.GET
  def _getNumberAlternativeRoutes(self) -> int:
    """
    Reads Qt's data member 'int
    QGeoRouteRequestPrivate::numberAlternativeRoutes'.
    """
    #  reads the data member int
    #      QGeoRouteRequestPrivate::numberAlternativeRoutes
    return self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate23numberAlternativeRoutes',
    )

  @travelModes.GET
  def _getTravelModes(self) -> QGeoRouteRequest.TravelModes:
    """
    Reads Qt's data member 'QGeoRouteRequest::TravelModes
    QGeoRouteRequestPrivate::travelModes'.
    """
    #  reads the data member QGeoRouteRequest::TravelModes
    #      QGeoRouteRequestPrivate::travelModes
    return QGeoRouteRequest.TravelModes(self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate11travelModes',
    ))

  @featureWeights.GET
  def _getFeatureWeights(
      self,
  ) -> QMap[QGeoRouteRequest.FeatureType, QGeoRouteRequest.FeatureWeight]:
    """
    Reads Qt's data member 'QMap<QGeoRouteRequest::FeatureType,
    QGeoRouteRequest::FeatureWeight> QGeoRouteRequestPrivate::featureWeights'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRouteRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMap<QGeoRouteRequest::FeatureType,
    #      QGeoRouteRequest::FeatureWeight>
    #      QGeoRouteRequestPrivate::featureWeights
    address = self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate14featureWeights',
    )
    return QMap[QGeoRouteRequest.FeatureType, QGeoRouteRequest.FeatureWeight]._cuteInside(address, self)

  @routeOptimization.GET
  def _getRouteOptimization(self) -> QGeoRouteRequest.RouteOptimizations:
    """
    Reads Qt's data member 'QGeoRouteRequest::RouteOptimizations
    QGeoRouteRequestPrivate::routeOptimization'.
    """
    #  reads the data member QGeoRouteRequest::RouteOptimizations
    #      QGeoRouteRequestPrivate::routeOptimization
    return QGeoRouteRequest.RouteOptimizations(self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate17routeOptimization',
    ))

  @segmentDetail.GET
  def _getSegmentDetail(self) -> QGeoRouteRequest.SegmentDetail:
    """
    Reads Qt's data member 'QGeoRouteRequest::SegmentDetail
    QGeoRouteRequestPrivate::segmentDetail'.
    """
    #  reads the data member QGeoRouteRequest::SegmentDetail
    #      QGeoRouteRequestPrivate::segmentDetail
    return QGeoRouteRequest.SegmentDetail(self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate13segmentDetail',
    ))

  @maneuverDetail.GET
  def _getManeuverDetail(self) -> QGeoRouteRequest.ManeuverDetail:
    """
    Reads Qt's data member 'QGeoRouteRequest::ManeuverDetail
    QGeoRouteRequestPrivate::maneuverDetail'.
    """
    #  reads the data member QGeoRouteRequest::ManeuverDetail
    #      QGeoRouteRequestPrivate::maneuverDetail
    return QGeoRouteRequest.ManeuverDetail(self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate14maneuverDetail',
    ))

  @departureTime.GET
  def _getDepartureTime(self) -> QDateTime:
    """
    Reads Qt's data member 'QDateTime QGeoRouteRequestPrivate::departureTime'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRouteRequestPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QDateTime QGeoRouteRequestPrivate::departureTime
    address = self.uglySide.call(
        'ritual_get_23QGeoRouteRequestPrivate13departureTime',
    )
    from ..QtCore import QDateTime
    return QDateTime._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @waypoints.SET
  def _setWaypoints(self, value: QList[QGeoCoordinate]) -> None:
    """
    Writes Qt's data member 'QList<QGeoCoordinate>
    QGeoRouteRequestPrivate::waypoints'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoCoordinate
    if isinstance(value, (list, tuple)):
      value = QList[QGeoCoordinate](value)
    if not isinstance(value, QList[QGeoCoordinate]):
      raise TypeException('waypoints', value, QList[QGeoCoordinate])
    #  writes the data member QList<QGeoCoordinate>
    #      QGeoRouteRequestPrivate::waypoints
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate9waypoints',
        self._valueOf(value),
    )

  @excludeAreas.SET
  def _setExcludeAreas(self, value: QList[QGeoRectangle]) -> None:
    """
    Writes Qt's data member 'QList<QGeoRectangle>
    QGeoRouteRequestPrivate::excludeAreas'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtPositioning import QGeoRectangle
    if isinstance(value, (list, tuple)):
      value = QList[QGeoRectangle](value)
    if not isinstance(value, QList[QGeoRectangle]):
      raise TypeException('excludeAreas', value, QList[QGeoRectangle])
    #  writes the data member QList<QGeoRectangle>
    #      QGeoRouteRequestPrivate::excludeAreas
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate12excludeAreas',
        self._valueOf(value),
    )

  @numberAlternativeRoutes.SET
  def _setNumberAlternativeRoutes(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGeoRouteRequestPrivate::numberAlternativeRoutes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numberAlternativeRoutes', value, int)
    #  writes the data member int
    #      QGeoRouteRequestPrivate::numberAlternativeRoutes
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate23numberAlternativeRoutes',
        value,
    )

  @travelModes.SET
  def _setTravelModes(self, value: QGeoRouteRequest.TravelModes) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::TravelModes
    QGeoRouteRequestPrivate::travelModes'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.TravelModes):
      raise TypeException('travelModes', value, QGeoRouteRequest.TravelModes)
    #  writes the data member QGeoRouteRequest::TravelModes
    #      QGeoRouteRequestPrivate::travelModes
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate11travelModes', value.value,
    )

  @featureWeights.SET
  def _setFeatureWeights(
      self,
      value: QMap[QGeoRouteRequest.FeatureType, QGeoRouteRequest.FeatureWeight],
  ) -> None:
    """
    Writes Qt's data member 'QMap<QGeoRouteRequest::FeatureType,
    QGeoRouteRequest::FeatureWeight>
    QGeoRouteRequestPrivate::featureWeights'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[QGeoRouteRequest.FeatureType, QGeoRouteRequest.FeatureWeight](value)
    if not isinstance(value, QMap[QGeoRouteRequest.FeatureType, QGeoRouteRequest.FeatureWeight]):
      raise TypeException(
          'featureWeights', value, QMap[QGeoRouteRequest.FeatureType, QGeoRouteRequest.FeatureWeight])
    #  writes the data member QMap<QGeoRouteRequest::FeatureType,
    #      QGeoRouteRequest::FeatureWeight>
    #      QGeoRouteRequestPrivate::featureWeights
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate14featureWeights',
        self._valueOf(value),
    )

  @routeOptimization.SET
  def _setRouteOptimization(
      self,
      value: QGeoRouteRequest.RouteOptimizations,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::RouteOptimizations
    QGeoRouteRequestPrivate::routeOptimization'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.RouteOptimizations):
      raise TypeException(
          'routeOptimization', value, QGeoRouteRequest.RouteOptimizations)
    #  writes the data member QGeoRouteRequest::RouteOptimizations
    #      QGeoRouteRequestPrivate::routeOptimization
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate17routeOptimization',
        value.value,
    )

  @segmentDetail.SET
  def _setSegmentDetail(self, value: QGeoRouteRequest.SegmentDetail) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::SegmentDetail
    QGeoRouteRequestPrivate::segmentDetail'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.SegmentDetail):
      raise TypeException(
          'segmentDetail', value, QGeoRouteRequest.SegmentDetail)
    #  writes the data member QGeoRouteRequest::SegmentDetail
    #      QGeoRouteRequestPrivate::segmentDetail
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate13segmentDetail', value.value,
    )

  @maneuverDetail.SET
  def _setManeuverDetail(
      self,
      value: QGeoRouteRequest.ManeuverDetail,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::ManeuverDetail
    QGeoRouteRequestPrivate::maneuverDetail'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.ManeuverDetail):
      raise TypeException(
          'maneuverDetail', value, QGeoRouteRequest.ManeuverDetail)
    #  writes the data member QGeoRouteRequest::ManeuverDetail
    #      QGeoRouteRequestPrivate::maneuverDetail
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate14maneuverDetail', value.value,
    )

  @departureTime.SET
  def _setDepartureTime(self, value: QDateTime) -> None:
    """
    Writes Qt's data member 'QDateTime
    QGeoRouteRequestPrivate::departureTime'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QDateTime
    if not isinstance(value, QDateTime):
      raise TypeException('departureTime', value, QDateTime)
    #  writes the data member QDateTime
    #      QGeoRouteRequestPrivate::departureTime
    self.uglySide.call(
        'ritual_set_23QGeoRouteRequestPrivate13departureTime',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoRouteRequestPrivate:
    """
    Gives a new QGeoRouteRequestPrivate made by Qt's copy constructor: a C++
    QGeoRouteRequestPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QGeoRouteRequestPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoRouteRequestPrivate:
    """As '__copy__': C++ copies a QGeoRouteRequestPrivate whole."""
    return QGeoRouteRequestPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QGeoRouteRequestPrivate) -> bool:
    """
    Calls Qt's 'bool QGeoRouteRequestPrivate::operator==(const
    QGeoRouteRequestPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouterequestprivate.html#operator==

    Parameters
    ----------

    other : QGeoRouteRequestPrivate
      Passed on as a value: Qt reads the C++ QGeoRouteRequestPrivate, which
      stays Python's own.
    """
    #  bool QGeoRouteRequestPrivate::operator==(const QGeoRouteRequestPrivate
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK23QGeoRouteRequestPrivateeqERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's
    'QGeoRouteRequestPrivate::QGeoRouteRequestPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouterequestprivate.html
    """
    #  QGeoRouteRequestPrivate::QGeoRouteRequestPrivate()
    self._noteCreation(QGeoRouteRequestPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN23QGeoRouteRequestPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoRouteRequestPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoRouteRequestPrivate::QGeoRouteRequestPrivate(const
    QGeoRouteRequestPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeorouterequestprivate.html

    Parameters
    ----------

    other : QGeoRouteRequestPrivate
      Passed on as a value: Qt reads the C++ QGeoRouteRequestPrivate, which
      stays Python's own.
    """
    #  QGeoRouteRequestPrivate::QGeoRouteRequestPrivate(const
    #      QGeoRouteRequestPrivate &other)
    self._noteCreation(QGeoRouteRequestPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN23QGeoRouteRequestPrivateC1ERKS_',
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
