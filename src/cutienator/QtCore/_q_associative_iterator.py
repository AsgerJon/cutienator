"""
QAssociativeIterator binding of the Qt C++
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
  from typing import Never

  from . import QVariant


class QAssociativeIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAssociativeIterator: a plain Python object standing
  in front of one C++ QAssociativeIterator.

  What exists
  -----------

  Every function of Qt's QAssociativeIterator that has a ritual and that
  Python can call so far, 1 name in all: 'key'. It can be made from Python,
  in 1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariantRef<QAssociativeIterator> QAssociativeIterator::value()
    const': gives a type Python has no way to take yet.
  - Qt's 'QVariantRef<QAssociativeIterator> QAssociativeIterator::operator*()
    const': an operator Python has no name for.
  - Qt's 'QVariantPointer<QAssociativeIterator>
    QAssociativeIterator::operator->() const': an operator Python has no name
    for.

  What to expect
  --------------

  - Qt's constructor
    'QAssociativeIterator::QAssociativeIterator(QIterator<QMetaAssociation>
    &&it)' is written by hand, on rituals of its own:
    'QAssociativeIterator(it)' takes a QAssociativeIterator or a
    QtMetaContainerPrivate.AssociativeIterator, the classes of Qt built on
    QIterator<QMetaAssociation>, and hands Qt a copy where C++ moves 'it'
    in, so 'it' stays as it was. The C++ QAssociativeIterator is made at
    once, by 'QAssociativeIterator(it)'; anything else is refused with
    'TypeException'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes a C++ QAssociativeIterator a function of another
    class hands it by its address. One 'QAssociativeIterator(it)' makes is
    Python's own, removed by Qt's destructor when the cute object goes.
  - Each name of Qt's QAssociativeIterator that has no cute function yet,
    'value', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAssociativeIterator'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def key(self) -> QVariant:
    """
    Calls Qt's 'QVariant QAssociativeIterator::key() const'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterator.html#key

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QAssociativeIterator::key() const
    address = self.uglySide.call('ritual_ZNK20QAssociativeIterator3keyEv')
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

  def __init__(self, it: object) -> None:
    """
    Makes a QAssociativeIterator standing where another iterator of an
    associative container stands, as Qt's
    'QAssociativeIterator::QAssociativeIterator(QIterator<QMetaAssociation>
    &&it)': 'QAssociativeIterator(it)'. Written by hand, on the rituals
    'ritual_cute_associative_iterator_from_iterator' and
    'ritual_cute_associative_iterator_from_meta_iterator'.

    C++ takes any iterator built on QIterator<QMetaAssociation>, and so
    does Python: a QAssociativeIterator or a
    QtMetaContainerPrivate.AssociativeIterator. Where C++ moves 'it' in
    and leaves it empty, Python hands Qt a copy, made by Qt's copy
    constructor of QIterator<QMetaAssociation>, and 'it' stays as it was.

    The C++ QAssociativeIterator is made here, at once, of 'it' as it
    stands at the call. It is Python's own, removed by Qt's destructor
    when the cute object goes. It stands in the container 'it' stands in,
    which has to outlive it, as in C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qassociativeiterator.html#QAssociativeIterator

    Parameters
    ----------

    it : object
      A QAssociativeIterator or a
      QtMetaContainerPrivate.AssociativeIterator. Qt reads a copy of it,
      and the C++ object stays Python's own.

    Raises
    ------

    TypeException
      'it' is neither: C++ takes no other class for
      QIterator<QMetaAssociation>.
    """
    #  QAssociativeIterator::QAssociativeIterator(QIterator<QMetaAssociation>
    #      &&it)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    from . import QtMetaContainerPrivate
    metaIterator = QtMetaContainerPrivate.AssociativeIterator
    if isinstance(it, QAssociativeIterator):
      ritual = 'ritual_cute_associative_iterator_from_iterator'
    elif isinstance(it, metaIterator):
      ritual = 'ritual_cute_associative_iterator_from_meta_iterator'
    else:
      raise TypeException('it', it, QAssociativeIterator, metaIterator)
    self._noteCreation(QAssociativeIterator, lambda: Rituals.callFrom(
        'QtCore', ritual, self._valueOf(it),
    ))
    #  Made at once, so that the copy is of 'it' as it stands now, and made
    #  Python's own here: the class names no '__delete_ritual__', since a
    #  C++ QAssociativeIterator another class hands out by its address is
    #  not Python's to remove.
    self.uglySide.setDeleteRitual('ritual_ZN20QAssociativeIteratorD1Ev')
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

  @staticmethod
  def value(*__, **_) -> Never:
    """
    Qt's 'QVariantRef<QAssociativeIterator> QAssociativeIterator::value()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QAssociativeIterator.value' has no cute function yet. Qt's "
        "'QVariantRef<QAssociativeIterator> QAssociativeIterator::value() "
        "const': gives a type Python has no way to take yet.")
