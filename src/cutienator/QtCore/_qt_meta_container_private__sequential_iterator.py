"""
QtMetaContainerPrivate::SequentialIterator binding of the Qt C++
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


class SequentialIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaContainerPrivate::SequentialIterator: a plain
  Python object standing in front of one C++
  QtMetaContainerPrivate::SequentialIterator.

  C++ hands a QtMetaContainerPrivate::SequentialIterator around as a copy, so
  every C++ QtMetaContainerPrivate::SequentialIterator behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMetaContainerPrivate::SequentialIterator yet. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::SequentialIterator::SequentialIterator(
    QIterator<QMetaSequence> &&it)': takes a type Python has no way to hand
    over yet.
  - Qt's 'reference QtMetaContainerPrivate::SequentialIterator::operator*()
    const': an operator Python has no name for.
  - Qt's 'pointer QtMetaContainerPrivate::SequentialIterator::operator->()
    const': an operator Python has no name for.
  - Qt's 'reference
    QtMetaContainerPrivate::SequentialIterator::operator[](qsizetype n)
    const': gives a type Python has no way to take yet.
  - Qt's 'QtMetaContainerPrivate::SequentialIterator::~SequentialIterator()':
    the destructor: Python removes its C++
    QtMetaContainerPrivate::SequentialIterator by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::SequentialIterator is created at the
    first use, not by 'QtMetaContainerPrivate::SequentialIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::SequentialIterator back gives
    a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::SequentialIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::SequentialIterator'

  #  Qt's '~QtMetaContainerPrivate::SequentialIterator()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMetaContainerPrivate::SequentialIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtMetaContainerPrivate18SequentialIteratorD1Ev')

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

  def __copy__(self) -> SequentialIterator:
    """
    Gives a new QtMetaContainerPrivate::SequentialIterator made by Qt's copy
    constructor: a C++ QtMetaContainerPrivate::SequentialIterator of its own,
    which Python owns, holding what this one holds.
    """
    return SequentialIterator(self)

  def __deepcopy__(self, memo: dict) -> SequentialIterator:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::SequentialIterator whole."""
    return SequentialIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: SequentialIterator) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::SequentialIterator::SequentialIterator(const
    QtMetaContainerPrivate::SequentialIterator &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequentialiterator.html

    Parameters
    ----------

    other : SequentialIterator
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::SequentialIterator, which stays Python's own.
    """
    #  QtMetaContainerPrivate::SequentialIterator::SequentialIterator(const
    #      QtMetaContainerPrivate::SequentialIterator &other)
    self._noteCreation(SequentialIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate18SequentialIteratorC1ERKS0_',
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
