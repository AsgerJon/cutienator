"""
QtMetaContainerPrivate::SequentialConstIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetasequence.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-07 (made at once on 2026-12-12),
#  and '__iter__', written by hand on 2026-12-12, and '__eq__', '__ne__',
#  written by hand on 2026-12-26 (the ledger's P325), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ...cute import CuteMixin, MetaCute
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator
  from .. import QVariant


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
  has a ritual and that Python can call so far, 1 name in all: '__getitem__';
  and '__iter__', written by hand, which reads and steps it. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::SequentialConstIterator::
    SequentialConstIterator(QConstIterator<QMetaSequence> &&it)': takes a
    type Python has no way to hand over yet.
  - Qt's 'value_type
    QtMetaContainerPrivate::SequentialConstIterator::operator*() const' and
    'pointer QtMetaContainerPrivate::SequentialConstIterator::operator->()
    const': the reads of the iterator, which Python has no operator for:
    '__iter__' reads each element by the first, and 'it[0]' reads where
    it stands; the second gives what C++'s '->' reaches the members of
    that QVariant through, which Python reaches on the QVariant itself.
  - Qt's 'QtMetaContainerPrivate::SequentialConstIterator::
    ~SequentialConstIterator()': the destructor: Python removes its C++
    QtMetaContainerPrivate::SequentialConstIterator by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::SequentialConstIterator is created at
    once by 'QtMetaContainerPrivate.SequentialConstIterator(other)', a copy
    of 'other' as it stands at the call; see '__init__'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::SequentialConstIterator back
    gives a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::SequentialConstIterator.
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

  @overload(THIS)
  def __eq__(self, other: SequentialConstIterator) -> bool:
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
        'ritual_cute_meta_sequential_const_iterator_equal', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: SequentialConstIterator) -> bool:
    """As '__eq__', the other way round."""
    return not self == other

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  def __iter__(self) -> Iterator[QVariant]:
    """
    Gives each element of the container, from the one this iterator stands
    at to the last, each as Qt's 'value_type
    QtMetaContainerPrivate::SequentialConstIterator::operator*() const'
    gives it: a QVariant holding a copy. Python's way of what C++ writes as
    'for (; it != sequence.end(); ++it)': 'for value in sequence.begin()'.
    Written by hand: a copy of this iterator, made by Qt's copy
    constructor, walks, so this one stays where it stands; it is read by
    the ritual of Qt's 'operator*()', stepped and compared with the end by
    rituals written by hand on the public 'operator++()' and 'operator=='
    of QConstIterator<QMetaSequence>, the class of Qt it is built on.

    The end is that of the iterable the iterator stands in: the
    QtMetaContainerPrivate.Sequence, or QSequentialIterable, whose
    'begin()', 'end()' or the like gave it, or gave the iterator it is a
    copy of. As in C++, the container must not change while the walk
    goes on.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequentialconstiterator.html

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
    from .. import QSequentialIterable, QtMetaContainerPrivate, QVariant
    for iterable in self.__stands_on__ or ():
      if isinstance(
          iterable, (QtMetaContainerPrivate.Sequence, QSequentialIterable)):
        break
    else:
      infoSpec = """This QtMetaContainerPrivate.SequentialConstIterator
      stands in no iterable Python knows, so the end of its container is
      not known. Walk one that 'begin()' of a
      QtMetaContainerPrivate.Sequence gave, or a copy of it."""
      raise RuntimeError(' '.join(infoSpec.split()))
    end = iterable.constEnd()
    walker = SequentialConstIterator(self)

    def walk() -> Iterator[QVariant]:
      """Reads each element, from where the iterator stands."""
      while not walker.uglySide.call(
          'ritual_cute_meta_sequential_const_iterator_equal',
          self._valueOf(end),
      ):
        #  value_type
        #      QtMetaContainerPrivate::SequentialConstIterator::operator*()
        #      const
        address = walker.uglySide.call(
            'ritual_ZNK22QtMetaContainerPrivate23SequentialConstIterator'
            'deEv',
        )
        yield QVariant._cuteOwning(address)
        #  QConstIterator<QMetaSequence>
        #      &QConstIterator<QMetaSequence>::operator++()
        walker.uglySide.call(
            'ritual_cute_meta_sequential_const_iterator_step',
        )

    return walk()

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
    from .. import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: SequentialConstIterator) -> None:
    """
    Calls Qt's 'QtMetaContainerPrivate::SequentialConstIterator::
    SequentialConstIterator(const
    QtMetaContainerPrivate::SequentialConstIterator &other)' at once, so
    that the copy stands where 'other' stands at the call, as C++'s copy
    does. Made at once by hand on 2026-12-12.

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
    #  Made at once, by hand on 2026-12-12, so that the copy is of 'other'
    #  as it stands now, not where it stands at the first use, as
    #  'QSequentialConstIterator(it)' makes its own.
    self._getUglySide()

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
