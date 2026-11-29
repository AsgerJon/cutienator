"""
QNonContiguousByteDeviceIoDeviceImpl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qnoncontiguousbytedevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNonContiguousByteDeviceIoDeviceImpl to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from . import QNonContiguousByteDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNonContiguousByteDeviceIoDeviceImpl(QNonContiguousByteDevice):
  """
  The cute side of Qt's QNonContiguousByteDeviceIoDeviceImpl: a plain Python
  object standing in front of one C++ QNonContiguousByteDeviceIoDeviceImpl.

  It is built on the cute 'QNonContiguousByteDevice', as Qt's
  QNonContiguousByteDeviceIoDeviceImpl is built on Qt's
  QNonContiguousByteDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNonContiguousByteDeviceIoDeviceImpl that has a
  ritual and that Python can call so far, 7 names in all: 'metaObject',
  'readPointer', 'advanceReadPointer', 'atEnd', 'reset', 'size', 'pos'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's
  QNonContiguousByteDeviceIoDeviceImpl that Python can read are attributes, 8
  in all: 'device', 'currentReadBuffer', 'currentReadBufferSize',
  'currentReadBufferAmount', 'currentReadBufferPosition',
  'totalAdvancements', 'eof', 'initialPosition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QNonContiguousByteDeviceIoDeviceImpl::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QNonContiguousByteDeviceIoDeviceImpl::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QNonContiguousByteDeviceIoDeviceImpl::
    ~QNonContiguousByteDeviceIoDeviceImpl()': the destructor: Python never
    removes a C++ QNonContiguousByteDeviceIoDeviceImpl.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 2 not a gap; 2 leans on
  'QNonContiguousByteDeviceIoDeviceImpl.

  What to expect
  --------------

  - The C++ QNonContiguousByteDeviceIoDeviceImpl is created at the first use,
    not by 'QNonContiguousByteDeviceIoDeviceImpl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNonContiguousByteDeviceIoDeviceImpl.
  - Qt tells when it has removed the C++
    QNonContiguousByteDeviceIoDeviceImpl. Every call on the cute object, and
    every use of it as an argument, then raises 'RuntimeError', and nothing
    reaches C++.
  - Each name of Qt's QNonContiguousByteDeviceIoDeviceImpl that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNonContiguousByteDeviceIoDeviceImpl'

  #  A C++ QNonContiguousByteDeviceIoDeviceImpl Python makes is of a C++
  #  class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNonContiguousByteDeviceIoDeviceImpl'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNonContiguousByteDeviceIoDeviceImpl, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  device = Field()
  currentReadBuffer = Field()
  currentReadBufferSize = Field()
  currentReadBufferAmount = Field()
  currentReadBufferPosition = Field()
  totalAdvancements = Field()
  eof = Field()
  initialPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.GET
  def _getDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QNonContiguousByteDeviceIoDeviceImpl::device'.
    """
    #  reads the data member QIODevice *
    #      QNonContiguousByteDeviceIoDeviceImpl::device
    address = self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl6device',
    )
    from . import QIODevice
    return QIODevice._cuteAt(address)

  @currentReadBuffer.GET
  def _getCurrentReadBuffer(self) -> Optional[QByteArray]:
    """
    Reads Qt's data member 'QByteArray *
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBuffer'.
    """
    #  reads the data member QByteArray *
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBuffer
    address = self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl17currentReadBuff'
        'er',
    )
    from . import QByteArray
    return QByteArray._cuteAt(address)

  @currentReadBufferSize.GET
  def _getCurrentReadBufferSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferSize'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferSize
    return self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl21currentReadBuff'
        'erSize',
    )

  @currentReadBufferAmount.GET
  def _getCurrentReadBufferAmount(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferAmount'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferAmount
    return self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl23currentReadBuff'
        'erAmount',
    )

  @currentReadBufferPosition.GET
  def _getCurrentReadBufferPosition(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferPosition'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferPosition
    return self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl25currentReadBuff'
        'erPosition',
    )

  @totalAdvancements.GET
  def _getTotalAdvancements(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::totalAdvancements'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::totalAdvancements
    return self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl17totalAdvancemen'
        'ts',
    )

  @eof.GET
  def _getEof(self) -> bool:
    """
    Reads Qt's data member 'bool QNonContiguousByteDeviceIoDeviceImpl::eof'.
    """
    #  reads the data member bool QNonContiguousByteDeviceIoDeviceImpl::eof
    return self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl3eof',
    )

  @initialPosition.GET
  def _getInitialPosition(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::initialPosition'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::initialPosition
    return self.uglySide.call(
        'ritual_get_36QNonContiguousByteDeviceIoDeviceImpl15initialPosition',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QNonContiguousByteDeviceIoDeviceImpl::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceiodeviceimpl.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QNonContiguousByteDeviceIoDeviceImpl::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK36QNonContiguousByteDeviceIoDeviceImpl10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QNonContiguousByteDeviceIoDeviceImpl::atEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceiodeviceimpl.html#atEnd
    """
    #  bool QNonContiguousByteDeviceIoDeviceImpl::atEnd() const
    ritual = 'ritual_ZNK36QNonContiguousByteDeviceIoDeviceImpl5atEndEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK36QNonContiguousByteDeviceIoDeviceImpl5atEndEv'
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QNonContiguousByteDeviceIoDeviceImpl::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceiodeviceimpl.html#size
    """
    #  qint64 QNonContiguousByteDeviceIoDeviceImpl::size() const
    ritual = 'ritual_ZNK36QNonContiguousByteDeviceIoDeviceImpl4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK36QNonContiguousByteDeviceIoDeviceImpl4sizeEv'
    return self.uglySide.call(ritual)

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QNonContiguousByteDeviceIoDeviceImpl::pos() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceiodeviceimpl.html#pos
    """
    #  qint64 QNonContiguousByteDeviceIoDeviceImpl::pos() const
    ritual = 'ritual_ZNK36QNonContiguousByteDeviceIoDeviceImpl3posEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK36QNonContiguousByteDeviceIoDeviceImpl3posEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.SET
  def _setDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QNonContiguousByteDeviceIoDeviceImpl::device'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('device', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QNonContiguousByteDeviceIoDeviceImpl::device
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl6device',
        self._addressOf(value),
    )

  @currentReadBuffer.SET
  def _setCurrentReadBuffer(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray *
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBuffer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, (QByteArray, NoneType)):
      raise TypeException('currentReadBuffer', value, QByteArray, NoneType)
    #  writes the data member QByteArray *
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBuffer
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl17currentReadBuff'
        'er',
        self._addressOf(value),
    )

  @currentReadBufferSize.SET
  def _setCurrentReadBufferSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentReadBufferSize', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferSize
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl21currentReadBuff'
        'erSize',
        value,
    )

  @currentReadBufferAmount.SET
  def _setCurrentReadBufferAmount(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferAmount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentReadBufferAmount', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferAmount
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl23currentReadBuff'
        'erAmount',
        value,
    )

  @currentReadBufferPosition.SET
  def _setCurrentReadBufferPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferPosition'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentReadBufferPosition', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::currentReadBufferPosition
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl25currentReadBuff'
        'erPosition',
        value,
    )

  @totalAdvancements.SET
  def _setTotalAdvancements(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::totalAdvancements'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('totalAdvancements', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::totalAdvancements
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl17totalAdvancemen'
        'ts',
        value,
    )

  @eof.SET
  def _setEof(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QNonContiguousByteDeviceIoDeviceImpl::eof'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('eof', value, bool)
    #  writes the data member bool QNonContiguousByteDeviceIoDeviceImpl::eof
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl3eof', value,
    )

  @initialPosition.SET
  def _setInitialPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceIoDeviceImpl::initialPosition'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('initialPosition', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceIoDeviceImpl::initialPosition
    self.uglySide.call(
        'ritual_set_36QNonContiguousByteDeviceIoDeviceImpl15initialPosition',
        value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QNonContiguousByteDeviceIoDeviceImpl::
    QNonContiguousByteDeviceIoDeviceImpl(QIODevice *d)': leans on
    'QNonContiguousByteDeviceIoDeviceImpl::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNonContiguousByteDeviceIoDeviceImpl.__init__' has no cute "
        "function yet. Qt's "
        "'QNonContiguousByteDeviceIoDeviceImpl::QNonContiguousByteDeviceIoDe"
        "viceImpl(QIODevice *d)': leans on "
        "'QNonContiguousByteDeviceIoDeviceImpl::qt_metacall(QMetaObject::Cal"
        "l, int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  @overload(int, int)
  def readPointer(
      self,
      maximumLength: int,
      len: int,
  ) -> Tuple[Optional[str], int]:
    """
    Calls Qt's 'const char
    *QNonContiguousByteDeviceIoDeviceImpl::readPointer(qint64 maximumLength,
    qint64 &len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceiodeviceimpl.html

    Parameters
    ----------

    maximumLength : int
      Passed on as it is.

    len : int
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[Optional[str], int]
      The text Qt gave back. None when Qt gave back no text. Then what Qt
      left in 'len'.
    """
    #  const char *QNonContiguousByteDeviceIoDeviceImpl::readPointer(qint64
    #      maximumLength, qint64 &len)
    len = ctypes.c_longlong(len)
    chars = self.uglySide.call(
        'ritual_ZN36QNonContiguousByteDeviceIoDeviceImpl11readPointerExRx',
        maximumLength, ctypes.addressof(len),
    )
    given = None if not chars else ctypes.string_at(chars).decode()
    return given, len.value

  @overload(int)
  def advanceReadPointer(self, amount: int) -> bool:
    """
    Calls Qt's 'bool
    QNonContiguousByteDeviceIoDeviceImpl::advanceReadPointer(qint64 amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceiodeviceimpl.html

    Parameters
    ----------

    amount : int
      Passed on as it is.
    """
    #  bool QNonContiguousByteDeviceIoDeviceImpl::advanceReadPointer(qint64
    #      amount)
    ritual = (
        'ritual_ZN36QNonContiguousByteDeviceIoDeviceImpl18advanceReadPointe'
        'rEx')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN36QNonContiguousByteDeviceIoDeviceImpl18advanceRead'
          'PointerEx')
    return self.uglySide.call(ritual, amount)

  def reset(self) -> bool:
    """
    Calls Qt's 'bool QNonContiguousByteDeviceIoDeviceImpl::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceiodeviceimpl.html#reset
    """
    #  bool QNonContiguousByteDeviceIoDeviceImpl::reset()
    ritual = 'ritual_ZN36QNonContiguousByteDeviceIoDeviceImpl5resetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN36QNonContiguousByteDeviceIoDeviceImpl5resetEv'
    return self.uglySide.call(ritual)
