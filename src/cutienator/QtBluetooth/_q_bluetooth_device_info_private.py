"""
QBluetoothDeviceInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtBluetooth/6.12.0/QtBluetooth/private/qbluetoothdeviceinfo_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QBluetoothDeviceInfoPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList, QMultiHash
from . import QBluetoothDeviceInfo


class QBluetoothDeviceInfoPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBluetoothDeviceInfoPrivate: a plain Python object
  standing in front of one C++ QBluetoothDeviceInfoPrivate.

  C++ hands a QBluetoothDeviceInfoPrivate around as a copy, so every C++
  QBluetoothDeviceInfoPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QBluetoothDeviceInfoPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QBluetoothDeviceInfoPrivate that Python can read are attributes, 13 in all:
  'valid', 'cached', 'rssi', 'minorDeviceClass', 'address', 'name',
  'majorDeviceClass', 'serviceClasses', 'serviceUuids', 'manufacturerData',
  'serviceData', 'deviceCoreConfiguration', 'deviceUuid'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBluetoothDeviceInfoPrivate::~QBluetoothDeviceInfoPrivate()': the
    destructor: Python removes its C++ QBluetoothDeviceInfoPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QBluetoothDeviceInfoPrivate is created at the first use, not by
    'QBluetoothDeviceInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBluetoothDeviceInfoPrivate back gives a copy the
    ritual made for Python, in a new cute QBluetoothDeviceInfoPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBluetoothDeviceInfoPrivate'

  #  Qt's '~QBluetoothDeviceInfoPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QBluetoothDeviceInfoPrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QBluetoothDeviceInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBluetoothDeviceInfoPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  valid = Field()
  cached = Field()
  rssi = Field()
  minorDeviceClass = Field()
  address = Field()
  name = Field()
  majorDeviceClass = Field()
  serviceClasses = Field()
  serviceUuids = Field()
  manufacturerData = Field()
  serviceData = Field()
  deviceCoreConfiguration = Field()
  deviceUuid = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @valid.GET
  def _getValid(self) -> bool:
    """
    Reads Qt's data member 'bool QBluetoothDeviceInfoPrivate::valid'.
    """
    #  reads the data member bool QBluetoothDeviceInfoPrivate::valid
    return self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate5valid',
    )

  @cached.GET
  def _getCached(self) -> bool:
    """
    Reads Qt's data member 'bool QBluetoothDeviceInfoPrivate::cached'.
    """
    #  reads the data member bool QBluetoothDeviceInfoPrivate::cached
    return self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate6cached',
    )

  @rssi.GET
  def _getRssi(self) -> int:
    """
    Reads Qt's data member 'qint16 QBluetoothDeviceInfoPrivate::rssi'.
    """
    #  reads the data member qint16 QBluetoothDeviceInfoPrivate::rssi
    return self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate4rssi',
    )

  @minorDeviceClass.GET
  def _getMinorDeviceClass(self) -> int:
    """
    Reads Qt's data member 'quint8
    QBluetoothDeviceInfoPrivate::minorDeviceClass'.
    """
    #  reads the data member quint8
    #      QBluetoothDeviceInfoPrivate::minorDeviceClass
    return self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate16minorDeviceClass',
    )

  @address.GET
  def _getAddress(self) -> QBluetoothAddress:
    """
    Reads Qt's data member 'QBluetoothAddress
    QBluetoothDeviceInfoPrivate::address' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QBluetoothDeviceInfoPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBluetoothAddress
    #      QBluetoothDeviceInfoPrivate::address
    address = self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate7address',
    )
    from . import QBluetoothAddress
    return QBluetoothAddress._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QBluetoothDeviceInfoPrivate::name'.
    """
    #  reads the data member QString QBluetoothDeviceInfoPrivate::name
    return self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate4name',
    )

  @majorDeviceClass.GET
  def _getMajorDeviceClass(self) -> QBluetoothDeviceInfo.MajorDeviceClass:
    """
    Reads Qt's data member 'QBluetoothDeviceInfo::MajorDeviceClass
    QBluetoothDeviceInfoPrivate::majorDeviceClass'.
    """
    #  reads the data member QBluetoothDeviceInfo::MajorDeviceClass
    #      QBluetoothDeviceInfoPrivate::majorDeviceClass
    return QBluetoothDeviceInfo.MajorDeviceClass(self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate16majorDeviceClass',
    ))

  @serviceClasses.GET
  def _getServiceClasses(self) -> QBluetoothDeviceInfo.ServiceClasses:
    """
    Reads Qt's data member 'QBluetoothDeviceInfo::ServiceClasses
    QBluetoothDeviceInfoPrivate::serviceClasses'.
    """
    #  reads the data member QBluetoothDeviceInfo::ServiceClasses
    #      QBluetoothDeviceInfoPrivate::serviceClasses
    return QBluetoothDeviceInfo.ServiceClasses(self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate14serviceClasses',
    ))

  @serviceUuids.GET
  def _getServiceUuids(self) -> QList[QBluetoothUuid]:
    """
    Reads Qt's data member 'QList<QBluetoothUuid>
    QBluetoothDeviceInfoPrivate::serviceUuids' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QBluetoothDeviceInfoPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QBluetoothUuid>
    #      QBluetoothDeviceInfoPrivate::serviceUuids
    address = self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate12serviceUuids',
    )
    from . import QBluetoothUuid
    return QList[QBluetoothUuid]._cuteInside(address, self)

  @manufacturerData.GET
  def _getManufacturerData(self) -> QMultiHash['quint16', QByteArray]:
    """
    Reads Qt's data member 'QMultiHash<quint16, QByteArray>
    QBluetoothDeviceInfoPrivate::manufacturerData' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QBluetoothDeviceInfoPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMultiHash<quint16, QByteArray>
    #      QBluetoothDeviceInfoPrivate::manufacturerData
    address = self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate16manufacturerData',
    )
    from ..QtCore import QByteArray
    return QMultiHash['quint16', QByteArray]._cuteInside(address, self)

  @serviceData.GET
  def _getServiceData(self) -> QMultiHash[QBluetoothUuid, QByteArray]:
    """
    Reads Qt's data member 'QMultiHash<QBluetoothUuid, QByteArray>
    QBluetoothDeviceInfoPrivate::serviceData' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QBluetoothDeviceInfoPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMultiHash<QBluetoothUuid, QByteArray>
    #      QBluetoothDeviceInfoPrivate::serviceData
    address = self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate11serviceData',
    )
    from ..QtCore import QByteArray
    return QMultiHash[QBluetoothUuid, QByteArray]._cuteInside(address, self)

  @deviceCoreConfiguration.GET
  def _getDeviceCoreConfiguration(
      self,
  ) -> QBluetoothDeviceInfo.CoreConfigurations:
    """
    Reads Qt's data member 'QBluetoothDeviceInfo::CoreConfigurations
    QBluetoothDeviceInfoPrivate::deviceCoreConfiguration'.
    """
    #  reads the data member QBluetoothDeviceInfo::CoreConfigurations
    #      QBluetoothDeviceInfoPrivate::deviceCoreConfiguration
    return QBluetoothDeviceInfo.CoreConfigurations(self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate23deviceCoreConfiguration',
    ))

  @deviceUuid.GET
  def _getDeviceUuid(self) -> QBluetoothUuid:
    """
    Reads Qt's data member 'QBluetoothUuid
    QBluetoothDeviceInfoPrivate::deviceUuid' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QBluetoothDeviceInfoPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QBluetoothUuid
    #      QBluetoothDeviceInfoPrivate::deviceUuid
    address = self.uglySide.call(
        'ritual_get_27QBluetoothDeviceInfoPrivate10deviceUuid',
    )
    from . import QBluetoothUuid
    return QBluetoothUuid._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @valid.SET
  def _setValid(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBluetoothDeviceInfoPrivate::valid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('valid', value, bool)
    #  writes the data member bool QBluetoothDeviceInfoPrivate::valid
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate5valid', value,
    )

  @cached.SET
  def _setCached(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QBluetoothDeviceInfoPrivate::cached'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('cached', value, bool)
    #  writes the data member bool QBluetoothDeviceInfoPrivate::cached
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate6cached', value,
    )

  @rssi.SET
  def _setRssi(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 QBluetoothDeviceInfoPrivate::rssi'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('rssi', value, int)
    #  writes the data member qint16 QBluetoothDeviceInfoPrivate::rssi
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate4rssi', value,
    )

  @minorDeviceClass.SET
  def _setMinorDeviceClass(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8
    QBluetoothDeviceInfoPrivate::minorDeviceClass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('minorDeviceClass', value, int)
    #  writes the data member quint8
    #      QBluetoothDeviceInfoPrivate::minorDeviceClass
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate16minorDeviceClass', value,
    )

  @address.SET
  def _setAddress(self, value: QBluetoothAddress) -> None:
    """
    Writes Qt's data member 'QBluetoothAddress
    QBluetoothDeviceInfoPrivate::address'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QBluetoothAddress
    if not isinstance(value, QBluetoothAddress):
      raise TypeException('address', value, QBluetoothAddress)
    #  writes the data member QBluetoothAddress
    #      QBluetoothDeviceInfoPrivate::address
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate7address',
        self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QBluetoothDeviceInfoPrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QBluetoothDeviceInfoPrivate::name
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate4name', value,
    )

  @majorDeviceClass.SET
  def _setMajorDeviceClass(
      self,
      value: QBluetoothDeviceInfo.MajorDeviceClass,
  ) -> None:
    """
    Writes Qt's data member 'QBluetoothDeviceInfo::MajorDeviceClass
    QBluetoothDeviceInfoPrivate::majorDeviceClass'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothDeviceInfo.MajorDeviceClass):
      raise TypeException(
          'majorDeviceClass', value, QBluetoothDeviceInfo.MajorDeviceClass)
    #  writes the data member QBluetoothDeviceInfo::MajorDeviceClass
    #      QBluetoothDeviceInfoPrivate::majorDeviceClass
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate16majorDeviceClass',
        value.value,
    )

  @serviceClasses.SET
  def _setServiceClasses(
      self,
      value: QBluetoothDeviceInfo.ServiceClasses,
  ) -> None:
    """
    Writes Qt's data member 'QBluetoothDeviceInfo::ServiceClasses
    QBluetoothDeviceInfoPrivate::serviceClasses'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothDeviceInfo.ServiceClasses):
      raise TypeException(
          'serviceClasses', value, QBluetoothDeviceInfo.ServiceClasses)
    #  writes the data member QBluetoothDeviceInfo::ServiceClasses
    #      QBluetoothDeviceInfoPrivate::serviceClasses
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate14serviceClasses',
        value.value,
    )

  @serviceUuids.SET
  def _setServiceUuids(self, value: QList[QBluetoothUuid]) -> None:
    """
    Writes Qt's data member 'QList<QBluetoothUuid>
    QBluetoothDeviceInfoPrivate::serviceUuids'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBluetoothUuid
    if isinstance(value, (list, tuple)):
      value = QList[QBluetoothUuid](value)
    if not isinstance(value, QList[QBluetoothUuid]):
      raise TypeException('serviceUuids', value, QList[QBluetoothUuid])
    #  writes the data member QList<QBluetoothUuid>
    #      QBluetoothDeviceInfoPrivate::serviceUuids
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate12serviceUuids',
        self._valueOf(value),
    )

  @manufacturerData.SET
  def _setManufacturerData(
      self,
      value: QMultiHash['quint16', QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<quint16, QByteArray>
    QBluetoothDeviceInfoPrivate::manufacturerData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMultiHash['quint16', QByteArray](value)
    if not isinstance(value, QMultiHash['quint16', QByteArray]):
      raise TypeException(
          'manufacturerData', value, QMultiHash['quint16', QByteArray])
    #  writes the data member QMultiHash<quint16, QByteArray>
    #      QBluetoothDeviceInfoPrivate::manufacturerData
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate16manufacturerData',
        self._valueOf(value),
    )

  @serviceData.SET
  def _setServiceData(
      self,
      value: QMultiHash[QBluetoothUuid, QByteArray],
  ) -> None:
    """
    Writes Qt's data member 'QMultiHash<QBluetoothUuid, QByteArray>
    QBluetoothDeviceInfoPrivate::serviceData'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QMultiHash[QBluetoothUuid, QByteArray](value)
    if not isinstance(value, QMultiHash[QBluetoothUuid, QByteArray]):
      raise TypeException(
          'serviceData', value, QMultiHash[QBluetoothUuid, QByteArray])
    #  writes the data member QMultiHash<QBluetoothUuid, QByteArray>
    #      QBluetoothDeviceInfoPrivate::serviceData
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate11serviceData',
        self._valueOf(value),
    )

  @deviceCoreConfiguration.SET
  def _setDeviceCoreConfiguration(
      self,
      value: QBluetoothDeviceInfo.CoreConfigurations,
  ) -> None:
    """
    Writes Qt's data member 'QBluetoothDeviceInfo::CoreConfigurations
    QBluetoothDeviceInfoPrivate::deviceCoreConfiguration'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QBluetoothDeviceInfo.CoreConfigurations):
      raise TypeException(
          'deviceCoreConfiguration', value, QBluetoothDeviceInfo.CoreConfigurations)
    #  writes the data member QBluetoothDeviceInfo::CoreConfigurations
    #      QBluetoothDeviceInfoPrivate::deviceCoreConfiguration
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate23deviceCoreConfiguration',
        value.value,
    )

  @deviceUuid.SET
  def _setDeviceUuid(self, value: QBluetoothUuid) -> None:
    """
    Writes Qt's data member 'QBluetoothUuid
    QBluetoothDeviceInfoPrivate::deviceUuid'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QBluetoothUuid
    if not isinstance(value, QBluetoothUuid):
      raise TypeException('deviceUuid', value, QBluetoothUuid)
    #  writes the data member QBluetoothUuid
    #      QBluetoothDeviceInfoPrivate::deviceUuid
    self.uglySide.call(
        'ritual_set_27QBluetoothDeviceInfoPrivate10deviceUuid',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBluetoothDeviceInfoPrivate:
    """
    Gives a new QBluetoothDeviceInfoPrivate made by Qt's copy constructor: a
    C++ QBluetoothDeviceInfoPrivate of its own, which Python owns, holding
    what this one holds.
    """
    return QBluetoothDeviceInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QBluetoothDeviceInfoPrivate:
    """As '__copy__': C++ copies a QBluetoothDeviceInfoPrivate whole."""
    return QBluetoothDeviceInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QBluetoothDeviceInfoPrivate::QBluetoothDeviceInfoPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothdeviceinfoprivate.html
    """
    #  QBluetoothDeviceInfoPrivate::QBluetoothDeviceInfoPrivate()
    self._noteCreation(QBluetoothDeviceInfoPrivate, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN27QBluetoothDeviceInfoPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBluetoothDeviceInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QBluetoothDeviceInfoPrivate::QBluetoothDeviceInfoPrivate(const
    QBluetoothDeviceInfoPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbluetoothdeviceinfoprivate.html

    Parameters
    ----------

    other : QBluetoothDeviceInfoPrivate
      Passed on as a value: Qt reads the C++ QBluetoothDeviceInfoPrivate,
      which stays Python's own.
    """
    #  QBluetoothDeviceInfoPrivate::QBluetoothDeviceInfoPrivate(const
    #      QBluetoothDeviceInfoPrivate &other)
    self._noteCreation(QBluetoothDeviceInfoPrivate, lambda: Rituals.callFrom(
        'QtBluetooth', 'ritual_ZN27QBluetoothDeviceInfoPrivateC1ERKS_',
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
