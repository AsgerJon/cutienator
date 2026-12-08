"""
QModbusDevicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusdevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QModbusDevicePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import QModbusDevice
from ..QtSerialPort import QSerialPort

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice


class QModbusDevicePrivate(QObjectPrivate):
  """
  The cute side of Qt's QModbusDevicePrivate: a plain Python object standing
  in front of one C++ QModbusDevicePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QModbusDevicePrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QModbusDevicePrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func',
  'calculateInterFrameDelay', 'device'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QModbusDevicePrivate that Python
  can read are attributes, 11 in all: 'state', 'error', 'errorString',
  'm_comPort', 'm_dataBits', 'm_parity', 'm_stopBits', 'm_baudRate',
  'm_interFrameDelayMilliseconds', 'm_networkPort', 'm_networkAddress'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QModbusDevice *QModbusDevicePrivate::q_func() const': takes
    in Python what 'QModbusDevice *QModbusDevicePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QModbusDevicePrivate is created at the first use, not by
    'QModbusDevicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QModbusDevicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QModbusDevicePrivate'

  #  A C++ QModbusDevicePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QModbusDevicePrivate'

  #  The functions Qt calls itself that QModbusDevicePrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'device': (
          ('_ZNK20QModbusDevicePrivate6deviceEv',
           ('address', 'address', 'QtCore:QIODevice'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QModbusDevicePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  state = Field()
  error = Field()
  errorString = Field()
  m_comPort = Field()
  m_dataBits = Field()
  m_parity = Field()
  m_stopBits = Field()
  m_baudRate = Field()
  m_interFrameDelayMilliseconds = Field()
  m_networkPort = Field()
  m_networkAddress = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.GET
  def _getState(self) -> QModbusDevice.State:
    """
    Reads Qt's data member 'QModbusDevice::State
    QModbusDevicePrivate::state'.
    """
    #  reads the data member QModbusDevice::State QModbusDevicePrivate::state
    return QModbusDevice.State(self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate5state',
    ))

  @error.GET
  def _getError(self) -> QModbusDevice.Error:
    """
    Reads Qt's data member 'QModbusDevice::Error
    QModbusDevicePrivate::error'.
    """
    #  reads the data member QModbusDevice::Error QModbusDevicePrivate::error
    return QModbusDevice.Error(self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate5error',
    ))

  @errorString.GET
  def _getErrorString(self) -> str:
    """
    Reads Qt's data member 'QString QModbusDevicePrivate::errorString'.
    """
    #  reads the data member QString QModbusDevicePrivate::errorString
    return self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate11errorString',
    )

  @m_comPort.GET
  def _getM_comPort(self) -> str:
    """
    Reads Qt's data member 'QString QModbusDevicePrivate::m_comPort'.
    """
    #  reads the data member QString QModbusDevicePrivate::m_comPort
    return self.uglySide.call('ritual_get_20QModbusDevicePrivate9m_comPort')

  @m_dataBits.GET
  def _getM_dataBits(self) -> QSerialPort.DataBits:
    """
    Reads Qt's data member 'QSerialPort::DataBits
    QModbusDevicePrivate::m_dataBits'.
    """
    #  reads the data member QSerialPort::DataBits
    #      QModbusDevicePrivate::m_dataBits
    return QSerialPort.DataBits(self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate10m_dataBits',
    ))

  @m_parity.GET
  def _getM_parity(self) -> QSerialPort.Parity:
    """
    Reads Qt's data member 'QSerialPort::Parity
    QModbusDevicePrivate::m_parity'.
    """
    #  reads the data member QSerialPort::Parity
    #      QModbusDevicePrivate::m_parity
    return QSerialPort.Parity(self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate8m_parity',
    ))

  @m_stopBits.GET
  def _getM_stopBits(self) -> QSerialPort.StopBits:
    """
    Reads Qt's data member 'QSerialPort::StopBits
    QModbusDevicePrivate::m_stopBits'.
    """
    #  reads the data member QSerialPort::StopBits
    #      QModbusDevicePrivate::m_stopBits
    return QSerialPort.StopBits(self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate10m_stopBits',
    ))

  @m_baudRate.GET
  def _getM_baudRate(self) -> QSerialPort.BaudRate:
    """
    Reads Qt's data member 'QSerialPort::BaudRate
    QModbusDevicePrivate::m_baudRate'.
    """
    #  reads the data member QSerialPort::BaudRate
    #      QModbusDevicePrivate::m_baudRate
    return QSerialPort.BaudRate(self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate10m_baudRate',
    ))

  @m_interFrameDelayMilliseconds.GET
  def _getM_interFrameDelayMilliseconds(self) -> int:
    """
    Reads Qt's data member 'int
    QModbusDevicePrivate::m_interFrameDelayMilliseconds'.
    """
    #  reads the data member int
    #      QModbusDevicePrivate::m_interFrameDelayMilliseconds
    return self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate29m_interFrameDelayMilliseconds',
    )

  @m_networkPort.GET
  def _getM_networkPort(self) -> int:
    """
    Reads Qt's data member 'int QModbusDevicePrivate::m_networkPort'.
    """
    #  reads the data member int QModbusDevicePrivate::m_networkPort
    return self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate13m_networkPort',
    )

  @m_networkAddress.GET
  def _getM_networkAddress(self) -> str:
    """
    Reads Qt's data member 'QString QModbusDevicePrivate::m_networkAddress'.
    """
    #  reads the data member QString QModbusDevicePrivate::m_networkAddress
    return self.uglySide.call(
        'ritual_get_20QModbusDevicePrivate16m_networkAddress',
    )

  def device(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QModbusDevicePrivate::device() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdeviceprivate.html#device

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QModbusDevicePrivate::device() const
    ritual = 'ritual_ZNK20QModbusDevicePrivate6deviceEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QModbusDevicePrivate6deviceEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @state.SET
  def _setState(self, value: QModbusDevice.State) -> None:
    """
    Writes Qt's data member 'QModbusDevice::State
    QModbusDevicePrivate::state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QModbusDevice.State):
      raise TypeException('state', value, QModbusDevice.State)
    #  writes the data member QModbusDevice::State
    #      QModbusDevicePrivate::state
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate5state', value.value,
    )

  @error.SET
  def _setError(self, value: QModbusDevice.Error) -> None:
    """
    Writes Qt's data member 'QModbusDevice::Error
    QModbusDevicePrivate::error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QModbusDevice.Error):
      raise TypeException('error', value, QModbusDevice.Error)
    #  writes the data member QModbusDevice::Error
    #      QModbusDevicePrivate::error
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate5error', value.value,
    )

  @errorString.SET
  def _setErrorString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QModbusDevicePrivate::errorString'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('errorString', value, str)
    #  writes the data member QString QModbusDevicePrivate::errorString
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate11errorString', value,
    )

  @m_comPort.SET
  def _setM_comPort(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QModbusDevicePrivate::m_comPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_comPort', value, str)
    #  writes the data member QString QModbusDevicePrivate::m_comPort
    self.uglySide.call('ritual_set_20QModbusDevicePrivate9m_comPort', value)

  @m_dataBits.SET
  def _setM_dataBits(self, value: QSerialPort.DataBits) -> None:
    """
    Writes Qt's data member 'QSerialPort::DataBits
    QModbusDevicePrivate::m_dataBits'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSerialPort.DataBits):
      raise TypeException('m_dataBits', value, QSerialPort.DataBits)
    #  writes the data member QSerialPort::DataBits
    #      QModbusDevicePrivate::m_dataBits
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate10m_dataBits', value.value,
    )

  @m_parity.SET
  def _setM_parity(self, value: QSerialPort.Parity) -> None:
    """
    Writes Qt's data member 'QSerialPort::Parity
    QModbusDevicePrivate::m_parity'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSerialPort.Parity):
      raise TypeException('m_parity', value, QSerialPort.Parity)
    #  writes the data member QSerialPort::Parity
    #      QModbusDevicePrivate::m_parity
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate8m_parity', value.value,
    )

  @m_stopBits.SET
  def _setM_stopBits(self, value: QSerialPort.StopBits) -> None:
    """
    Writes Qt's data member 'QSerialPort::StopBits
    QModbusDevicePrivate::m_stopBits'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSerialPort.StopBits):
      raise TypeException('m_stopBits', value, QSerialPort.StopBits)
    #  writes the data member QSerialPort::StopBits
    #      QModbusDevicePrivate::m_stopBits
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate10m_stopBits', value.value,
    )

  @m_baudRate.SET
  def _setM_baudRate(self, value: QSerialPort.BaudRate) -> None:
    """
    Writes Qt's data member 'QSerialPort::BaudRate
    QModbusDevicePrivate::m_baudRate'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSerialPort.BaudRate):
      raise TypeException('m_baudRate', value, QSerialPort.BaudRate)
    #  writes the data member QSerialPort::BaudRate
    #      QModbusDevicePrivate::m_baudRate
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate10m_baudRate', value.value,
    )

  @m_interFrameDelayMilliseconds.SET
  def _setM_interFrameDelayMilliseconds(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QModbusDevicePrivate::m_interFrameDelayMilliseconds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_interFrameDelayMilliseconds', value, int)
    #  writes the data member int
    #      QModbusDevicePrivate::m_interFrameDelayMilliseconds
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate29m_interFrameDelayMilliseconds',
        value,
    )

  @m_networkPort.SET
  def _setM_networkPort(self, value: int) -> None:
    """
    Writes Qt's data member 'int QModbusDevicePrivate::m_networkPort'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_networkPort', value, int)
    #  writes the data member int QModbusDevicePrivate::m_networkPort
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate13m_networkPort', value,
    )

  @m_networkAddress.SET
  def _setM_networkAddress(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QModbusDevicePrivate::m_networkAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_networkAddress', value, str)
    #  writes the data member QString QModbusDevicePrivate::m_networkAddress
    self.uglySide.call(
        'ritual_set_20QModbusDevicePrivate16m_networkAddress', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QModbusDevicePrivate::QModbusDevicePrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdeviceprivate.html#QModbusDevicePrivate
    """
    #  QModbusDevicePrivate::QModbusDevicePrivate()
    self._noteCreation(QModbusDevicePrivate, lambda: Rituals.callFrom(
        'QtSerialBus', 'ritual_ZN20QModbusDevicePrivateC1Ev',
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

  def q_func(self) -> Optional[QModbusDevice]:
    """
    Calls Qt's 'QModbusDevice *QModbusDevicePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmodbusdeviceprivate.html#q_func

    Returns
    -------

    Optional[QModbusDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QModbusDevice *QModbusDevicePrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QModbusDevicePrivate6q_funcEv')
    return QModbusDevice._cuteAt(address)

  def calculateInterFrameDelay(self) -> None:
    """
    Calls Qt's 'void QModbusDevicePrivate::calculateInterFrameDelay()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmodbusdeviceprivate.html#calculateInterFrameDelay
    """
    #  void QModbusDevicePrivate::calculateInterFrameDelay()
    self.uglySide.call(
        'ritual_ZN20QModbusDevicePrivate24calculateInterFrameDelayEv',
    )
