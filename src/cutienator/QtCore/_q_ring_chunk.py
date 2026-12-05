"""
QRingChunk binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qringbuffer_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QRingChunk to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QRingChunk(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRingChunk: a plain Python object standing in front
  of one C++ QRingChunk.

  C++ hands a QRingChunk around as a copy, so every C++ QRingChunk behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRingChunk that has a ritual and that Python can
  call so far, 14 names in all: 'swap', 'allocate', 'isShared', 'detach',
  'head', 'size', 'capacity', 'available', 'data', 'advance', 'grow',
  'assign', 'reset', 'clear'. It can be made from Python, in 4 ways; see
  '__init__'. The data members of Qt's QRingChunk that Python can read are
  attributes, 3 in all: 'chunk', 'headOffset', 'tailOffset'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRingChunk::QRingChunk(QByteArray &&qba)': takes a type Python has
    no way to hand over yet.
  - Qt's 'char *QRingChunk::data()': takes in Python what 'const char
    *QRingChunk::data() const' takes.
  - Qt's 'void QRingChunk::assign(QByteArray &&qba)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QRingChunk::~QRingChunk()': the destructor: Python removes its C++
    QRingChunk by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 23 functions Qt declares: 1 can only be called on a value about to
  be thrown away.

  What to expect
  --------------

  - The C++ QRingChunk is created at the first use, not by 'QRingChunk(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRingChunk back gives a copy the ritual made for
    Python, in a new cute QRingChunk.
  - Each name of Qt's QRingChunk that has no cute function yet,
    'toByteArray', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRingChunk'

  #  Qt's '~QRingChunk()'. Naming it makes this a value class: Python owns
  #  every C++ QRingChunk behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QRingChunkD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRingChunk, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  chunk = Field()
  headOffset = Field()
  tailOffset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @chunk.GET
  def _getChunk(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QRingChunk::chunk' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QRingChunk. It keeps this object alive while it is held.
    """
    #  reads the data member QByteArray QRingChunk::chunk
    address = self.uglySide.call('ritual_get_10QRingChunk5chunk')
    from . import QByteArray
    return QByteArray._cuteInside(address, self)

  @headOffset.GET
  def _getHeadOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QRingChunk::headOffset'.
    """
    #  reads the data member qsizetype QRingChunk::headOffset
    return self.uglySide.call('ritual_get_10QRingChunk10headOffset')

  @tailOffset.GET
  def _getTailOffset(self) -> int:
    """
    Reads Qt's data member 'qsizetype QRingChunk::tailOffset'.
    """
    #  reads the data member qsizetype QRingChunk::tailOffset
    return self.uglySide.call('ritual_get_10QRingChunk10tailOffset')

  def isShared(self) -> bool:
    """
    Calls Qt's 'bool QRingChunk::isShared() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#isShared
    """
    #  bool QRingChunk::isShared() const
    return self.uglySide.call('ritual_ZNK10QRingChunk8isSharedEv')

  def head(self) -> int:
    """
    Calls Qt's 'qsizetype QRingChunk::head() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#head
    """
    #  qsizetype QRingChunk::head() const
    return self.uglySide.call('ritual_ZNK10QRingChunk4headEv')

  def size(self) -> int:
    """
    Calls Qt's 'qsizetype QRingChunk::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#size
    """
    #  qsizetype QRingChunk::size() const
    return self.uglySide.call('ritual_ZNK10QRingChunk4sizeEv')

  def capacity(self) -> int:
    """
    Calls Qt's 'qsizetype QRingChunk::capacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#capacity
    """
    #  qsizetype QRingChunk::capacity() const
    return self.uglySide.call('ritual_ZNK10QRingChunk8capacityEv')

  def available(self) -> int:
    """
    Calls Qt's 'qsizetype QRingChunk::available() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#available
    """
    #  qsizetype QRingChunk::available() const
    return self.uglySide.call('ritual_ZNK10QRingChunk9availableEv')

  def data(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QRingChunk::data() const'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#data

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QRingChunk::data() const
    chars = self.uglySide.call('ritual_ZNK10QRingChunk4dataEv')
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @chunk.SET
  def _setChunk(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QRingChunk::chunk'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('chunk', value, QByteArray)
    #  writes the data member QByteArray QRingChunk::chunk
    self.uglySide.call('ritual_set_10QRingChunk5chunk', self._valueOf(value))

  @headOffset.SET
  def _setHeadOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QRingChunk::headOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('headOffset', value, int)
    #  writes the data member qsizetype QRingChunk::headOffset
    self.uglySide.call('ritual_set_10QRingChunk10headOffset', value)

  @tailOffset.SET
  def _setTailOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QRingChunk::tailOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tailOffset', value, int)
    #  writes the data member qsizetype QRingChunk::tailOffset
    self.uglySide.call('ritual_set_10QRingChunk10tailOffset', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRingChunk:
    """
    Gives a new QRingChunk made by Qt's copy constructor: a C++ QRingChunk of
    its own, which Python owns, holding what this one holds.
    """
    return QRingChunk(self)

  def __deepcopy__(self, memo: dict) -> QRingChunk:
    """As '__copy__': C++ copies a QRingChunk whole."""
    return QRingChunk(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRingChunk::QRingChunk()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#QRingChunk
    """
    #  QRingChunk::QRingChunk()
    self._noteCreation(QRingChunk, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QRingChunkC1Ev',
    ))

  @overload(int)
  def __init__(self, alloc: int) -> None:
    """
    Notes what was given, for Qt's 'QRingChunk::QRingChunk(qsizetype alloc)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#QRingChunk

    Parameters
    ----------

    alloc : int
      Passed on as it is.
    """
    #  QRingChunk::QRingChunk(qsizetype alloc)
    self._noteCreation(QRingChunk, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QRingChunkC1Ex', alloc,
    ))

  @overload(QByteArray)
  def __init__(self, qba: QByteArray) -> None:
    """
    Notes what was given, for Qt's 'QRingChunk::QRingChunk(const QByteArray
    &qba)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#QRingChunk

    Parameters
    ----------

    qba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  QRingChunk::QRingChunk(const QByteArray &qba)
    self._noteCreation(QRingChunk, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QRingChunkC1ERK10QByteArray',
        self._valueOf(qba),
    ))

  @overload(THIS)
  def __init__(self, other: QRingChunk) -> None:
    """
    Notes what was given, for Qt's 'QRingChunk::QRingChunk(const QRingChunk
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#QRingChunk

    Parameters
    ----------

    other : QRingChunk
      Passed on as a value: Qt reads the C++ QRingChunk, which stays Python's
      own.
    """
    #  QRingChunk::QRingChunk(const QRingChunk &other)
    self._noteCreation(QRingChunk, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN10QRingChunkC1ERKS_', self._valueOf(other),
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
  def swap(self, other: QRingChunk) -> None:
    """
    Calls Qt's 'void QRingChunk::swap(QRingChunk &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#swap

    Parameters
    ----------

    other : QRingChunk
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QRingChunk::swap(QRingChunk &other)
    self.uglySide.call(
        'ritual_ZN10QRingChunk4swapERS_', self._addressOf(other),
    )

  @overload(int)
  def allocate(self, alloc: int) -> None:
    """
    Calls Qt's 'void QRingChunk::allocate(qsizetype alloc)'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#allocate

    Parameters
    ----------

    alloc : int
      Passed on as it is.
    """
    #  void QRingChunk::allocate(qsizetype alloc)
    self.uglySide.call('ritual_ZN10QRingChunk8allocateEx', alloc)

  def detach(self) -> None:
    """
    Calls Qt's 'void QRingChunk::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#detach
    """
    #  void QRingChunk::detach()
    self.uglySide.call('ritual_ZN10QRingChunk6detachEv')

  @overload(int)
  def advance(self, offset: int) -> None:
    """
    Calls Qt's 'void QRingChunk::advance(qsizetype offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#advance

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QRingChunk::advance(qsizetype offset)
    self.uglySide.call('ritual_ZN10QRingChunk7advanceEx', offset)

  @overload(int)
  def grow(self, offset: int) -> None:
    """
    Calls Qt's 'void QRingChunk::grow(qsizetype offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#grow

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QRingChunk::grow(qsizetype offset)
    self.uglySide.call('ritual_ZN10QRingChunk4growEx', offset)

  @overload(QByteArray)
  def assign(self, qba: QByteArray) -> None:
    """
    Calls Qt's 'void QRingChunk::assign(const QByteArray &qba)'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#assign

    Parameters
    ----------

    qba : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRingChunk::assign(const QByteArray &qba)
    self.uglySide.call(
        'ritual_ZN10QRingChunk6assignERK10QByteArray', self._valueOf(qba),
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QRingChunk::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#reset
    """
    #  void QRingChunk::reset()
    self.uglySide.call('ritual_ZN10QRingChunk5resetEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QRingChunk::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qringchunk.html#clear
    """
    #  void QRingChunk::clear()
    self.uglySide.call('ritual_ZN10QRingChunk5clearEv')

  @staticmethod
  def toByteArray(*__, **_) -> Never:
    """
    Qt's 'QByteArray QRingChunk::toByteArray()': can only be called on a
    value about to be thrown away.
    """
    raise NotImplementedError(
        "'QRingChunk.toByteArray' has no cute function yet. Qt's "
        "'QByteArray QRingChunk::toByteArray()': can only be called on a "
        "value about to be thrown away.")


#  Qt's 'QList<QRingChunk>': the list of QRingChunk, which
#  'QList[QRingChunk]' gives. It is made here, so that there is one as soon
#  as there can be a QRingChunk.
QList.createSpecialization(
    QRingChunk, 'value',
    make='ritual_list_make_QRingChunk',
    add='ritual_list_add_QRingChunk',
    size='ritual_list_size_QRingChunk',
    at='ritual_list_at_QRingChunk',
    drop='ritual_list_drop_QRingChunk',
)
