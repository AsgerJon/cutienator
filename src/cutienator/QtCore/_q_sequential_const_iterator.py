"""
QSequentialConstIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsequentialiterable.h, Qt 6.12.0. Changes made here are lost,
#  save '__init__', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QSequentialConstIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSequentialConstIterator: a plain Python object
  standing in front of one C++ QSequentialConstIterator.

  What exists
  -----------

  No function of Qt's QSequentialConstIterator yet. It can be made from
  Python, in 1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant QSequentialConstIterator::operator*() const': an operator
    Python has no name for.
  - Qt's 'QVariantConstPointer QSequentialConstIterator::operator->() const':
    an operator Python has no name for.

  What to expect
  --------------

  - Qt's constructor 'QSequentialConstIterator::QSequentialConstIterator(
    QConstIterator<QMetaSequence> &&it)' is written by hand, on rituals of
    its own: 'QSequentialConstIterator(it)' takes a
    QSequentialConstIterator or a
    QtMetaContainerPrivate.SequentialConstIterator, the classes of Qt built
    on QConstIterator<QMetaSequence>, and hands Qt a copy where C++ moves
    'it' in, so 'it' stays as it was. The C++ QSequentialConstIterator is
    made at once, by 'QSequentialConstIterator(it)'; anything else is
    refused with 'TypeException'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes a C++ QSequentialConstIterator a function of
    another class hands it by its address. One
    'QSequentialConstIterator(it)' makes is Python's own, removed by Qt's
    destructor when the cute object goes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSequentialConstIterator'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, it: object) -> None:
    """
    Makes a QSequentialConstIterator standing where another const iterator
    of a sequential container stands, as Qt's
    'QSequentialConstIterator::QSequentialConstIterator(
    QConstIterator<QMetaSequence> &&it)': 'QSequentialConstIterator(it)'.
    Written by hand, on the rituals
    'ritual_cute_sequential_const_iterator_from_iterator' and
    'ritual_cute_sequential_const_iterator_from_meta_iterator'.

    C++ takes any iterator built on QConstIterator<QMetaSequence>, and so
    does Python: a QSequentialConstIterator or a
    QtMetaContainerPrivate.SequentialConstIterator. Where C++ moves 'it'
    in and leaves it empty, Python hands Qt a copy, made by Qt's copy
    constructor of QConstIterator<QMetaSequence>, and 'it' stays as it
    was.

    The C++ QSequentialConstIterator is made here, at once, of 'it' as it
    stands at the call. It is Python's own, removed by Qt's destructor
    when the cute object goes. It stands in the container 'it' stands in,
    which has to outlive it, as in C++.

    Qt's own words: https://doc.qt.io/qt-6/qsequentialconstiterator.html

    Parameters
    ----------

    it : object
      A QSequentialConstIterator or a
      QtMetaContainerPrivate.SequentialConstIterator. Qt reads a copy of
      it, and the C++ object stays Python's own.

    Raises
    ------

    TypeException
      'it' is neither: C++ takes no other class for
      QConstIterator<QMetaSequence>.
    """
    #  QSequentialConstIterator::QSequentialConstIterator(
    #      QConstIterator<QMetaSequence> &&it)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    from . import QtMetaContainerPrivate
    metaIterator = QtMetaContainerPrivate.SequentialConstIterator
    if isinstance(it, QSequentialConstIterator):
      ritual = 'ritual_cute_sequential_const_iterator_from_iterator'
    elif isinstance(it, metaIterator):
      ritual = 'ritual_cute_sequential_const_iterator_from_meta_iterator'
    else:
      raise TypeException(
          'it', it, QSequentialConstIterator, metaIterator)
    self._noteCreation(QSequentialConstIterator, lambda: Rituals.callFrom(
        'QtCore', ritual, self._valueOf(it),
    ))
    #  Made at once, so that the copy is of 'it' as it stands now, and made
    #  Python's own here: the class names no '__delete_ritual__', since a
    #  C++ QSequentialConstIterator another class hands out by its address
    #  is not Python's to remove.
    self.uglySide.setDeleteRitual('ritual_ZN24QSequentialConstIteratorD1Ev')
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
