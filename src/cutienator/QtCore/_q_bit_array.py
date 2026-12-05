"""
QBitArray binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qbitarray.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList, QSysInfo

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QBitRef, QDataStream
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']


class QBitArray(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBitArray: a plain Python object standing in front of
  one C++ QBitArray.

  C++ hands a QBitArray around as a copy, so every C++ QBitArray behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBitArray that has a ritual and that Python can call
  so far, 30 names in all: '__and__', '__or__', '__xor__', '__rlshift__',
  '__invert__', 'swap', 'size', 'count', 'isEmpty', 'isNull', 'resize',
  'detach', 'isDetached', 'clear', 'testBit', 'setBit', 'clearBit',
  'toggleBit', 'at', '__getitem__', '__iand__', '__ior__', '__ixor__',
  'fill', 'truncate', 'bits', 'fromBits', 'toUInt32', '__eq__', '__ne__'. It
  can be made from Python, in 3 ways; see '__init__'. The data members of
  Qt's QBitArray that Python can read are attributes, 1 in all: 'd'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBitArray operator&(QBitArray &&a1, const QBitArray &a2)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QBitArray operator&(const QBitArray &a1, QBitArray &&a2)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QBitArray operator&(QBitArray &&a1, QBitArray &&a2)': an operator
    between other classes, written inside this one.
  - Qt's 'QBitArray operator|(QBitArray &&a1, const QBitArray &a2)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QBitArray operator|(const QBitArray &a1, QBitArray &&a2)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QBitArray operator|(QBitArray &&a1, QBitArray &&a2)': an operator
    between other classes, written inside this one.
  - Qt's 'QBitArray operator^(QBitArray &&a1, const QBitArray &a2)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QBitArray operator^(const QBitArray &a1, QBitArray &&a2)': takes a
    type Python has no way to hand over yet.
  - Qt's 'QBitArray operator^(QBitArray &&a1, QBitArray &&a2)': an operator
    between other classes, written inside this one.
  - Qt's 'QDataStream &operator>>(QDataStream &a0, QBitArray &a1)': an
    operator between other classes, written inside this one.
  - Qt's 'QBitArray::QBitArray(QByteArrayData &&dd)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QBitArray &QBitArray::operator=(const QBitArray &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QBitArray::QBitArray(QBitArray &&other)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QBitArray &QBitArray::operator=(QBitArray &&other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'bool QBitArray::operator[](qsizetype i) const': takes in Python
    what 'QBitRef QBitArray::operator[](qsizetype i)' takes.
  - Qt's 'QBitArray &QBitArray::operator&=(QBitArray &&a0)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QBitArray &QBitArray::operator|=(QBitArray &&a0)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QBitArray &QBitArray::operator^=(QBitArray &&a0)': takes a type
    Python has no way to hand over yet.
  - Qt's 'DataPtr &QBitArray::data_ptr()': gives 'QArrayDataPointer<char>',
    which has no cute class yet.
  - Qt's 'const DataPtr &QBitArray::data_ptr() const': gives
    'QArrayDataPointer<char>', which has no cute class yet.
  - Qt's 'QBitArray::~QBitArray()': the destructor: Python removes its C++
    QBitArray by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 59 functions Qt declares: 1 a template; 1 can only be called on a
  value about to be thrown away.

  What to expect
  --------------

  - The C++ QBitArray is created at the first use, not by 'QBitArray(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBitArray back gives a copy the ritual made for
    Python, in a new cute QBitArray.
  - Each name of Qt's QBitArray that has no cute function yet, 'bitLocation',
    'data_ptr', 'inverted_inplace', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(bytes)
  def fromBits(data: bytes) -> QBitArray:
    """
    Calls Qt's 'QBitArray QBitArray::fromBits(const char *data, qsizetype
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#fromBits

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    QBitArray
      A new cute QBitArray around the copy Qt gave back. Python owns it.
    """
    #  QBitArray QBitArray::fromBits(const char *data, qsizetype len)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN9QBitArray8fromBitsEPKcx', data, len(data),
    )
    return QBitArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBitArray'

  #  Qt's '~QBitArray()'. Naming it makes this a value class: Python owns
  #  every C++ QBitArray behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QBitArrayD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QBitArray, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QBitArray::d' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QBitArray. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QBitArray::d
    address = self.uglySide.call('ritual_get_9QBitArray1d')
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QBitArray::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#size
    """
    #  qsizetype QBitArray::size() const
    return self.uglySide.call('ritual_ZNK9QBitArray4sizeEv')

  @overload()
  def count(self) -> int:
    """
    Calls Qt's 'qsizetype QBitArray::count() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#count
    """
    #  qsizetype QBitArray::count() const
    return self.uglySide.call('ritual_ZNK9QBitArray5countEv')

  @overload(bool)
  def count(self, on: bool) -> int:
    """
    Calls Qt's 'qsizetype QBitArray::count(bool on) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#count

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  qsizetype QBitArray::count(bool on) const
    return self.uglySide.call('ritual_ZNK9QBitArray5countEb', on)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QBitArray::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#isEmpty
    """
    #  bool QBitArray::isEmpty() const
    return self.uglySide.call('ritual_ZNK9QBitArray7isEmptyEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QBitArray::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#isNull
    """
    #  bool QBitArray::isNull() const
    return self.uglySide.call('ritual_ZNK9QBitArray6isNullEv')

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QBitArray::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#isDetached
    """
    #  bool QBitArray::isDetached() const
    return self.uglySide.call('ritual_ZNK9QBitArray10isDetachedEv')

  @overload(int)
  def testBit(self, i: int) -> bool:
    """
    Calls Qt's 'bool QBitArray::testBit(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#testBit

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  bool QBitArray::testBit(qsizetype i) const
    return self.uglySide.call('ritual_ZNK9QBitArray7testBitEx', i)

  @overload(int)
  def at(self, i: int) -> bool:
    """
    Calls Qt's 'bool QBitArray::at(qsizetype i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#at

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  bool QBitArray::at(qsizetype i) const
    return self.uglySide.call('ritual_ZNK9QBitArray2atEx', i)

  def bits(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QBitArray::bits() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#bits

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QBitArray::bits() const
    chars = self.uglySide.call('ritual_ZNK9QBitArray4bitsEv')
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(QSysInfo.Endian)
  def toUInt32(self, endianness: QSysInfo.Endian) -> Tuple[int, bool]:
    """
    Calls Qt's 'quint32 QBitArray::toUInt32(QSysInfo::Endian endianness, bool
    *ok) const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#toUInt32

    Parameters
    ----------

    endianness : QSysInfo.Endian
      Passed on as its number.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'ok'.
    """
    #  quint32 QBitArray::toUInt32(QSysInfo::Endian endianness, bool *ok)
    #      const
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK9QBitArray8toUInt32EN8QSysInfo6EndianEPb',
        endianness.value, ctypes.addressof(ok),
    )
    return given, ok.value

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QBitArray::d'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('d', value, QByteArray)
    #  writes the data member QByteArray QBitArray::d
    self.uglySide.call('ritual_set_9QBitArray1d', self._valueOf(value))

  @overload(int)
  def setBit(self, i: int) -> None:
    """
    Calls Qt's 'void QBitArray::setBit(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#setBit

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QBitArray::setBit(qsizetype i)
    self.uglySide.call('ritual_ZN9QBitArray6setBitEx', i)

  @overload(int, bool)
  def setBit(self, i: int, val: bool) -> None:
    """
    Calls Qt's 'void QBitArray::setBit(qsizetype i, bool val)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#setBit

    Parameters
    ----------

    i : int
      Passed on as it is.

    val : bool
      Passed on as it is.
    """
    #  void QBitArray::setBit(qsizetype i, bool val)
    self.uglySide.call('ritual_ZN9QBitArray6setBitExb', i, val)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBitArray:
    """
    Gives a new QBitArray made by Qt's copy constructor: a C++ QBitArray of
    its own, which Python owns, holding what this one holds.
    """
    return QBitArray(self)

  def __deepcopy__(self, memo: dict) -> QBitArray:
    """As '__copy__': C++ copies a QBitArray whole."""
    return QBitArray(self)

  @overload(THIS)
  def __and__(self, a2: QBitArray) -> QBitArray:
    """
    Calls Qt's 'QBitArray operator&(const QBitArray &a1, const QBitArray
    &a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator&

    Parameters
    ----------

    a2 : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.

    Returns
    -------

    QBitArray
      A new cute QBitArray around the copy Qt gave back. Python owns it.
    """
    #  QBitArray operator&(const QBitArray &a1, const QBitArray &a2)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZanRK9QBitArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a2),
    )
    return QBitArray._cuteOwning(address)

  @overload.fallback
  def __and__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __or__(self, a2: QBitArray) -> QBitArray:
    """
    Calls Qt's 'QBitArray operator|(const QBitArray &a1, const QBitArray
    &a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator|

    Parameters
    ----------

    a2 : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.

    Returns
    -------

    QBitArray
      A new cute QBitArray around the copy Qt gave back. Python owns it.
    """
    #  QBitArray operator|(const QBitArray &a1, const QBitArray &a2)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZorRK9QBitArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a2),
    )
    return QBitArray._cuteOwning(address)

  @overload.fallback
  def __or__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __xor__(self, a2: QBitArray) -> QBitArray:
    """
    Calls Qt's 'QBitArray operator^(const QBitArray &a1, const QBitArray
    &a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator^

    Parameters
    ----------

    a2 : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.

    Returns
    -------

    QBitArray
      A new cute QBitArray around the copy Qt gave back. Python owns it.
    """
    #  QBitArray operator^(const QBitArray &a1, const QBitArray &a2)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZeoRK9QBitArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(a2),
    )
    return QBitArray._cuteOwning(address)

  @overload.fallback
  def __xor__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(QDataStream)
  def __rlshift__(self, a0: QDataStream) -> Optional[QDataStream]:
    """
    Calls Qt's 'QDataStream &operator<<(QDataStream &a0, const QBitArray
    &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator<<

    Parameters
    ----------

    a0 : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QDataStream]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDataStream &operator<<(QDataStream &a0, const QBitArray &a1)
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZlsR11QDataStreamRK9QBitArray',
        CuteMixin._addressOf(a0), CuteMixin._valueOf(self),
    )
    from . import QDataStream
    return QDataStream._cuteAt(address)

  @overload.fallback
  def __rlshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __invert__(self) -> QBitArray:
    """
    Calls Qt's 'QBitArray operator~(QBitArray a)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator~

    Returns
    -------

    QBitArray
      A new cute QBitArray around the copy Qt gave back. Python owns it.
    """
    #  QBitArray operator~(QBitArray a)
    address = Rituals.callFrom(
        'QtCore', 'ritual_Zco9QBitArray', CuteMixin._valueOf(self),
    )
    return QBitArray._cuteOwning(address)

  @overload(int)
  def __getitem__(self, i: int) -> QBitRef:
    """
    Calls Qt's 'QBitRef QBitArray::operator[](qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator[]

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    QBitRef
      A new cute QBitRef around the copy Qt gave back. Python owns it.
    """
    #  QBitRef QBitArray::operator[](qsizetype i)
    address = self.uglySide.call('ritual_ZN9QBitArrayixEx', i)
    from . import QBitRef
    return QBitRef._cuteOwning(address)

  @overload(THIS)
  def __iand__(self, other: QBitArray) -> QBitArray:
    """
    Calls Qt's 'QBitArray &QBitArray::operator&=(const QBitArray &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator&=

    Parameters
    ----------

    other : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  QBitArray &QBitArray::operator&=(const QBitArray &a0)
    self.uglySide.call('ritual_ZN9QBitArrayaNERKS_', self._valueOf(other))
    return self

  @overload.fallback
  def __iand__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ior__(self, other: QBitArray) -> QBitArray:
    """
    Calls Qt's 'QBitArray &QBitArray::operator|=(const QBitArray &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator|=

    Parameters
    ----------

    other : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  QBitArray &QBitArray::operator|=(const QBitArray &a0)
    self.uglySide.call('ritual_ZN9QBitArrayoRERKS_', self._valueOf(other))
    return self

  @overload.fallback
  def __ior__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ixor__(self, other: QBitArray) -> QBitArray:
    """
    Calls Qt's 'QBitArray &QBitArray::operator^=(const QBitArray &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator^=

    Parameters
    ----------

    other : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  QBitArray &QBitArray::operator^=(const QBitArray &a0)
    self.uglySide.call('ritual_ZN9QBitArrayeOERKS_', self._valueOf(other))
    return self

  @overload.fallback
  def __ixor__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QBitArray) -> bool:
    """
    Calls Qt's 'bool operator==(const QBitArray &lhs, const QBitArray &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator==

    Parameters
    ----------

    rhs : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  bool operator==(const QBitArray &lhs, const QBitArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK9QBitArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QBitArray) -> bool:
    """
    Calls Qt's 'bool operator!=(const QBitArray &lhs, const QBitArray &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#operator!=

    Parameters
    ----------

    rhs : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  bool operator!=(const QBitArray &lhs, const QBitArray &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK9QBitArrayS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QBitArray::QBitArray()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#QBitArray
    """
    #  QBitArray::QBitArray()
    self._noteCreation(QBitArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QBitArrayC1Ev',
    ))

  @overload(int)
  @overload(int, bool)
  def __init__(self, size: int, val: bool = False) -> None:
    """
    Notes what was given, for Qt's 'QBitArray::QBitArray(qsizetype size, bool
    val)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#QBitArray

    Parameters
    ----------

    size : int
      Passed on as it is.

    val : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QBitArray::QBitArray(qsizetype size, bool val)
    self._noteCreation(QBitArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QBitArrayC1Exb', size, val,
    ))

  @overload(THIS)
  def __init__(self, other: QBitArray) -> None:
    """
    Notes what was given, for Qt's 'QBitArray::QBitArray(const QBitArray
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#QBitArray

    Parameters
    ----------

    other : QBitArray
      Passed on as a value: Qt reads the C++ QBitArray, which stays Python's
      own.
    """
    #  QBitArray::QBitArray(const QBitArray &other)
    self._noteCreation(QBitArray, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN9QBitArrayC1ERKS_', self._valueOf(other),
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

  @overload(THIS)
  def swap(self, other: QBitArray) -> None:
    """
    Calls Qt's 'void QBitArray::swap(QBitArray &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#swap

    Parameters
    ----------

    other : QBitArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QBitArray::swap(QBitArray &other)
    self.uglySide.call(
        'ritual_ZN9QBitArray4swapERS_', self._addressOf(other),
    )

  @overload(int)
  def resize(self, size: int) -> None:
    """
    Calls Qt's 'void QBitArray::resize(qsizetype size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#resize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void QBitArray::resize(qsizetype size)
    self.uglySide.call('ritual_ZN9QBitArray6resizeEx', size)

  def detach(self) -> None:
    """
    Calls Qt's 'void QBitArray::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#detach
    """
    #  void QBitArray::detach()
    self.uglySide.call('ritual_ZN9QBitArray6detachEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QBitArray::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#clear
    """
    #  void QBitArray::clear()
    self.uglySide.call('ritual_ZN9QBitArray5clearEv')

  @overload(int)
  def clearBit(self, i: int) -> None:
    """
    Calls Qt's 'void QBitArray::clearBit(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#clearBit

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  void QBitArray::clearBit(qsizetype i)
    self.uglySide.call('ritual_ZN9QBitArray8clearBitEx', i)

  @overload(int)
  def toggleBit(self, i: int) -> bool:
    """
    Calls Qt's 'bool QBitArray::toggleBit(qsizetype i)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#toggleBit

    Parameters
    ----------

    i : int
      Passed on as it is.
    """
    #  bool QBitArray::toggleBit(qsizetype i)
    return self.uglySide.call('ritual_ZN9QBitArray9toggleBitEx', i)

  @overload(bool)
  @overload(bool, int)
  def fill(self, aval: bool, asize: int = -1) -> bool:
    """
    Calls Qt's 'bool QBitArray::fill(bool aval, qsizetype asize)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#fill

    Parameters
    ----------

    aval : bool
      Passed on as it is.

    asize : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QBitArray::fill(bool aval, qsizetype asize)
    return self.uglySide.call('ritual_ZN9QBitArray4fillEbx', aval, asize)

  @overload(bool, int, int)
  def fill(self, val: bool, first: int, last: int) -> None:
    """
    Calls Qt's 'void QBitArray::fill(bool val, qsizetype first, qsizetype
    last)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#fill

    Parameters
    ----------

    val : bool
      Passed on as it is.

    first : int
      Passed on as it is.

    last : int
      Passed on as it is.
    """
    #  void QBitArray::fill(bool val, qsizetype first, qsizetype last)
    self.uglySide.call('ritual_ZN9QBitArray4fillEbxx', val, first, last)

  @overload(int)
  def truncate(self, pos: int) -> None:
    """
    Calls Qt's 'void QBitArray::truncate(qsizetype pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitarray.html#truncate

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  void QBitArray::truncate(qsizetype pos)
    self.uglySide.call('ritual_ZN9QBitArray8truncateEx', pos)

  @staticmethod
  def bitLocation(*__, **_) -> Never:
    """
    Qt's 'QBitArray::bitLocation': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QBitArray.bitLocation' has no cute function yet. Qt's "
        "'QBitArray::bitLocation': a template: a pattern and no single "
        "function.")

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    - Qt's 'DataPtr &QBitArray::data_ptr()': gives 'QArrayDataPointer<char>',
      which has no cute class yet.
    - Qt's 'const DataPtr &QBitArray::data_ptr() const': gives
      'QArrayDataPointer<char>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QBitArray.data_ptr' has no cute function yet. Qt's 'DataPtr "
        "&QBitArray::data_ptr()': gives 'QArrayDataPointer<char>', which "
        "has no cute class yet. Qt's 'const DataPtr &QBitArray::data_ptr() "
        "const': gives 'QArrayDataPointer<char>', which has no cute class "
        "yet.")

  @staticmethod
  def inverted_inplace(*__, **_) -> Never:
    """
    Qt's 'QBitArray QBitArray::inverted_inplace()': can only be called on a
    value about to be thrown away.
    """
    raise NotImplementedError(
        "'QBitArray.inverted_inplace' has no cute function yet. Qt's "
        "'QBitArray QBitArray::inverted_inplace()': can only be called on a "
        "value about to be thrown away.")


#  Qt's 'QList<QBitArray>': the list of QBitArray, which 'QList[QBitArray]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QBitArray.
QList.createSpecialization(
    QBitArray, 'value',
    make='ritual_list_make_QBitArray',
    add='ritual_list_add_QBitArray',
    size='ritual_list_size_QBitArray',
    at='ritual_list_at_QBitArray',
    drop='ritual_list_drop_QBitArray',
)
