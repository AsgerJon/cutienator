"""
HPack::BitIStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/bitstreams_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means HPack::BitIStream to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class BitIStream(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's HPack::BitIStream: a plain Python object standing in
  front of one C++ HPack::BitIStream.

  C++ hands a HPack::BitIStream around as a copy, so every C++
  HPack::BitIStream behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's HPack::BitIStream that has a ritual and that Python
  can call so far, 8 names in all: 'bitLength', 'hasMoreBits',
  'streamOffset', 'skipBits', 'rewindOffset', 'read', 'error', 'setError'. It
  can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's HPack::BitIStream that Python can read are attributes, 4 in all:
  'first', 'last', 'offset', 'streamError'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'HPack::BitIStream::~BitIStream()': the destructor: Python removes
    its C++ HPack::BitIStream by it, and has no other use for it.
  - Qt's 'writes the data member const uchar * HPack::BitIStream::first': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member const uchar * HPack::BitIStream::last': a
    data member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ HPack::BitIStream is created at the first use, not by
    'HPack::BitIStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a HPack::BitIStream back gives a copy the ritual made
    for Python, in a new cute HPack::BitIStream.
  - Each name of Qt's HPack::BitIStream that has no cute function yet,
    'peekBits', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside HPack::BitIStream, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Error(CuteNum, scoped=True):
    """
    The enum 'HPack::BitIStream::Error' of Qt, with the 4 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    NoError = Kee[int](0)
    NotEnoughData = Kee[int](1)
    CompressionError = Kee[int](2)
    InvalidInteger = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'HPack::BitIStream'

  #  Qt's '~HPack::BitIStream()'. Naming it makes this a value class: Python
  #  owns every C++ HPack::BitIStream behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN5HPack10BitIStreamD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's HPack::BitIStream, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  first = Field()
  last = Field()
  offset = Field()
  streamError = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @first.GET
  def _getFirst(self) -> Optional[int]:
    """
    Reads Qt's data member 'const uchar * HPack::BitIStream::first'.
    """
    #  reads the data member const uchar * HPack::BitIStream::first
    return self.uglySide.call('ritual_get_5HPack10BitIStream5first')

  @last.GET
  def _getLast(self) -> Optional[int]:
    """
    Reads Qt's data member 'const uchar * HPack::BitIStream::last'.
    """
    #  reads the data member const uchar * HPack::BitIStream::last
    return self.uglySide.call('ritual_get_5HPack10BitIStream4last')

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint64 HPack::BitIStream::offset'.
    """
    #  reads the data member quint64 HPack::BitIStream::offset
    return self.uglySide.call('ritual_get_5HPack10BitIStream6offset')

  @streamError.GET
  def _getStreamError(self) -> Error:
    """
    Reads Qt's data member 'HPack::BitIStream::Error
    HPack::BitIStream::streamError'.
    """
    #  reads the data member Error HPack::BitIStream::streamError
    return BitIStream.Error(self.uglySide.call(
        'ritual_get_5HPack10BitIStream11streamError',
    ))

  def bitLength(self) -> int:
    """
    Calls Qt's 'quint64 HPack::BitIStream::bitLength() const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#bitLength
    """
    #  quint64 HPack::BitIStream::bitLength() const
    return self.uglySide.call('ritual_ZNK5HPack10BitIStream9bitLengthEv')

  def hasMoreBits(self) -> bool:
    """
    Calls Qt's 'bool HPack::BitIStream::hasMoreBits() const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#hasMoreBits
    """
    #  bool HPack::BitIStream::hasMoreBits() const
    return self.uglySide.call('ritual_ZNK5HPack10BitIStream11hasMoreBitsEv')

  def streamOffset(self) -> int:
    """
    Calls Qt's 'quint64 HPack::BitIStream::streamOffset() const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#streamOffset
    """
    #  quint64 HPack::BitIStream::streamOffset() const
    return self.uglySide.call('ritual_ZNK5HPack10BitIStream12streamOffsetEv')

  def error(self) -> Error:
    """
    Calls Qt's 'Error HPack::BitIStream::error() const'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#error

    Returns
    -------

    Error
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Error(number)' gives.
    """
    #  Error HPack::BitIStream::error() const
    return BitIStream.Error(self.uglySide.call(
        'ritual_ZNK5HPack10BitIStream5errorEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64 HPack::BitIStream::offset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint64 HPack::BitIStream::offset
    self.uglySide.call('ritual_set_5HPack10BitIStream6offset', value)

  @streamError.SET
  def _setStreamError(self, value: Error) -> None:
    """
    Writes Qt's data member 'HPack::BitIStream::Error
    HPack::BitIStream::streamError'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, BitIStream.Error):
      raise TypeException('streamError', value, BitIStream.Error)
    #  writes the data member Error HPack::BitIStream::streamError
    self.uglySide.call(
        'ritual_set_5HPack10BitIStream11streamError', value.value,
    )

  @overload(Error)
  def setError(self, newState: Error) -> None:
    """
    Calls Qt's 'void HPack::BitIStream::setError(Error newState)'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#setError

    Parameters
    ----------

    newState : Error
      Passed on as its number.
    """
    #  void HPack::BitIStream::setError(Error newState)
    self.uglySide.call(
        'ritual_ZN5HPack10BitIStream8setErrorENS0_5ErrorE', newState.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> BitIStream:
    """
    Gives a new HPack::BitIStream made by Qt's copy constructor: a C++
    HPack::BitIStream of its own, which Python owns, holding what this one
    holds.
    """
    return BitIStream(self)

  def __deepcopy__(self, memo: dict) -> BitIStream:
    """As '__copy__': C++ copies a HPack::BitIStream whole."""
    return BitIStream(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'HPack::BitIStream::BitIStream()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#BitIStream
    """
    #  HPack::BitIStream::BitIStream()
    self._noteCreation(BitIStream, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack10BitIStreamC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: BitIStream) -> None:
    """
    Notes what was given, for Qt's 'HPack::BitIStream::BitIStream(const
    HPack::BitIStream &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#BitIStream

    Parameters
    ----------

    other : BitIStream
      Passed on as a value: Qt reads the C++ HPack::BitIStream, which stays
      Python's own.
    """
    #  HPack::BitIStream::BitIStream(const HPack::BitIStream &other)
    self._noteCreation(BitIStream, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack10BitIStreamC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(object, object)
  def __init__(self, f: object, l: object) -> None:
    """
    Notes what was given, for Qt's 'HPack::BitIStream::BitIStream(const uchar
    *f, const uchar *l)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#BitIStream

    Parameters
    ----------

    f : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    l : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  HPack::BitIStream::BitIStream(const uchar *f, const uchar *l)
    f = self._memoryOf(f, ctypes.c_ubyte, False)
    l = self._memoryOf(l, ctypes.c_ubyte, False)
    self._noteCreation(BitIStream, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5HPack10BitIStreamC1EPKhS2_', f[0], l[0],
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

  @overload(int)
  def skipBits(self, nBits: int) -> bool:
    """
    Calls Qt's 'bool HPack::BitIStream::skipBits(quint64 nBits)'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#skipBits

    Parameters
    ----------

    nBits : int
      Passed on as it is.
    """
    #  bool HPack::BitIStream::skipBits(quint64 nBits)
    return self.uglySide.call(
        'ritual_ZN5HPack10BitIStream8skipBitsEy', nBits,
    )

  @overload(int)
  def rewindOffset(self, nBits: int) -> bool:
    """
    Calls Qt's 'bool HPack::BitIStream::rewindOffset(quint64 nBits)'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#rewindOffset

    Parameters
    ----------

    nBits : int
      Passed on as it is.
    """
    #  bool HPack::BitIStream::rewindOffset(quint64 nBits)
    return self.uglySide.call(
        'ritual_ZN5HPack10BitIStream12rewindOffsetEy', nBits,
    )

  @overload()
  def read(self) -> Tuple[bool, int]:
    """
    Calls Qt's 'bool HPack::BitIStream::read(quint32 *dstPtr)'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#read

    Returns
    -------

    Tuple[bool, int]
      What Qt gave back. Then what Qt left in 'dstPtr'.
    """
    #  bool HPack::BitIStream::read(quint32 *dstPtr)
    dstPtr = ctypes.c_uint()
    given = self.uglySide.call(
        'ritual_ZN5HPack10BitIStream4readEPj', ctypes.addressof(dstPtr),
    )
    return given, dstPtr.value

  @overload(QByteArray)
  @overload(NoneType)
  def read(self, dstPtr: Optional[QByteArray]) -> bool:
    """
    Calls Qt's 'bool HPack::BitIStream::read(QByteArray *dstPtr)'.

    Qt's own words: https://doc.qt.io/qt-6/hpack-bitistream.html#read

    Parameters
    ----------

    dstPtr : Optional[QByteArray]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool HPack::BitIStream::read(QByteArray *dstPtr)
    return self.uglySide.call(
        'ritual_ZN5HPack10BitIStream4readEP10QByteArray',
        self._addressOf(dstPtr),
    )

  @staticmethod
  def peekBits(*__, **_) -> Never:
    """
    Qt's 'HPack::BitIStream::peekBits': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'HPack.BitIStream.peekBits' has no cute function yet. Qt's "
        "'HPack::BitIStream::peekBits': a template: a pattern and no single "
        "function.")
