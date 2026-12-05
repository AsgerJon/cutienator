"""
QSGAreaAllocator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgareaallocator_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGAreaAllocator to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QPoint, QRect, QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGAreaAllocator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGAreaAllocator: a plain Python object standing in
  front of one C++ QSGAreaAllocator.

  C++ hands a QSGAreaAllocator around as a copy, so every C++
  QSGAreaAllocator behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSGAreaAllocator that has a ritual and that Python
  can call so far, 9 names in all: 'allocate', 'deallocate', 'isEmpty',
  'size', 'serialize', 'deserialize', 'allocateInNode', 'deallocateInNode',
  'mergeNodeWithNeighbors'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QSGAreaAllocator that Python can read
  are attributes, 2 in all: 'm_root', 'm_size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGAreaAllocator::~QSGAreaAllocator()': the destructor: Python
    removes its C++ QSGAreaAllocator by it, and has no other use for it.
  - Qt's 'writes the data member QSGAreaAllocatorNode *
    QSGAreaAllocator::m_root': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QSGAreaAllocator is created at the first use, not by
    'QSGAreaAllocator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGAreaAllocator back gives a copy the ritual made
    for Python, in a new cute QSGAreaAllocator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGAreaAllocator'

  #  What C++ makes a QSGAreaAllocator of, unasked, where a QSGAreaAllocator
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSGAreaAllocator is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSize',)

  #  Qt's '~QSGAreaAllocator()'. Naming it makes this a value class: Python
  #  owns every C++ QSGAreaAllocator behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGAreaAllocatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGAreaAllocator, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_root = Field()
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_root.GET
  def _getM_root(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSGAreaAllocatorNode * QSGAreaAllocator::m_root'.
    """
    #  reads the data member QSGAreaAllocatorNode * QSGAreaAllocator::m_root
    return self.uglySide.call('ritual_get_16QSGAreaAllocator6m_root')

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize QSGAreaAllocator::m_size' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGAreaAllocator. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QSGAreaAllocator::m_size
    address = self.uglySide.call('ritual_get_16QSGAreaAllocator6m_size')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QSGAreaAllocator::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgareaallocator.html#isEmpty
    """
    #  bool QSGAreaAllocator::isEmpty() const
    return self.uglySide.call('ritual_ZNK16QSGAreaAllocator7isEmptyEv')

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QSGAreaAllocator::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsgareaallocator.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QSGAreaAllocator::size() const
    address = self.uglySide.call('ritual_ZNK16QSGAreaAllocator4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QSGAreaAllocator::m_size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize QSGAreaAllocator::m_size
    self.uglySide.call(
        'ritual_set_16QSGAreaAllocator6m_size', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSGAreaAllocator:
    """
    Gives a new QSGAreaAllocator made by Qt's copy constructor: a C++
    QSGAreaAllocator of its own, which Python owns, holding what this one
    holds.
    """
    return QSGAreaAllocator(self)

  def __deepcopy__(self, memo: dict) -> QSGAreaAllocator:
    """As '__copy__': C++ copies a QSGAreaAllocator whole."""
    return QSGAreaAllocator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSize)
  def __init__(self, size: QSize) -> None:
    """
    Notes what was given, for Qt's 'QSGAreaAllocator::QSGAreaAllocator(const
    QSize &size)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgareaallocator.html#QSGAreaAllocator

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  QSGAreaAllocator::QSGAreaAllocator(const QSize &size)
    self._noteCreation(QSGAreaAllocator, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGAreaAllocatorC1ERK5QSize',
        self._valueOf(size),
    ))

  @overload(THIS)
  def __init__(self, other: QSGAreaAllocator) -> None:
    """
    Notes what was given, for Qt's 'QSGAreaAllocator::QSGAreaAllocator(const
    QSGAreaAllocator &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgareaallocator.html#QSGAreaAllocator

    Parameters
    ----------

    other : QSGAreaAllocator
      Passed on as a value: Qt reads the C++ QSGAreaAllocator, which stays
      Python's own.
    """
    #  QSGAreaAllocator::QSGAreaAllocator(const QSGAreaAllocator &other)
    self._noteCreation(QSGAreaAllocator, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGAreaAllocatorC1ERKS_',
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

  @overload(QSize)
  def allocate(self, size: QSize) -> QRect:
    """
    Calls Qt's 'QRect QSGAreaAllocator::allocate(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgareaallocator.html#allocate

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QSGAreaAllocator::allocate(const QSize &size)
    address = self.uglySide.call(
        'ritual_ZN16QSGAreaAllocator8allocateERK5QSize', self._valueOf(size),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRect)
  def deallocate(self, rect: QRect) -> bool:
    """
    Calls Qt's 'bool QSGAreaAllocator::deallocate(const QRect &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgareaallocator.html#deallocate

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  bool QSGAreaAllocator::deallocate(const QRect &rect)
    return self.uglySide.call(
        'ritual_ZN16QSGAreaAllocator10deallocateERK5QRect',
        self._valueOf(rect),
    )

  def serialize(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QSGAreaAllocator::serialize()'.

    Qt's own words: https://doc.qt.io/qt-6/qsgareaallocator.html#serialize

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QSGAreaAllocator::serialize()
    address = self.uglySide.call('ritual_ZN16QSGAreaAllocator9serializeEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(bytes)
  def deserialize(self, data: bytes) -> Optional[str]:
    """
    Calls Qt's 'const char *QSGAreaAllocator::deserialize(const char *data,
    int size)'.

    Qt's own words: https://doc.qt.io/qt-6/qsgareaallocator.html#deserialize

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QSGAreaAllocator::deserialize(const char *data, int size)
    chars = self.uglySide.call(
        'ritual_ZN16QSGAreaAllocator11deserializeEPKci', data, len(data),
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @overload(QSize, QPoint, QRect, int)
  @overload(QSize, QPoint, QRect, NoneType)
  def allocateInNode(
      self,
      size: QSize,
      result: QPoint,
      currentRect: QRect,
      node: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool QSGAreaAllocator::allocateInNode(const QSize &size,
    QPoint &result, const QRect &currentRect, QSGAreaAllocatorNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgareaallocator.html#allocateInNode

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    result : QPoint
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    currentRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    node : Optional[int]
      The address of a 'QSGAreaAllocatorNode', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  bool QSGAreaAllocator::allocateInNode(const QSize &size, QPoint
    #      &result, const QRect &currentRect, QSGAreaAllocatorNode *node)
    return self.uglySide.call(
        'ritual_ZN16QSGAreaAllocator14allocateInNodeERK5QSizeR6QPointRK5QRe'
        'ctP20QSGAreaAllocatorNode',
        self._valueOf(size), self._addressOf(result),
        self._valueOf(currentRect), node,
    )

  @overload(QPoint, int)
  @overload(QPoint, NoneType)
  def deallocateInNode(self, pos: QPoint, node: Optional[int]) -> bool:
    """
    Calls Qt's 'bool QSGAreaAllocator::deallocateInNode(const QPoint &pos,
    QSGAreaAllocatorNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgareaallocator.html#deallocateInNode

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    node : Optional[int]
      The address of a 'QSGAreaAllocatorNode', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  bool QSGAreaAllocator::deallocateInNode(const QPoint &pos,
    #      QSGAreaAllocatorNode *node)
    return self.uglySide.call(
        'ritual_ZN16QSGAreaAllocator16deallocateInNodeERK6QPointP20QSGAreaA'
        'llocatorNode',
        self._valueOf(pos), node,
    )

  @overload(int)
  @overload(NoneType)
  def mergeNodeWithNeighbors(self, node: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QSGAreaAllocator::mergeNodeWithNeighbors(QSGAreaAllocatorNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgareaallocator.html#mergeNodeWithNeighbors

    Parameters
    ----------

    node : Optional[int]
      The address of a 'QSGAreaAllocatorNode', which no cute class stands
      for, as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QSGAreaAllocator::mergeNodeWithNeighbors(QSGAreaAllocatorNode
    #      *node)
    self.uglySide.call(
        'ritual_ZN16QSGAreaAllocator22mergeNodeWithNeighborsEP20QSGAreaAllo'
        'catorNode',
        node,
    )
