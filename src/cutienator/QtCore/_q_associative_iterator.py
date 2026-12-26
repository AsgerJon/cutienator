"""
QAssociativeIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qassociativeiterable.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-06, and 'value', '__iter__',
#  '_walkEnd', written by hand on 2026-12-12, and '__eq__', '__ne__', written
#  by hand on 2026-12-26 (the ledger's P325), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Iterator

  from . import QVariant


class QAssociativeIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAssociativeIterator: a plain Python object standing
  in front of one C++ QAssociativeIterator.

  What exists
  -----------

  Every function of Qt's QAssociativeIterator that has a ritual and that
  Python can call so far, 3 names in all: 'key', 'value', '__iter__'. It can
  be made from Python, in 1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariantRef<QAssociativeIterator> QAssociativeIterator::operator*()
    const': an operator Python has no name for. Python reads through the
    iterator by walking it, '__iter__', which gives what it gives at each
    entry, taken as a QVariant.
  - Qt's 'QVariantPointer<QAssociativeIterator>
    QAssociativeIterator::operator->() const': the same; Python has no '->',
    and '__iter__' gives the QVariant it points to.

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
  - Qt's 'value' gives a QVariantRef, a reference to the mapped value in
    the container, which has no cute class: 'value' is written by hand and
    gives what the reference reads, a QVariant, as C++ takes it; see
    'value'.
  - 'for value in it:' walks from where 'it' stands to the end of the
    iterable it came from, as C++ reads '*it' and steps '++it' until the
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

  def _walkEnd(self) -> QAssociativeIterator:
    """Gives a QAssociativeIterator at the end of the iterable this one
    stands on, for '__iter__': 'mutableEnd' of a QAssociativeIterable, or
    that of a QtMetaContainerPrivate.Association made a
    QAssociativeIterator. Written by hand on 2026-12-12.

    Raises
    ------

    RuntimeError
      This iterator stands on neither, as one a function of another class
      gave: its end is not known."""
    from . import QAssociativeIterable
    from .QtMetaContainerPrivate import Association
    for iterable in self.__stands_on__ or ():
      if isinstance(iterable, QAssociativeIterable):
        return iterable.mutableEnd()
      if isinstance(iterable, Association):
        return QAssociativeIterator(iterable.mutableEnd())
    infoSpec = """This QAssociativeIterator came from no
    QAssociativeIterable or QtMetaContainerPrivate.Association Python
    made, so the end of its walk is not known."""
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
    Calls Qt's 'QVariantRef<QAssociativeIterator>
    QAssociativeIterator::value() const' and takes what it gives as a
    QVariant at once, as C++ does with 'QVariant v = it.value();': the
    mapped value at the iterator, or an invalid QVariant where the
    container maps no value to its keys, as a set: Qt then gives a
    QVariantRef standing at no iterator (qassociativeiterable.cpp), whose
    'operator QVariant()' gives 'QVariant()' (qassociativeiterable.h).
    Only Qt's 'operator*()', which '__iter__' reads, gives the key there.
    Written by hand on 2026-12-12, on the ritual written by hand
    'ritual_cute_associative_iterator_value': Qt's QVariantRef, a
    reference to the value in the container, has no cute class.

    C++ also writes through the reference, 'it.value() = v'; Python
    cannot assign to what a call gives, and writes the same with
    'QAssociativeIterable.setValue(it.key(), v)'.

    Qt's own words: https://doc.qt.io/qt-6/qassociativeiterator.html

    Returns
    -------

    QVariant
      A new cute QVariant, a copy of the value, invalid where the
      container maps none. Python owns it.
    """
    #  QVariantRef<QAssociativeIterator> QAssociativeIterator::value()
    #      const, taken as a QVariant
    address = self.uglySide.call('ritual_cute_associative_iterator_value')
    from . import QVariant
    return QVariant._cuteOwning(address)

  @overload(THIS)
  def __eq__(self, other: QAssociativeIterator) -> bool:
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
        'ritual_cute_associative_iterator_equals', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QAssociativeIterator) -> bool:
    """As '__eq__', the other way round."""
    return not self == other

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  def __iter__(self) -> Iterator[QVariant]:
    """
    Walks the iterable this iterator stands in, from where it stands to
    its end, and gives at each entry what Qt's
    'QVariantRef<QAssociativeIterator> QAssociativeIterator::operator*()
    const' gives there, taken as a QVariant: the mapped value, or the key
    where the container maps none, each a new cute QVariant Python owns.
    Python has neither '*' nor '->' for an iterator, nor C++'s '++': this
    is how it reads through one, as C++ does

      for (; it != end; ++it) use(*it);

    on a copy of this iterator, which stays where it is. The end is that
    of the QAssociativeIterable or QtMetaContainerPrivate.Association this
    iterator came from. As in C++, the container is not to change while
    the walk goes on. Written by hand on 2026-12-12, on rituals written by
    hand for Qt's 'operator*', taken as a QVariant, and for 'operator++'
    and 'operator==', which the class has of the class template it is
    built on.

    Raises
    ------

    RuntimeError
      This iterator came from no iterable Python made, so its end is not
      known. Raised at once, before the walk.
    """
    from . import QVariant
    end = self._walkEnd()
    here = QAssociativeIterator(self)

    def walk() -> Iterator[QVariant]:
      """Reads and steps the copy until it stands at the end."""
      while not here.uglySide.call(
          'ritual_cute_associative_iterator_equals', self._valueOf(end)):
        #  QVariantRef<QAssociativeIterator>
        #      QAssociativeIterator::operator*() const, taken as a QVariant
        yield QVariant._cuteOwning(here.uglySide.call(
            'ritual_cute_associative_iterator_read'))
        #  QIterator<QMetaAssociation> &operator++()
        here.uglySide.call('ritual_cute_associative_iterator_step')

    return walk()
