"""
QCanBusDeviceInfoPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qcanbusdeviceinfo_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QCanBusDeviceInfoPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QCanBusDeviceInfoPrivate(QSharedData):
  """
  The cute side of Qt's QCanBusDeviceInfoPrivate: a plain Python object
  standing in front of one C++ QCanBusDeviceInfoPrivate.

  It is built on the cute 'QSharedData', as Qt's QCanBusDeviceInfoPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QCanBusDeviceInfoPrivate around as a copy, so every C++
  QCanBusDeviceInfoPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QCanBusDeviceInfoPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QCanBusDeviceInfoPrivate that Python can read are attributes, 8 in all:
  'plugin', 'name', 'description', 'serialNumber', 'alias', 'channel',
  'hasFlexibleDataRate', 'isVirtual'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanBusDeviceInfoPrivate::~QCanBusDeviceInfoPrivate()': the
    destructor: Python removes its C++ QCanBusDeviceInfoPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QCanBusDeviceInfoPrivate is created at the first use, not by
    'QCanBusDeviceInfoPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCanBusDeviceInfoPrivate back gives a copy the ritual
    made for Python, in a new cute QCanBusDeviceInfoPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanBusDeviceInfoPrivate'

  #  Qt's '~QCanBusDeviceInfoPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QCanBusDeviceInfoPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QCanBusDeviceInfoPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCanBusDeviceInfoPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  plugin = Field()
  name = Field()
  description = Field()
  serialNumber = Field()
  alias = Field()
  channel = Field()
  hasFlexibleDataRate = Field()
  isVirtual = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @plugin.GET
  def _getPlugin(self) -> str:
    """
    Reads Qt's data member 'QString QCanBusDeviceInfoPrivate::plugin'.
    """
    #  reads the data member QString QCanBusDeviceInfoPrivate::plugin
    return self.uglySide.call('ritual_get_24QCanBusDeviceInfoPrivate6plugin')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QCanBusDeviceInfoPrivate::name'.
    """
    #  reads the data member QString QCanBusDeviceInfoPrivate::name
    return self.uglySide.call('ritual_get_24QCanBusDeviceInfoPrivate4name')

  @description.GET
  def _getDescription(self) -> str:
    """
    Reads Qt's data member 'QString QCanBusDeviceInfoPrivate::description'.
    """
    #  reads the data member QString QCanBusDeviceInfoPrivate::description
    return self.uglySide.call(
        'ritual_get_24QCanBusDeviceInfoPrivate11description',
    )

  @serialNumber.GET
  def _getSerialNumber(self) -> str:
    """
    Reads Qt's data member 'QString QCanBusDeviceInfoPrivate::serialNumber'.
    """
    #  reads the data member QString QCanBusDeviceInfoPrivate::serialNumber
    return self.uglySide.call(
        'ritual_get_24QCanBusDeviceInfoPrivate12serialNumber',
    )

  @alias.GET
  def _getAlias(self) -> str:
    """
    Reads Qt's data member 'QString QCanBusDeviceInfoPrivate::alias'.
    """
    #  reads the data member QString QCanBusDeviceInfoPrivate::alias
    return self.uglySide.call('ritual_get_24QCanBusDeviceInfoPrivate5alias')

  @channel.GET
  def _getChannel(self) -> int:
    """
    Reads Qt's data member 'int QCanBusDeviceInfoPrivate::channel'.
    """
    #  reads the data member int QCanBusDeviceInfoPrivate::channel
    return self.uglySide.call(
        'ritual_get_24QCanBusDeviceInfoPrivate7channel',
    )

  @hasFlexibleDataRate.GET
  def _getHasFlexibleDataRate(self) -> bool:
    """
    Reads Qt's data member 'bool
    QCanBusDeviceInfoPrivate::hasFlexibleDataRate'.
    """
    #  reads the data member bool
    #      QCanBusDeviceInfoPrivate::hasFlexibleDataRate
    return self.uglySide.call(
        'ritual_get_24QCanBusDeviceInfoPrivate19hasFlexibleDataRate',
    )

  @isVirtual.GET
  def _getIsVirtual(self) -> bool:
    """
    Reads Qt's data member 'bool QCanBusDeviceInfoPrivate::isVirtual'.
    """
    #  reads the data member bool QCanBusDeviceInfoPrivate::isVirtual
    return self.uglySide.call(
        'ritual_get_24QCanBusDeviceInfoPrivate9isVirtual',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @plugin.SET
  def _setPlugin(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanBusDeviceInfoPrivate::plugin'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('plugin', value, str)
    #  writes the data member QString QCanBusDeviceInfoPrivate::plugin
    self.uglySide.call('ritual_set_24QCanBusDeviceInfoPrivate6plugin', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanBusDeviceInfoPrivate::name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QCanBusDeviceInfoPrivate::name
    self.uglySide.call('ritual_set_24QCanBusDeviceInfoPrivate4name', value)

  @description.SET
  def _setDescription(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanBusDeviceInfoPrivate::description'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('description', value, str)
    #  writes the data member QString QCanBusDeviceInfoPrivate::description
    self.uglySide.call(
        'ritual_set_24QCanBusDeviceInfoPrivate11description', value,
    )

  @serialNumber.SET
  def _setSerialNumber(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanBusDeviceInfoPrivate::serialNumber'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('serialNumber', value, str)
    #  writes the data member QString QCanBusDeviceInfoPrivate::serialNumber
    self.uglySide.call(
        'ritual_set_24QCanBusDeviceInfoPrivate12serialNumber', value,
    )

  @alias.SET
  def _setAlias(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCanBusDeviceInfoPrivate::alias'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('alias', value, str)
    #  writes the data member QString QCanBusDeviceInfoPrivate::alias
    self.uglySide.call('ritual_set_24QCanBusDeviceInfoPrivate5alias', value)

  @channel.SET
  def _setChannel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCanBusDeviceInfoPrivate::channel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('channel', value, int)
    #  writes the data member int QCanBusDeviceInfoPrivate::channel
    self.uglySide.call(
        'ritual_set_24QCanBusDeviceInfoPrivate7channel', value,
    )

  @hasFlexibleDataRate.SET
  def _setHasFlexibleDataRate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QCanBusDeviceInfoPrivate::hasFlexibleDataRate'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasFlexibleDataRate', value, bool)
    #  writes the data member bool
    #      QCanBusDeviceInfoPrivate::hasFlexibleDataRate
    self.uglySide.call(
        'ritual_set_24QCanBusDeviceInfoPrivate19hasFlexibleDataRate', value,
    )

  @isVirtual.SET
  def _setIsVirtual(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QCanBusDeviceInfoPrivate::isVirtual'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isVirtual', value, bool)
    #  writes the data member bool QCanBusDeviceInfoPrivate::isVirtual
    self.uglySide.call(
        'ritual_set_24QCanBusDeviceInfoPrivate9isVirtual', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QCanBusDeviceInfoPrivate:
    """
    Gives a new QCanBusDeviceInfoPrivate made by Qt's copy constructor: a C++
    QCanBusDeviceInfoPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QCanBusDeviceInfoPrivate(self)

  def __deepcopy__(self, memo: dict) -> QCanBusDeviceInfoPrivate:
    """As '__copy__': C++ copies a QCanBusDeviceInfoPrivate whole."""
    return QCanBusDeviceInfoPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanBusDeviceInfoPrivate::QCanBusDeviceInfoPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusdeviceinfoprivate.html
    """
    #  QCanBusDeviceInfoPrivate::QCanBusDeviceInfoPrivate()
    self._noteCreation(QCanBusDeviceInfoPrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN24QCanBusDeviceInfoPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QCanBusDeviceInfoPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QCanBusDeviceInfoPrivate::QCanBusDeviceInfoPrivate(const
    QCanBusDeviceInfoPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanbusdeviceinfoprivate.html

    Parameters
    ----------

    other : QCanBusDeviceInfoPrivate
      Passed on as a value: Qt reads the C++ QCanBusDeviceInfoPrivate, which
      stays Python's own.
    """
    #  QCanBusDeviceInfoPrivate::QCanBusDeviceInfoPrivate(const
    #      QCanBusDeviceInfoPrivate &other)
    self._noteCreation(QCanBusDeviceInfoPrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN24QCanBusDeviceInfoPrivateC1ERKS_',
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
