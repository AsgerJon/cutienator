"""
QQmlProfilerData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlprofiler_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlProfilerData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QQmlProfilerDefinitions


class QQmlProfilerData(QQmlProfilerDefinitions):
  """
  The cute side of Qt's QQmlProfilerData: a plain Python object standing in
  front of one C++ QQmlProfilerData.

  It is built on the cute 'QQmlProfilerDefinitions', as Qt's QQmlProfilerData
  is built on Qt's QQmlProfilerDefinitions, and has everything that class
  has.

  C++ hands a QQmlProfilerData around as a copy, so every C++
  QQmlProfilerData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlProfilerData yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QQmlProfilerData that Python
  can read are attributes, 4 in all: 'time', 'locationId', 'messageType',
  'detailType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlProfilerData::~QQmlProfilerData()': the destructor: Python
    removes its C++ QQmlProfilerData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlProfilerData is created at the first use, not by
    'QQmlProfilerData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProfilerData back gives a copy the ritual made
    for Python, in a new cute QQmlProfilerData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlProfilerData'

  #  What C++ makes a QQmlProfilerData of, unasked, where a QQmlProfilerData
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQmlProfilerData is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQmlProfilerData()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlProfilerData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QQmlProfilerDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlProfilerData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  time = Field()
  locationId = Field()
  messageType = Field()
  detailType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.GET
  def _getTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QQmlProfilerData::time'.
    """
    #  reads the data member qint64 QQmlProfilerData::time
    return self.uglySide.call('ritual_get_16QQmlProfilerData4time')

  @locationId.GET
  def _getLocationId(self) -> int:
    """
    Reads Qt's data member 'quintptr QQmlProfilerData::locationId'.
    """
    #  reads the data member quintptr QQmlProfilerData::locationId
    return self.uglySide.call('ritual_get_16QQmlProfilerData10locationId')

  @messageType.GET
  def _getMessageType(self) -> int:
    """
    Reads Qt's data member 'int QQmlProfilerData::messageType'.
    """
    #  reads the data member int QQmlProfilerData::messageType
    return self.uglySide.call('ritual_get_16QQmlProfilerData11messageType')

  @detailType.GET
  def _getDetailType(self) -> QQmlProfilerDefinitions.RangeType:
    """
    Reads Qt's data member 'QQmlProfilerDefinitions::RangeType
    QQmlProfilerData::detailType'.
    """
    #  reads the data member RangeType QQmlProfilerData::detailType
    return QQmlProfilerDefinitions.RangeType(self.uglySide.call(
        'ritual_get_16QQmlProfilerData10detailType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @time.SET
  def _setTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQmlProfilerData::time'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('time', value, int)
    #  writes the data member qint64 QQmlProfilerData::time
    self.uglySide.call('ritual_set_16QQmlProfilerData4time', value)

  @locationId.SET
  def _setLocationId(self, value: int) -> None:
    """
    Writes Qt's data member 'quintptr QQmlProfilerData::locationId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('locationId', value, int)
    #  writes the data member quintptr QQmlProfilerData::locationId
    self.uglySide.call('ritual_set_16QQmlProfilerData10locationId', value)

  @messageType.SET
  def _setMessageType(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlProfilerData::messageType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('messageType', value, int)
    #  writes the data member int QQmlProfilerData::messageType
    self.uglySide.call('ritual_set_16QQmlProfilerData11messageType', value)

  @detailType.SET
  def _setDetailType(self, value: QQmlProfilerDefinitions.RangeType) -> None:
    """
    Writes Qt's data member 'QQmlProfilerDefinitions::RangeType
    QQmlProfilerData::detailType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlProfilerDefinitions.RangeType):
      raise TypeException(
          'detailType', value, QQmlProfilerDefinitions.RangeType)
    #  writes the data member RangeType QQmlProfilerData::detailType
    self.uglySide.call(
        'ritual_set_16QQmlProfilerData10detailType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlProfilerData:
    """
    Gives a new QQmlProfilerData made by Qt's copy constructor: a C++
    QQmlProfilerData of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlProfilerData(self)

  def __deepcopy__(self, memo: dict) -> QQmlProfilerData:
    """As '__copy__': C++ copies a QQmlProfilerData whole."""
    return QQmlProfilerData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(int)
  @overload(int, int)
  @overload(int, int, QQmlProfilerDefinitions.RangeType)
  @overload(int, int, QQmlProfilerDefinitions.RangeType, int)
  def __init__(
      self,
      time: int = -1,
      messageType: int = -1,
      detailType: QQmlProfilerDefinitions.RangeType = (
          QQmlProfilerDefinitions.RangeType.MaximumRangeType),
      locationId: int = 0,
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlProfilerData::QQmlProfilerData(qint64
    time, int messageType, RangeType detailType, quintptr locationId)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprofilerdata.html#QQmlProfilerData

    Parameters
    ----------

    time : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    messageType : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    detailType : QQmlProfilerDefinitions.RangeType
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlProfilerDefinitions.RangeType.MaximumRangeType.

    locationId : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  QQmlProfilerData::QQmlProfilerData(qint64 time, int messageType,
    #      RangeType detailType, quintptr locationId)
    self._noteCreation(QQmlProfilerData, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN16QQmlProfilerDataC1ExiN23QQmlProfilerDefinitions9RangeTy'
        'peEy',
        time, messageType, detailType.value, locationId,
    ))

  @overload(THIS)
  def __init__(self, other: QQmlProfilerData) -> None:
    """
    Notes what was given, for Qt's 'QQmlProfilerData::QQmlProfilerData(const
    QQmlProfilerData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprofilerdata.html#QQmlProfilerData

    Parameters
    ----------

    other : QQmlProfilerData
      Passed on as a value: Qt reads the C++ QQmlProfilerData, which stays
      Python's own.
    """
    #  QQmlProfilerData::QQmlProfilerData(const QQmlProfilerData &other)
    self._noteCreation(QQmlProfilerData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QQmlProfilerDataC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QQmlProfilerData>': the list of QQmlProfilerData, which
#  'QList[QQmlProfilerData]' gives. It is made here, so that there is one as
#  soon as there can be a QQmlProfilerData.
QList.createSpecialization(
    QQmlProfilerData, 'value',
    make='ritual_list_make_QQmlProfilerData',
    add='ritual_list_add_QQmlProfilerData',
    size='ritual_list_size_QQmlProfilerData',
    at='ritual_list_at_QQmlProfilerData',
    drop='ritual_list_drop_QQmlProfilerData',
)
