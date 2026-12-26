"""
QtTaskTree::For binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost, save
#  'iterator', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
#  Edited by hand on 2026-12-26 (the ledger's P353): '__delete_ritual__'.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from .. import QtTaskTree

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class For(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtTaskTree::For: a plain Python object standing in
  front of one C++ QtTaskTree::For.

  What exists
  -----------

  Every function of Qt's QtTaskTree::For that has a ritual and that Python
  can call so far, 3 names in all: 'swap', '__rshift__', 'iterator'. It can
  be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'For &QtTaskTree::For::operator=(const For &other)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'QtTaskTree::For::For(For &&other)': takes a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 leans on
  'QExplicitlySharedDataPointer<QtTaskTree. 'iterator', which Qt's library
  has no name for, has a ritual written by hand.

  What to expect
  --------------

  - The C++ QtTaskTree::For is created at the first use, not by
    'QtTaskTree::For(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtTaskTree::For.
  - Qt's private 'iterator', which its library carries under no name, is
    written by hand: a ritual written by hand calls a copy of Qt's code,
    and 'loop.iterator()' gives a copy of the iterator, which Python owns
    and removes by a ritual written by hand beside it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtTaskTree::For'

  #  Qt's '~For()'. Naming it makes this a value class: Python owns every C++
  #  QtTaskTree::For behind a cute one, and removes it by this ritual. By
  #  hand on 2026-12-26 (the ledger's P353).
  __delete_ritual__ = 'ritual_ZN10QtTaskTree3ForD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QtTaskTree.Do'])
  def __rshift__(self, doItem: QtTaskTree.Do) -> QtTaskTree.Group:
    """
    Calls Qt's 'Group operator>>(const For &forItem, const Do &doItem)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-for.html#operator>>

    Parameters
    ----------

    doItem : QtTaskTree.Do
      Passed on as a value: Qt reads the C++ QtTaskTree::Do, which stays
      Python's own.

    Returns
    -------

    QtTaskTree.Group
      A new cute QtTaskTree::Group around the copy Qt gave back. Python owns
      it.
    """
    #  Group operator>>(const For &forItem, const Do &doItem)
    address = Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTreersERKNS_3ForERKNS_2DoE',
        CuteMixin._valueOf(self), CuteMixin._valueOf(doItem),
    )
    return QtTaskTree.Group._cuteOwning(address)

  @overload.fallback
  def __rshift__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QtTaskTree.Iterator'])
  def __init__(self, loop: QtTaskTree.Iterator) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::For::For(const Iterator
    &loop)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-for.html#For

    Parameters
    ----------

    loop : QtTaskTree.Iterator
      Passed on as a value: Qt reads the C++ QtTaskTree::Iterator, which
      stays Python's own.
    """
    #  QtTaskTree::For::For(const Iterator &loop)
    self._noteCreation(For, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree3ForC1ERKNS_8IteratorE',
        self._valueOf(loop),
    ))

  @overload(int)
  def __init__(self, count: int) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::For::For(qsizetype count)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-for.html#For

    Parameters
    ----------

    count : int
      Passed on as it is.
    """
    #  QtTaskTree::For::For(qsizetype count)
    self._noteCreation(For, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree3ForC1Ex', count,
    ))

  @overload(THIS)
  def __init__(self, other: For) -> None:
    """
    Notes what was given, for Qt's 'QtTaskTree::For::For(const For &other)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-for.html#For

    Parameters
    ----------

    other : For
      Passed on as a value: Qt reads the C++ QtTaskTree::For, which stays
      Python's own.
    """
    #  QtTaskTree::For::For(const For &other)
    self._noteCreation(For, lambda: Rituals.callFrom(
        'QtTaskTree', 'ritual_ZN10QtTaskTree3ForC1ERKS0_',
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

  @overload(THIS)
  def swap(self, other: For) -> None:
    """
    Calls Qt's 'void QtTaskTree::For::swap(For &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qttasktree-for.html#swap

    Parameters
    ----------

    other : For
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QtTaskTree::For::swap(For &other)
    self.uglySide.call(
        'ritual_ZN10QtTaskTree3For4swapERS0_', self._valueOf(other),
    )

  def iterator(self) -> QtTaskTree.Iterator:
    """
    Calls Qt's 'Iterator QtTaskTree::For::iterator() const', which gives the
    iterator the 'For' was made of (one counting to the number for
    'For(count)'). Written by hand: the function is private, and Qt's library
    has no name for it, so the ritual 'ritual_cute_for_iterator', written by
    hand, calls a copy of Qt's code, which stands after the copy of Qt's
    private class 'ForPrivate' in the ritual file, as it holds what it reads.

    Qt's own words: Qt documents no private function.

    Returns
    -------

    QtTaskTree.Iterator
      A new cute QtTaskTree::Iterator around the copy the ritual made.
      Python owns it, and removes it by 'ritual_cute_for_iterator_drop',
      written by hand beside it, as the cute QtTaskTree::Iterator names
      no destructor.
    """
    #  Iterator QtTaskTree::For::iterator() const
    address = self.uglySide.call('ritual_cute_for_iterator')
    made = QtTaskTree.Iterator._cuteAnew(address)
    made.uglySide.setDeleteRitual('ritual_cute_for_iterator_drop')
    return made
