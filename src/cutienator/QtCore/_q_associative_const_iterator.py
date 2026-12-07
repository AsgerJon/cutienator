"""
QAssociativeConstIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qassociativeiterable.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never

  from . import QVariant


class QAssociativeConstIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAssociativeConstIterator: a plain Python object
  standing in front of one C++ QAssociativeConstIterator.

  What exists
  -----------

  Every function of Qt's QAssociativeConstIterator that has a ritual and that
  Python can call so far, 2 names in all: 'key', 'value'. It can be made
  from Python, in 1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant QAssociativeConstIterator::operator*() const': an operator
    Python has no name for.
  - Qt's 'QVariantConstPointer QAssociativeConstIterator::operator->()
    const': an operator Python has no name for.

  What to expect
  --------------

  - The C++ QAssociativeConstIterator is created by
    'QAssociativeConstIterator(it)' at once, from the position 'it' has
    then.
  - A wrong argument is refused in Python, with worktoy's 'TypeException',
    and never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes a C++ QAssociativeConstIterator it made, when the cute
    object goes, and one a function of another class gave as that class
    says.
  - Qt's constructor taking a 'QConstIterator<QMetaAssociation> &&' is
    written by hand, on the hand rituals
    'ritual_cute_associative_const_iterator_of' and
    'ritual_cute_associative_const_iterator_of_meta': it takes a
    QAssociativeConstIterator or a
    QtMetaContainerPrivate.AssociativeConstIterator, of which Qt is handed
    a copy; see '__init__'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAssociativeConstIterator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def key(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAssociativeConstIterator::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeconstiterator.html#key

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAssociativeConstIterator::key() const
    address = self.uglySide.call(
        'ritual_ZNK25QAssociativeConstIterator3keyEv',
    )
    from . import QVariant
    return QVariant._cuteOwning(address)

  def value(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAssociativeConstIterator::value() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeconstiterator.html#value

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAssociativeConstIterator::value() const
    address = self.uglySide.call(
        'ritual_ZNK25QAssociativeConstIterator5valueEv',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, it: Any) -> None:
    """
    Makes a QAssociativeConstIterator standing where 'it' stands, by Qt's
    'QAssociativeConstIterator::QAssociativeConstIterator(
    QConstIterator<QMetaAssociation> &&it)'. Written by hand, on the hand
    rituals 'ritual_cute_associative_const_iterator_of' and
    'ritual_cute_associative_const_iterator_of_meta', one for each class
    Python has of a 'QConstIterator<QMetaAssociation>'. C++ moves from the
    iterator and leaves it empty; Python keeps 'it' valid, so Qt moves
    from a copy of it, made at once by Qt's copy constructor. The C++
    QAssociativeConstIterator is Python's and is removed, by Qt's
    destructor, when the cute object goes.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeconstiterator.html

    Parameters
    ----------

    it : Any
      A QAssociativeConstIterator, as 'QAssociativeIterable.constBegin'
      gives, or a QtMetaContainerPrivate.AssociativeConstIterator. Both
      read the container of the iterable they came from, which has to
      live as long as they are used, as in C++.

    Raises
    ------

    TypeException
      'it' is neither: Qt takes a 'QConstIterator<QMetaAssociation>' and
      nothing else.
    """
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    from .QtMetaContainerPrivate import AssociativeConstIterator
    if isinstance(it, QAssociativeConstIterator):
      ritual = 'ritual_cute_associative_const_iterator_of'
    elif isinstance(it, AssociativeConstIterator):
      ritual = 'ritual_cute_associative_const_iterator_of_meta'
    else:
      raise TypeException(
          'it', it, QAssociativeConstIterator, AssociativeConstIterator)
    given = self._valueOf(it)
    #  QAssociativeConstIterator::QAssociativeConstIterator(
    #      QConstIterator<QMetaAssociation> &&it)
    self._noteCreation(QAssociativeConstIterator, lambda: Rituals.callFrom(
        'QtCore', ritual, given,
    ))
    #  QAssociativeConstIterator::~QAssociativeConstIterator()
    self.uglySide.setDeleteRitual('ritual_ZN25QAssociativeConstIteratorD1Ev')
    #  Qt's copy reads the iterable that 'it' reads, as long as it lives,
    #  its removal included; see 'CuteMixin._standOn'.
    self._standOn(*(it.__stands_on__ or ()))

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
