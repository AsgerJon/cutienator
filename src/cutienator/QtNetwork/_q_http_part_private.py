"""
QHttpPartPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qhttpmultipart_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QHttpPartPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QNetworkHeadersPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QHttpPartPrivate(QSharedData, QNetworkHeadersPrivate):
  """
  The cute side of Qt's QHttpPartPrivate: a plain Python object standing in
  front of one C++ QHttpPartPrivate.

  It is built on the cute 'QSharedData', as Qt's QHttpPartPrivate is built on
  Qt's QSharedData, and has everything that class has. It is built on the
  cute 'QNetworkHeadersPrivate' as well, as Qt's QHttpPartPrivate is built on
  Qt's QNetworkHeadersPrivate too, and has everything that class has.

  C++ hands a QHttpPartPrivate around as a copy, so every C++
  QHttpPartPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QHttpPartPrivate that has a ritual and that Python
  can call so far, 8 names in all: '__eq__', 'setBodyDevice', 'setBody',
  'bytesAvailable', 'readData', 'size', 'reset', 'checkHeaderCreated'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QHttpPartPrivate that Python can read are attributes, 5 in all: 'body',
  'bodyDevice', 'header', 'headerCreated', 'readPointer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHttpPartPrivate::~QHttpPartPrivate()': the destructor: Python
    removes its C++ QHttpPartPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QHttpPartPrivate is created at the first use, not by
    'QHttpPartPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QHttpPartPrivate back gives a copy the ritual made
    for Python, in a new cute QHttpPartPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QHttpPartPrivate'

  #  Qt's QHttpPartPrivate is built on more than one class. The part of a C++
  #  QHttpPartPrivate that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QNetworkHeadersPrivate':
          'ritual_cast_QHttpPartPrivate_QNetworkHeadersPrivate',
  }

  #  Qt's '~QHttpPartPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QHttpPartPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QHttpPartPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QHttpPartPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  body = Field()
  bodyDevice = Field()
  header = Field()
  headerCreated = Field()
  readPointer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @body.GET
  def _getBody(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpPartPrivate::body' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QHttpPartPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QHttpPartPrivate::body
    address = self.uglySide.call('ritual_get_16QHttpPartPrivate4body')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @bodyDevice.GET
  def _getBodyDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QHttpPartPrivate::bodyDevice'.
    """
    #  reads the data member QIODevice * QHttpPartPrivate::bodyDevice
    address = self.uglySide.call('ritual_get_16QHttpPartPrivate10bodyDevice')
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @header.GET
  def _getHeader(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QHttpPartPrivate::header' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QHttpPartPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QHttpPartPrivate::header
    address = self.uglySide.call('ritual_get_16QHttpPartPrivate6header')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @headerCreated.GET
  def _getHeaderCreated(self) -> bool:
    """
    Reads Qt's data member 'bool QHttpPartPrivate::headerCreated'.
    """
    #  reads the data member bool QHttpPartPrivate::headerCreated
    return self.uglySide.call('ritual_get_16QHttpPartPrivate13headerCreated')

  @readPointer.GET
  def _getReadPointer(self) -> int:
    """
    Reads Qt's data member 'qint64 QHttpPartPrivate::readPointer'.
    """
    #  reads the data member qint64 QHttpPartPrivate::readPointer
    return self.uglySide.call('ritual_get_16QHttpPartPrivate11readPointer')

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QHttpPartPrivate::bytesAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttppartprivate.html#bytesAvailable
    """
    #  qint64 QHttpPartPrivate::bytesAvailable() const
    return self.uglySide.call(
        'ritual_ZNK16QHttpPartPrivate14bytesAvailableEv',
    )

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QHttpPartPrivate::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttppartprivate.html#size
    """
    #  qint64 QHttpPartPrivate::size() const
    return self.uglySide.call('ritual_ZNK16QHttpPartPrivate4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @body.SET
  def _setBody(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpPartPrivate::body'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('body', value, QByteArray)
    #  writes the data member QByteArray QHttpPartPrivate::body
    self.uglySide.call(
        'ritual_set_16QHttpPartPrivate4body', self._valueOf(value),
    )

  @bodyDevice.SET
  def _setBodyDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QHttpPartPrivate::bodyDevice'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('bodyDevice', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QHttpPartPrivate::bodyDevice
    self.uglySide.call(
        'ritual_set_16QHttpPartPrivate10bodyDevice', self._addressOf(value),
    )

  @header.SET
  def _setHeader(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QHttpPartPrivate::header'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('header', value, QByteArray)
    #  writes the data member QByteArray QHttpPartPrivate::header
    self.uglySide.call(
        'ritual_set_16QHttpPartPrivate6header', self._valueOf(value),
    )

  @headerCreated.SET
  def _setHeaderCreated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QHttpPartPrivate::headerCreated'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('headerCreated', value, bool)
    #  writes the data member bool QHttpPartPrivate::headerCreated
    self.uglySide.call('ritual_set_16QHttpPartPrivate13headerCreated', value)

  @readPointer.SET
  def _setReadPointer(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QHttpPartPrivate::readPointer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('readPointer', value, int)
    #  writes the data member qint64 QHttpPartPrivate::readPointer
    self.uglySide.call('ritual_set_16QHttpPartPrivate11readPointer', value)

  @overload(QIODevice)
  @overload(NoneType)
  def setBodyDevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QHttpPartPrivate::setBodyDevice(QIODevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttppartprivate.html#setBodyDevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QHttpPartPrivate::setBodyDevice(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN16QHttpPartPrivate13setBodyDeviceEP9QIODevice',
        self._addressOf(device),
    )

  @overload(QByteArray)
  def setBody(self, newBody: QByteArray) -> None:
    """
    Calls Qt's 'void QHttpPartPrivate::setBody(const QByteArray &newBody)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttppartprivate.html#setBody

    Parameters
    ----------

    newBody : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QHttpPartPrivate::setBody(const QByteArray &newBody)
    self.uglySide.call(
        'ritual_ZN16QHttpPartPrivate7setBodyERK10QByteArray',
        self._valueOf(newBody),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QHttpPartPrivate:
    """
    Gives a new QHttpPartPrivate made by Qt's copy constructor: a C++
    QHttpPartPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QHttpPartPrivate(self)

  def __deepcopy__(self, memo: dict) -> QHttpPartPrivate:
    """As '__copy__': C++ copies a QHttpPartPrivate whole."""
    return QHttpPartPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QHttpPartPrivate) -> bool:
    """
    Calls Qt's 'bool QHttpPartPrivate::operator==(const QHttpPartPrivate
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qhttppartprivate.html#operator==

    Parameters
    ----------

    other : QHttpPartPrivate
      Passed on as a value: Qt reads the C++ QHttpPartPrivate, which stays
      Python's own.
    """
    #  bool QHttpPartPrivate::operator==(const QHttpPartPrivate &other) const
    return self.uglySide.call(
        'ritual_ZNK16QHttpPartPrivateeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QHttpPartPrivate::QHttpPartPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttppartprivate.html#QHttpPartPrivate
    """
    #  QHttpPartPrivate::QHttpPartPrivate()
    self._noteCreation(QHttpPartPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN16QHttpPartPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QHttpPartPrivate) -> None:
    """
    Notes what was given, for Qt's 'QHttpPartPrivate::QHttpPartPrivate(const
    QHttpPartPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttppartprivate.html#QHttpPartPrivate

    Parameters
    ----------

    other : QHttpPartPrivate
      Passed on as a value: Qt reads the C++ QHttpPartPrivate, which stays
      Python's own.
    """
    #  QHttpPartPrivate::QHttpPartPrivate(const QHttpPartPrivate &other)
    self._noteCreation(QHttpPartPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN16QHttpPartPrivateC1ERKS_',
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

  @overload(object, int)
  def readData(self, data: object, maxSize: int) -> int:
    """
    Calls Qt's 'qint64 QHttpPartPrivate::readData(char *data, qint64
    maxSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qhttppartprivate.html#readData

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
    #  qint64 QHttpPartPrivate::readData(char *data, qint64 maxSize)
    data = self._memoryOf(data, ctypes.c_char, True)
    return self.uglySide.call(
        'ritual_ZN16QHttpPartPrivate8readDataEPcx', data[0], maxSize,
    )

  def reset(self) -> bool:
    """
    Calls Qt's 'bool QHttpPartPrivate::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qhttppartprivate.html#reset
    """
    #  bool QHttpPartPrivate::reset()
    return self.uglySide.call('ritual_ZN16QHttpPartPrivate5resetEv')

  def checkHeaderCreated(self) -> None:
    """
    Calls Qt's 'void QHttpPartPrivate::checkHeaderCreated() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qhttppartprivate.html#checkHeaderCreated
    """
    #  void QHttpPartPrivate::checkHeaderCreated() const
    self.uglySide.call('ritual_ZNK16QHttpPartPrivate18checkHeaderCreatedEv')
