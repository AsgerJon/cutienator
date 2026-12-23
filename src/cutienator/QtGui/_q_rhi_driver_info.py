"""
QRhiDriverInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiDriverInfo in 'rhi/qrhi.h',
#  a folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import BytesLike, CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QByteArray


class QRhiDriverInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiDriverInfo: which graphics card a QRhi draws
  with. 'QRhi.driverInfo()' gives one:

    info = rhi.driverInfo()
    print(info.deviceName.data().decode())
    if info.deviceType is info.DeviceType.CpuDevice:
      print('no graphics card: the processor draws')

  A struct of C++ with data members alone, which a program can make as
  well. C++ hands one around as a copy, so every C++ object behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data members of Qt's struct are attributes, 4 in all, named here with
  what each holds in one just made: 'deviceName' (no bytes), 'deviceId' (0),
  'vendorId' (0), 'deviceType' ('DeviceType.UnknownDevice'); see the section
  'NAMESPACE'. The enumerating class 'DeviceType' is here too. It can be
  made from Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - 'deviceName' alone is there with every graphics API. With OpenGL it is
    the names of the maker, the card and the version in one, and the other
    three are 0 and 'UnknownDevice'.
  - 'vendorId' is 0 with Metal as well. 'deviceType' is told by Vulkan and
    Metal; Direct 3D says 'CpuDevice' where the processor draws, and
    'UnknownDevice' for everything else.
  - The Null backend draws with nothing: 'deviceName' is 'Null' and the rest
    as in one just made.
  - 'deviceName' stands for the member itself: a change made through it
    changes this object. Every other attribute is read and written in the
    C++ object at once. Anything but what the member holds is refused with
    'TypeException', and never reaches C++.
  - Qt writes no '==' for the struct: two cute objects are equal where they
    are one object, as Python has it.
  """

  class DeviceType(CuteNum):
    """
    The enum 'QRhiDriverInfo::DeviceType' of Qt, with the 6 names Qt gives
    in it.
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

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_driver_info_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of the struct, each read and written where the C++
  #  object is.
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
    the name of the graphics card, in bytes. What it gives stands for the
    member itself, and a change made through it changes this object. It
    keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QRhiDriverInfo::deviceName
    address = self.uglySide.call('ritual_cute_rhi_driver_info_device_name')
    return QByteArray._cuteInside(address, self)

  @deviceId.GET
  def _getDeviceId(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiDriverInfo::deviceId': the number
    the graphics card goes by.
    """
    #  reads the data member quint64 QRhiDriverInfo::deviceId
    return self.uglySide.call('ritual_cute_rhi_driver_info_device_id')

  @vendorId.GET
  def _getVendorId(self) -> int:
    """
    Reads Qt's data member 'quint64 QRhiDriverInfo::vendorId': the number
    the maker of the graphics card goes by.
    """
    #  reads the data member quint64 QRhiDriverInfo::vendorId
    return self.uglySide.call('ritual_cute_rhi_driver_info_vendor_id')

  @deviceType.GET
  def _getDeviceType(self) -> DeviceType:
    """
    Reads Qt's data member 'DeviceType QRhiDriverInfo::deviceType': whether
    it is a card of its own, part of the processor, and the like.
    """
    #  reads the data member DeviceType QRhiDriverInfo::deviceType
    return QRhiDriverInfo.DeviceType(self.uglySide.call(
        'ritual_cute_rhi_driver_info_device_type',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @deviceName.SET
  def _setDeviceName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRhiDriverInfo::deviceName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    value = BytesLike.fit(QByteArray, value)
    if not isinstance(value, QByteArray):
      raise TypeException('deviceName', value, QByteArray)
    #  writes the data member QByteArray QRhiDriverInfo::deviceName
    self.uglySide.call(
        'ritual_cute_rhi_driver_info_set_device_name', self._valueOf(value),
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
    self.uglySide.call('ritual_cute_rhi_driver_info_set_device_id', value)

  @vendorId.SET
  def _setVendorId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 QRhiDriverInfo::vendorId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vendorId', value, int)
    #  writes the data member quint64 QRhiDriverInfo::vendorId
    self.uglySide.call('ritual_cute_rhi_driver_info_set_vendor_id', value)

  @deviceType.SET
  def _setDeviceType(self, value: DeviceType) -> None:
    """
    Writes Qt's data member 'DeviceType QRhiDriverInfo::deviceType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhiDriverInfo.DeviceType):
      raise TypeException('deviceType', value, QRhiDriverInfo.DeviceType)
    #  writes the data member DeviceType QRhiDriverInfo::deviceType
    self.uglySide.call(
        'ritual_cute_rhi_driver_info_set_device_type',
        self._namedNumber('deviceType', value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiDriverInfo:
    """
    Gives a new QRhiDriverInfo made by C++'s copy constructor: a C++ object
    of its own, which Python owns, holding what this one holds.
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
    is called at the first use: no name, no numbers and no type.
    """
    #  QRhiDriverInfo::QRhiDriverInfo()
    self._noteCreation(
        QRhiDriverInfo, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_driver_info_new',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiDriverInfo) -> None:
    """
    Calls C++'s copy constructor of QRhiDriverInfo at once, as C++ does: it
    reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiDriverInfo
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiDriverInfo::QRhiDriverInfo(const QRhiDriverInfo &other)
    self._noteCreation(
        QRhiDriverInfo, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_driver_info_copy',
            self._valueOf(other),
        ))
    self._getUglySide()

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
