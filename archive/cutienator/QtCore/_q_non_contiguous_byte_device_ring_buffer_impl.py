"""
QNonContiguousByteDeviceRingBufferImpl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qnoncontiguousbytedevice_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNonContiguousByteDeviceRingBufferImpl to be private: it declares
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


class QNonContiguousByteDeviceRingBufferImpl(QNonContiguousByteDevice):
  """
  The cute side of Qt's QNonContiguousByteDeviceRingBufferImpl: a plain
  Python object standing in front of one C++
  QNonContiguousByteDeviceRingBufferImpl.

  It is built on the cute 'QNonContiguousByteDevice', as Qt's
  QNonContiguousByteDeviceRingBufferImpl is built on Qt's
  QNonContiguousByteDevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QNonContiguousByteDeviceRingBufferImpl that has a
  ritual and that Python can call so far, 7 names in all: 'metaObject',
  'readPointer', 'advanceReadPointer', 'atEnd', 'reset', 'size', 'pos'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's
  QNonContiguousByteDeviceRingBufferImpl that Python can read are attributes,
  2 in all: 'ringBuffer', 'currentPosition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QNonContiguousByteDeviceRingBufferImpl::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    QNonContiguousByteDeviceRingBufferImpl::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QNonContiguousByteDeviceRingBufferImpl::
    ~QNonContiguousByteDeviceRingBufferImpl()': the destructor: Python never
    removes a C++ QNonContiguousByteDeviceRingBufferImpl.
  - Qt's 'writes the data member std::shared_ptr<QRingBuffer>
    QNonContiguousByteDeviceRingBufferImpl::ringBuffer': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 2 not a gap; 2 leans on
  'QNonContiguousByteDeviceRingBufferImpl.

  What to expect
  --------------

  - The C++ QNonContiguousByteDeviceRingBufferImpl is created at the first
    use, not by 'QNonContiguousByteDeviceRingBufferImpl(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNonContiguousByteDeviceRingBufferImpl.
  - Qt tells when it has removed the C++
    QNonContiguousByteDeviceRingBufferImpl. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
  - Each name of Qt's QNonContiguousByteDeviceRingBufferImpl that has no cute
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
  __qt_class__ = 'QNonContiguousByteDeviceRingBufferImpl'

  #  A C++ QNonContiguousByteDeviceRingBufferImpl Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNonContiguousByteDeviceRingBufferImpl'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNonContiguousByteDeviceRingBufferImpl, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  ringBuffer = Field()
  currentPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ringBuffer.GET
  def _getRingBuffer(self) -> Optional[QRingBuffer]:
    """
    Reads Qt's data member 'std::shared_ptr<QRingBuffer>
    QNonContiguousByteDeviceRingBufferImpl::ringBuffer'.
    """
    #  reads the data member std::shared_ptr<QRingBuffer>
    #      QNonContiguousByteDeviceRingBufferImpl::ringBuffer
    address = self.uglySide.call(
        'ritual_get_38QNonContiguousByteDeviceRingBufferImpl10ringBuffer',
    )
    from . import QRingBuffer
    return QRingBuffer._cuteShared(
        address,
        'QtCore',
        'QNonContiguousByteDeviceRingBufferImpl__ssp_QRingBuffer')

  @currentPosition.GET
  def _getCurrentPosition(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNonContiguousByteDeviceRingBufferImpl::currentPosition'.
    """
    #  reads the data member qint64
    #      QNonContiguousByteDeviceRingBufferImpl::currentPosition
    return self.uglySide.call(
        'ritual_get_38QNonContiguousByteDeviceRingBufferImpl15currentPositi'
        'on',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QNonContiguousByteDeviceRingBufferImpl::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceringbufferimpl.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *QNonContiguousByteDeviceRingBufferImpl::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK38QNonContiguousByteDeviceRingBufferImpl10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QNonContiguousByteDeviceRingBufferImpl::atEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceringbufferimpl.html#atEnd
    """
    #  bool QNonContiguousByteDeviceRingBufferImpl::atEnd() const
    ritual = 'ritual_ZNK38QNonContiguousByteDeviceRingBufferImpl5atEndEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK38QNonContiguousByteDeviceRingBufferImpl5atEndEv')
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QNonContiguousByteDeviceRingBufferImpl::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceringbufferimpl.html#size
    """
    #  qint64 QNonContiguousByteDeviceRingBufferImpl::size() const
    ritual = 'ritual_ZNK38QNonContiguousByteDeviceRingBufferImpl4sizeEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK38QNonContiguousByteDeviceRingBufferImpl4sizeEv')
    return self.uglySide.call(ritual)

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QNonContiguousByteDeviceRingBufferImpl::pos() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceringbufferimpl.html#pos
    """
    #  qint64 QNonContiguousByteDeviceRingBufferImpl::pos() const
    ritual = 'ritual_ZNK38QNonContiguousByteDeviceRingBufferImpl3posEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK38QNonContiguousByteDeviceRingBufferImpl3posEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentPosition.SET
  def _setCurrentPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNonContiguousByteDeviceRingBufferImpl::currentPosition'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentPosition', value, int)
    #  writes the data member qint64
    #      QNonContiguousByteDeviceRingBufferImpl::currentPosition
    self.uglySide.call(
        'ritual_set_38QNonContiguousByteDeviceRingBufferImpl15currentPositi'
        'on',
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
    Qt's 'QNonContiguousByteDeviceRingBufferImpl::
    QNonContiguousByteDeviceRingBufferImpl(std::shared_ptr<QRingBuffer> rb)':
    leans on
    'QNonContiguousByteDeviceRingBufferImpl::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QNonContiguousByteDeviceRingBufferImpl.__init__' has no cute "
        "function yet. Qt's "
        "'QNonContiguousByteDeviceRingBufferImpl::QNonContiguousByteDeviceRi"
        "ngBufferImpl(std::shared_ptr<QRingBuffer> rb)': leans on "
        "'QNonContiguousByteDeviceRingBufferImpl::qt_metacall(QMetaObject::C"
        "all, int, void**)', which Qt's source does not mark for use from "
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
    *QNonContiguousByteDeviceRingBufferImpl::readPointer(qint64
    maximumLength, qint64 &len)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceringbufferimpl.html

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
    #  const char *QNonContiguousByteDeviceRingBufferImpl::readPointer(qint64
    #      maximumLength, qint64 &len)
    len = ctypes.c_longlong(len)
    chars = self.uglySide.call(
        'ritual_ZN38QNonContiguousByteDeviceRingBufferImpl11readPointerExRx',
        maximumLength, ctypes.addressof(len),
    )
    given = None if not chars else ctypes.string_at(chars).decode()
    return given, len.value

  @overload(int)
  def advanceReadPointer(self, amount: int) -> bool:
    """
    Calls Qt's 'bool
    QNonContiguousByteDeviceRingBufferImpl::advanceReadPointer(qint64
    amount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceringbufferimpl.html

    Parameters
    ----------

    amount : int
      Passed on as it is.
    """
    #  bool QNonContiguousByteDeviceRingBufferImpl::advanceReadPointer(qint64
    #      amount)
    ritual = (
        'ritual_ZN38QNonContiguousByteDeviceRingBufferImpl18advanceReadPoin'
        'terEx')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN38QNonContiguousByteDeviceRingBufferImpl18advanceRe'
          'adPointerEx')
    return self.uglySide.call(ritual, amount)

  def reset(self) -> bool:
    """
    Calls Qt's 'bool QNonContiguousByteDeviceRingBufferImpl::reset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnoncontiguousbytedeviceringbufferimpl.html#reset
    """
    #  bool QNonContiguousByteDeviceRingBufferImpl::reset()
    ritual = 'ritual_ZN38QNonContiguousByteDeviceRingBufferImpl5resetEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN38QNonContiguousByteDeviceRingBufferImpl5resetEv')
    return self.uglySide.call(ritual)
