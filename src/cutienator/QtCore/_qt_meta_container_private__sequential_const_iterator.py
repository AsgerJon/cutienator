"""
QtMetaContainerPrivate::SequentialConstIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetasequence.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', written by hand on 2026-12-07 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QVariant


class SequentialConstIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaContainerPrivate::SequentialConstIterator: a
  plain Python object standing in front of one C++
  QtMetaContainerPrivate::SequentialConstIterator.

  C++ hands a QtMetaContainerPrivate::SequentialConstIterator around as a
  copy, so every C++ QtMetaContainerPrivate::SequentialConstIterator behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMetaContainerPrivate::SequentialConstIterator that
  has a ritual and that Python can call so far, 1 name in all: '__getitem__'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::SequentialConstIterator::
    SequentialConstIterator(QConstIterator<QMetaSequence> &&it)': takes a
    type Python has no way to hand over yet.
  - Qt's 'value_type
    QtMetaContainerPrivate::SequentialConstIterator::operator*() const': an
    operator Python has no name for.
  - Qt's 'pointer
    QtMetaContainerPrivate::SequentialConstIterator::operator->() const': an
    operator Python has no name for.
  - Qt's 'QtMetaContainerPrivate::SequentialConstIterator::
    ~SequentialConstIterator()': the destructor: Python removes its C++
    QtMetaContainerPrivate::SequentialConstIterator by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::SequentialConstIterator is created at the
    first use, not by 'QtMetaContainerPrivate::SequentialConstIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::SequentialConstIterator back
    gives a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::SequentialConstIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::SequentialConstIterator'

  #  Qt's '~QtMetaContainerPrivate::SequentialConstIterator()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMetaContainerPrivate::SequentialConstIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtMetaContainerPrivate23SequentialConstIteratorD1Ev')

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

  def __copy__(self) -> SequentialConstIterator:
    """
    Gives a new QtMetaContainerPrivate::SequentialConstIterator made by Qt's
    copy constructor: a C++ QtMetaContainerPrivate::SequentialConstIterator
    of its own, which Python owns, holding what this one holds.
    """
    return SequentialConstIterator(self)

  def __deepcopy__(self, memo: dict) -> SequentialConstIterator:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::SequentialConstIterator whole."""
    return SequentialConstIterator(self)

  @overload(int)
  def __getitem__(self, n: int) -> QVariant:
    """
    Calls Qt's 'value_type
    QtMetaContainerPrivate::SequentialConstIterator::operator[](qsizetype n)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequentialconstiterator.html

    Parameters
    ----------

    n : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  value_type
    #      QtMetaContainerPrivate::SequentialConstIterator::operator[](
    #      qsizetype n) const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate23SequentialConstIteratorixEx', n,
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: SequentialConstIterator) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::SequentialConstIterator::
    SequentialConstIterator(const
    QtMetaContainerPrivate::SequentialConstIterator &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequentialconstiterator.html

    Parameters
    ----------

    other : SequentialConstIterator
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::SequentialConstIterator, which stays Python's
      own.
    """
    #  QtMetaContainerPrivate::SequentialConstIterator::
    #      SequentialConstIterator(const
    #      QtMetaContainerPrivate::SequentialConstIterator &other)
    self._noteCreation(SequentialConstIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate23SequentialConstIteratorC1ERKS0_',
        self._valueOf(other),
    ))
    #  Written by hand: Qt's copy reads the iterable that 'other' reads,
    #  as long as it lives, its removal included; see
    #  'CuteMixin._standOn'.
    self._standOn(*(other.__stands_on__ or ()))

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
