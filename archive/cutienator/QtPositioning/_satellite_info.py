"""
SatelliteInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qnmeasatelliteinfosource_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SatelliteInfo to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QMap


class SatelliteInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's SatelliteInfo: a plain Python object standing in
  front of one C++ SatelliteInfo.

  C++ hands a SatelliteInfo around as a copy, so every C++ SatelliteInfo
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's SatelliteInfo yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's SatelliteInfo that Python
  can read are attributes, 7 in all: 'satellitesInView', 'satellitesInUse',
  'inUseIds', 'satellitesInUseReceived', 'updatingGSV', 'validInView',
  'validInUse'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'SatelliteInfo::~SatelliteInfo()': the destructor: Python removes
    its C++ SatelliteInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ SatelliteInfo is created at the first use, not by
    'SatelliteInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SatelliteInfo back gives a copy the ritual made for
    Python, in a new cute SatelliteInfo.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SatelliteInfo'

  #  Qt's '~SatelliteInfo()'. Naming it makes this a value class: Python owns
  #  every C++ SatelliteInfo behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13SatelliteInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's SatelliteInfo, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  satellitesInView = Field()
  satellitesInUse = Field()
  inUseIds = Field()
  satellitesInUseReceived = Field()
  updatingGSV = Field()
  validInView = Field()
  validInUse = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @satellitesInView.GET
  def _getSatellitesInView(self) -> QList[QGeoSatelliteInfo]:
    """
    Reads Qt's data member 'QList<QGeoSatelliteInfo>
    SatelliteInfo::satellitesInView' in place: what it gives stands for the
    member itself, and a change made through it changes this SatelliteInfo.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoSatelliteInfo>
    #      SatelliteInfo::satellitesInView
    address = self.uglySide.call(
        'ritual_get_13SatelliteInfo16satellitesInView',
    )
    from . import QGeoSatelliteInfo
    return QList[QGeoSatelliteInfo]._cuteInside(address, self)

  @satellitesInUse.GET
  def _getSatellitesInUse(self) -> QList[QGeoSatelliteInfo]:
    """
    Reads Qt's data member 'QList<QGeoSatelliteInfo>
    SatelliteInfo::satellitesInUse' in place: what it gives stands for the
    member itself, and a change made through it changes this SatelliteInfo.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGeoSatelliteInfo>
    #      SatelliteInfo::satellitesInUse
    address = self.uglySide.call(
        'ritual_get_13SatelliteInfo15satellitesInUse',
    )
    from . import QGeoSatelliteInfo
    return QList[QGeoSatelliteInfo]._cuteInside(address, self)

  @inUseIds.GET
  def _getInUseIds(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> SatelliteInfo::inUseIds' in place:
    what it gives stands for the member itself, and a change made through it
    changes this SatelliteInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> SatelliteInfo::inUseIds
    address = self.uglySide.call('ritual_get_13SatelliteInfo8inUseIds')
    return QList[int]._cuteInside(address, self)

  @satellitesInUseReceived.GET
  def _getSatellitesInUseReceived(self) -> bool:
    """
    Reads Qt's data member 'bool SatelliteInfo::satellitesInUseReceived'.
    """
    #  reads the data member bool SatelliteInfo::satellitesInUseReceived
    return self.uglySide.call(
        'ritual_get_13SatelliteInfo23satellitesInUseReceived',
    )

  @updatingGSV.GET
  def _getUpdatingGSV(self) -> bool:
    """
    Reads Qt's data member 'bool SatelliteInfo::updatingGSV'.
    """
    #  reads the data member bool SatelliteInfo::updatingGSV
    return self.uglySide.call('ritual_get_13SatelliteInfo11updatingGSV')

  @validInView.GET
  def _getValidInView(self) -> bool:
    """
    Reads Qt's data member 'bool SatelliteInfo::validInView'.
    """
    #  reads the data member bool SatelliteInfo::validInView
    return self.uglySide.call('ritual_get_13SatelliteInfo11validInView')

  @validInUse.GET
  def _getValidInUse(self) -> bool:
    """
    Reads Qt's data member 'bool SatelliteInfo::validInUse'.
    """
    #  reads the data member bool SatelliteInfo::validInUse
    return self.uglySide.call('ritual_get_13SatelliteInfo10validInUse')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @satellitesInView.SET
  def _setSatellitesInView(self, value: QList[QGeoSatelliteInfo]) -> None:
    """
    Writes Qt's data member 'QList<QGeoSatelliteInfo>
    SatelliteInfo::satellitesInView'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoSatelliteInfo
    if isinstance(value, (list, tuple)):
      value = QList[QGeoSatelliteInfo](value)
    if not isinstance(value, QList[QGeoSatelliteInfo]):
      raise TypeException(
          'satellitesInView', value, QList[QGeoSatelliteInfo])
    #  writes the data member QList<QGeoSatelliteInfo>
    #      SatelliteInfo::satellitesInView
    self.uglySide.call(
        'ritual_set_13SatelliteInfo16satellitesInView', self._valueOf(value),
    )

  @satellitesInUse.SET
  def _setSatellitesInUse(self, value: QList[QGeoSatelliteInfo]) -> None:
    """
    Writes Qt's data member 'QList<QGeoSatelliteInfo>
    SatelliteInfo::satellitesInUse'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QGeoSatelliteInfo
    if isinstance(value, (list, tuple)):
      value = QList[QGeoSatelliteInfo](value)
    if not isinstance(value, QList[QGeoSatelliteInfo]):
      raise TypeException('satellitesInUse', value, QList[QGeoSatelliteInfo])
    #  writes the data member QList<QGeoSatelliteInfo>
    #      SatelliteInfo::satellitesInUse
    self.uglySide.call(
        'ritual_set_13SatelliteInfo15satellitesInUse', self._valueOf(value),
    )

  @inUseIds.SET
  def _setInUseIds(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> SatelliteInfo::inUseIds'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('inUseIds', value, QList[int])
    #  writes the data member QList<int> SatelliteInfo::inUseIds
    self.uglySide.call(
        'ritual_set_13SatelliteInfo8inUseIds', self._valueOf(value),
    )

  @satellitesInUseReceived.SET
  def _setSatellitesInUseReceived(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SatelliteInfo::satellitesInUseReceived'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('satellitesInUseReceived', value, bool)
    #  writes the data member bool SatelliteInfo::satellitesInUseReceived
    self.uglySide.call(
        'ritual_set_13SatelliteInfo23satellitesInUseReceived', value,
    )

  @updatingGSV.SET
  def _setUpdatingGSV(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SatelliteInfo::updatingGSV'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updatingGSV', value, bool)
    #  writes the data member bool SatelliteInfo::updatingGSV
    self.uglySide.call('ritual_set_13SatelliteInfo11updatingGSV', value)

  @validInView.SET
  def _setValidInView(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SatelliteInfo::validInView'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('validInView', value, bool)
    #  writes the data member bool SatelliteInfo::validInView
    self.uglySide.call('ritual_set_13SatelliteInfo11validInView', value)

  @validInUse.SET
  def _setValidInUse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool SatelliteInfo::validInUse'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('validInUse', value, bool)
    #  writes the data member bool SatelliteInfo::validInUse
    self.uglySide.call('ritual_set_13SatelliteInfo10validInUse', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> SatelliteInfo:
    """
    Gives a new SatelliteInfo made by Qt's copy constructor: a C++
    SatelliteInfo of its own, which Python owns, holding what this one holds.
    """
    return SatelliteInfo(self)

  def __deepcopy__(self, memo: dict) -> SatelliteInfo:
    """As '__copy__': C++ copies a SatelliteInfo whole."""
    return SatelliteInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'SatelliteInfo::SatelliteInfo()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/satelliteinfo.html#SatelliteInfo
    """
    #  SatelliteInfo::SatelliteInfo()
    self._noteCreation(SatelliteInfo, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN13SatelliteInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SatelliteInfo) -> None:
    """
    Notes what was given, for Qt's 'SatelliteInfo::SatelliteInfo(const
    SatelliteInfo &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/satelliteinfo.html#SatelliteInfo

    Parameters
    ----------

    other : SatelliteInfo
      Passed on as a value: Qt reads the C++ SatelliteInfo, which stays
      Python's own.
    """
    #  SatelliteInfo::SatelliteInfo(const SatelliteInfo &other)
    self._noteCreation(SatelliteInfo, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN13SatelliteInfoC1ERKS_',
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


#  Qt's 'QMap<QGeoSatelliteInfo::SatelliteSystem, SatelliteInfo>', which
#  'QMap[QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo]' gives. It is
#  completed here, in the file of the class whose rituals it has.
from . import QGeoSatelliteInfo
QMap.createSpecialization(
    QGeoSatelliteInfo.SatelliteSystem, SatelliteInfo, 'value',
    keyCrossing='enum',
    make='ritual_map_make_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
    put='ritual_map_put_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
    size='ritual_map_size_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
    key='ritual_map_key_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
    value='ritual_map_value_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
    has='ritual_map_has_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
    get='ritual_map_get_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
    drop='ritual_map_drop_QMap_QGeoSatelliteInfo__SatelliteSystem_SatelliteInfo',
)
