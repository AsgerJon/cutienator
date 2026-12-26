"""
QtMetaContainerPrivate::SequentialIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetasequence.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-07, and '__iter__', '_walkEnd',
#  written by hand on 2026-12-12, and '__eq__', '__ne__', written by hand on
#  2026-12-26 (the ledger's P325), and kept by hand; see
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

  Every function of Qt's QtMetaContainerPrivate::SequentialIterator that
  Python can call so far, 1 name in all, written by hand: '__iter__'. It can
  be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::SequentialIterator::SequentialIterator(
    QIterator<QMetaSequence> &&it)': takes a type Python has no way to hand
    over yet.
  - Qt's 'reference QtMetaContainerPrivate::SequentialIterator::operator*()
    const': an operator Python has no name for. Python reads through the
    iterator by walking it, '__iter__', which gives what it gives at each
    element, taken as a QVariant.
  - Qt's 'pointer QtMetaContainerPrivate::SequentialIterator::operator->()
    const': the same; Python has no '->', and '__iter__' gives the QVariant
    it points to.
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
  - 'for value in it:' walks from where 'it' stands to the end of the
    QtMetaContainerPrivate.Sequence it came from, as C++ reads '*it' and
    steps '++it' until the end, on a copy, so 'it' stays where it is; see
    '__iter__'. Written by hand.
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

  @overload(THIS)
  def __eq__(self, other: SequentialIterator) -> bool:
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
        'ritual_cute_meta_sequential_iterator_equals', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: SequentialIterator) -> bool:
    """As '__eq__', the other way round."""
    return not self == other

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  def __iter__(self) -> Iterator[QVariant]:
    """
    Walks the Sequence this iterator stands in, from where it stands to
    its end, and gives at each element what Qt's 'reference
    QtMetaContainerPrivate::SequentialIterator::operator*() const' gives
    there, taken as a QVariant, as C++ takes it: the element, each a new
    cute QVariant Python owns. Qt's 'operator->()' reads the same element.
    Python has neither '*' nor '->' for an iterator, nor C++'s '++': this
    is how it reads through one, as C++ does

      for (; it != end; ++it) use(*it);

    on a copy of this iterator, which stays where it is. The end is that
    of the QtMetaContainerPrivate.Sequence this iterator came from. As in
    C++, the container is not to change while the walk goes on; write an
    element with the Sequence's 'setAt', as Python cannot assign to what
    '*it' gives. Written by hand on 2026-12-12, on rituals written by hand
    for Qt's 'operator*', taken as a QVariant, and for 'operator++' and
    'operator==', which the class has of the class template it is built
    on.

    Raises
    ------

    RuntimeError
      This iterator came from no QtMetaContainerPrivate.Sequence Python
      made, so its end is not known. Raised at once, before the walk.
    """
    end = self._walkEnd()
    here = SequentialIterator(self)
    from .. import QVariant

    def walk() -> Iterator[QVariant]:
      """Reads and steps the copy until it stands at the end."""
      while not here.uglySide.call(
          'ritual_cute_meta_sequential_iterator_equals',
          self._valueOf(end)):
        #  reference QtMetaContainerPrivate::SequentialIterator::operator*()
        #      const, taken as a QVariant
        address = here.uglySide.call(
            'ritual_cute_meta_sequential_iterator_value')
        yield QVariant._cuteOwning(address)
        #  QIterator<QMetaSequence> &operator++()
        here.uglySide.call('ritual_cute_meta_sequential_iterator_step')

    return walk()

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

  def _walkEnd(self) -> SequentialIterator:
    """
    Gives a SequentialIterator at the end of the
    QtMetaContainerPrivate.Sequence this one stands on, its 'mutableEnd',
    for '__iter__'. Written by hand on 2026-12-12.

    Raises
    ------

    RuntimeError
      This iterator stands on no Sequence: its end is not known.
    """
    from ..QtMetaContainerPrivate import Sequence
    for iterable in self.__stands_on__ or ():
      if isinstance(iterable, Sequence):
        return iterable.mutableEnd()
    infoSpec = """This QtMetaContainerPrivate.SequentialIterator came from
    no QtMetaContainerPrivate.Sequence Python made, so the end of its walk
    is not known."""
    raise RuntimeError(' '.join(infoSpec.split()))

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
