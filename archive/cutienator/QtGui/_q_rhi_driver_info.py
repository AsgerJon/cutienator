"""
QRhiDriverInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QRhiDriverInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiDriverInfo: a plain Python object standing in
  front of one C++ QRhiDriverInfo.

  C++ hands a QRhiDriverInfo around as a copy, so every C++ QRhiDriverInfo
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QRhiDriverInfo yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QRhiDriverInfo that Python
  can read are attributes, 4 in all: 'deviceName', 'deviceId', 'vendorId',
  'deviceType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhiDriverInfo::~QRhiDriverInfo()': the destructor: Python removes
    its C++ QRhiDriverInfo by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QRhiDriverInfo is created at the first use, not by
    'QRhiDriverInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiDriverInfo back gives a copy the ritual made for
    Python, in a new cute QRhiDriverInfo.
  """

  #  The enums Qt writes inside QRhiDriverInfo, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class DeviceType(CuteNum):
    """
    The enum 'QRhiDriverInfo::DeviceType' of Qt, with the 6 names Qt gives in
    it.
    """

    UnknownDevice = Kee[int](0)
    IntegratedDevice = Kee[int](1)
    DiscreteDevice = Kee[int](2)
    ExternalDevice = Kee[int](3)
    VirtualDevice = Kee[int](4)
    CpuDevice = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiDriverInfo'

  #  Qt's '~QRhiDriverInfo()'. Naming it makes this a value class: Python
  #  owns every C++ QRhiDriverInfo behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QRhiDriverInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiDriverInfo, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  deviceName = Field()
  deviceId = Field()
  vendorId = Field()
  deviceType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deviceName.GET
  def _getDeviceName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRhiDriverInfo::deviceName' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRhiDriverInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QRhiDriverInfo::deviceName
    address = self.uglySide.call('ritual_get_14QRhiDriverInfo10deviceName')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @deviceId.GET
  def _getDeviceId(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiDriverInfo::deviceId'.
    """
    #  reads the data member quint64 QRhiDriverInfo::deviceId
    return self.uglySide.call('ritual_get_14QRhiDriverInfo8deviceId')

  @vendorId.GET
  def _getVendorId(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiDriverInfo::vendorId'.
    """
    #  reads the data member quint64 QRhiDriverInfo::vendorId
    return self.uglySide.call('ritual_get_14QRhiDriverInfo8vendorId')

  @deviceType.GET
  def _getDeviceType(self) -> DeviceType:
    """
    Reads Qt's data member 'QRhiDriverInfo::DeviceType
    QRhiDriverInfo::deviceType'.
    """
    #  reads the data member DeviceType QRhiDriverInfo::deviceType
    return QRhiDriverInfo.DeviceType(self.uglySide.call(
        'ritual_get_14QRhiDriverInfo10deviceType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deviceName.SET
  def _setDeviceName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRhiDriverInfo::deviceName'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('deviceName', value, QByteArray)
    #  writes the data member QByteArray QRhiDriverInfo::deviceName
    self.uglySide.call(
        'ritual_set_14QRhiDriverInfo10deviceName', self._valueOf(value),
    )

  @deviceId.SET
  def _setDeviceId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiDriverInfo::deviceId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('deviceId', value, int)
    #  writes the data member quint64 QRhiDriverInfo::deviceId
    self.uglySide.call('ritual_set_14QRhiDriverInfo8deviceId', value)

  @vendorId.SET
  def _setVendorId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiDriverInfo::vendorId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vendorId', value, int)
    #  writes the data member quint64 QRhiDriverInfo::vendorId
    self.uglySide.call('ritual_set_14QRhiDriverInfo8vendorId', value)

  @deviceType.SET
  def _setDeviceType(self, value: DeviceType) -> None:
    """
    Writes Qt's data member 'QRhiDriverInfo::DeviceType
    QRhiDriverInfo::deviceType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QRhiDriverInfo.DeviceType):
      raise TypeException('deviceType', value, QRhiDriverInfo.DeviceType)
    #  writes the data member DeviceType QRhiDriverInfo::deviceType
    self.uglySide.call(
        'ritual_set_14QRhiDriverInfo10deviceType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiDriverInfo:
    """
    Gives a new QRhiDriverInfo made by Qt's copy constructor: a C++
    QRhiDriverInfo of its own, which Python owns, holding what this one
    holds.
    """
    return QRhiDriverInfo(self)

  def __deepcopy__(self, memo: dict) -> QRhiDriverInfo:
    """As '__copy__': C++ copies a QRhiDriverInfo whole."""
    return QRhiDriverInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiDriverInfo::QRhiDriverInfo()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrhidriverinfo.html#QRhiDriverInfo
    """
    #  QRhiDriverInfo::QRhiDriverInfo()
    self._noteCreation(QRhiDriverInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QRhiDriverInfoC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRhiDriverInfo) -> None:
    """
    Notes what was given, for Qt's 'QRhiDriverInfo::QRhiDriverInfo(const
    QRhiDriverInfo &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrhidriverinfo.html#QRhiDriverInfo

    Parameters
    ----------

    other : QRhiDriverInfo
      Passed on as a value: Qt reads the C++ QRhiDriverInfo, which stays
      Python's own.
    """
    #  QRhiDriverInfo::QRhiDriverInfo(const QRhiDriverInfo &other)
    self._noteCreation(QRhiDriverInfo, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QRhiDriverInfoC1ERKS_', self._valueOf(other),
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
