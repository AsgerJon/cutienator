"""
QtMetaContainerPrivate::Sequence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetasequence.h, Qt 6.12.0. Changes made here are lost, save
#  'begin', 'constBegin', 'constEnd', 'end', 'mutableBegin', 'mutableEnd',
#  '_ownConstIterator', '_ownIterator', written by hand on 2026-12-05, and
#  '__init__', written by hand on 2026-12-19, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ...cute import CuteMixin, CuteNum, MetaCute, WAIT
from ...occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from .. import QMetaSequence, QMetaType, QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaSequence = WAIT['QMetaSequence']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class Sequence(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMetaContainerPrivate::Sequence: a plain Python
  object standing in front of one C++ QtMetaContainerPrivate::Sequence.

  C++ hands a QtMetaContainerPrivate::Sequence around as a copy, so every C++
  QtMetaContainerPrivate::Sequence behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QtMetaContainerPrivate::Sequence that has a ritual
  and that Python can call so far, 15 names in all: 'begin', 'end',
  'constBegin', 'constEnd', 'mutableBegin', 'mutableEnd', 'at', 'setAt',
  'append', 'prepend', 'removeLast', 'removeFirst', 'addValue',
  'removeValue', 'valueMetaType'. It can be made from Python, in 3 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMetaContainerPrivate::Sequence::Sequence(const QMetaSequence
    &metaSequence, QMetaType metaType, const void *iterable)': takes in
    Python what 'QtMetaContainerPrivate::Sequence::Sequence(const
    QMetaSequence &metaSequence, QMetaType metaType, void *iterable)' takes.
  - Qt's 'QtMetaContainerPrivate::Sequence::Sequence(QIterable<QMetaSequence>
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'Sequence
    &QtMetaContainerPrivate::Sequence::operator=(QIterable<QMetaSequence>
    &&other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'QtMetaContainerPrivate::Sequence::~Sequence()': the destructor:
    Python removes its C++ QtMetaContainerPrivate::Sequence by it, and has no
    other use for it.

  What has no ritual
  ------------------

  4 of the 26 functions Qt declares: 3 a template; 1 forbidden.

  What to expect
  --------------

  - The C++ QtMetaContainerPrivate::Sequence is created at the first use, not
    by 'QtMetaContainerPrivate::Sequence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMetaContainerPrivate::Sequence back gives a copy
    the ritual made for Python, in a new cute
    QtMetaContainerPrivate::Sequence.
  """

  #  The enums Qt writes inside QtMetaContainerPrivate::Sequence, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class Position(CuteNum):
    """
    The enum 'QtMetaContainerPrivate::Sequence::Position' of Qt, with the 3
    names Qt gives in it.
    """

    Unspecified = Kee[int](0)
    AtBegin = Kee[int](1)
    AtEnd = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMetaContainerPrivate::Sequence'

  #  Qt's '~QtMetaContainerPrivate::Sequence()'. Naming it makes this a value
  #  class: Python owns every C++ QtMetaContainerPrivate::Sequence behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QtMetaContainerPrivate8SequenceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def at(self, idx: int) -> QVariant:
    """
    Calls Qt's 'QVariant QtMetaContainerPrivate::Sequence::at(qsizetype idx)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#at

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QtMetaContainerPrivate::Sequence::at(qsizetype idx) const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate8Sequence2atEx', idx,
    )
    from .. import QVariant
    return QVariant._cuteOwning(address)

  def valueMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QtMetaContainerPrivate::Sequence::valueMetaType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#valueMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QtMetaContainerPrivate::Sequence::valueMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate8Sequence13valueMetaTypeEv',
    )
    from .. import QMetaType
    return QMetaType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, QVariant)
  def setAt(self, idx: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Sequence::setAt(qsizetype idx,
    const QVariant &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#setAt

    Parameters
    ----------

    idx : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QtMetaContainerPrivate::Sequence::setAt(qsizetype idx, const
    #      QVariant &value)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence5setAtExRK8QVariant',
        idx, self._valueOf(value),
    )

  @staticmethod
  def _ownConstIterator(
      address: int,
  ) -> QtMetaContainerPrivate.SequentialConstIterator:
    """
    Gives a new cute QtMetaContainerPrivate::SequentialConstIterator around
    the copy a ritual of QtMetaContainerPrivate::Sequence made with 'new',
    which Python owns and removes by the ritual of
    QtMetaContainerPrivate::Sequence for it. Written by hand: what the
    ritual made is Qt's 'QtMetaContainerPrivate::Sequence::ConstIterator',
    a 'QTaggedIterator<SequentialConstIterator, void>' built on
    QtMetaContainerPrivate::SequentialConstIterator and adding nothing to
    it, so it is removed as what it is, not by the destructor ritual
    QtMetaContainerPrivate::SequentialConstIterator names in
    '__delete_ritual__'.
    """
    from .. import QtMetaContainerPrivate
    iterator = QtMetaContainerPrivate.SequentialConstIterator._cuteAnew(
        address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QtMetaContainerPrivate_Sequence__QtMetaContainerPriv'
        'ate_Sequence_ConstIterator')
    return iterator

  @staticmethod
  def _ownIterator(
      address: int,
  ) -> QtMetaContainerPrivate.SequentialIterator:
    """
    Gives a new cute QtMetaContainerPrivate::SequentialIterator around the
    copy a ritual of QtMetaContainerPrivate::Sequence made with 'new',
    which Python owns and removes by the ritual of
    QtMetaContainerPrivate::Sequence for it. Written by hand: what the
    ritual made is Qt's 'QtMetaContainerPrivate::Sequence::Iterator', a
    'QTaggedIterator<SequentialIterator, void>' built on
    QtMetaContainerPrivate::SequentialIterator and adding nothing to it, so
    it is removed as what it is, not by the destructor ritual
    QtMetaContainerPrivate::SequentialIterator names in
    '__delete_ritual__'.
    """
    from .. import QtMetaContainerPrivate
    iterator = QtMetaContainerPrivate.SequentialIterator._cuteAnew(address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QtMetaContainerPrivate_Sequence__QtMetaContainerPriv'
        'ate_Sequence_Iterator')
    return iterator

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Sequence:
    """
    Gives a new QtMetaContainerPrivate::Sequence made by Qt's copy
    constructor: a C++ QtMetaContainerPrivate::Sequence of its own, which
    Python owns, holding what this one holds.
    """
    return Sequence(self)

  def __deepcopy__(self, memo: dict) -> Sequence:
    """As '__copy__': C++ copies a QtMetaContainerPrivate::Sequence whole."""
    return Sequence(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMetaContainerPrivate::Sequence::Sequence()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#Sequence
    """
    #  QtMetaContainerPrivate::Sequence::Sequence()
    self._noteCreation(Sequence, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QtMetaContainerPrivate8SequenceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Sequence) -> None:
    """
    Calls Qt's 'QtMetaContainerPrivate::Sequence::Sequence(const
    QtMetaContainerPrivate::Sequence &other)' at once, as C++ does: Qt reads
    what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#Sequence

    Parameters
    ----------

    other : Sequence
      Passed on as a value: Qt reads the C++
      QtMetaContainerPrivate::Sequence, which stays Python's own.
    """
    #  QtMetaContainerPrivate::Sequence::Sequence(const
    #      QtMetaContainerPrivate::Sequence &other)
    self._noteCreation(Sequence, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN22QtMetaContainerPrivate8SequenceC1ERKS0_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QMetaSequence, QMetaType, object)
  def __init__(
      self,
      metaSequence: QMetaSequence,
      metaType: QMetaType,
      iterable: object,
  ) -> None:
    """
    Calls Qt's 'QtMetaContainerPrivate::Sequence::Sequence(const
    QMetaSequence &metaSequence, QMetaType metaType, void *iterable)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#Sequence

    Parameters
    ----------

    metaSequence : QMetaSequence
      Passed on as a value: Qt reads the C++ QMetaSequence, which stays
      Python's own.

    metaType : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    iterable : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  QtMetaContainerPrivate::Sequence::Sequence(const QMetaSequence
    #      &metaSequence, QMetaType metaType, void *iterable)
    iterable = self._memoryOf(iterable, None, True)
    from .. import QMetaType
    QMetaType._cuteMadeByQt(
        iterable,
        'QtMetaContainerPrivate::Sequence::Sequence',
        'iterable', 'a container')
    self._noteCreation(Sequence, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN22QtMetaContainerPrivate8SequenceC1ERK13QMetaSequence9QMe'
        'taTypePv',
        self._valueOf(metaSequence), self._valueOf(metaType), iterable[0],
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

  @overload(QVariant)
  def append(self, value: QVariant) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Sequence::append(const QVariant
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#append

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QtMetaContainerPrivate::Sequence::append(const QVariant &value)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence6appendERK8QVariant',
        self._valueOf(value),
    )

  @overload(QVariant)
  def prepend(self, value: QVariant) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Sequence::prepend(const QVariant
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#prepend

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QtMetaContainerPrivate::Sequence::prepend(const QVariant &value)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence7prependERK8QVariant',
        self._valueOf(value),
    )

  def removeLast(self) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Sequence::removeLast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#removeLast
    """
    #  void QtMetaContainerPrivate::Sequence::removeLast()
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence10removeLastEv',
    )

  def removeFirst(self) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Sequence::removeFirst()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#removeFirst
    """
    #  void QtMetaContainerPrivate::Sequence::removeFirst()
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence11removeFirstEv',
    )

  @overload(QVariant)
  @overload(QVariant, Position)
  def addValue(
      self,
      value: QVariant,
      position: Position = Position.Unspecified,
  ) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Sequence::addValue(const
    QVariant &value, Position position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#addValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    position : Position
      Passed on as its number. May be left out, as in Qt: it is then
      Position.Unspecified.
    """
    #  void QtMetaContainerPrivate::Sequence::addValue(const QVariant &value,
    #      Position position)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence8addValueERK8QVariantNS0'
        '_8PositionE',
        self._valueOf(value), position.value,
    )

  @overload()
  @overload(Position)
  def removeValue(self, position: Position = Position.Unspecified) -> None:
    """
    Calls Qt's 'void QtMetaContainerPrivate::Sequence::removeValue(Position
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#removeValue

    Parameters
    ----------

    position : Position
      Passed on as its number. May be left out, as in Qt: it is then
      Position.Unspecified.
    """
    #  void QtMetaContainerPrivate::Sequence::removeValue(Position position)
    self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence11removeValueENS0_8Posit'
        'ionE',
        position.value,
    )

  def begin(self) -> QtMetaContainerPrivate.SequentialConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Sequence::begin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#begin

    Returns
    -------

    QtMetaContainerPrivate.SequentialConstIterator
      A new cute QtMetaContainerPrivate::SequentialConstIterator around
      the copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Sequence::begin() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate8Sequence5beginEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constBegin(self) -> QtMetaContainerPrivate.SequentialConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Sequence::constBegin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#constBegin

    Returns
    -------

    QtMetaContainerPrivate.SequentialConstIterator
      A new cute QtMetaContainerPrivate::SequentialConstIterator around
      the copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Sequence::constBegin() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate8Sequence10constBeginEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constEnd(self) -> QtMetaContainerPrivate.SequentialConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Sequence::constEnd()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#constEnd

    Returns
    -------

    QtMetaContainerPrivate.SequentialConstIterator
      A new cute QtMetaContainerPrivate::SequentialConstIterator around
      the copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Sequence::constEnd() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate8Sequence8constEndEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def end(self) -> QtMetaContainerPrivate.SequentialConstIterator:
    """
    Calls Qt's 'ConstIterator QtMetaContainerPrivate::Sequence::end()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#end

    Returns
    -------

    QtMetaContainerPrivate.SequentialConstIterator
      A new cute QtMetaContainerPrivate::SequentialConstIterator around
      the copy Qt gave back. Python owns it.
    """
    #  ConstIterator QtMetaContainerPrivate::Sequence::end() const
    address = self.uglySide.call(
        'ritual_ZNK22QtMetaContainerPrivate8Sequence3endEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableBegin(self) -> QtMetaContainerPrivate.SequentialIterator:
    """
    Calls Qt's 'Iterator QtMetaContainerPrivate::Sequence::mutableBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#mutableBegin

    Returns
    -------

    QtMetaContainerPrivate.SequentialIterator
      A new cute QtMetaContainerPrivate::SequentialIterator around the copy
      Qt gave back. Python owns it.
    """
    #  Iterator QtMetaContainerPrivate::Sequence::mutableBegin()
    address = self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence12mutableBeginEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableEnd(self) -> QtMetaContainerPrivate.SequentialIterator:
    """
    Calls Qt's 'Iterator QtMetaContainerPrivate::Sequence::mutableEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmetacontainerprivate-sequence.html#mutableEnd

    Returns
    -------

    QtMetaContainerPrivate.SequentialIterator
      A new cute QtMetaContainerPrivate::SequentialIterator around the copy
      Qt gave back. Python owns it.
    """
    #  Iterator QtMetaContainerPrivate::Sequence::mutableEnd()
    address = self.uglySide.call(
        'ritual_ZN22QtMetaContainerPrivate8Sequence10mutableEndEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator
