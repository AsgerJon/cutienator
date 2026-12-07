"""
QtMetaContainerPrivate::AssociativeConstIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaassociation.h, Qt 6.12.0. Changes made here are lost,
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


class AssociativeConstIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaContainerPrivate::AssociativeConstIterator: a
  plain Python object standing in front of one C++
  QtMetaContainerPrivate::AssociativeConstIterator.

  C++ hands a QtMetaContainerPrivate::AssociativeConstIterator around as a
  copy, so every C++ QtMetaContainerPrivate::AssociativeConstIterator behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMetaContainerPrivate::AssociativeConstIterator
  that has a ritual and that Python can call so far, 2 names in all: 'key',
  'value'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::AssociativeConstIterator::
    AssociativeConstIterator(QConstIterator<QMetaAssociation> &&it)': takes a
    type Python has no way to hand over yet.
  - Qt's 'mapped_type
    QtMetaContainerPrivate::AssociativeConstIterator::operator*() const': an
    operator Python has no name for.
  - Qt's 'pointer
    QtMetaContainerPrivate::AssociativeConstIterator::operator->() const': an
    operator Python has no name for.
  - Qt's 'QtMetaContainerPrivate::AssociativeConstIterator::
    ~AssociativeConstIterator()': the destructor: Python removes its C++
    QtMetaContainerPrivate::AssociativeConstIterator by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::AssociativeConstIterator is created at
    the first use, not by
    'QtMetaContainerPrivate::AssociativeConstIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::AssociativeConstIterator back
    gives a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::AssociativeConstIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::AssociativeConstIterator'

  #  Qt's '~QtMetaContainerPrivate::AssociativeConstIterator()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMetaContainerPrivate::AssociativeConstIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtMetaContainerPrivate24AssociativeConstIteratorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def key(self) -> QVariant:
    """
    Calls Qt's 'key_type
    QtMetaContainerPrivate::AssociativeConstIterator::key() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-associativeconstiterator.html

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  key_type QtMetaContainerPrivate::AssociativeConstIterator::key() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate24AssociativeConstIterator3keyEv',
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  def value(self) -> QVariant:
    """
    Calls Qt's 'mapped_type
    QtMetaContainerPrivate::AssociativeConstIterator::value() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-associativeconstiterator.html

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  mapped_type QtMetaContainerPrivate::AssociativeConstIterator::value()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate24AssociativeConstIterator5value'
        'Ev',
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> AssociativeConstIterator:
    """
    Gives a new QtMetaContainerPrivate::AssociativeConstIterator made by Qt's
    copy constructor: a C++ QtMetaContainerPrivate::AssociativeConstIterator
    of its own, which Python owns, holding what this one holds.
    """
    return AssociativeConstIterator(self)

  def __deepcopy__(self, memo: dict) -> AssociativeConstIterator:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::AssociativeConstIterator whole."""
    return AssociativeConstIterator(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: AssociativeConstIterator) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::AssociativeConstIterator::
    AssociativeConstIterator(const
    QtMetaContainerPrivate::AssociativeConstIterator &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-associativeconstiterator.html

    Parameters
    ----------

    other : AssociativeConstIterator
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::AssociativeConstIterator, which stays Python's
      own.
    """
    #  QtMetaContainerPrivate::AssociativeConstIterator::
    #      AssociativeConstIterator(const
    #      QtMetaContainerPrivate::AssociativeConstIterator &other)
    self._noteCreation(AssociativeConstIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate24AssociativeConstIteratorC1ERKS0'
        '_',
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
