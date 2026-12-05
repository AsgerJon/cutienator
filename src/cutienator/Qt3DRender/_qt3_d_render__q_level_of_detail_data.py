"""
Qt3DRender::QLevelOfDetailData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qlevelofdetail_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QLevelOfDetailData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import Qt3DRender


class QLevelOfDetailData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DRender::QLevelOfDetailData: a plain Python object
  standing in front of one C++ Qt3DRender::QLevelOfDetailData.

  C++ hands a Qt3DRender::QLevelOfDetailData around as a copy, so every C++
  Qt3DRender::QLevelOfDetailData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QLevelOfDetailData yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QLevelOfDetailData that Python can read are attributes, 5 in
  all: 'camera', 'currentIndex', 'thresholdType', 'thresholds',
  'volumeOverride'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QLevelOfDetailData::~QLevelOfDetailData()': the
    destructor: Python removes its C++ Qt3DRender::QLevelOfDetailData by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DRender::QLevelOfDetailData is created at the first use, not
    by 'Qt3DRender::QLevelOfDetailData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QLevelOfDetailData back gives a copy the
    ritual made for Python, in a new cute Qt3DRender::QLevelOfDetailData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QLevelOfDetailData'

  #  Qt's '~Qt3DRender::QLevelOfDetailData()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DRender::QLevelOfDetailData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender18QLevelOfDetailDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QLevelOfDetailData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  camera = Field()
  currentIndex = Field()
  thresholdType = Field()
  thresholds = Field()
  volumeOverride = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @camera.GET
  def _getCamera(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QLevelOfDetailData::camera' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QLevelOfDetailData. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::QLevelOfDetailData::camera
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QLevelOfDetailData6camera',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @currentIndex.GET
  def _getCurrentIndex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QLevelOfDetailData::currentIndex'.
    """
    #  reads the data member int Qt3DRender::QLevelOfDetailData::currentIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender18QLevelOfDetailData12currentIndex',
    )

  @thresholdType.GET
  def _getThresholdType(self) -> Qt3DRender.QLevelOfDetail.ThresholdType:
    """
    Reads Qt's data member 'Qt3DRender::QLevelOfDetail::ThresholdType
    Qt3DRender::QLevelOfDetailData::thresholdType'.
    """
    #  reads the data member QLevelOfDetail::ThresholdType
    #      Qt3DRender::QLevelOfDetailData::thresholdType
    return Qt3DRender.QLevelOfDetail.ThresholdType(self.uglySide.call(
        'ritual_get_10Qt3DRender18QLevelOfDetailData13thresholdType',
    ))

  @thresholds.GET
  def _getThresholds(self) -> QList[float]:
    """
    Reads Qt's data member 'QList<qreal>
    Qt3DRender::QLevelOfDetailData::thresholds' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QLevelOfDetailData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<qreal>
    #      Qt3DRender::QLevelOfDetailData::thresholds
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QLevelOfDetailData10thresholds',
    )
    return QList[float]._cuteInside(address, self)

  @volumeOverride.GET
  def _getVolumeOverride(self) -> Qt3DRender.QLevelOfDetailBoundingSphere:
    """
    Reads Qt's data member 'Qt3DRender::QLevelOfDetailBoundingSphere
    Qt3DRender::QLevelOfDetailData::volumeOverride' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QLevelOfDetailData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QLevelOfDetailBoundingSphere
    #      Qt3DRender::QLevelOfDetailData::volumeOverride
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QLevelOfDetailData14volumeOverride',
    )
    return Qt3DRender.QLevelOfDetailBoundingSphere._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @camera.SET
  def _setCamera(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::QLevelOfDetailData::camera'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('camera', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::QLevelOfDetailData::camera
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QLevelOfDetailData6camera',
        self._valueOf(value),
    )

  @currentIndex.SET
  def _setCurrentIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QLevelOfDetailData::currentIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentIndex', value, int)
    #  writes the data member int
    #      Qt3DRender::QLevelOfDetailData::currentIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QLevelOfDetailData12currentIndex', value,
    )

  @thresholdType.SET
  def _setThresholdType(
      self,
      value: Qt3DRender.QLevelOfDetail.ThresholdType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLevelOfDetail::ThresholdType
    Qt3DRender::QLevelOfDetailData::thresholdType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLevelOfDetail.ThresholdType):
      raise TypeException(
          'thresholdType', value, Qt3DRender.QLevelOfDetail.ThresholdType)
    #  writes the data member QLevelOfDetail::ThresholdType
    #      Qt3DRender::QLevelOfDetailData::thresholdType
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QLevelOfDetailData13thresholdType',
        value.value,
    )

  @thresholds.SET
  def _setThresholds(self, value: QList[float]) -> None:
    """
    Writes Qt's data member 'QList<qreal>
    Qt3DRender::QLevelOfDetailData::thresholds'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[float](value)
    if not isinstance(value, QList[float]):
      raise TypeException('thresholds', value, QList[float])
    #  writes the data member QList<qreal>
    #      Qt3DRender::QLevelOfDetailData::thresholds
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QLevelOfDetailData10thresholds',
        self._valueOf(value),
    )

  @volumeOverride.SET
  def _setVolumeOverride(
      self,
      value: Qt3DRender.QLevelOfDetailBoundingSphere,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QLevelOfDetailBoundingSphere
    Qt3DRender::QLevelOfDetailData::volumeOverride'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QLevelOfDetailBoundingSphere):
      raise TypeException(
          'volumeOverride', value, Qt3DRender.QLevelOfDetailBoundingSphere)
    #  writes the data member QLevelOfDetailBoundingSphere
    #      Qt3DRender::QLevelOfDetailData::volumeOverride
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QLevelOfDetailData14volumeOverride',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QLevelOfDetailData:
    """
    Gives a new Qt3DRender::QLevelOfDetailData made by Qt's copy constructor:
    a C++ Qt3DRender::QLevelOfDetailData of its own, which Python owns,
    holding what this one holds.
    """
    return QLevelOfDetailData(self)

  def __deepcopy__(self, memo: dict) -> QLevelOfDetailData:
    """As '__copy__': C++ copies a Qt3DRender::QLevelOfDetailData whole."""
    return QLevelOfDetailData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QLevelOfDetailData::QLevelOfDetailData()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlevelofdetaildata.html
    """
    #  Qt3DRender::QLevelOfDetailData::QLevelOfDetailData()
    self._noteCreation(QLevelOfDetailData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QLevelOfDetailDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QLevelOfDetailData) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QLevelOfDetailData::QLevelOfDetailData(const
    Qt3DRender::QLevelOfDetailData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qlevelofdetaildata.html

    Parameters
    ----------

    other : QLevelOfDetailData
      Passed on as a value: Qt reads the C++ Qt3DRender::QLevelOfDetailData,
      which stays Python's own.
    """
    #  Qt3DRender::QLevelOfDetailData::QLevelOfDetailData(const
    #      Qt3DRender::QLevelOfDetailData &other)
    self._noteCreation(QLevelOfDetailData, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QLevelOfDetailDataC1ERKS0_',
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
