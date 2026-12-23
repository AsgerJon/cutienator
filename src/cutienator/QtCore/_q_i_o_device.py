"""
QIODevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qiodevice.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', 'readData', 'writeData', '__virtual_functions__' (with
#  'readData', 'readLineData', 'writeData'), written by hand on 2026-12-07,
#  and 'read', 'readLine', 'readLineInto', written by hand on 2026-12-18, and
#  'peek', 'getChar', written by hand on 2026-12-18, and 'ungetChar',
#  'putChar', written by hand on 2026-12-22, and 'skipData', '_checkOpen',
#  written by hand on 2026-12-22, and 'open', 'setOpenMode',
#  '_lookBeforeOpening', written by hand on 2026-12-22, and 'read',
#  'readLine', 'peek', 'getChar', 'readData', 'readLineData', written by hand
#  on 2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT, char
from ..occult import Rituals
from . import QHash, QIODeviceBase, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Union

  from . import QByteArray, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QIODevice(QObject, QIODeviceBase):
  """
  The cute side of Qt's QIODevice: a plain Python object standing in front of
  one C++ QIODevice.

  It is built on the cute 'QObject', as Qt's QIODevice is built on Qt's
  QObject, and has everything that class has. It is built on the cute
  'QIODeviceBase' as well, as Qt's QIODevice is built on Qt's QIODeviceBase
  too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QIODevice that has a ritual and that Python can call
  so far, 54 names in all: 'metaObject', 'tr', 'openMode',
  'setTextModeEnabled', 'isTextModeEnabled', 'isOpen', 'isReadable',
  'isWritable', 'isSequential', 'readChannelCount', 'writeChannelCount',
  'currentReadChannel', 'setCurrentReadChannel', 'currentWriteChannel',
  'setCurrentWriteChannel', 'open', 'close', 'pos', 'size', 'seek', 'atEnd',
  'reset', 'bytesAvailable', 'bytesToWrite', 'read', 'readAll', 'readLine',
  'readLineInto', 'canReadLine', 'startTransaction', 'commitTransaction',
  'rollbackTransaction', 'isTransactionStarted', 'write', 'peek', 'skip',
  'waitForReadyRead', 'waitForBytesWritten', 'ungetChar', 'putChar',
  'getChar', 'errorString', 'readyRead', 'channelReadyRead', 'bytesWritten',
  'channelBytesWritten', 'aboutToClose', 'readChannelFinished', 'readData',
  'readLineData', 'skipData', 'writeData', 'setOpenMode', 'setErrorString'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QIODevice::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QIODevice::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QIODevice::~QIODevice()': the destructor: Python never removes a
    C++ QIODevice.
  - Qt's 'QByteArrayView QIODevice::readLineInto(QSpan<char> buffer)': takes
    a type Python has no way to hand over yet.
  - Qt's 'QByteArrayView QIODevice::readLineInto(QSpan<uchar> buffer)': takes
    a type Python has no way to hand over yet.
  - Qt's 'QByteArrayView QIODevice::readLineInto(QSpan<std::byte> buffer)':
    takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 74 functions Qt declares: 1 not written by hand on 2026-12-07,
  'QIODevice::QIODevice(QIODevicePrivate &dd, QObject *parent)', by which
  Qt's own classes hand their private data over; 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QIODevice is created at the first use, not by 'QIODevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QIODevice.
  - Qt tells when it has removed the C++ QIODevice. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  - A class of a program built on QIODevice writes 'readData', worktoy's
    abstract method, and 'writeData', and Qt calls what it wrote, and so
    every other function of '__virtual_functions__' it writes anew, as
    'readLineData'. Memory Qt lends 'readData' and 'readLineData' to fill
    is a memoryview for the call alone; the bytes Qt hands 'writeData'
    are 'bytes'. Each has the shape of the cute function of its name:
    'readData(data, maxlen)', 'writeData(data)'. See
    'CuteMixin._turnMemory'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QIODevice::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIODevice::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN9QIODevice2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QIODevice'
  #  The signals Qt declares in QIODevice, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = (
      'readyRead', 'channelReadyRead', 'bytesWritten', 'channelBytesWritten',
      'aboutToClose', 'readChannelFinished',
  )

  #  Qt's QIODevice is built on more than one class. The part of a C++
  #  QIODevice that belongs to a class after the first begins somewhere
  #  inside the object, and the ritual named for that class gives where; see
  #  'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QIODeviceBase': 'ritual_cast_QIODevice_QIODeviceBase',
  }

  #  What C++ makes a QIODevice of, unasked, where a QIODevice is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QIODevice is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QIODevicePrivate',)

  #  A C++ QIODevice Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QIODevice'

  #  The functions Qt calls itself that QIODevice is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes. 'readData', 'readLineData' and 'writeData' written
  #  by hand on 2026-12-07: memory with its length after it, 'buffer' to
  #  fill and 'bytes' to read, the third place naming the place of the
  #  length, which for 'bytes' is 'length', no argument, as the cute
  #  'writeData(data)' takes none; see 'CuteMixin._turnMemory'.
  __virtual_functions__ = {
      'isSequential': (
          ('_ZNK9QIODevice12isSequentialEv',
           ('bool', 'number', ''),
           ()),
      ),
      'open': (
          ('_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE',
           ('bool', 'number', ''),
           (
               ('int', 'flags', 'QtCore:QIODeviceBase.OpenModeFlag'),
           )),
      ),
      'close': (
          ('_ZN9QIODevice5closeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'pos': (
          ('_ZNK9QIODevice3posEv',
           ('long long', 'number', ''),
           ()),
      ),
      'size': (
          ('_ZNK9QIODevice4sizeEv',
           ('long long', 'number', ''),
           ()),
      ),
      'seek': (
          ('_ZN9QIODevice4seekEx',
           ('bool', 'number', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'atEnd': (
          ('_ZNK9QIODevice5atEndEv',
           ('bool', 'number', ''),
           ()),
      ),
      'reset': (
          ('_ZN9QIODevice5resetEv',
           ('bool', 'number', ''),
           ()),
      ),
      'bytesAvailable': (
          ('_ZNK9QIODevice14bytesAvailableEv',
           ('long long', 'number', ''),
           ()),
      ),
      'bytesToWrite': (
          ('_ZNK9QIODevice12bytesToWriteEv',
           ('long long', 'number', ''),
           ()),
      ),
      'canReadLine': (
          ('_ZNK9QIODevice11canReadLineEv',
           ('bool', 'number', ''),
           ()),
      ),
      'waitForReadyRead': (
          ('_ZN9QIODevice16waitForReadyReadEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'waitForBytesWritten': (
          ('_ZN9QIODevice19waitForBytesWrittenEi',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'readData': (
          ('_ZN9QIODevice8readDataEPcx',
           ('long long', 'number', ''),
           (
               ('address', 'buffer', '1'),
               ('long long', 'number', ''),
           )),
      ),
      'readLineData': (
          ('_ZN9QIODevice12readLineDataEPcx',
           ('long long', 'number', ''),
           (
               ('address', 'buffer', '1'),
               ('long long', 'number', ''),
           )),
      ),
      'skipData': (
          ('_ZN9QIODevice8skipDataEx',
           ('long long', 'number', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'writeData': (
          ('_ZN9QIODevice9writeDataEPKcx',
           ('long long', 'number', ''),
           (
               ('address', 'bytes', '1'),
               ('long long', 'length', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QIODevice::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QIODevice::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QIODevice10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def openMode(self) -> QIODeviceBase.OpenMode:
    """
    Calls Qt's 'QIODeviceBase::OpenMode QIODevice::openMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#openMode

    Returns
    -------

    QIODeviceBase.OpenMode
      The value standing for the combination Qt gave back.
    """
    #  QIODeviceBase::OpenMode QIODevice::openMode() const
    return QIODeviceBase.OpenMode(self.uglySide.call(
        'ritual_ZNK9QIODevice8openModeEv',
    ))

  def isTextModeEnabled(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::isTextModeEnabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#isTextModeEnabled
    """
    #  bool QIODevice::isTextModeEnabled() const
    return self.uglySide.call('ritual_ZNK9QIODevice17isTextModeEnabledEv')

  def isOpen(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::isOpen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#isOpen
    """
    #  bool QIODevice::isOpen() const
    return self.uglySide.call('ritual_ZNK9QIODevice6isOpenEv')

  def _lookBeforeOpening(self, function: str) -> None:
    """
    Looks whether the device can be said to be open. 'QIODevice::open' and
    'QIODevice::setOpenMode' note a mode and open nothing. That will do for
    a class of a program, and for most classes of Qt, which look for
    themselves what they read from. It does nothing here. QFileDevice and
    QSslSocket do not look and read through nothing then, which ends the
    program: these two write it. By hand on 2026-12-22 (the ledger's P217).

    Parameters
    ----------

    function : str
      The name of the function of QIODevice, for the message.

    Raises
    ------

    ValueError
      Nothing is under the device.
    """

  def _checkOpen(self, function: str, way: str = 'open') -> None:
    """
    Looks whether the device is open, before a function of Qt that takes it
    for granted, as 'QFileDevice::writeData'. Qt runs such a function only
    from another that has looked, as 'write'. A program can call it itself,
    and of a closed device, or of one open for reading alone, it writes where
    nothing is, which ends the program. Written by hand, for the classes
    built on QIODevice too.

    Parameters
    ----------

    function : str
      The name of Qt's function, for the message.

    way : str
      What the device has to be: 'open', or 'readable' or 'writable', which
      is open for that. Qt's own functions are asked, not those a class of a
      program writes by the same name.

    Raises
    ------

    ValueError
      The device is not so.
    """
    looks = dict(
        open=QIODevice.isOpen, readable=QIODevice.isReadable,
        writable=QIODevice.isWritable)
    if not looks[way](self):
      infoSpec = """Qt's '%s' works on a device that is %s, and this '%s' is
      not."""
      info = infoSpec % (function, way, type(self).__name__)
      raise ValueError(' '.join(info.split()))

  def isReadable(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::isReadable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#isReadable
    """
    #  bool QIODevice::isReadable() const
    return self.uglySide.call('ritual_ZNK9QIODevice10isReadableEv')

  def isWritable(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::isWritable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#isWritable
    """
    #  bool QIODevice::isWritable() const
    return self.uglySide.call('ritual_ZNK9QIODevice10isWritableEv')

  def isSequential(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::isSequential() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#isSequential
    """
    #  bool QIODevice::isSequential() const
    ritual = 'ritual_ZNK9QIODevice12isSequentialEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QIODevice12isSequentialEv'
    return self.uglySide.call(ritual)

  def readChannelCount(self) -> int:
    """
    Calls Qt's 'int QIODevice::readChannelCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readChannelCount
    """
    #  int QIODevice::readChannelCount() const
    return self.uglySide.call('ritual_ZNK9QIODevice16readChannelCountEv')

  def writeChannelCount(self) -> int:
    """
    Calls Qt's 'int QIODevice::writeChannelCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#writeChannelCount
    """
    #  int QIODevice::writeChannelCount() const
    return self.uglySide.call('ritual_ZNK9QIODevice17writeChannelCountEv')

  def currentReadChannel(self) -> int:
    """
    Calls Qt's 'int QIODevice::currentReadChannel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#currentReadChannel
    """
    #  int QIODevice::currentReadChannel() const
    return self.uglySide.call('ritual_ZNK9QIODevice18currentReadChannelEv')

  def currentWriteChannel(self) -> int:
    """
    Calls Qt's 'int QIODevice::currentWriteChannel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#currentWriteChannel
    """
    #  int QIODevice::currentWriteChannel() const
    return self.uglySide.call('ritual_ZNK9QIODevice19currentWriteChannelEv')

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QIODevice::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#pos
    """
    #  qint64 QIODevice::pos() const
    ritual = 'ritual_ZNK9QIODevice3posEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QIODevice3posEv'
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QIODevice::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#size
    """
    #  qint64 QIODevice::size() const
    ritual = 'ritual_ZNK9QIODevice4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QIODevice4sizeEv'
    return self.uglySide.call(ritual)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#atEnd
    """
    #  bool QIODevice::atEnd() const
    ritual = 'ritual_ZNK9QIODevice5atEndEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QIODevice5atEndEv'
    return self.uglySide.call(ritual)

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QIODevice::bytesAvailable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#bytesAvailable
    """
    #  qint64 QIODevice::bytesAvailable() const
    ritual = 'ritual_ZNK9QIODevice14bytesAvailableEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QIODevice14bytesAvailableEv'
    return self.uglySide.call(ritual)

  def bytesToWrite(self) -> int:
    """
    Calls Qt's 'qint64 QIODevice::bytesToWrite() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#bytesToWrite
    """
    #  qint64 QIODevice::bytesToWrite() const
    ritual = 'ritual_ZNK9QIODevice12bytesToWriteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QIODevice12bytesToWriteEv'
    return self.uglySide.call(ritual)

  def canReadLine(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::canReadLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#canReadLine
    """
    #  bool QIODevice::canReadLine() const
    ritual = 'ritual_ZNK9QIODevice11canReadLineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QIODevice11canReadLineEv'
    return self.uglySide.call(ritual)

  def isTransactionStarted(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::isTransactionStarted() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodevice.html#isTransactionStarted
    """
    #  bool QIODevice::isTransactionStarted() const
    return self.uglySide.call('ritual_ZNK9QIODevice20isTransactionStartedEv')

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QIODevice::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QIODevice::errorString() const
    return self.uglySide.call('ritual_ZNK9QIODevice11errorStringEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setTextModeEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QIODevice::setTextModeEnabled(bool enabled)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#setTextModeEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QIODevice::setTextModeEnabled(bool enabled)
    self.uglySide.call('ritual_ZN9QIODevice18setTextModeEnabledEb', enabled)

  @overload(int)
  def setCurrentReadChannel(self, channel: int) -> None:
    """
    Calls Qt's 'void QIODevice::setCurrentReadChannel(int channel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodevice.html#setCurrentReadChannel

    Parameters
    ----------

    channel : int
      Passed on as it is.
    """
    #  void QIODevice::setCurrentReadChannel(int channel)
    self.uglySide.call(
        'ritual_ZN9QIODevice21setCurrentReadChannelEi', channel,
    )

  @overload(int)
  def setCurrentWriteChannel(self, channel: int) -> None:
    """
    Calls Qt's 'void QIODevice::setCurrentWriteChannel(int channel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qiodevice.html#setCurrentWriteChannel

    Parameters
    ----------

    channel : int
      Passed on as it is.
    """
    #  void QIODevice::setCurrentWriteChannel(int channel)
    self.uglySide.call(
        'ritual_ZN9QIODevice22setCurrentWriteChannelEi', channel,
    )

  @overload(QIODeviceBase.OpenMode)
  def setOpenMode(self, openMode: QIODeviceBase.OpenMode) -> None:
    """
    Calls Qt's 'void QIODevice::setOpenMode(QIODeviceBase::OpenMode
    openMode)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#setOpenMode

    Parameters
    ----------

    openMode : QIODeviceBase.OpenMode
      Passed on as its number.

    Raises
    ------

    ValueError
      As 'open' of this class raises it, for every mode but 'NotOpen'.
    """
    #  void QIODevice::setOpenMode(QIODeviceBase::OpenMode openMode)
    if openMode.value:
      self._lookBeforeOpening('setOpenMode')
    self.uglySide.call(
        'ritual_ZN9QIODevice11setOpenModeE6QFlagsIN13QIODeviceBase12OpenMod'
        'eFlagEE',
        openMode.value,
    )

  @overload(str)
  def setErrorString(self, errorString: str) -> None:
    """
    Calls Qt's 'void QIODevice::setErrorString(const QString &errorString)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#setErrorString

    Parameters
    ----------

    errorString : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QIODevice::setErrorString(const QString &errorString)
    self.uglySide.call(
        'ritual_ZN9QIODevice14setErrorStringERK7QString', errorString,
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
    Notes what was given, for Qt's 'QIODevice::QIODevice()', which is called
    at once. Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#QIODevice

    QIODevice has an abstract method, 'readData', so worktoy refuses
    'QIODevice()' itself with 'MissingImplementation': only an object of a
    class built on it that writes 'readData' is made, and the C++ object
    of a Cute++ class calls what it wrote, and its 'writeData'.
    """
    #  QIODevice::QIODevice()
    self._noteCreation(QIODevice, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QIODeviceC1Ev'))

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QIODevice::QIODevice(QObject *parent)',
    which is called at once. Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#QIODevice-1

    Made only of a class built on QIODevice that writes 'readData', as
    'QIODevice()' is.

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QIODevice::QIODevice(QObject *parent)
    self._noteCreation(QIODevice, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QIODeviceC1EP7QObject',
        self._addressOf(parent, 'QObject')))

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

  @overload(QIODeviceBase.OpenMode)
  def open(self, mode: QIODeviceBase.OpenMode) -> bool:
    """
    Calls Qt's 'bool QIODevice::open(QIODeviceBase::OpenMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#open

    Parameters
    ----------

    mode : QIODeviceBase.OpenMode
      Passed on as its number.

    Raises
    ------

    ValueError
      This function opens nothing, and the class of the device reads through
      what its own way of opening makes; see '_lookBeforeOpening'.
    """
    #  bool QIODevice::open(QIODeviceBase::OpenMode mode)
    self._lookBeforeOpening('open')
    ritual = (
        'ritual_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QIODevice4openE6QFlagsIN13QIODeviceBase12OpenModeF'
          'lagEE')
    return self.uglySide.call(ritual, mode.value)

  def close(self) -> None:
    """
    Calls Qt's 'void QIODevice::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#close
    """
    #  void QIODevice::close()
    ritual = 'ritual_ZN9QIODevice5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QIODevice5closeEv'
    self.uglySide.call(ritual)

  @overload(int)
  def seek(self, pos: int) -> bool:
    """
    Calls Qt's 'bool QIODevice::seek(qint64 pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#seek

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  bool QIODevice::seek(qint64 pos)
    ritual = 'ritual_ZN9QIODevice4seekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QIODevice4seekEx'
    return self.uglySide.call(ritual, pos)

  def reset(self) -> bool:
    """
    Calls Qt's 'bool QIODevice::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#reset
    """
    #  bool QIODevice::reset()
    ritual = 'ritual_ZN9QIODevice5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QIODevice5resetEv'
    return self.uglySide.call(ritual)

  @overload(int)
  def read(self, maxlen: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIODevice::read(qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#read

    Parameters
    ----------

    maxlen : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    MemoryError
      The system has no room for 'maxlen' bytes, for which Qt makes room
      before it reads, and C++ would end the program: 'readAll()' reads what
      there is.
    """
    #  QByteArray QIODevice::read(qint64 maxlen)
    self._roomFor(maxlen, 1, 'QIODevice::read')
    address = self.uglySide.call('ritual_ZN9QIODevice4readEx', maxlen)
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def read(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QIODevice::read(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#read

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0.
    """
    #  qint64 QIODevice::read(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(data, maxlen, 1, 'QIODevice::read', address=False)
    return self.uglySide.call(
        'ritual_ZN9QIODevice4readEPcx', data[0], maxlen,
    )

  def readAll(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIODevice::readAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readAll

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QIODevice::readAll()
    address = self.uglySide.call('ritual_ZN9QIODevice7readAllEv')
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload()
  @overload(int)
  def readLine(self, maxlen: int = 0) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIODevice::readLine(qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readLine

    Parameters
    ----------

    maxlen : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.

    Raises
    ------

    MemoryError
      The system has no room for 'maxlen' bytes, for which Qt makes room
      before it reads, and C++ would end the program: 'readAll()' reads what
      there is.
    """
    #  QByteArray QIODevice::readLine(qint64 maxlen)
    self._roomFor(maxlen, 1, 'QIODevice::readLine')
    address = self.uglySide.call('ritual_ZN9QIODevice8readLineEx', maxlen)
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def readLine(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QIODevice::readLine(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readLine

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0.
    """
    #  qint64 QIODevice::readLine(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(data, maxlen, 1, 'QIODevice::readLine', address=False)
    return self.uglySide.call(
        'ritual_ZN9QIODevice8readLineEPcx', data[0], maxlen,
    )

  @overload(QByteArray)
  @overload(NoneType)
  @overload(QByteArray, int)
  @overload(NoneType, int)
  def readLineInto(
      self,
      result: Optional[QByteArray],
      maxlen: int = 0,
  ) -> bool:
    """
    Calls Qt's 'bool QIODevice::readLineInto(QByteArray *result, qint64
    maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readLineInto

    Parameters
    ----------

    result : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    maxlen : int
      Passed on as it is. May be left out, as in Qt: it is then 0.

    Raises
    ------

    MemoryError
      The system has no room for 'maxlen' bytes, for which Qt makes room
      before it reads, and C++ would end the program: 'readAll()' reads what
      there is.
    """
    #  bool QIODevice::readLineInto(QByteArray *result, qint64 maxlen)
    self._roomFor(maxlen, 1, 'QIODevice::readLineInto')
    return self.uglySide.call(
        'ritual_ZN9QIODevice12readLineIntoEP10QByteArrayx',
        self._addressOf(result), maxlen,
    )

  def startTransaction(self) -> None:
    """
    Calls Qt's 'void QIODevice::startTransaction()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#startTransaction
    """
    #  void QIODevice::startTransaction()
    self.uglySide.call('ritual_ZN9QIODevice16startTransactionEv')

  def commitTransaction(self) -> None:
    """
    Calls Qt's 'void QIODevice::commitTransaction()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#commitTransaction
    """
    #  void QIODevice::commitTransaction()
    self.uglySide.call('ritual_ZN9QIODevice17commitTransactionEv')

  def rollbackTransaction(self) -> None:
    """
    Calls Qt's 'void QIODevice::rollbackTransaction()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#rollbackTransaction
    """
    #  void QIODevice::rollbackTransaction()
    self.uglySide.call('ritual_ZN9QIODevice19rollbackTransactionEv')

  @overload(bytes)
  def write(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QIODevice::write(const char *data, qint64 len)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#write

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QIODevice::write(const char *data, qint64 len)
    return self.uglySide.call(
        'ritual_ZN9QIODevice5writeEPKcx', data, len(data),
    )

  @overload(str)
  @overload(NoneType)
  def write(self, data: Optional[str]) -> int:
    """
    Calls Qt's 'qint64 QIODevice::write(const char *data)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#write

    Parameters
    ----------

    data : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  qint64 QIODevice::write(const char *data)
    return self.uglySide.call(
        'ritual_ZN9QIODevice5writeEPKc', self._bytesOf(data),
    )

  @overload(QByteArray)
  def write(self, data: QByteArray) -> int:
    """
    Calls Qt's 'qint64 QIODevice::write(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#write

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  qint64 QIODevice::write(const QByteArray &data)
    return self.uglySide.call(
        'ritual_ZN9QIODevice5writeERK10QByteArray', self._valueOf(data),
    )

  @overload(int)
  def peek(self, maxlen: int) -> QByteArray:
    """
    Calls Qt's 'QByteArray QIODevice::peek(qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#peek

    Parameters
    ----------

    maxlen : int
      Passed on as it is.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QIODevice::peek(qint64 maxlen)
    address = self.uglySide.call('ritual_ZN9QIODevice4peekEx', maxlen)
    from . import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(object, int)
  def peek(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QIODevice::peek(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#peek

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0.
    """
    #  qint64 QIODevice::peek(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(data, maxlen, 1, 'QIODevice::peek', address=False)
    return self.uglySide.call(
        'ritual_ZN9QIODevice4peekEPcx', data[0], maxlen,
    )

  @overload(int)
  def skip(self, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QIODevice::skip(qint64 maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#skip

    Parameters
    ----------

    maxSize : int
      Passed on as it is.
    """
    #  qint64 QIODevice::skip(qint64 maxSize)
    return self.uglySide.call('ritual_ZN9QIODevice4skipEx', maxSize)

  @overload(int)
  def waitForReadyRead(self, msecs: int) -> bool:
    """
    Calls Qt's 'bool QIODevice::waitForReadyRead(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#waitForReadyRead

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  bool QIODevice::waitForReadyRead(int msecs)
    ritual = 'ritual_ZN9QIODevice16waitForReadyReadEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QIODevice16waitForReadyReadEi'
    return self.uglySide.call(ritual, msecs)

  @overload(int)
  def waitForBytesWritten(self, msecs: int) -> bool:
    """
    Calls Qt's 'bool QIODevice::waitForBytesWritten(int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#waitForBytesWritten

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  bool QIODevice::waitForBytesWritten(int msecs)
    ritual = 'ritual_ZN9QIODevice19waitForBytesWrittenEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QIODevice19waitForBytesWrittenEi'
    return self.uglySide.call(ritual, msecs)

  @overload(char)
  def ungetChar(self, c: Union[str, int, bytes]) -> None:
    """
    Calls Qt's 'void QIODevice::ungetChar(char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#ungetChar

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  void QIODevice::ungetChar(char c)
    c = char.byteOf('c', c)
    self.uglySide.call(
        'ritual_ZN9QIODevice9ungetCharEc', c,
    )

  @overload(char)
  def putChar(self, c: Union[str, int, bytes]) -> bool:
    """
    Calls Qt's 'bool QIODevice::putChar(char c)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#putChar

    Parameters
    ----------

    c : Union[str, int, bytes]
      One 'char' of C++, passed on as one byte: a letter of Latin-1, a number
      from 0 to 255, or bytes of one. Another letter, number or text is
      refused with ValueError.
    """
    #  bool QIODevice::putChar(char c)
    c = char.byteOf('c', c)
    return self.uglySide.call(
        'ritual_ZN9QIODevice7putCharEc', c,
    )

  @overload(object)
  def getChar(self, c: object) -> bool:
    """
    Calls Qt's 'bool QIODevice::getChar(char *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#getChar

    Parameters
    ----------

    c : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least one
      byte: Qt writes up to so many there without a look, and a smaller one
      is refused. Qt is handed where it begins. An int is refused with
      TypeError: Qt would write at whatever address it is. None is taken, and
      Qt then drops the byte it read, as in C++.

    Raises
    ------

    ValueError
      The memory holds no byte, which Qt writes there.
    """
    #  bool QIODevice::getChar(char *c)
    c = self._memoryOf(c, ctypes.c_char, True)
    self._memoryHolds(c, 1, 1, 'QIODevice::getChar', True, address=False)
    return self.uglySide.call('ritual_ZN9QIODevice7getCharEPc', c[0])

  def readyRead(self) -> None:
    """
    Calls Qt's 'void QIODevice::readyRead()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readyRead
    """
    #  void QIODevice::readyRead()
    self.uglySide.call('ritual_ZN9QIODevice9readyReadEv')

  @overload(int)
  def channelReadyRead(self, channel: int) -> None:
    """
    Calls Qt's 'void QIODevice::channelReadyRead(int channel)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#channelReadyRead

    Parameters
    ----------

    channel : int
      Passed on as it is.
    """
    #  void QIODevice::channelReadyRead(int channel)
    self.uglySide.call('ritual_ZN9QIODevice16channelReadyReadEi', channel)

  @overload(int)
  def bytesWritten(self, bytes: int) -> None:
    """
    Calls Qt's 'void QIODevice::bytesWritten(qint64 bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#bytesWritten

    Parameters
    ----------

    bytes : int
      Passed on as it is.
    """
    #  void QIODevice::bytesWritten(qint64 bytes)
    self.uglySide.call('ritual_ZN9QIODevice12bytesWrittenEx', bytes)

  @overload(int, int)
  def channelBytesWritten(self, channel: int, bytes: int) -> None:
    """
    Calls Qt's 'void QIODevice::channelBytesWritten(int channel, qint64
    bytes)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#channelBytesWritten

    Parameters
    ----------

    channel : int
      Passed on as it is.

    bytes : int
      Passed on as it is.
    """
    #  void QIODevice::channelBytesWritten(int channel, qint64 bytes)
    self.uglySide.call(
        'ritual_ZN9QIODevice19channelBytesWrittenEix', channel, bytes,
    )

  def aboutToClose(self) -> None:
    """
    Calls Qt's 'void QIODevice::aboutToClose()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#aboutToClose
    """
    #  void QIODevice::aboutToClose()
    self.uglySide.call('ritual_ZN9QIODevice12aboutToCloseEv')

  def readChannelFinished(self) -> None:
    """
    Calls Qt's 'void QIODevice::readChannelFinished()'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readChannelFinished
    """
    #  void QIODevice::readChannelFinished()
    self.uglySide.call('ritual_ZN9QIODevice19readChannelFinishedEv')

  @overload(object, int)
  @AbstractCute
  def readData(self, data: object, maxlen: int) -> int:
    """
    Qt's 'qint64 QIODevice::readData(char *data, qint64 maxlen)', an abstract
    method: a class built on QIODevice writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten. Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readData

    Qt calls it to have at most 'maxlen' bytes read from the device into
    'data', and takes the number read, or -1 for an error.

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      How many bytes 'data' holds.

    Returns
    -------

    int
      The number of bytes read, 0 at the end of the data, or -1 for an
      error. A number C++ cannot hold in a 'qint64' is refused with
      'OverflowError', anything else than an 'int' with 'TypeError'.

    Called on a device Qt made of a class of its own, it calls Qt's, which
    that class writes in C++: 'data' is then memory Qt writes, a writable
    object with the buffer protocol holding 'maxlen' bytes or more, as a
    bytearray.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QIODevice, as
      'super().readData(data, maxlen)': Qt has no 'readData' of its own to
      run.

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0.
    """
    #  Written by hand on 2026-12-14 (the ledger's P79): the call to Qt,
    #  for a device Qt made of a class of its own, in the shape
    #  ClassGenerator writes for QBuffer.readData.
    #  qint64 QIODevice::readData(char *data, qint64 maxlen)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QIODevice has no 'readData' of its own: it is an
      abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(data, maxlen, 1, 'QIODevice::readData', address=False)
    return self.uglySide.call(
        'ritual_ZN9QIODevice8readDataEPcx', data[0], maxlen,
    )

  @overload(object, int)
  def readLineData(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QIODevice::readLineData(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#readLineData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'maxlen' bytes: Qt writes up to so many there without a look, and a
      smaller one is refused. Qt is handed where it begins. An int is refused
      with TypeError: Qt would write at whatever address it is. None is
      refused where 'maxlen' is above 0.

    maxlen : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the count says, which Qt writes up
      to, or None is given with a count above 0.
    """
    #  qint64 QIODevice::readLineData(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    self._memoryHolds(
        data, maxlen, 1, 'QIODevice::readLineData', address=False)
    ritual = 'ritual_ZN9QIODevice12readLineDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QIODevice12readLineDataEPcx'
    return self.uglySide.call(ritual, data[0], maxlen)

  @overload(int)
  def skipData(self, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QIODevice::skipData(qint64 maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#skipData

    Parameters
    ----------

    maxSize : int
      Passed on as it is.

    Raises
    ------

    ValueError
      The device is not open for reading; see '_checkOpen'.
    """
    #  qint64 QIODevice::skipData(qint64 maxSize)
    self._checkOpen('QIODevice::skipData', 'readable')
    ritual = 'ritual_ZN9QIODevice8skipDataEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QIODevice8skipDataEx'
    return self.uglySide.call(ritual, maxSize)

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QIODevice::writeData(const char *data, qint64 len)'.
    Written by hand on 2026-12-07.

    Qt's own words: https://doc.qt.io/qt-6/qiodevice.html#writeData

    In Qt it is an abstract method: a class built on QIODevice writes it,
    and Qt calls what it wrote, in the shape of this function,
    'writeData(self, data)', handed the bytes to be written as 'bytes', a
    copy holding all Qt hands, and giving the number written, or -1 for
    an error. It is no worktoy '@abstract': that would refuse the
    'writeData(data: Optional[str], a1: int)' ClassGenerator wrote for
    QLocalSocket. So a class that leaves it unwritten is made, and its
    C++ object answers Qt that no byte was written.

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QIODevice, as
      'super().writeData(data)': Qt has no 'writeData' of its own to run.
    """
    #  qint64 QIODevice::writeData(const char *data, qint64 len)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QIODevice has no 'writeData' of its own: it is
      an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN9QIODevice9writeDataEPKcx', data, len(data),
    )
