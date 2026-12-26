"""
QtMetaContainerPrivate::AssociativeIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaassociation.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-07, and 'value', '__iter__',
#  '_walkEnd', written by hand on 2026-12-12, and '__eq__', '__ne__', written
#  by hand on 2026-12-26 (the ledger's P325), and kept by hand; see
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


class AssociativeIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaContainerPrivate::AssociativeIterator: a plain
  Python object standing in front of one C++
  QtMetaContainerPrivate::AssociativeIterator.

  C++ hands a QtMetaContainerPrivate::AssociativeIterator around as a copy,
  so every C++ QtMetaContainerPrivate::AssociativeIterator behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMetaContainerPrivate::AssociativeIterator that has
  a ritual and that Python can call so far, 3 names in all: 'key', 'value',
  '__iter__'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::AssociativeIterator::AssociativeIterator(
    QIterator<QMetaAssociation> &&it)': takes a type Python has no way to
    hand over yet.
  - Qt's 'reference QtMetaContainerPrivate::AssociativeIterator::operator*()
    const': an operator Python has no name for. Python reads through the
    iterator by walking it, '__iter__', which gives what it gives at each
    entry, taken as a QVariant.
  - Qt's 'pointer QtMetaContainerPrivate::AssociativeIterator::operator->()
    const': the same; Python has no '->', and '__iter__' gives the QVariant
    it points to.
  - Qt's
    'QtMetaContainerPrivate::AssociativeIterator::~AssociativeIterator()':
    the destructor: Python removes its C++
    QtMetaContainerPrivate::AssociativeIterator by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::AssociativeIterator is created at the
    first use, not by 'QtMetaContainerPrivate::AssociativeIterator(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::AssociativeIterator back
    gives a copy the ritual made for Python, in a new cute
    QtMetaContainerPrivate::AssociativeIterator.
  - Qt's 'value' gives a QVariant::Reference, a reference to the mapped
    value in the container, which has no cute class: 'value' is written by
    hand and gives what the reference reads, a QVariant, as C++ takes it;
    see 'value'.
  - 'for value in it:' walks from where 'it' stands to the end of the
    Association it came from, as C++ reads '*it' and steps '++it' until the
    end, on a copy, so 'it' stays where it is; see '__iter__'. Written by
    hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::AssociativeIterator'

  #  Qt's '~QtMetaContainerPrivate::AssociativeIterator()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMetaContainerPrivate::AssociativeIterator behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN22QtMetaContainerPrivate19AssociativeIteratorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def key(self) -> QVariant:
    """
    Calls Qt's 'key_type QtMetaContainerPrivate::AssociativeIterator::key()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-associativeiterator.html

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  key_type QtMetaContainerPrivate::AssociativeIterator::key() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate19AssociativeIterator3keyEv',
    )
    from .. import QVariant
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

  def __copy__(self) -> AssociativeIterator:
    """
    Gives a new QtMetaContainerPrivate::AssociativeIterator made by Qt's copy
    constructor: a C++ QtMetaContainerPrivate::AssociativeIterator of its
    own, which Python owns, holding what this one holds.
    """
    return AssociativeIterator(self)

  def __deepcopy__(self, memo: dict) -> AssociativeIterator:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::AssociativeIterator whole."""
    return AssociativeIterator(self)

  @overload(THIS)
  def __eq__(self, other: AssociativeIterator) -> bool:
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
        'ritual_cute_meta_associative_iterator_equals', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: AssociativeIterator) -> bool:
    """As '__eq__', the other way round."""
    return not self == other

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  def __iter__(self) -> Iterator[QVariant]:
    """
    Walks the Association this iterator stands in, from where it stands to
    its end, and gives at each entry what Qt's 'reference
    QtMetaContainerPrivate::AssociativeIterator::operator*() const' gives
    there, taken as a QVariant: the mapped value, or an invalid QVariant
    where the container maps none, as 'value' says, each a new cute QVariant
    Python owns. Python has neither '*' nor '->' for an iterator, nor C++'s
    '++': this is how it reads through one, as C++ does

      for (; it != end; ++it) use(*it);

    on a copy of this iterator, which stays where it is. The end is that
    of the QtMetaContainerPrivate.Association this iterator came from. As
    in C++, the container is not to change while the walk goes on.
    Written by hand on 2026-12-12, on rituals written by hand for Qt's
    'operator*' ('value', which Qt writes as it), taken as a QVariant,
    and for 'operator++' and 'operator==', which the class has of the
    class template it is built on.

    Raises
    ------

    RuntimeError
      This iterator came from no Association Python made, so its end is
      not known. Raised at once, before the walk.
    """
    end = self._walkEnd()
    here = AssociativeIterator(self)

    def walk() -> Iterator[QVariant]:
      """Reads and steps the copy until it stands at the end."""
      while not here.uglySide.call(
          'ritual_cute_meta_associative_iterator_equals',
          self._valueOf(end)):
        #  reference QtMetaContainerPrivate::AssociativeIterator::operator*()
        #      const, taken as a QVariant
        yield here.value()
        #  QIterator<QMetaAssociation> &operator++()
        here.uglySide.call('ritual_cute_meta_associative_iterator_step')

    return walk()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: AssociativeIterator) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::AssociativeIterator::AssociativeIterator(const
    QtMetaContainerPrivate::AssociativeIterator &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-associativeiterator.html

    Parameters
    ----------

    other : AssociativeIterator
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::AssociativeIterator, which stays Python's own.
    """
    #  QtMetaContainerPrivate::AssociativeIterator::AssociativeIterator(const
    #      QtMetaContainerPrivate::AssociativeIterator &other)
    self._noteCreation(AssociativeIterator, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate19AssociativeIteratorC1ERKS0_',
        self._valueOf(other),
    ))
    #  Written by hand: Qt's copy reads the iterable that 'other' reads,
    #  as long as it lives, its removal included; see
    #  'CuteMixin._standOn'.
    self._standOn(*(other.__stands_on__ or ()))

  def _walkEnd(self) -> AssociativeIterator:
    """Gives an AssociativeIterator at the end of the Association this
    one stands on, its 'mutableEnd', for '__iter__'. Written by hand on
    2026-12-12.

    Raises
    ------

    RuntimeError
      This iterator stands on no Association: its end is not known."""
    from ..QtMetaContainerPrivate import Association
    for iterable in self.__stands_on__ or ():
      if isinstance(iterable, Association):
        return iterable.mutableEnd()
    infoSpec = """This QtMetaContainerPrivate.AssociativeIterator came
    from no QtMetaContainerPrivate.Association Python made, so the end of
    its walk is not known."""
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

  def value(self) -> QVariant:
    """
    Calls Qt's 'reference QtMetaContainerPrivate::AssociativeIterator::
    value() const', which is Qt's 'operator*()', and takes the
    QVariant::Reference it gives as a QVariant at once, as C++ does with
    'QVariant v = it.value();': the mapped value at the iterator; where
    the container maps none, as a set, an invalid QVariant: Qt's
    QtPrivate::associativeIteratorToVariant in qmetaassociation.h hands the
    invalid mapped type to the read of the key. Written by hand on
    2026-12-12, on the ritual written by hand
    'ritual_cute_meta_associative_iterator_value':
    Qt's QVariant::Reference, a reference to the value in the container,
    has no cute class.

    C++ also writes through the reference, 'it.value() = v'; Python
    cannot assign to what a call gives, and writes the same with
    'QtMetaContainerPrivate.Association.setValue(it.key(), v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-associativeiterator.html

    Returns
    -------

    QVariant
      A new cute QVariant, a copy of the value. Python owns it.
    """
    #  reference QtMetaContainerPrivate::AssociativeIterator::value() const,
    #      taken as a QVariant
    address = self.uglySide.call(
        'ritual_cute_meta_associative_iterator_value')
    from .. import QVariant
    return QVariant._cuteOwning(address)
