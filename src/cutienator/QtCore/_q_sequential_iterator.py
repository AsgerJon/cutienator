"""
QSequentialIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsequentialiterable.h, Qt 6.12.0. Changes made here are lost, save
#  '__init__', written by hand on 2026-12-06, and '__iter__', '_walkEnd',
#  written by hand on 2026-12-12, and '__eq__', '__ne__', written by hand on
#  2026-12-26 (the ledger's P325), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QSequentialIterable, QVariant
  from .QtMetaContainerPrivate import SequentialIterator
  from typing import Iterator, Never, Union


class QSequentialIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSequentialIterator: a plain Python object standing
  in front of one C++ QSequentialIterator.

  What exists
  -----------

  Every function of Qt's QSequentialIterator that Python can call so far, 1
  name in all, written by hand: '__iter__'. It can be made from Python, in
  1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariantRef<QSequentialIterator> QSequentialIterator::operator*()
    const': an operator Python has no name for. Python reads through the
    iterator by walking it, '__iter__', which gives what it gives at each
    element, taken as a QVariant.
  - Qt's 'QVariantPointer<QSequentialIterator>
    QSequentialIterator::operator->() const': the same; Python has no '->',
    and '__iter__' gives the QVariant it points to.

  What to expect
  --------------

  - Qt's constructor
    'QSequentialIterator::QSequentialIterator(QIterator<QMetaSequence>
    &&it)' is written by hand, on rituals of its own:
    'QSequentialIterator(it)' takes a QSequentialIterator or a
    QtMetaContainerPrivate.SequentialIterator, the classes of Qt built on
    QIterator<QMetaSequence>, and hands Qt a copy where C++ moves 'it' in,
    so 'it' stays as it was. The C++ QSequentialIterator is made at once,
    by 'QSequentialIterator(it)'; anything else is refused with
    'TypeException'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes a C++ QSequentialIterator a function of another
    class hands it by its address. One 'QSequentialIterator(it)' makes is
    Python's own, removed by Qt's destructor when the cute object goes.
  - 'for value in it:' walks from where 'it' stands to the end of the
    QSequentialIterable or QtMetaContainerPrivate.Sequence it came from, as
    C++ reads '*it' and steps '++it' until the end, on a copy, so 'it'
    stays where it is; see '__iter__'. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSequentialIterator'

  @overload(THIS)
  def __eq__(self, other: QSequentialIterator) -> bool:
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
        'ritual_cute_sequential_iterator_equals_iterator', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QSequentialIterator) -> bool:
    """As '__eq__', the other way round."""
    return not self == other

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  def __iter__(self) -> Iterator[QVariant]:
    """
    Walks the container this iterator stands in, from where it stands to
    its end, and gives at each element what Qt's
    'QVariantRef<QSequentialIterator> QSequentialIterator::operator*()
    const' gives there, taken as a QVariant, as C++ takes it: the element,
    each a new cute QVariant Python owns. Qt's 'operator->()' reads the
    same element. Python has neither '*' nor '->' for an iterator, nor
    C++'s '++': this is how it reads through one, as C++ does

      for (; it != end; ++it) use(*it);

    on a copy of this iterator, which stays where it is. The end is that
    of the QSequentialIterable or QtMetaContainerPrivate.Sequence this
    iterator came from. As in C++, the container is not to change while
    the walk goes on; write an element with the iterable's 'set' or
    'setAt', as Python cannot assign to what '*it' gives. Written by hand
    on 2026-12-12, on rituals written by hand for Qt's 'operator*', taken
    as a QVariant, and for 'operator++' and 'operator==', which the class
    has of the class template it is built on.

    Raises
    ------

    RuntimeError
      This iterator came from no QSequentialIterable and no
      QtMetaContainerPrivate.Sequence Python made, so its end is not
      known. Raised at once, before the walk.
    """
    end = self._walkEnd()
    if isinstance(end, QSequentialIterator):
      equals = 'ritual_cute_sequential_iterator_equals_iterator'
    else:
      equals = 'ritual_cute_sequential_iterator_equals_meta_iterator'
    here = QSequentialIterator(self)
    from . import QVariant

    def walk() -> Iterator[QVariant]:
      """Reads and steps the copy until it stands at the end."""
      while not here.uglySide.call(equals, self._valueOf(end)):
        #  QVariantRef<QSequentialIterator> QSequentialIterator::operator*()
        #      const, taken as a QVariant
        address = here.uglySide.call('ritual_cute_sequential_iterator_value')
        yield QVariant._cuteOwning(address)
        #  QIterator<QMetaSequence> &operator++()
        here.uglySide.call('ritual_cute_sequential_iterator_step')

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
    Makes a QSequentialIterator standing where another iterator of a
    sequential container stands, as Qt's
    'QSequentialIterator::QSequentialIterator(QIterator<QMetaSequence>
    &&it)': 'QSequentialIterator(it)'. Written by hand, on the rituals
    'ritual_cute_sequential_iterator_from_iterator' and
    'ritual_cute_sequential_iterator_from_meta_iterator'.

    C++ takes any iterator built on QIterator<QMetaSequence>, and so does
    Python: a QSequentialIterator or a
    QtMetaContainerPrivate.SequentialIterator. Where C++ moves 'it' in and
    leaves it empty, Python hands Qt a copy, made by Qt's copy constructor
    of QIterator<QMetaSequence>, and 'it' stays as it was.

    The C++ QSequentialIterator is made here, at once, of 'it' as it
    stands at the call. It is Python's own, removed by Qt's destructor
    when the cute object goes. It stands in the container 'it' stands in,
    which has to outlive it, as in C++.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterator.html#QSequentialIterator

    Parameters
    ----------

    it : object
      A QSequentialIterator or a QtMetaContainerPrivate.SequentialIterator.
      Qt reads a copy of it, and the C++ object stays Python's own.

    Raises
    ------

    TypeException
      'it' is neither: C++ takes no other class for
      QIterator<QMetaSequence>.
    """
    #  QSequentialIterator::QSequentialIterator(QIterator<QMetaSequence>
    #      &&it)
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    from worktoy.waitaminute import TypeException
    from ..occult import Rituals
    from . import QtMetaContainerPrivate
    metaIterator = QtMetaContainerPrivate.SequentialIterator
    if isinstance(it, QSequentialIterator):
      ritual = 'ritual_cute_sequential_iterator_from_iterator'
    elif isinstance(it, metaIterator):
      ritual = 'ritual_cute_sequential_iterator_from_meta_iterator'
    else:
      raise TypeException('it', it, QSequentialIterator, metaIterator)
    self._noteCreation(QSequentialIterator, lambda: Rituals.callFrom(
        'QtCore', ritual, self._valueOf(it),
    ))
    #  Made at once, so that the copy is of 'it' as it stands now, and made
    #  Python's own here: the class names no '__delete_ritual__', since a
    #  C++ QSequentialIterator another class hands out by its address is
    #  not Python's to remove.
    self.uglySide.setDeleteRitual('ritual_ZN19QSequentialIteratorD1Ev')
    #  Qt's copy reads the iterable that 'it' reads, as long as it lives,
    #  its removal included; see 'CuteMixin._standOn'.
    self._standOn(*(it.__stands_on__ or ()))

  def _walkEnd(
      self,
  ) -> Union[QSequentialIterator, SequentialIterator]:
    """
    Gives an iterator at the end of the QSequentialIterable or the
    QtMetaContainerPrivate.Sequence this one stands on, its 'mutableEnd',
    for '__iter__'. Written by hand on 2026-12-12.

    Raises
    ------

    RuntimeError
      This iterator stands on neither: its end is not known.
    """
    from . import QSequentialIterable
    from .QtMetaContainerPrivate import Sequence
    for iterable in self.__stands_on__ or ():
      if isinstance(iterable, (QSequentialIterable, Sequence)):
        return iterable.mutableEnd()
    infoSpec = """This QSequentialIterator came from no QSequentialIterable
    and no QtMetaContainerPrivate.Sequence Python made, so the end of its
    walk is not known."""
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
