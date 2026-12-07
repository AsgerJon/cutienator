"""
QHttpMultiPartIODevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpmultipart_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QHttpMultiPartIODevice to be private: it declares the class in a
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
from ..QtCore import QIODevice, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QHttpMultiPartPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHttpMultiPartPrivate = WAIT['QHttpMultiPartPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpMultiPartIODevice(QIODevice):
  """
  The cute side of Qt's QHttpMultiPartIODevice: a plain Python object
  standing in front of one C++ QHttpMultiPartIODevice.

  It is built on the cute 'QIODevice', as Qt's QHttpMultiPartIODevice is
  built on Qt's QIODevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QHttpMultiPartIODevice that has a ritual and that
  Python can call so far, 9 names in all: 'atEnd', 'bytesAvailable', 'close',
  'bytesToWrite', 'size', 'isSequential', 'reset', 'readData', 'writeData'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QHttpMultiPartIODevice that Python can read are attributes, 4 in all:
  'multiPart', 'readPointer', 'partOffsets', 'deviceSize'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpMultiPartIODevice::~QHttpMultiPartIODevice()': the destructor:
    Python never removes a C++ QHttpMultiPartIODevice.

  What to expect
  --------------

  - The C++ QHttpMultiPartIODevice is created at the first use, not by
    'QHttpMultiPartIODevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QHttpMultiPartIODevice.
  - Qt tells when it has removed the C++ QHttpMultiPartIODevice. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpMultiPartIODevice'

  #  What C++ makes a QHttpMultiPartIODevice of, unasked, where a
  #  QHttpMultiPartIODevice is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QHttpMultiPartIODevice is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QHttpMultiPartPrivate',)

  #  A C++ QHttpMultiPartIODevice Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QHttpMultiPartIODevice'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpMultiPartIODevice, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  multiPart = Field()
  readPointer = Field()
  partOffsets = Field()
  deviceSize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @multiPart.GET
  def _getMultiPart(self) -> Optional[QHttpMultiPartPrivate]:
    """
    Reads Qt's data member 'QHttpMultiPartPrivate *
    QHttpMultiPartIODevice::multiPart'.
    """
    #  reads the data member QHttpMultiPartPrivate *
    #      QHttpMultiPartIODevice::multiPart
    address = self.uglySide.call(
        'ritual_get_22QHttpMultiPartIODevice9multiPart',
    )
    from . import QHttpMultiPartPrivate
    return QHttpMultiPartPrivate._cuteAt(address)

  @readPointer.GET
  def _getReadPointer(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpMultiPartIODevice::readPointer'.
    """
    #  reads the data member qint64 QHttpMultiPartIODevice::readPointer
    return self.uglySide.call(
        'ritual_get_22QHttpMultiPartIODevice11readPointer',
    )

  @partOffsets.GET
  def _getPartOffsets(self) -> QList['qint64']:
    """
    Reads Qt's data member 'QList<qint64>
    QHttpMultiPartIODevice::partOffsets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QHttpMultiPartIODevice. It keeps this object alive while it is held.
    """
    #  reads the data member QList<qint64>
    #      QHttpMultiPartIODevice::partOffsets
    address = self.uglySide.call(
        'ritual_get_22QHttpMultiPartIODevice11partOffsets',
    )
    return QList['qint64']._cuteInside(address, self)

  @deviceSize.GET
  def _getDeviceSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpMultiPartIODevice::deviceSize'.
    """
    #  reads the data member qint64 QHttpMultiPartIODevice::deviceSize
    return self.uglySide.call(
        'ritual_get_22QHttpMultiPartIODevice10deviceSize',
    )

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QHttpMultiPartIODevice::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#atEnd
    """
    #  bool QHttpMultiPartIODevice::atEnd() const
    ritual = 'ritual_ZNK22QHttpMultiPartIODevice5atEndEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QHttpMultiPartIODevice5atEndEv'
    return self.uglySide.call(ritual)

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QHttpMultiPartIODevice::bytesAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#bytesAvailable
    """
    #  qint64 QHttpMultiPartIODevice::bytesAvailable() const
    ritual = 'ritual_ZNK22QHttpMultiPartIODevice14bytesAvailableEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QHttpMultiPartIODevice14bytesAvailableEv'
    return self.uglySide.call(ritual)

  def bytesToWrite(self) -> int:
    """
    Calls Qt's 'qint64 QHttpMultiPartIODevice::bytesToWrite() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#bytesToWrite
    """
    #  qint64 QHttpMultiPartIODevice::bytesToWrite() const
    ritual = 'ritual_ZNK22QHttpMultiPartIODevice12bytesToWriteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QHttpMultiPartIODevice12bytesToWriteEv'
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QHttpMultiPartIODevice::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#size
    """
    #  qint64 QHttpMultiPartIODevice::size() const
    ritual = 'ritual_ZNK22QHttpMultiPartIODevice4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QHttpMultiPartIODevice4sizeEv'
    return self.uglySide.call(ritual)

  def isSequential(self) -> bool:
    """
    Calls Qt's 'bool QHttpMultiPartIODevice::isSequential() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#isSequential
    """
    #  bool QHttpMultiPartIODevice::isSequential() const
    ritual = 'ritual_ZNK22QHttpMultiPartIODevice12isSequentialEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QHttpMultiPartIODevice12isSequentialEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @multiPart.SET
  def _setMultiPart(self, value: QHttpMultiPartPrivate) -> None:
    """
    Writes Qt's data member 'QHttpMultiPartPrivate *
    QHttpMultiPartIODevice::multiPart'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHttpMultiPartPrivate
    if not isinstance(value, (QHttpMultiPartPrivate, NoneType)):
      raise TypeException(
          'multiPart', value, QHttpMultiPartPrivate, NoneType)
    #  writes the data member QHttpMultiPartPrivate *
    #      QHttpMultiPartIODevice::multiPart
    self.uglySide.call(
        'ritual_set_22QHttpMultiPartIODevice9multiPart',
        self._addressOf(value),
    )

  @readPointer.SET
  def _setReadPointer(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpMultiPartIODevice::readPointer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readPointer', value, int)
    #  writes the data member qint64 QHttpMultiPartIODevice::readPointer
    self.uglySide.call(
        'ritual_set_22QHttpMultiPartIODevice11readPointer', value,
    )

  @partOffsets.SET
  def _setPartOffsets(self, value: QList['qint64']) -> None:
    """
    Writes Qt's data member 'QList<qint64>
    QHttpMultiPartIODevice::partOffsets'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['qint64'](value)
    if not isinstance(value, QList['qint64']):
      raise TypeException('partOffsets', value, QList['qint64'])
    #  writes the data member QList<qint64>
    #      QHttpMultiPartIODevice::partOffsets
    self.uglySide.call(
        'ritual_set_22QHttpMultiPartIODevice11partOffsets',
        self._valueOf(value),
    )

  @deviceSize.SET
  def _setDeviceSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpMultiPartIODevice::deviceSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('deviceSize', value, int)
    #  writes the data member qint64 QHttpMultiPartIODevice::deviceSize
    self.uglySide.call(
        'ritual_set_22QHttpMultiPartIODevice10deviceSize', value,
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

  @overload(QHttpMultiPartPrivate)
  @overload(NoneType)
  def __init__(
      self,
      parentMultiPart: Optional[QHttpMultiPartPrivate],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QHttpMultiPartIODevice::QHttpMultiPartIODevice(QHttpMultiPartPrivate
    *parentMultiPart)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#QHttpMultiPartIODevice

    Parameters
    ----------

    parentMultiPart : Optional[QHttpMultiPartPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QHttpMultiPartIODevice::QHttpMultiPartIODevice(QHttpMultiPartPrivate
    #      *parentMultiPart)
    self._noteCreation(QHttpMultiPartIODevice, lambda: Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN22QHttpMultiPartIODeviceC1EP21QHttpMultiPartPrivate',
        self._addressOf(parentMultiPart),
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

  def close(self) -> None:
    """
    Calls Qt's 'void QHttpMultiPartIODevice::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#close
    """
    #  void QHttpMultiPartIODevice::close()
    ritual = 'ritual_ZN22QHttpMultiPartIODevice5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QHttpMultiPartIODevice5closeEv'
    self.uglySide.call(ritual)

  def reset(self) -> bool:
    """
    Calls Qt's 'bool QHttpMultiPartIODevice::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#reset
    """
    #  bool QHttpMultiPartIODevice::reset()
    ritual = 'ritual_ZN22QHttpMultiPartIODevice5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QHttpMultiPartIODevice5resetEv'
    return self.uglySide.call(ritual)

  @overload(object, int)
  def readData(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QHttpMultiPartIODevice::readData(char *data, qint64
    maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#readData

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
    #  qint64 QHttpMultiPartIODevice::readData(char *data, qint64 maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    ritual = 'ritual_ZN22QHttpMultiPartIODevice8readDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QHttpMultiPartIODevice8readDataEPcx'
    return self.uglySide.call(ritual, data[0], maxSize)

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QHttpMultiPartIODevice::writeData(const char *data,
    qint64 maxSize)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttpmultipartiodevice.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QHttpMultiPartIODevice::writeData(const char *data, qint64
    #      maxSize)
    ritual = 'ritual_ZN22QHttpMultiPartIODevice9writeDataEPKcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QHttpMultiPartIODevice9writeDataEPKcx'
    return self.uglySide.call(ritual, data, len(data))
