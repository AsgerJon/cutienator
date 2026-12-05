"""
QGeoRoutingManagerEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qgeoroutingmanagerengine_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QGeoRoutingManagerEnginePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QLocale
from . import QGeoRouteRequest


class QGeoRoutingManagerEnginePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGeoRoutingManagerEnginePrivate: a plain Python
  object standing in front of one C++ QGeoRoutingManagerEnginePrivate.

  C++ hands a QGeoRoutingManagerEnginePrivate around as a copy, so every C++
  QGeoRoutingManagerEnginePrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QGeoRoutingManagerEnginePrivate yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QGeoRoutingManagerEnginePrivate that Python can read are attributes, 10 in
  all: 'managerName', 'managerVersion', 'supportedTravelModes',
  'supportedFeatureTypes', 'supportedFeatureWeights',
  'supportedRouteOptimizations', 'supportedSegmentDetails',
  'supportedManeuverDetails', 'locale', 'measurementSystem'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QGeoRoutingManagerEnginePrivate::~QGeoRoutingManagerEnginePrivate()':
    the destructor: Python removes its C++ QGeoRoutingManagerEnginePrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QGeoRoutingManagerEnginePrivate is created at the first use, not
    by 'QGeoRoutingManagerEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoRoutingManagerEnginePrivate back gives a copy the
    ritual made for Python, in a new cute QGeoRoutingManagerEnginePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoRoutingManagerEnginePrivate'

  #  Qt's '~QGeoRoutingManagerEnginePrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QGeoRoutingManagerEnginePrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QGeoRoutingManagerEnginePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoRoutingManagerEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  managerName = Field()
  managerVersion = Field()
  supportedTravelModes = Field()
  supportedFeatureTypes = Field()
  supportedFeatureWeights = Field()
  supportedRouteOptimizations = Field()
  supportedSegmentDetails = Field()
  supportedManeuverDetails = Field()
  locale = Field()
  measurementSystem = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.GET
  def _getManagerName(self) -> str:
    """
    Reads Qt's data member 'QString
    QGeoRoutingManagerEnginePrivate::managerName'.
    """
    #  reads the data member QString
    #      QGeoRoutingManagerEnginePrivate::managerName
    return self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate11managerName',
    )

  @managerVersion.GET
  def _getManagerVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QGeoRoutingManagerEnginePrivate::managerVersion'.
    """
    #  reads the data member int
    #      QGeoRoutingManagerEnginePrivate::managerVersion
    return self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate14managerVersion',
    )

  @supportedTravelModes.GET
  def _getSupportedTravelModes(self) -> QGeoRouteRequest.TravelModes:
    """
    Reads Qt's data member 'QGeoRouteRequest::TravelModes
    QGeoRoutingManagerEnginePrivate::supportedTravelModes'.
    """
    #  reads the data member QGeoRouteRequest::TravelModes
    #      QGeoRoutingManagerEnginePrivate::supportedTravelModes
    return QGeoRouteRequest.TravelModes(self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate20supportedTravelModes',
    ))

  @supportedFeatureTypes.GET
  def _getSupportedFeatureTypes(self) -> QGeoRouteRequest.FeatureTypes:
    """
    Reads Qt's data member 'QGeoRouteRequest::FeatureTypes
    QGeoRoutingManagerEnginePrivate::supportedFeatureTypes'.
    """
    #  reads the data member QGeoRouteRequest::FeatureTypes
    #      QGeoRoutingManagerEnginePrivate::supportedFeatureTypes
    return QGeoRouteRequest.FeatureTypes(self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate21supportedFeatureType'
        's',
    ))

  @supportedFeatureWeights.GET
  def _getSupportedFeatureWeights(self) -> QGeoRouteRequest.FeatureWeights:
    """
    Reads Qt's data member 'QGeoRouteRequest::FeatureWeights
    QGeoRoutingManagerEnginePrivate::supportedFeatureWeights'.
    """
    #  reads the data member QGeoRouteRequest::FeatureWeights
    #      QGeoRoutingManagerEnginePrivate::supportedFeatureWeights
    return QGeoRouteRequest.FeatureWeights(self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate23supportedFeatureWeig'
        'hts',
    ))

  @supportedRouteOptimizations.GET
  def _getSupportedRouteOptimizations(
      self,
  ) -> QGeoRouteRequest.RouteOptimizations:
    """
    Reads Qt's data member 'QGeoRouteRequest::RouteOptimizations
    QGeoRoutingManagerEnginePrivate::supportedRouteOptimizations'.
    """
    #  reads the data member QGeoRouteRequest::RouteOptimizations
    #      QGeoRoutingManagerEnginePrivate::supportedRouteOptimizations
    return QGeoRouteRequest.RouteOptimizations(self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate27supportedRouteOptimi'
        'zations',
    ))

  @supportedSegmentDetails.GET
  def _getSupportedSegmentDetails(self) -> QGeoRouteRequest.SegmentDetails:
    """
    Reads Qt's data member 'QGeoRouteRequest::SegmentDetails
    QGeoRoutingManagerEnginePrivate::supportedSegmentDetails'.
    """
    #  reads the data member QGeoRouteRequest::SegmentDetails
    #      QGeoRoutingManagerEnginePrivate::supportedSegmentDetails
    return QGeoRouteRequest.SegmentDetails(self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate23supportedSegmentDeta'
        'ils',
    ))

  @supportedManeuverDetails.GET
  def _getSupportedManeuverDetails(self) -> QGeoRouteRequest.ManeuverDetails:
    """
    Reads Qt's data member 'QGeoRouteRequest::ManeuverDetails
    QGeoRoutingManagerEnginePrivate::supportedManeuverDetails'.
    """
    #  reads the data member QGeoRouteRequest::ManeuverDetails
    #      QGeoRoutingManagerEnginePrivate::supportedManeuverDetails
    return QGeoRouteRequest.ManeuverDetails(self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate24supportedManeuverDet'
        'ails',
    ))

  @locale.GET
  def _getLocale(self) -> QLocale:
    """
    Reads Qt's data member 'QLocale QGeoRoutingManagerEnginePrivate::locale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoRoutingManagerEnginePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QLocale QGeoRoutingManagerEnginePrivate::locale
    address = self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate6locale',
    )
    return QLocale._cuteInside(address, self)

  @measurementSystem.GET
  def _getMeasurementSystem(self) -> QLocale.MeasurementSystem:
    """
    Reads Qt's data member 'QLocale::MeasurementSystem
    QGeoRoutingManagerEnginePrivate::measurementSystem'.
    """
    #  reads the data member QLocale::MeasurementSystem
    #      QGeoRoutingManagerEnginePrivate::measurementSystem
    return QLocale.MeasurementSystem(self.uglySide.call(
        'ritual_get_31QGeoRoutingManagerEnginePrivate17measurementSystem',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @managerName.SET
  def _setManagerName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QGeoRoutingManagerEnginePrivate::managerName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('managerName', value, str)
    #  writes the data member QString
    #      QGeoRoutingManagerEnginePrivate::managerName
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate11managerName', value,
    )

  @managerVersion.SET
  def _setManagerVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QGeoRoutingManagerEnginePrivate::managerVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('managerVersion', value, int)
    #  writes the data member int
    #      QGeoRoutingManagerEnginePrivate::managerVersion
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate14managerVersion',
        value,
    )

  @supportedTravelModes.SET
  def _setSupportedTravelModes(
      self,
      value: QGeoRouteRequest.TravelModes,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::TravelModes
    QGeoRoutingManagerEnginePrivate::supportedTravelModes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.TravelModes):
      raise TypeException(
          'supportedTravelModes', value, QGeoRouteRequest.TravelModes)
    #  writes the data member QGeoRouteRequest::TravelModes
    #      QGeoRoutingManagerEnginePrivate::supportedTravelModes
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate20supportedTravelModes',
        value.value,
    )

  @supportedFeatureTypes.SET
  def _setSupportedFeatureTypes(
      self,
      value: QGeoRouteRequest.FeatureTypes,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::FeatureTypes
    QGeoRoutingManagerEnginePrivate::supportedFeatureTypes'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.FeatureTypes):
      raise TypeException(
          'supportedFeatureTypes', value, QGeoRouteRequest.FeatureTypes)
    #  writes the data member QGeoRouteRequest::FeatureTypes
    #      QGeoRoutingManagerEnginePrivate::supportedFeatureTypes
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate21supportedFeatureType'
        's',
        value.value,
    )

  @supportedFeatureWeights.SET
  def _setSupportedFeatureWeights(
      self,
      value: QGeoRouteRequest.FeatureWeights,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::FeatureWeights
    QGeoRoutingManagerEnginePrivate::supportedFeatureWeights'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.FeatureWeights):
      raise TypeException(
          'supportedFeatureWeights', value, QGeoRouteRequest.FeatureWeights)
    #  writes the data member QGeoRouteRequest::FeatureWeights
    #      QGeoRoutingManagerEnginePrivate::supportedFeatureWeights
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate23supportedFeatureWeig'
        'hts',
        value.value,
    )

  @supportedRouteOptimizations.SET
  def _setSupportedRouteOptimizations(
      self,
      value: QGeoRouteRequest.RouteOptimizations,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::RouteOptimizations
    QGeoRoutingManagerEnginePrivate::supportedRouteOptimizations'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.RouteOptimizations):
      raise TypeException(
          'supportedRouteOptimizations', value, QGeoRouteRequest.RouteOptimizations)
    #  writes the data member QGeoRouteRequest::RouteOptimizations
    #      QGeoRoutingManagerEnginePrivate::supportedRouteOptimizations
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate27supportedRouteOptimi'
        'zations',
        value.value,
    )

  @supportedSegmentDetails.SET
  def _setSupportedSegmentDetails(
      self,
      value: QGeoRouteRequest.SegmentDetails,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::SegmentDetails
    QGeoRoutingManagerEnginePrivate::supportedSegmentDetails'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.SegmentDetails):
      raise TypeException(
          'supportedSegmentDetails', value, QGeoRouteRequest.SegmentDetails)
    #  writes the data member QGeoRouteRequest::SegmentDetails
    #      QGeoRoutingManagerEnginePrivate::supportedSegmentDetails
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate23supportedSegmentDeta'
        'ils',
        value.value,
    )

  @supportedManeuverDetails.SET
  def _setSupportedManeuverDetails(
      self,
      value: QGeoRouteRequest.ManeuverDetails,
  ) -> None:
    """
    Writes Qt's data member 'QGeoRouteRequest::ManeuverDetails
    QGeoRoutingManagerEnginePrivate::supportedManeuverDetails'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QGeoRouteRequest.ManeuverDetails):
      raise TypeException(
          'supportedManeuverDetails', value, QGeoRouteRequest.ManeuverDetails)
    #  writes the data member QGeoRouteRequest::ManeuverDetails
    #      QGeoRoutingManagerEnginePrivate::supportedManeuverDetails
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate24supportedManeuverDet'
        'ails',
        value.value,
    )

  @locale.SET
  def _setLocale(self, value: QLocale) -> None:
    """
    Writes Qt's data member 'QLocale
    QGeoRoutingManagerEnginePrivate::locale'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLocale):
      raise TypeException('locale', value, QLocale)
    #  writes the data member QLocale QGeoRoutingManagerEnginePrivate::locale
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate6locale',
        self._valueOf(value),
    )

  @measurementSystem.SET
  def _setMeasurementSystem(self, value: QLocale.MeasurementSystem) -> None:
    """
    Writes Qt's data member 'QLocale::MeasurementSystem
    QGeoRoutingManagerEnginePrivate::measurementSystem'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QLocale.MeasurementSystem):
      raise TypeException(
          'measurementSystem', value, QLocale.MeasurementSystem)
    #  writes the data member QLocale::MeasurementSystem
    #      QGeoRoutingManagerEnginePrivate::measurementSystem
    self.uglySide.call(
        'ritual_set_31QGeoRoutingManagerEnginePrivate17measurementSystem',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoRoutingManagerEnginePrivate:
    """
    Gives a new QGeoRoutingManagerEnginePrivate made by Qt's copy
    constructor: a C++ QGeoRoutingManagerEnginePrivate of its own, which
    Python owns, holding what this one holds.
    """
    return QGeoRoutingManagerEnginePrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoRoutingManagerEnginePrivate:
    """As '__copy__': C++ copies a QGeoRoutingManagerEnginePrivate whole."""
    return QGeoRoutingManagerEnginePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGeoRoutingManagerEnginePrivate::QGeoRoutingManagerEnginePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutingmanagerengineprivate.html
    """
    #  QGeoRoutingManagerEnginePrivate::QGeoRoutingManagerEnginePrivate()
    self._noteCreation(
        QGeoRoutingManagerEnginePrivate, lambda: Rituals.callFrom(
            'QtLocation', 'ritual_ZN31QGeoRoutingManagerEnginePrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QGeoRoutingManagerEnginePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoRoutingManagerEnginePrivate::QGeoRoutingManagerEnginePrivate(const
    QGeoRoutingManagerEnginePrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeoroutingmanagerengineprivate.html

    Parameters
    ----------

    other : QGeoRoutingManagerEnginePrivate
      Passed on as a value: Qt reads the C++ QGeoRoutingManagerEnginePrivate,
      which stays Python's own.
    """
    #  QGeoRoutingManagerEnginePrivate::QGeoRoutingManagerEnginePrivate(const
    #      QGeoRoutingManagerEnginePrivate &other)
    self._noteCreation(
        QGeoRoutingManagerEnginePrivate, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN31QGeoRoutingManagerEnginePrivateC1ERKS_',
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
