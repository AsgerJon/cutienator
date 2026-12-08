"""
Qt3DExtras::AreaAllocator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/areaallocator_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DExtras::AreaAllocator to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from ..QtCore import QRect, QSize
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']


class AreaAllocator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DExtras::AreaAllocator: a plain Python object
  standing in front of one C++ Qt3DExtras::AreaAllocator.

  C++ hands a Qt3DExtras::AreaAllocator around as a copy, so every C++
  Qt3DExtras::AreaAllocator behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::AreaAllocator that has a ritual and that
  Python can call so far, 4 names in all: 'allocate', 'deallocate',
  'isEmpty', 'size'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's Qt3DExtras::AreaAllocator that Python can read are
  attributes, 1 in all: 'm_size'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DExtras::AreaAllocator::~AreaAllocator()': the destructor:
    Python removes its C++ Qt3DExtras::AreaAllocator by it, and has no other
    use for it.

  What has no ritual
  ------------------

  3 of the 10 functions Qt declares: 3 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ Qt3DExtras::AreaAllocator is created at the first use, not by
    'Qt3DExtras::AreaAllocator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DExtras::AreaAllocator back gives a copy the
    ritual made for Python, in a new cute Qt3DExtras::AreaAllocator.
  - Each name of Qt's Qt3DExtras::AreaAllocator that has no cute function
    yet, 'allocateInNode', 'deallocateInNode', 'mergeNodeWithNeighbors',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::AreaAllocator'

  #  What C++ makes a Qt3DExtras::AreaAllocator of, unasked, where a
  #  Qt3DExtras::AreaAllocator is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  Qt3DExtras::AreaAllocator is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSize',)

  #  Qt's '~Qt3DExtras::AreaAllocator()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DExtras::AreaAllocator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DExtras13AreaAllocatorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::AreaAllocator, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_size = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize Qt3DExtras::AreaAllocator::m_size' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DExtras::AreaAllocator. It keeps this object
    alive while it is held.
    """
    #  reads the data member QSize Qt3DExtras::AreaAllocator::m_size
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras13AreaAllocator6m_size',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool Qt3DExtras::AreaAllocator::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-areaallocator.html#isEmpty
    """
    #  bool Qt3DExtras::AreaAllocator::isEmpty() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DExtras13AreaAllocator7isEmptyEv',
    )

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize Qt3DExtras::AreaAllocator::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dextras-areaallocator.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize Qt3DExtras::AreaAllocator::size() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras13AreaAllocator4sizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_size.SET
  def _setM_size(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize Qt3DExtras::AreaAllocator::m_size'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_size', value, QSize)
    #  writes the data member QSize Qt3DExtras::AreaAllocator::m_size
    self.uglySide.call(
        'ritual_set_10Qt3DExtras13AreaAllocator6m_size',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AreaAllocator:
    """
    Gives a new Qt3DExtras::AreaAllocator made by Qt's copy constructor: a
    C++ Qt3DExtras::AreaAllocator of its own, which Python owns, holding what
    this one holds.
    """
    return AreaAllocator(self)

  def __deepcopy__(self, memo: dict) -> AreaAllocator:
    """As '__copy__': C++ copies a Qt3DExtras::AreaAllocator whole."""
    return AreaAllocator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSize)
  def __init__(self, size: QSize) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::AreaAllocator::AreaAllocator(const QSize &size)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-areaallocator.html#AreaAllocator

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  Qt3DExtras::AreaAllocator::AreaAllocator(const QSize &size)
    self._noteCreation(AreaAllocator, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras13AreaAllocatorC1ERK5QSize',
        self._valueOf(size),
    ))

  @overload(THIS)
  def __init__(self, other: AreaAllocator) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::AreaAllocator::AreaAllocator(const Qt3DExtras::AreaAllocator
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-areaallocator.html#AreaAllocator

    Parameters
    ----------

    other : AreaAllocator
      Passed on as a value: Qt reads the C++ Qt3DExtras::AreaAllocator, which
      stays Python's own.
    """
    #  Qt3DExtras::AreaAllocator::AreaAllocator(const
    #      Qt3DExtras::AreaAllocator &other)
    self._noteCreation(AreaAllocator, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras13AreaAllocatorC1ERKS0_',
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
    Calls Qt's 'QRect Qt3DExtras::AreaAllocator::allocate(const QSize
    &size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-areaallocator.html#allocate

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect Qt3DExtras::AreaAllocator::allocate(const QSize &size)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras13AreaAllocator8allocateERK5QSize',
        self._valueOf(size),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QRect)
  def deallocate(self, rect: QRect) -> bool:
    """
    Calls Qt's 'bool Qt3DExtras::AreaAllocator::deallocate(const QRect
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-areaallocator.html#deallocate

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  bool Qt3DExtras::AreaAllocator::deallocate(const QRect &rect)
    return self.uglySide.call(
        'ritual_ZN10Qt3DExtras13AreaAllocator10deallocateERK5QRect',
        self._valueOf(rect),
    )

  @staticmethod
  def allocateInNode(*__, **_) -> Never:
    """
    Qt's 'bool Qt3DExtras::AreaAllocator::allocateInNode(const QSize &size,
    QPoint &result, const QRect &currentRect, AreaAllocatorNode *node)': the
    compiler refuses its ritual as it would be written here: unknown type
    name 'AreaAllocatorNode'; did you mean 'Qt3DExtras::AreaAllocatorNode'?.
    """
    raise NotImplementedError(
        "'Qt3DExtras.AreaAllocator.allocateInNode' has no cute function "
        "yet. Qt's 'bool Qt3DExtras::AreaAllocator::allocateInNode(const "
        "QSize &size, QPoint &result, const QRect &currentRect, "
        "AreaAllocatorNode *node)': the compiler refuses its ritual as it "
        "would be written here: unknown type name 'AreaAllocatorNode'; did "
        "you mean 'Qt3DExtras::AreaAllocatorNode'?.")

  @staticmethod
  def deallocateInNode(*__, **_) -> Never:
    """
    Qt's 'bool Qt3DExtras::AreaAllocator::deallocateInNode(const QPoint &pos,
    AreaAllocatorNode *node)': the compiler refuses its ritual as it would be
    written here: unknown type name 'AreaAllocatorNode'; did you mean
    'Qt3DExtras::AreaAllocatorNode'?.
    """
    raise NotImplementedError(
        "'Qt3DExtras.AreaAllocator.deallocateInNode' has no cute function "
        "yet. Qt's 'bool Qt3DExtras::AreaAllocator::deallocateInNode(const "
        "QPoint &pos, AreaAllocatorNode *node)': the compiler refuses its "
        "ritual as it would be written here: unknown type name "
        "'AreaAllocatorNode'; did you mean 'Qt3DExtras::AreaAllocatorNode'?."
    )

  @staticmethod
  def mergeNodeWithNeighbors(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DExtras::AreaAllocator::mergeNodeWithNeighbors(AreaAllocatorNode
    *node)': the compiler refuses its ritual as it would be written here:
    unknown type name 'AreaAllocatorNode'; did you mean
    'Qt3DExtras::AreaAllocatorNode'?.
    """
    raise NotImplementedError(
        "'Qt3DExtras.AreaAllocator.mergeNodeWithNeighbors' has no cute "
        "function yet. Qt's 'void "
        "Qt3DExtras::AreaAllocator::mergeNodeWithNeighbors(AreaAllocatorNode"
        " *node)': the compiler refuses its ritual as it would be written "
        "here: unknown type name 'AreaAllocatorNode'; did you mean "
        "'Qt3DExtras::AreaAllocatorNode'?.")
