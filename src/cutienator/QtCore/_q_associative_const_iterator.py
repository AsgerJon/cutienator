"""
QAssociativeConstIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qassociativeiterable.h, Qt 6.12.0. Changes made here are lost, save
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
  from typing import Any, Iterator, Never

  from . import QVariant


class QAssociativeConstIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAssociativeConstIterator: a plain Python object
  standing in front of one C++ QAssociativeConstIterator.

  What exists
  -----------

  Every function of Qt's QAssociativeConstIterator that has a ritual and that
  Python can call so far, 3 names in all: 'key', 'value', '__iter__'. It can
  be made from Python, in 1 way, written by hand; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVariant QAssociativeConstIterator::operator*() const': an operator
    Python has no name for. Python reads through the iterator by walking
    it, '__iter__', which gives what it gives at each entry.
  - Qt's 'QVariantConstPointer QAssociativeConstIterator::operator->()
    const': the same; Python has no '->', and '__iter__' gives the QVariant
    it points to.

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

  @overload(THIS)
  def __eq__(self, other: QAssociativeConstIterator) -> bool:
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
        'ritual_cute_associative_const_iterator_equals', self._valueOf(other))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QAssociativeConstIterator) -> bool:
    """As '__eq__', the other way round."""
    return not self == other

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """Leaves it to the other side of the operator."""
    return NotImplemented

  def __iter__(self) -> Iterator[QVariant]:
    """
    Walks the iterable this iterator stands in, from where it stands to
    its end, and gives at each entry what Qt's 'QVariant
    QAssociativeConstIterator::operator*() const' gives there: the mapped
    value, or the key where the container maps none, each a new cute
    QVariant Python owns. Python has neither '*' nor '->' for an iterator,
    nor C++'s '++': this is how it reads through one, as C++ does

      for (; it != end; ++it) use(*it);

    on a copy of this iterator, which stays where it is. The end is that
    of the QAssociativeIterable or QtMetaContainerPrivate.Association this
    iterator came from. As in C++, the container is not to change while
    the walk goes on. Written by hand on 2026-12-12, on Qt's
    'operator*', and on rituals written by hand for Qt's 'operator++' and
    'operator==', which the class has of the class template it is built
    on.

    Raises
    ------

    RuntimeError
      This iterator came from no iterable Python made, so its end is not
      known. Raised at once, before the walk.
    """
    from . import QVariant
    end = self._walkEnd()
    here = QAssociativeConstIterator(self)

    def walk() -> Iterator[QVariant]:
      """Reads and steps the copy until it stands at the end."""
      while not here.uglySide.call(
          'ritual_cute_associative_const_iterator_equals',
          self._valueOf(end)):
        #  QVariant QAssociativeConstIterator::operator*() const
        yield QVariant._cuteOwning(here.uglySide.call(
            'ritual_ZNK25QAssociativeConstIteratordeEv'))
        #  QConstIterator<QMetaAssociation> &operator++()
        here.uglySide.call('ritual_cute_associative_const_iterator_step')

    return walk()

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

  def _walkEnd(self) -> QAssociativeConstIterator:
    """Gives a QAssociativeConstIterator at the end of the iterable this
    one stands on, for '__iter__': 'constEnd' of a QAssociativeIterable,
    or that of a QtMetaContainerPrivate.Association made a
    QAssociativeConstIterator. Written by hand on 2026-12-12.

    Raises
    ------

    RuntimeError
      This iterator stands on neither, as one a function of another class
      gave: its end is not known."""
    from . import QAssociativeIterable
    from .QtMetaContainerPrivate import Association
    for iterable in self.__stands_on__ or ():
      if isinstance(iterable, QAssociativeIterable):
        return iterable.constEnd()
      if isinstance(iterable, Association):
        return QAssociativeConstIterator(iterable.constEnd())
    infoSpec = """This QAssociativeConstIterator came from no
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
