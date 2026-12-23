"""
QRegularExpressionMatchIterator binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qregularexpression.h, Qt 6.12.0. Changes made here are lost, save
#  '__iter__', '__next__', written by hand on 2026-12-23, and kept by hand;
#  see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QRegularExpression

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QRegularExpressionMatch


class QRegularExpressionMatchIterator(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRegularExpressionMatchIterator: a plain Python
  object standing in front of one C++ QRegularExpressionMatchIterator.

  C++ hands a QRegularExpressionMatchIterator around as a copy, so every C++
  QRegularExpressionMatchIterator behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QRegularExpressionMatchIterator that has a ritual
  and that Python can call so far, 8 names in all: 'swap', 'isValid',
  'hasNext', 'next', 'peekNext', 'regularExpression', 'matchType',
  'matchOptions'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QRegularExpressionMatchIterator::~QRegularExpressionMatchIterator()':
    the destructor: Python removes its C++ QRegularExpressionMatchIterator by
    it, and has no other use for it.
  - Qt's 'QRegularExpressionMatchIterator::QRegularExpressionMatchIterator(
    QRegularExpressionMatchIterator &&iterator)': takes a type Python has no
    way to hand over yet.
  - Qt's 'QRegularExpressionMatchIterator
    &QRegularExpressionMatchIterator::operator=(const
    QRegularExpressionMatchIterator &iterator)': assignment: Python binds a
    name and has no operator for it.
  - Qt's 'QRegularExpressionMatchIterator
    &QRegularExpressionMatchIterator::operator=(
    QRegularExpressionMatchIterator &&iterator)': assignment: Python binds a
    name and has no operator for it.

  What has no ritual
  ------------------

  1 of the 15 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QRegularExpressionMatchIterator is created by
    'QRegularExpressionMatchIterator(...)' at once where it is handed a cute
    object, a list, a map or memory, which Qt reads as it is then, as C++
    does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRegularExpressionMatchIterator back gives a copy the
    ritual made for Python, in a new cute QRegularExpressionMatchIterator.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRegularExpressionMatchIterator'

  #  Qt's '~QRegularExpressionMatchIterator()'. Naming it makes this a value
  #  class: Python owns every C++ QRegularExpressionMatchIterator behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QRegularExpressionMatchIteratorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QRegularExpressionMatchIterator::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html#isValid
    """
    #  bool QRegularExpressionMatchIterator::isValid() const
    return self.uglySide.call(
        'ritual_ZNK31QRegularExpressionMatchIterator7isValidEv',
    )

  def hasNext(self) -> bool:
    """
    Calls Qt's 'bool QRegularExpressionMatchIterator::hasNext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html#hasNext
    """
    #  bool QRegularExpressionMatchIterator::hasNext() const
    return self.uglySide.call(
        'ritual_ZNK31QRegularExpressionMatchIterator7hasNextEv',
    )

  def peekNext(self) -> QRegularExpressionMatch:
    """
    Calls Qt's 'QRegularExpressionMatch
    QRegularExpressionMatchIterator::peekNext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html#peekNext

    Returns
    -------

    QRegularExpressionMatch
      A new cute QRegularExpressionMatch around the copy Qt gave back. Python
      owns it.
    """
    #  QRegularExpressionMatch QRegularExpressionMatchIterator::peekNext()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK31QRegularExpressionMatchIterator8peekNextEv',
    )
    from . import QRegularExpressionMatch
    return QRegularExpressionMatch._cuteOwning(address)

  def regularExpression(self) -> QRegularExpression:
    """
    Calls Qt's 'QRegularExpression
    QRegularExpressionMatchIterator::regularExpression() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html

    Returns
    -------

    QRegularExpression
      A new cute QRegularExpression around the copy Qt gave back. Python owns
      it.
    """
    #  QRegularExpression
    #      QRegularExpressionMatchIterator::regularExpression() const
    address = self.uglySide.call(
        'ritual_ZNK31QRegularExpressionMatchIterator17regularExpressionEv',
    )
    return QRegularExpression._cuteOwning(address)

  def matchType(self) -> QRegularExpression.MatchType:
    """
    Calls Qt's 'QRegularExpression::MatchType
    QRegularExpressionMatchIterator::matchType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html#matchType

    Returns
    -------

    QRegularExpression.MatchType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRegularExpression.MatchType(number)' gives.
    """
    #  QRegularExpression::MatchType
    #      QRegularExpressionMatchIterator::matchType() const
    return QRegularExpression.MatchType(self.uglySide.call(
        'ritual_ZNK31QRegularExpressionMatchIterator9matchTypeEv',
    ))

  def matchOptions(self) -> QRegularExpression.MatchOptions:
    """
    Calls Qt's 'QRegularExpression::MatchOptions
    QRegularExpressionMatchIterator::matchOptions() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html#matchOptions

    Returns
    -------

    QRegularExpression.MatchOptions
      The value standing for the combination Qt gave back.
    """
    #  QRegularExpression::MatchOptions
    #      QRegularExpressionMatchIterator::matchOptions() const
    return QRegularExpression.MatchOptions(self.uglySide.call(
        'ritual_ZNK31QRegularExpressionMatchIterator12matchOptionsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRegularExpressionMatchIterator:
    """
    Gives a new QRegularExpressionMatchIterator made by Qt's copy
    constructor: a C++ QRegularExpressionMatchIterator of its own, which
    Python owns, holding what this one holds.
    """
    return QRegularExpressionMatchIterator(self)

  def __deepcopy__(self, memo: dict) -> QRegularExpressionMatchIterator:
    """As '__copy__': C++ copies a QRegularExpressionMatchIterator whole."""
    return QRegularExpressionMatchIterator(self)

  def __iter__(self) -> QRegularExpressionMatchIterator:
    """
    Lets a loop go over what is left: 'for match in
    expression.globalMatch(text)', as C++ goes over one by its 'begin()'. It
    is this object itself, and is at its end after. Written by hand on
    2026-12-23 (the ledger's P221).
    """
    return self

  def __next__(self) -> QRegularExpressionMatch:
    """Gives the next one, as 'next' does, for a loop; see '__iter__'."""
    if not QRegularExpressionMatchIterator.hasNext(self):
      raise StopIteration
    return QRegularExpressionMatchIterator.next(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRegularExpressionMatchIterator::QRegularExpressionMatchIterator()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html
    """
    #  QRegularExpressionMatchIterator::QRegularExpressionMatchIterator()
    self._noteCreation(
        QRegularExpressionMatchIterator, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN31QRegularExpressionMatchIteratorC1Ev',
        ))

  @overload(THIS)
  def __init__(self, iterator: QRegularExpressionMatchIterator) -> None:
    """
    Calls Qt's
    'QRegularExpressionMatchIterator::QRegularExpressionMatchIterator(const
    QRegularExpressionMatchIterator &iterator)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html

    Parameters
    ----------

    iterator : QRegularExpressionMatchIterator
      Passed on as a value: Qt reads the C++ QRegularExpressionMatchIterator,
      which stays Python's own.
    """
    #  QRegularExpressionMatchIterator::QRegularExpressionMatchIterator(const
    #      QRegularExpressionMatchIterator &iterator)
    self._noteCreation(
        QRegularExpressionMatchIterator, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN31QRegularExpressionMatchIteratorC1ERKS_',
            self._valueOf(iterator),
        ))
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

  @overload(THIS)
  def swap(self, other: QRegularExpressionMatchIterator) -> None:
    """
    Calls Qt's 'void
    QRegularExpressionMatchIterator::swap(QRegularExpressionMatchIterator
    &other)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html#swap

    Parameters
    ----------

    other : QRegularExpressionMatchIterator
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QRegularExpressionMatchIterator::swap(
    #      QRegularExpressionMatchIterator &other)
    self.uglySide.call(
        'ritual_ZN31QRegularExpressionMatchIterator4swapERS_',
        self._valueOf(other),
    )

  def next(self) -> QRegularExpressionMatch:
    """
    Calls Qt's 'QRegularExpressionMatch
    QRegularExpressionMatchIterator::next()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qregularexpressionmatchiterator.html#next

    Returns
    -------

    QRegularExpressionMatch
      A new cute QRegularExpressionMatch around the copy Qt gave back. Python
      owns it.
    """
    #  QRegularExpressionMatch QRegularExpressionMatchIterator::next()
    address = self.uglySide.call(
        'ritual_ZN31QRegularExpressionMatchIterator4nextEv',
    )
    from . import QRegularExpressionMatch
    return QRegularExpressionMatch._cuteOwning(address)
