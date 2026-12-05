"""
QtTaskTree::Iterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class Iterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::Iterator: a plain Python object standing
  in front of one C++ QtTaskTree::Iterator.

  What exists
  -----------

  Every function of Qt's QtTaskTree::Iterator that has a ritual and that
  Python can call so far, 3 names in all: 'swap', 'iteration', 'valuePtr'. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtTaskTree::Iterator::Iterator(Iterator &&other)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QtTaskTree::Iterator::Iterator(qsizetype count, const ValueGetter
    &valueGetter)': names 'QtTaskTree::Iterator::ValueGetter', which has no
    cute class yet.
  - Qt's 'QtTaskTree::Iterator::Iterator(const Condition &condition)': names
    'QtTaskTree::Iterator::Condition', which has no cute class yet.
  - Qt's 'QtTaskTree::Iterator::Iterator(LazyList &&lazyList)': takes a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  3 of the 12 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree; 1 Qt's library has no name for
  it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QtTaskTree::Iterator is created at the first use, not by
    'QtTaskTree::Iterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::Iterator.
  """

  #  The classes Qt writes inside QtTaskTree::Iterator, each a class in here
  #  as in C++.

  class LazyList(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QtTaskTree::Iterator::LazyList: a plain Python
    object standing in front of one C++ QtTaskTree::Iterator::LazyList.

    C++ hands a QtTaskTree::Iterator::LazyList around as a copy, so every C++
    QtTaskTree::Iterator::LazyList behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QtTaskTree::Iterator::LazyList yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QtTaskTree::Iterator::LazyList that Python can read are attributes, 2 in
    all: 'm_valueGetter', 'm_listSizer'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QtTaskTree::Iterator::LazyList::~LazyList()': the destructor:
      Python removes its C++ QtTaskTree::Iterator::LazyList by it, and has no
      other use for it.
    - Qt's 'writes the data member qsizetype (*)(const void *)
      QtTaskTree::Iterator::LazyList::m_listSizer': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QtTaskTree::Iterator::LazyList is created at the first use, not
      by 'QtTaskTree::Iterator::LazyList(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QtTaskTree::Iterator::LazyList back gives a copy
      the ritual made for Python, in a new cute
      QtTaskTree::Iterator::LazyList.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QtTaskTree::Iterator::LazyList'

    #  Qt's '~QtTaskTree::Iterator::LazyList()'. Naming it makes this a value
    #  class: Python owns every C++ QtTaskTree::Iterator::LazyList behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QtTaskTree8Iterator8LazyListD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QtTaskTree::Iterator::LazyList, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_valueGetter = Field()
    m_listSizer = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_valueGetter.GET
    def _getM_valueGetter(self) -> Optional[int]:
      """
      Reads Qt's data member 'const void *(*)(const void *, qsizetype)
      QtTaskTree::Iterator::LazyList::m_valueGetter'.
      """
      #  reads the data member const void *(*)(const void *, qsizetype)
      #      QtTaskTree::Iterator::LazyList::m_valueGetter
      return self.uglySide.call(
          'ritual_get_10QtTaskTree8Iterator8LazyList13m_valueGetter',
      )

    @m_listSizer.GET
    def _getM_listSizer(self) -> Optional[int]:
      """
      Reads Qt's data member 'qsizetype (*)(const void *)
      QtTaskTree::Iterator::LazyList::m_listSizer'.
      """
      #  reads the data member qsizetype (*)(const void *)
      #      QtTaskTree::Iterator::LazyList::m_listSizer
      return self.uglySide.call(
          'ritual_get_10QtTaskTree8Iterator8LazyList11m_listSizer',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LazyList:
      """
      Gives a new QtTaskTree::Iterator::LazyList made by Qt's copy
      constructor: a C++ QtTaskTree::Iterator::LazyList of its own, which
      Python owns, holding what this one holds.
      """
      return Iterator.LazyList(self)

    def __deepcopy__(self, memo: dict) -> LazyList:
      """As '__copy__': C++ copies a QtTaskTree::Iterator::LazyList whole."""
      return Iterator.LazyList(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QtTaskTree::Iterator::LazyList::LazyList()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-iterator-lazylist.html#LazyList
      """
      #  QtTaskTree::Iterator::LazyList::LazyList()
      self._noteCreation(Iterator.LazyList, lambda: Rituals.callFrom(
          'QtTaskTree', 'ritual_ZN10QtTaskTree8Iterator8LazyListC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Iterator.LazyList) -> None:
      """
      Notes what was given, for Qt's
      'QtTaskTree::Iterator::LazyList::LazyList(const
      QtTaskTree::Iterator::LazyList &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qttasktree-iterator-lazylist.html#LazyList

      Parameters
      ----------

      other : Iterator.LazyList
        Passed on as a value: Qt reads the C++
        QtTaskTree::Iterator::LazyList, which stays Python's own.
      """
      #  QtTaskTree::Iterator::LazyList::LazyList(const
      #      QtTaskTree::Iterator::LazyList &other)
      self._noteCreation(Iterator.LazyList, lambda: Rituals.callFrom(
          'QtTaskTree', 'ritual_ZN10QtTaskTree8Iterator8LazyListC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::Iterator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def iteration(self) -> int:
    """
    Calls Qt's 'qsizetype QtTaskTree::Iterator::iteration() const'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-iterator.html#iteration
    """
    #  qsizetype QtTaskTree::Iterator::iteration() const
    return self.uglySide.call('ritual_ZNK10QtTaskTree8Iterator9iterationEv')

  def valuePtr(self) -> Optional[int]:
    """
    Calls Qt's 'const void *QtTaskTree::Iterator::valuePtr() const'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-iterator.html#valuePtr

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QtTaskTree::Iterator::valuePtr() const
    return self.uglySide.call('ritual_ZNK10QtTaskTree8Iterator8valuePtrEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: Iterator) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Iterator::Iterator(const
    Iterator &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-iterator.html#Iterator

    Parameters
    ----------

    other : Iterator
      Passed on as a value: Qt reads the C++ QtTaskTree::Iterator, which
      stays Python's own.
    """
    #  QtTaskTree::Iterator::Iterator(const Iterator &other)
    self._noteCreation(Iterator, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree8IteratorC1ERKS0_',
        self._valueOf(other),
    ))

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::Iterator::Iterator()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-iterator.html#Iterator
    """
    #  QtTaskTree::Iterator::Iterator()
    self._noteCreation(Iterator, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree8IteratorC1Ev',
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
  def swap(self, other: Iterator) -> None:
    """
    Calls Qt's 'void QtTaskTree::Iterator::swap(Iterator &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-iterator.html#swap

    Parameters
    ----------

    other : Iterator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::Iterator::swap(Iterator &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree8Iterator4swapERS0_', self._addressOf(other),
    )
