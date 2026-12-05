"""
QSerialPortPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtSerialPort/6.12.0/QtSerialPort/private/qserialport_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSerialPortPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QIODevicePrivate
from . import QSerialPort

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSerialPortErrorInfo
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSerialPortErrorInfo = WAIT['QSerialPortErrorInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSerialPortPrivate(QIODevicePrivate):
  """
  The cute side of Qt's QSerialPortPrivate: a plain Python object standing in
  front of one C++ QSerialPortPrivate.

  It is built on the cute 'QIODevicePrivate', as Qt's QSerialPortPrivate is
  built on Qt's QIODevicePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSerialPortPrivate that has a ritual and that Python
  can call so far, 20 names in all: 'q_func', 'setError', 'setBindableError',
  '_qt_property_error_offset', 'setBindableDataBits',
  '_qt_property_dataBits_offset', 'setBindableParity',
  '_qt_property_parity_offset', 'setBindableStopBits',
  '_qt_property_stopBits_offset', 'setBindableFlowControl',
  '_qt_property_flowControl_offset', 'setBindableBreakEnabled',
  '_qt_property_isBreakEnabled_offset', 'settingFromBaudRate',
  'isReadNotificationEnabled', 'isWriteNotificationEnabled', 'readFromPort',
  'writeToPort', 'handleException'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QSerialPortPrivate that Python can
  read are attributes, 18 in all: 'readBufferMaxSize', 'writeBufferMaxSize',
  'systemLocation', 'inputBaudRate', 'outputBaudRate',
  'settingsRestoredOnClose', 'emittedReadyRead', 'descriptor',
  'readNotifier', 'writeNotifier', 'exceptionNotifier',
  'readPortNotifierCalled', 'readPortNotifierState',
  'readPortNotifierStateSet', 'emittedBytesWritten', 'pendingBytesWritten',
  'writeSequenceStarted', 'gotException'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSerialPort *QSerialPortPrivate::q_func() const': takes in
    Python what 'QSerialPort *QSerialPortPrivate::q_func()' takes.

  What has no ritual
  ------------------

  32 of the 54 functions Qt declares: 23 cannot be called and cannot be
  called through the meta-object and cannot be copied; 8 leans on
  'QSerialPortPrivate; 1 Qt's library has no name for it, and its code in
  Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QSerialPortPrivate is created at the first use, not by
    'QSerialPortPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSerialPortPrivate.
  - Each name of Qt's QSerialPortPrivate that has no cute function yet,
    'clear', 'close', 'completeAsyncWrite', 'flush', 'getSystemError',
    'getTermios', 'initialize', 'open', 'pinoutSignals', 'readNotification',
    'sendBreak', 'setBaudRate', 'setBreakEnabled', 'setCustomBaudRate',
    'setDataBits', 'setDataTerminalReady', 'setFlowControl', 'setParity',
    'setReadNotificationEnabled', 'setRequestToSend', 'setStandardBaudRate',
    'setStopBits', 'setTermios', 'setWriteNotificationEnabled',
    'standardBaudRates', 'startAsyncRead', 'startAsyncWrite',
    'waitForBytesWritten', 'waitForReadOrWrite', 'waitForReadyRead',
    'writeData', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _qt_property_error_offset() -> int:
    """
    Calls Qt's 'size_t QSerialPortPrivate::_qt_property_error_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#_qt_property_error_offset
    """
    #  size_t QSerialPortPrivate::_qt_property_error_offset()
    return Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN18QSerialPortPrivate25_qt_property_error_offsetEv',
    )

  @staticmethod
  def _qt_property_dataBits_offset() -> int:
    """
    Calls Qt's 'size_t QSerialPortPrivate::_qt_property_dataBits_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html
    """
    #  size_t QSerialPortPrivate::_qt_property_dataBits_offset()
    return Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN18QSerialPortPrivate28_qt_property_dataBits_offsetEv',
    )

  @staticmethod
  def _qt_property_parity_offset() -> int:
    """
    Calls Qt's 'size_t QSerialPortPrivate::_qt_property_parity_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#_qt_property_parity_offset
    """
    #  size_t QSerialPortPrivate::_qt_property_parity_offset()
    return Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN18QSerialPortPrivate26_qt_property_parity_offsetEv',
    )

  @staticmethod
  def _qt_property_stopBits_offset() -> int:
    """
    Calls Qt's 'size_t QSerialPortPrivate::_qt_property_stopBits_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html
    """
    #  size_t QSerialPortPrivate::_qt_property_stopBits_offset()
    return Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN18QSerialPortPrivate28_qt_property_stopBits_offsetEv',
    )

  @staticmethod
  def _qt_property_flowControl_offset() -> int:
    """
    Calls Qt's 'size_t
    QSerialPortPrivate::_qt_property_flowControl_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html
    """
    #  size_t QSerialPortPrivate::_qt_property_flowControl_offset()
    return Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN18QSerialPortPrivate31_qt_property_flowControl_offsetEv',
    )

  @staticmethod
  def _qt_property_isBreakEnabled_offset() -> int:
    """
    Calls Qt's 'size_t
    QSerialPortPrivate::_qt_property_isBreakEnabled_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html
    """
    #  size_t QSerialPortPrivate::_qt_property_isBreakEnabled_offset()
    return Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN18QSerialPortPrivate34_qt_property_isBreakEnabled_offsetE'
        'v',
    )

  @staticmethod
  @overload(int)
  def settingFromBaudRate(baudRate: int) -> int:
    """
    Calls Qt's 'qint32 QSerialPortPrivate::settingFromBaudRate(qint32
    baudRate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#settingFromBaudRate

    Parameters
    ----------

    baudRate : int
      Passed on as it is.
    """
    #  qint32 QSerialPortPrivate::settingFromBaudRate(qint32 baudRate)
    return Rituals.callFrom(
        'QtSerialPort',
        'ritual_ZN18QSerialPortPrivate19settingFromBaudRateEi',
        baudRate,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSerialPortPrivate'

  #  A C++ QSerialPortPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSerialPortPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSerialPortPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  readBufferMaxSize = Field()
  writeBufferMaxSize = Field()
  systemLocation = Field()
  inputBaudRate = Field()
  outputBaudRate = Field()
  settingsRestoredOnClose = Field()
  emittedReadyRead = Field()
  descriptor = Field()
  readNotifier = Field()
  writeNotifier = Field()
  exceptionNotifier = Field()
  readPortNotifierCalled = Field()
  readPortNotifierState = Field()
  readPortNotifierStateSet = Field()
  emittedBytesWritten = Field()
  pendingBytesWritten = Field()
  writeSequenceStarted = Field()
  gotException = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @readBufferMaxSize.GET
  def _getReadBufferMaxSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QSerialPortPrivate::readBufferMaxSize'.
    """
    #  reads the data member qint64 QSerialPortPrivate::readBufferMaxSize
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate17readBufferMaxSize',
    )

  @writeBufferMaxSize.GET
  def _getWriteBufferMaxSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QSerialPortPrivate::writeBufferMaxSize'.
    """
    #  reads the data member qint64 QSerialPortPrivate::writeBufferMaxSize
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate18writeBufferMaxSize',
    )

  @systemLocation.GET
  def _getSystemLocation(self) -> str:
    """
    Reads Qt's data member 'QString QSerialPortPrivate::systemLocation'.
    """
    #  reads the data member QString QSerialPortPrivate::systemLocation
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate14systemLocation',
    )

  @inputBaudRate.GET
  def _getInputBaudRate(self) -> int:
    """
    Reads Qt's data member 'qint32 QSerialPortPrivate::inputBaudRate'.
    """
    #  reads the data member qint32 QSerialPortPrivate::inputBaudRate
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate13inputBaudRate',
    )

  @outputBaudRate.GET
  def _getOutputBaudRate(self) -> int:
    """
    Reads Qt's data member 'qint32 QSerialPortPrivate::outputBaudRate'.
    """
    #  reads the data member qint32 QSerialPortPrivate::outputBaudRate
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate14outputBaudRate',
    )

  @settingsRestoredOnClose.GET
  def _getSettingsRestoredOnClose(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSerialPortPrivate::settingsRestoredOnClose'.
    """
    #  reads the data member bool QSerialPortPrivate::settingsRestoredOnClose
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate23settingsRestoredOnClose',
    )

  @emittedReadyRead.GET
  def _getEmittedReadyRead(self) -> bool:
    """
    Reads Qt's data member 'bool QSerialPortPrivate::emittedReadyRead'.
    """
    #  reads the data member bool QSerialPortPrivate::emittedReadyRead
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate16emittedReadyRead',
    )

  @descriptor.GET
  def _getDescriptor(self) -> int:
    """
    Reads Qt's data member 'int QSerialPortPrivate::descriptor'.
    """
    #  reads the data member int QSerialPortPrivate::descriptor
    return self.uglySide.call('ritual_get_18QSerialPortPrivate10descriptor')

  @readNotifier.GET
  def _getReadNotifier(self) -> Optional[QSocketNotifier]:
    """
    Reads Qt's data member 'QSocketNotifier *
    QSerialPortPrivate::readNotifier'.
    """
    #  reads the data member QSocketNotifier *
    #      QSerialPortPrivate::readNotifier
    address = self.uglySide.call(
        'ritual_get_18QSerialPortPrivate12readNotifier',
    )
    from ..QtCore import QSocketNotifier
    return QSocketNotifier._cuteAt(address)

  @writeNotifier.GET
  def _getWriteNotifier(self) -> Optional[QSocketNotifier]:
    """
    Reads Qt's data member 'QSocketNotifier *
    QSerialPortPrivate::writeNotifier'.
    """
    #  reads the data member QSocketNotifier *
    #      QSerialPortPrivate::writeNotifier
    address = self.uglySide.call(
        'ritual_get_18QSerialPortPrivate13writeNotifier',
    )
    from ..QtCore import QSocketNotifier
    return QSocketNotifier._cuteAt(address)

  @exceptionNotifier.GET
  def _getExceptionNotifier(self) -> Optional[QSocketNotifier]:
    """
    Reads Qt's data member 'QSocketNotifier *
    QSerialPortPrivate::exceptionNotifier'.
    """
    #  reads the data member QSocketNotifier *
    #      QSerialPortPrivate::exceptionNotifier
    address = self.uglySide.call(
        'ritual_get_18QSerialPortPrivate17exceptionNotifier',
    )
    from ..QtCore import QSocketNotifier
    return QSocketNotifier._cuteAt(address)

  @readPortNotifierCalled.GET
  def _getReadPortNotifierCalled(self) -> bool:
    """
    Reads Qt's data member 'bool QSerialPortPrivate::readPortNotifierCalled'.
    """
    #  reads the data member bool QSerialPortPrivate::readPortNotifierCalled
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate22readPortNotifierCalled',
    )

  @readPortNotifierState.GET
  def _getReadPortNotifierState(self) -> bool:
    """
    Reads Qt's data member 'bool QSerialPortPrivate::readPortNotifierState'.
    """
    #  reads the data member bool QSerialPortPrivate::readPortNotifierState
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate21readPortNotifierState',
    )

  @readPortNotifierStateSet.GET
  def _getReadPortNotifierStateSet(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSerialPortPrivate::readPortNotifierStateSet'.
    """
    #  reads the data member bool
    #      QSerialPortPrivate::readPortNotifierStateSet
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate24readPortNotifierStateSet',
    )

  @emittedBytesWritten.GET
  def _getEmittedBytesWritten(self) -> bool:
    """
    Reads Qt's data member 'bool QSerialPortPrivate::emittedBytesWritten'.
    """
    #  reads the data member bool QSerialPortPrivate::emittedBytesWritten
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate19emittedBytesWritten',
    )

  @pendingBytesWritten.GET
  def _getPendingBytesWritten(self) -> int:
    """
    Reads Qt's data member 'qint64 QSerialPortPrivate::pendingBytesWritten'.
    """
    #  reads the data member qint64 QSerialPortPrivate::pendingBytesWritten
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate19pendingBytesWritten',
    )

  @writeSequenceStarted.GET
  def _getWriteSequenceStarted(self) -> bool:
    """
    Reads Qt's data member 'bool QSerialPortPrivate::writeSequenceStarted'.
    """
    #  reads the data member bool QSerialPortPrivate::writeSequenceStarted
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate20writeSequenceStarted',
    )

  @gotException.GET
  def _getGotException(self) -> bool:
    """
    Reads Qt's data member 'bool QSerialPortPrivate::gotException'.
    """
    #  reads the data member bool QSerialPortPrivate::gotException
    return self.uglySide.call(
        'ritual_get_18QSerialPortPrivate12gotException',
    )

  def isReadNotificationEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSerialPortPrivate::isReadNotificationEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#isReadNotificationEnabled
    """
    #  bool QSerialPortPrivate::isReadNotificationEnabled() const
    return self.uglySide.call(
        'ritual_ZNK18QSerialPortPrivate25isReadNotificationEnabledEv',
    )

  def isWriteNotificationEnabled(self) -> bool:
    """
    Calls Qt's 'bool QSerialPortPrivate::isWriteNotificationEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#isWriteNotificationEnabled
    """
    #  bool QSerialPortPrivate::isWriteNotificationEnabled() const
    return self.uglySide.call(
        'ritual_ZNK18QSerialPortPrivate26isWriteNotificationEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @readBufferMaxSize.SET
  def _setReadBufferMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QSerialPortPrivate::readBufferMaxSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readBufferMaxSize', value, int)
    #  writes the data member qint64 QSerialPortPrivate::readBufferMaxSize
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate17readBufferMaxSize', value,
    )

  @writeBufferMaxSize.SET
  def _setWriteBufferMaxSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QSerialPortPrivate::writeBufferMaxSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('writeBufferMaxSize', value, int)
    #  writes the data member qint64 QSerialPortPrivate::writeBufferMaxSize
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate18writeBufferMaxSize', value,
    )

  @systemLocation.SET
  def _setSystemLocation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QSerialPortPrivate::systemLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('systemLocation', value, str)
    #  writes the data member QString QSerialPortPrivate::systemLocation
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate14systemLocation', value,
    )

  @inputBaudRate.SET
  def _setInputBaudRate(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSerialPortPrivate::inputBaudRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inputBaudRate', value, int)
    #  writes the data member qint32 QSerialPortPrivate::inputBaudRate
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate13inputBaudRate', value,
    )

  @outputBaudRate.SET
  def _setOutputBaudRate(self, value: int) -> None:
    """
    Writes Qt's data member 'qint32 QSerialPortPrivate::outputBaudRate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('outputBaudRate', value, int)
    #  writes the data member qint32 QSerialPortPrivate::outputBaudRate
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate14outputBaudRate', value,
    )

  @settingsRestoredOnClose.SET
  def _setSettingsRestoredOnClose(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSerialPortPrivate::settingsRestoredOnClose'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('settingsRestoredOnClose', value, bool)
    #  writes the data member bool
    #      QSerialPortPrivate::settingsRestoredOnClose
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate23settingsRestoredOnClose', value,
    )

  @emittedReadyRead.SET
  def _setEmittedReadyRead(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSerialPortPrivate::emittedReadyRead'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emittedReadyRead', value, bool)
    #  writes the data member bool QSerialPortPrivate::emittedReadyRead
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate16emittedReadyRead', value,
    )

  @descriptor.SET
  def _setDescriptor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSerialPortPrivate::descriptor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('descriptor', value, int)
    #  writes the data member int QSerialPortPrivate::descriptor
    self.uglySide.call('ritual_set_18QSerialPortPrivate10descriptor', value)

  @readNotifier.SET
  def _setReadNotifier(self, value: QSocketNotifier) -> None:
    """
    Writes Qt's data member 'QSocketNotifier *
    QSerialPortPrivate::readNotifier'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QSocketNotifier
    if not isinstance(value, (QSocketNotifier, NoneType)):
      raise TypeException('readNotifier', value, QSocketNotifier, NoneType)
    #  writes the data member QSocketNotifier *
    #      QSerialPortPrivate::readNotifier
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate12readNotifier',
        self._addressOf(value),
    )

  @writeNotifier.SET
  def _setWriteNotifier(self, value: QSocketNotifier) -> None:
    """
    Writes Qt's data member 'QSocketNotifier *
    QSerialPortPrivate::writeNotifier'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QSocketNotifier
    if not isinstance(value, (QSocketNotifier, NoneType)):
      raise TypeException('writeNotifier', value, QSocketNotifier, NoneType)
    #  writes the data member QSocketNotifier *
    #      QSerialPortPrivate::writeNotifier
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate13writeNotifier',
        self._addressOf(value),
    )

  @exceptionNotifier.SET
  def _setExceptionNotifier(self, value: QSocketNotifier) -> None:
    """
    Writes Qt's data member 'QSocketNotifier *
    QSerialPortPrivate::exceptionNotifier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSocketNotifier
    if not isinstance(value, (QSocketNotifier, NoneType)):
      raise TypeException(
          'exceptionNotifier', value, QSocketNotifier, NoneType)
    #  writes the data member QSocketNotifier *
    #      QSerialPortPrivate::exceptionNotifier
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate17exceptionNotifier',
        self._addressOf(value),
    )

  @readPortNotifierCalled.SET
  def _setReadPortNotifierCalled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSerialPortPrivate::readPortNotifierCalled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readPortNotifierCalled', value, bool)
    #  writes the data member bool QSerialPortPrivate::readPortNotifierCalled
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate22readPortNotifierCalled', value,
    )

  @readPortNotifierState.SET
  def _setReadPortNotifierState(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSerialPortPrivate::readPortNotifierState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readPortNotifierState', value, bool)
    #  writes the data member bool QSerialPortPrivate::readPortNotifierState
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate21readPortNotifierState', value,
    )

  @readPortNotifierStateSet.SET
  def _setReadPortNotifierStateSet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSerialPortPrivate::readPortNotifierStateSet'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('readPortNotifierStateSet', value, bool)
    #  writes the data member bool
    #      QSerialPortPrivate::readPortNotifierStateSet
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate24readPortNotifierStateSet', value,
    )

  @emittedBytesWritten.SET
  def _setEmittedBytesWritten(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSerialPortPrivate::emittedBytesWritten'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('emittedBytesWritten', value, bool)
    #  writes the data member bool QSerialPortPrivate::emittedBytesWritten
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate19emittedBytesWritten', value,
    )

  @pendingBytesWritten.SET
  def _setPendingBytesWritten(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QSerialPortPrivate::pendingBytesWritten'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pendingBytesWritten', value, int)
    #  writes the data member qint64 QSerialPortPrivate::pendingBytesWritten
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate19pendingBytesWritten', value,
    )

  @writeSequenceStarted.SET
  def _setWriteSequenceStarted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSerialPortPrivate::writeSequenceStarted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('writeSequenceStarted', value, bool)
    #  writes the data member bool QSerialPortPrivate::writeSequenceStarted
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate20writeSequenceStarted', value,
    )

  @gotException.SET
  def _setGotException(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSerialPortPrivate::gotException'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('gotException', value, bool)
    #  writes the data member bool QSerialPortPrivate::gotException
    self.uglySide.call(
        'ritual_set_18QSerialPortPrivate12gotException', value,
    )

  @overload(QSerialPortErrorInfo)
  def setError(self, errorInfo: QSerialPortErrorInfo) -> None:
    """
    Calls Qt's 'void QSerialPortPrivate::setError(const QSerialPortErrorInfo
    &errorInfo)'.

    Qt's own words: https://doc.qt.io/qt-6/qserialportprivate.html#setError

    Parameters
    ----------

    errorInfo : QSerialPortErrorInfo
      Passed on as a value: Qt reads the C++ QSerialPortErrorInfo, which
      stays Python's own.
    """
    #  void QSerialPortPrivate::setError(const QSerialPortErrorInfo
    #      &errorInfo)
    self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate8setErrorERK20QSerialPortErrorInfo',
        self._valueOf(errorInfo),
    )

  @overload(QSerialPort.SerialPortError)
  def setBindableError(self, error: QSerialPort.SerialPortError) -> None:
    """
    Calls Qt's 'void
    QSerialPortPrivate::setBindableError(QSerialPort::SerialPortError
    error)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#setBindableError

    Parameters
    ----------

    error : QSerialPort.SerialPortError
      Passed on as its number.
    """
    #  void QSerialPortPrivate::setBindableError(QSerialPort::SerialPortError
    #      error)
    self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate16setBindableErrorEN11QSerialPort15Se'
        'rialPortErrorE',
        error.value,
    )

  @overload(QSerialPort.DataBits)
  def setBindableDataBits(self, dataBits: QSerialPort.DataBits) -> bool:
    """
    Calls Qt's 'bool
    QSerialPortPrivate::setBindableDataBits(QSerialPort::DataBits dataBits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#setBindableDataBits

    Parameters
    ----------

    dataBits : QSerialPort.DataBits
      Passed on as its number.
    """
    #  bool QSerialPortPrivate::setBindableDataBits(QSerialPort::DataBits
    #      dataBits)
    return self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate19setBindableDataBitsEN11QSerialPort8'
        'DataBitsE',
        dataBits.value,
    )

  @overload(QSerialPort.Parity)
  def setBindableParity(self, parity: QSerialPort.Parity) -> bool:
    """
    Calls Qt's 'bool
    QSerialPortPrivate::setBindableParity(QSerialPort::Parity parity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#setBindableParity

    Parameters
    ----------

    parity : QSerialPort.Parity
      Passed on as its number.
    """
    #  bool QSerialPortPrivate::setBindableParity(QSerialPort::Parity parity)
    return self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate17setBindableParityEN11QSerialPort6Pa'
        'rityE',
        parity.value,
    )

  @overload(QSerialPort.StopBits)
  def setBindableStopBits(self, stopBits: QSerialPort.StopBits) -> bool:
    """
    Calls Qt's 'bool
    QSerialPortPrivate::setBindableStopBits(QSerialPort::StopBits stopBits)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#setBindableStopBits

    Parameters
    ----------

    stopBits : QSerialPort.StopBits
      Passed on as its number.
    """
    #  bool QSerialPortPrivate::setBindableStopBits(QSerialPort::StopBits
    #      stopBits)
    return self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate19setBindableStopBitsEN11QSerialPort8'
        'StopBitsE',
        stopBits.value,
    )

  @overload(QSerialPort.FlowControl)
  def setBindableFlowControl(
      self,
      flowControl: QSerialPort.FlowControl,
  ) -> bool:
    """
    Calls Qt's 'bool
    QSerialPortPrivate::setBindableFlowControl(QSerialPort::FlowControl
    flowControl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#setBindableFlowControl

    Parameters
    ----------

    flowControl : QSerialPort.FlowControl
      Passed on as its number.
    """
    #  bool QSerialPortPrivate::setBindableFlowControl(QSerialPort::
    #      FlowControl flowControl)
    return self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate22setBindableFlowControlEN11QSerialPo'
        'rt11FlowControlE',
        flowControl.value,
    )

  @overload(bool)
  def setBindableBreakEnabled(self, isBreakEnabled: bool) -> bool:
    """
    Calls Qt's 'bool QSerialPortPrivate::setBindableBreakEnabled(bool
    isBreakEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#setBindableBreakEnabled

    Parameters
    ----------

    isBreakEnabled : bool
      Passed on as it is.
    """
    #  bool QSerialPortPrivate::setBindableBreakEnabled(bool isBreakEnabled)
    return self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate23setBindableBreakEnabledEb',
        isBreakEnabled,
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
    'QSerialPortPrivate::QSerialPortPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#QSerialPortPrivate
    """
    #  QSerialPortPrivate::QSerialPortPrivate()
    self._noteCreation(QSerialPortPrivate, lambda: Rituals.callFrom(
        'QtSerialPort', 'ritual_ZN18QSerialPortPrivateC1Ev',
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

  def q_func(self) -> Optional[QSerialPort]:
    """
    Calls Qt's 'QSerialPort *QSerialPortPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qserialportprivate.html#q_func

    Returns
    -------

    Optional[QSerialPort]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSerialPort *QSerialPortPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QSerialPortPrivate6q_funcEv')
    return QSerialPort._cuteAt(address)

  @overload(object, int)
  def readFromPort(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QSerialPortPrivate::readFromPort(char *data, qint64
    maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#readFromPort

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxSize : int
      Passed on as it is.
    """
    #  qint64 QSerialPortPrivate::readFromPort(char *data, qint64 maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate12readFromPortEPcx', data[0], maxSize,
    )

  @overload(bytes)
  def writeToPort(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QSerialPortPrivate::writeToPort(const char *data,
    qint64 maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#writeToPort

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QSerialPortPrivate::writeToPort(const char *data, qint64
    #      maxSize)
    return self.uglySide.call(
        'ritual_ZN18QSerialPortPrivate11writeToPortEPKcx', data, len(data),
    )

  def handleException(self) -> None:
    """
    Calls Qt's 'void QSerialPortPrivate::handleException()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qserialportprivate.html#handleException
    """
    #  void QSerialPortPrivate::handleException()
    self.uglySide.call('ritual_ZN18QSerialPortPrivate15handleExceptionEv')

  @staticmethod
  def clear(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::clear(QSerialPort::Directions
    directions)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.clear' has no cute function yet. Qt's 'bool "
        "QSerialPortPrivate::clear(QSerialPort::Directions directions)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def close(*__, **_) -> Never:
    """
    Qt's 'void QSerialPortPrivate::close()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.close' has no cute function yet. Qt's 'void "
        "QSerialPortPrivate::close()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def completeAsyncWrite(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::completeAsyncWrite()': leans on
    'QSerialPortPrivate::getSystemError(int) const', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.completeAsyncWrite' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::completeAsyncWrite()': leans on "
        "'QSerialPortPrivate::getSystemError(int) const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def flush(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::flush()': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.flush' has no cute function yet. Qt's 'bool "
        "QSerialPortPrivate::flush()': cannot be called and cannot be "
        "called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def getSystemError(*__, **_) -> Never:
    """
    Qt's 'QSerialPortErrorInfo QSerialPortPrivate::getSystemError(int
    systemErrorCode) const': cannot be called and cannot be called through
    the meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.getSystemError' has no cute function yet. Qt's "
        "'QSerialPortErrorInfo QSerialPortPrivate::getSystemError(int "
        "systemErrorCode) const': cannot be called and cannot be called "
        "through the meta-object and cannot be copied: no header file has "
        "its code, Qt's source does not mark it or its class for use from "
        "outside Qt or writes it 'inline' or nowhere, and it is no signal, "
        "slot or invokable function giving back nothing, of a class built "
        "on QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def getTermios(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::getTermios(termios *tio)': leans on
    'QSerialPortPrivate::getSystemError(int) const', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.getTermios' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::getTermios(termios *tio)': leans on "
        "'QSerialPortPrivate::getSystemError(int) const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def initialize(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::initialize(QIODevice::OpenMode mode)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.initialize' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::initialize(QIODevice::OpenMode mode)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def open(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::open(QIODevice::OpenMode mode)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.open' has no cute function yet. Qt's 'bool "
        "QSerialPortPrivate::open(QIODevice::OpenMode mode)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def pinoutSignals(*__, **_) -> Never:
    """
    Qt's 'QSerialPort::PinoutSignals QSerialPortPrivate::pinoutSignals()':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.pinoutSignals' has no cute function yet. Qt's "
        "'QSerialPort::PinoutSignals QSerialPortPrivate::pinoutSignals()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def readNotification(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::readNotification()': leans on
    'QSerialPortPrivate::getSystemError(int) const', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.readNotification' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::readNotification()': leans on "
        "'QSerialPortPrivate::getSystemError(int) const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def sendBreak(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::sendBreak(int duration)': cannot be called
    and cannot be called through the meta-object and cannot be copied: no
    header file has its code, Qt's source does not mark it or its class for
    use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.sendBreak' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::sendBreak(int duration)': cannot be "
        "called and cannot be called through the meta-object and cannot be "
        "copied: no header file has its code, Qt's source does not mark it "
        "or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setBaudRate(*__, **_) -> Never:
    """
    - Qt's 'bool QSerialPortPrivate::setBaudRate()': cannot be called and
      cannot be called through the meta-object and cannot be copied: no
      header file has its code, Qt's source does not mark it or its class for
      use from outside Qt or writes it 'inline' or nowhere, and it is no
      signal, slot or invokable function giving back nothing, of a class
      built on QObject, and Qt's source has no code for it that could be told
      from the rest.
    - Qt's 'bool QSerialPortPrivate::setBaudRate(qint32 baudRate,
      QSerialPort::Directions directions)': cannot be called and cannot be
      called through the meta-object and cannot be copied: no header file has
      its code, Qt's source does not mark it or its class for use from
      outside Qt or writes it 'inline' or nowhere, and it is no signal, slot
      or invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setBaudRate' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::setBaudRate()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest. Qt's 'bool "
        "QSerialPortPrivate::setBaudRate(qint32 baudRate, "
        "QSerialPort::Directions directions)': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def setBreakEnabled(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setBreakEnabled(bool set)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setBreakEnabled' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::setBreakEnabled(bool set)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setCustomBaudRate(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setCustomBaudRate(qint32 baudRate,
    QSerialPort::Directions directions)': cannot be called and cannot be
    called through the meta-object and cannot be copied: no header file has
    its code, Qt's source does not mark it or its class for use from outside
    Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setCustomBaudRate' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::setCustomBaudRate(qint32 baudRate, "
        "QSerialPort::Directions directions)': cannot be called and cannot "
        "be called through the meta-object and cannot be copied: no header "
        "file has its code, Qt's source does not mark it or its class for "
        "use from outside Qt or writes it 'inline' or nowhere, and it is no "
        "signal, slot or invokable function giving back nothing, of a class "
        "built on QObject, and Qt's source has no code for it that could be "
        "told from the rest.")

  @staticmethod
  def setDataBits(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setDataBits(QSerialPort::DataBits
    dataBits)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setDataBits' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::setDataBits(QSerialPort::DataBits "
        "dataBits)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setDataTerminalReady(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setDataTerminalReady(bool set)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setDataTerminalReady' has no cute function "
        "yet. Qt's 'bool QSerialPortPrivate::setDataTerminalReady(bool "
        "set)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setFlowControl(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setFlowControl(QSerialPort::FlowControl
    flowControl)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setFlowControl' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::setFlowControl(QSerialPort::FlowControl "
        "flowControl)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setParity(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setParity(QSerialPort::Parity parity)':
    cannot be called and cannot be called through the meta-object and cannot
    be copied: no header file has its code, Qt's source does not mark it or
    its class for use from outside Qt or writes it 'inline' or nowhere, and
    it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setParity' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::setParity(QSerialPort::Parity parity)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def setReadNotificationEnabled(*__, **_) -> Never:
    """
    Qt's 'void QSerialPortPrivate::setReadNotificationEnabled(bool enable)':
    leans on 'QSerialPortPrivate::getSystemError(int) const', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setReadNotificationEnabled' has no cute "
        "function yet. Qt's 'void "
        "QSerialPortPrivate::setReadNotificationEnabled(bool enable)': "
        "leans on 'QSerialPortPrivate::getSystemError(int) const', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setRequestToSend(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setRequestToSend(bool set)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setRequestToSend' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::setRequestToSend(bool set)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def setStandardBaudRate(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setStandardBaudRate(qint32 baudRate,
    QSerialPort::Directions directions)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file:
    variable has incomplete type 'struct termios2'.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setStandardBaudRate' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::setStandardBaudRate(qint32 "
        "baudRate, QSerialPort::Directions directions)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: variable has incomplete type 'struct termios2'.")

  @staticmethod
  def setStopBits(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setStopBits(QSerialPort::StopBits
    stopBits)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setStopBits' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::setStopBits(QSerialPort::StopBits "
        "stopBits)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")

  @staticmethod
  def setTermios(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::setTermios(const termios *tio)': leans on
    'QSerialPortPrivate::getSystemError(int) const', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setTermios' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::setTermios(const termios *tio)': leans "
        "on 'QSerialPortPrivate::getSystemError(int) const', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setWriteNotificationEnabled(*__, **_) -> Never:
    """
    Qt's 'void QSerialPortPrivate::setWriteNotificationEnabled(bool enable)':
    leans on 'QSerialPortPrivate::getSystemError(int) const', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.setWriteNotificationEnabled' has no cute "
        "function yet. Qt's 'void "
        "QSerialPortPrivate::setWriteNotificationEnabled(bool enable)': "
        "leans on 'QSerialPortPrivate::getSystemError(int) const', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def standardBaudRates(*__, **_) -> Never:
    """
    Qt's 'QList<qint32> QSerialPortPrivate::standardBaudRates()': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.standardBaudRates' has no cute function yet. "
        "Qt's 'QList<qint32> QSerialPortPrivate::standardBaudRates()': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def startAsyncRead(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::startAsyncRead()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.startAsyncRead' has no cute function yet. Qt's "
        "'bool QSerialPortPrivate::startAsyncRead()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def startAsyncWrite(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::startAsyncWrite()': leans on
    'QSerialPortPrivate::getSystemError(int) const', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.startAsyncWrite' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::startAsyncWrite()': leans on "
        "'QSerialPortPrivate::getSystemError(int) const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def waitForBytesWritten(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::waitForBytesWritten(int msec)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.waitForBytesWritten' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::waitForBytesWritten(int msec)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")

  @staticmethod
  def waitForReadOrWrite(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::waitForReadOrWrite(bool *selectForRead,
    bool *selectForWrite, bool checkRead, bool checkWrite, int msecs)': leans
    on 'QSerialPortPrivate::getSystemError(int) const', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.waitForReadOrWrite' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::waitForReadOrWrite(bool "
        "*selectForRead, bool *selectForWrite, bool checkRead, bool "
        "checkWrite, int msecs)': leans on "
        "'QSerialPortPrivate::getSystemError(int) const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def waitForReadyRead(*__, **_) -> Never:
    """
    Qt's 'bool QSerialPortPrivate::waitForReadyRead(int msec)': cannot be
    called and cannot be called through the meta-object and cannot be copied:
    no header file has its code, Qt's source does not mark it or its class
    for use from outside Qt or writes it 'inline' or nowhere, and it is no
    signal, slot or invokable function giving back nothing, of a class built
    on QObject, and Qt's source has no code for it that could be told from
    the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.waitForReadyRead' has no cute function yet. "
        "Qt's 'bool QSerialPortPrivate::waitForReadyRead(int msec)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest.")

  @staticmethod
  def writeData(*__, **_) -> Never:
    """
    Qt's 'qint64 QSerialPortPrivate::writeData(const char *data, qint64
    maxSize)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QSerialPortPrivate.writeData' has no cute function yet. Qt's "
        "'qint64 QSerialPortPrivate::writeData(const char *data, qint64 "
        "maxSize)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
