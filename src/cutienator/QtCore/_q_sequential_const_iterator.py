"""
QSequentialConstIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsequentialiterable.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-06, and '__iter__', written by hand
#  on 2026-12-12, and '__eq__', '__ne__', written by hand on 2026-12-26 (the
#  ledger's P325), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QVariant
  from typing import Iterator, Never


class QSequentialConstIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSequentialConstIterator: a plain Python object
  standing in front of one C++ QSequentialConstIterator.

  What exists
  -----------

  No function of Qt's QSequentialConstIterator that Python has a name for;
  '__iter__', written by hand, reads and steps it. It can be made from
  Python, in 1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant QSequentialConstIterator::operator*() const' and
    'QVariantConstPointer QSequentialConstIterator::operator->() const': the
    reads of the iterator, which Python has no operator for: '__iter__'
    reads each element by the first; the second gives what C++'s '->'
    reaches the members of that QVariant through, which Python reaches on
    the QVariant itself.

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
  - 'for value in it' gives each element from the one the iterator stands
    at to the end of its iterable, each a QVariant; see '__iter__'.
    Written by hand.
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

  @overload(THIS)
  def __eq__(self, other: QSequentialConstIterator) -> bool:
    """
    Says whether both stand at the same place, by the 'operator==' the class
    has of the class template it is built on: 'iterable.find(key) ==
    iterable.end()' where there is no such key. Two of different containers
    are not equal, which C++ takes for granted. Written by hand on 2026-12-26
    (the ledger's P325).
    """
    if not any(one is another for one in self.__stands_on__ or ()
               for another in other.__stands_on__ or ()):
      return False
    return self.uglySide.call(
        'ritual_cute_sequential_const_iterator_equal', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QSequentialConstIterator) -> bool:
    """As '__eq__', the other way round."""
    return not self == other

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  def __iter__(self) -> Iterator[QVariant]:
    """
    Gives each element of the container, from the one this iterator stands
    at to the last, each as Qt's 'QVariant
    QSequentialConstIterator::operator*() const' gives it: a QVariant
    holding a copy. Python's way of what C++ writes as 'for (; it !=
    iterable.end(); ++it)': 'for value in iterable.begin()'. Written by
    hand: a copy of this iterator, made as 'QSequentialConstIterator(it)'
    makes one, walks, so this one stays where it stands; it is read by
    the ritual of Qt's 'operator*()', stepped and compared with the end
    by rituals written by hand on the public 'operator++()' and
    'operator==' of QConstIterator<QMetaSequence>, the class of Qt it is
    built on.

    The end is that of the iterable the iterator stands in: the
    QSequentialIterable, or QtMetaContainerPrivate.Sequence, whose
    'begin()', 'end()' or the like gave it, or gave the iterator it is a
    copy of. As in C++, the container must not change while the walk
    goes on.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html

    Returns
    -------

    Iterator[QVariant]
      Each element, a new cute QVariant around the copy Qt gave back.
      Python owns it.

    Raises
    ------

    RuntimeError
      The iterator stands in no iterable Python knows: Python made it of
      none, so the end of its container is not known.
    """
    from . import QSequentialIterable, QtMetaContainerPrivate, QVariant
    for iterable in self.__stands_on__ or ():
      if isinstance(
          iterable, (QSequentialIterable, QtMetaContainerPrivate.Sequence)):
        break
    else:
      infoSpec = """This QSequentialConstIterator stands in no iterable
      Python knows, so the end of its container is not known. Walk one
      that 'begin()' of a QSequentialIterable gave, or a copy of it."""
      raise RuntimeError(' '.join(infoSpec.split()))
    end = iterable.constEnd()
    walker = QSequentialConstIterator(self)

    def walk() -> Iterator[QVariant]:
      """Reads each element, from where the iterator stands."""
      while not walker.uglySide.call(
          'ritual_cute_sequential_const_iterator_equal',
          self._valueOf(end),
      ):
        #  QVariant QSequentialConstIterator::operator*() const
        address = walker.uglySide.call(
            'ritual_ZNK24QSequentialConstIteratordeEv',
        )
        yield QVariant._cuteOwning(address)
        #  QConstIterator<QMetaSequence>
        #      &QConstIterator<QMetaSequence>::operator++()
        walker.uglySide.call(
            'ritual_cute_sequential_const_iterator_step',
        )

    return walk()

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
