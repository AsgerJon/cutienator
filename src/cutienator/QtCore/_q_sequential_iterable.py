"""
QSequentialIterable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qsequentialiterable.h, Qt 6.12.0. Changes made here are lost, save
#  'begin', 'constBegin', 'constEnd', 'end', 'mutableBegin', 'mutableEnd',
#  '_ownConstIterator', '_ownIterator', written by hand on 2026-12-05, and
#  '__init__', written by hand on 2026-12-19, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never

  from . import QMetaSequence, QMetaType, QVariant
  from . import QSequentialConstIterator, QSequentialIterator
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaSequence = WAIT['QMetaSequence']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class QSequentialIterable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSequentialIterable: a plain Python object standing
  in front of one C++ QSequentialIterable.

  What exists
  -----------

  Every function of Qt's QSequentialIterable that has a ritual and that
  Python can call so far, 12 names in all: 'begin', 'end', 'constBegin',
  'constEnd', 'mutableBegin', 'mutableEnd', 'at', 'set', 'addValue',
  'removeValue', 'valueMetaType', 'canRandomAccessIterate'. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSequentialIterable::QSequentialIterable(const QMetaSequence
    &metaSequence, const QMetaType &metaType, const void *iterable)': takes
    in Python what 'QSequentialIterable::QSequentialIterable(const
    QMetaSequence &metaSequence, const QMetaType &metaType, void *iterable)'
    takes.
  - Qt's 'QSequentialIterable::QSequentialIterable(QIterable<QMetaSequence>
    &&other)': takes a type Python has no way to hand over yet.
  - Qt's 'QSequentialIterable
    &QSequentialIterable::operator=(QIterable<QMetaSequence> &&other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  3 of the 20 functions Qt declares: 3 a template.

  What to expect
  --------------

  - The C++ QSequentialIterable is created at the first use, not by
    'QSequentialIterable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSequentialIterable.
  """

  #  The enums Qt writes inside QSequentialIterable, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Position(CuteNum):
    """
    The enum 'QSequentialIterable::Position' of Qt, with the 3 names Qt gives
    in it.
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
  __qt_class__ = 'QSequentialIterable'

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
    Calls Qt's 'QVariant QSequentialIterable::at(qsizetype idx) const'.

    Qt's own words: https://doc.qt.io/qt-6/qsequentialiterable.html#at

    Parameters
    ----------

    idx : int
      Passed on as it is.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QSequentialIterable::at(qsizetype idx) const
    address = self.uglySide.call('ritual_ZNK19QSequentialIterable2atEx', idx)
    from . import QVariant
    return QVariant._cuteOwning(address)

  def valueMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QSequentialIterable::valueMetaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#valueMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QSequentialIterable::valueMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK19QSequentialIterable13valueMetaTypeEv',
    )
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def canRandomAccessIterate(self) -> bool:
    """
    Calls Qt's 'bool QSequentialIterable::canRandomAccessIterate() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#canRandomAccessIterate
    """
    #  bool QSequentialIterable::canRandomAccessIterate() const
    return self.uglySide.call(
        'ritual_ZNK19QSequentialIterable22canRandomAccessIterateEv',
    )

  @staticmethod
  def _ownConstIterator(address: int) -> QSequentialConstIterator:
    """
    Gives a new cute QSequentialConstIterator around the copy a ritual of
    QSequentialIterable made with 'new', which Python owns and removes by
    the ritual of QSequentialIterable for it. Written by hand:
    QSequentialConstIterator names no '__delete_ritual__', so its
    '_cuteOwning' refuses to own one.
    """
    from . import QSequentialConstIterator
    iterator = QSequentialConstIterator._cuteAnew(address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QSequentialIterable__QSequentialIterable'
        '_const_iterator')
    return iterator

  @staticmethod
  def _ownIterator(address: int) -> QSequentialIterator:
    """
    Gives a new cute QSequentialIterator around the copy a ritual of
    QSequentialIterable made with 'new', which Python owns and removes by
    the ritual of QSequentialIterable for it. Written by hand:
    QSequentialIterator names no '__delete_ritual__', so its '_cuteOwning'
    refuses to own one.
    """
    from . import QSequentialIterator
    iterator = QSequentialIterator._cuteAnew(address)
    iterator.uglySide.setDeleteRitual(
        'ritual_drop_QSequentialIterable__QSequentialIterable_iterator')
    return iterator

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSequentialIterable::QSequentialIterable()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#QSequentialIterable
    """
    #  QSequentialIterable::QSequentialIterable()
    self._noteCreation(QSequentialIterable, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QSequentialIterableC1Ev',
    ))

  @overload(QMetaSequence, QMetaType, object)
  def __init__(
      self,
      metaSequence: QMetaSequence,
      metaType: QMetaType,
      iterable: object,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSequentialIterable::QSequentialIterable(const QMetaSequence
    &metaSequence, const QMetaType &metaType, void *iterable)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#QSequentialIterable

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
    #  QSequentialIterable::QSequentialIterable(const QMetaSequence
    #      &metaSequence, const QMetaType &metaType, void *iterable)
    iterable = self._memoryOf(iterable, None, True)
    from . import QMetaType
    QMetaType._cuteMadeByQt(
        iterable,
        'QSequentialIterable::QSequentialIterable',
        'iterable', 'a container')
    self._noteCreation(QSequentialIterable, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN19QSequentialIterableC1ERK13QMetaSequenceRK9QMetaTypePv',
        self._valueOf(metaSequence), self._valueOf(metaType), iterable[0],
    ))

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

  @overload(int, QVariant)
  def set(self, idx: int, value: QVariant) -> None:
    """
    Calls Qt's 'void QSequentialIterable::set(qsizetype idx, const QVariant
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qsequentialiterable.html#set

    Parameters
    ----------

    idx : int
      Passed on as it is.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QSequentialIterable::set(qsizetype idx, const QVariant &value)
    self.uglySide.call(
        'ritual_ZN19QSequentialIterable3setExRK8QVariant',
        idx, self._valueOf(value),
    )

  @overload(QVariant)
  @overload(QVariant, Position)
  def addValue(
      self,
      value: QVariant,
      position: Position = Position.Unspecified,
  ) -> None:
    """
    Calls Qt's 'void QSequentialIterable::addValue(const QVariant &value,
    Position position)'.

    Qt's own words: https://doc.qt.io/qt-6/qsequentialiterable.html#addValue

    Parameters
    ----------

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    position : Position
      Passed on as its number. May be left out, as in Qt: it is then
      Position.Unspecified.
    """
    #  void QSequentialIterable::addValue(const QVariant &value, Position
    #      position)
    self.uglySide.call(
        'ritual_ZN19QSequentialIterable8addValueERK8QVariantNS_8PositionE',
        self._valueOf(value), position.value,
    )

  @overload()
  @overload(Position)
  def removeValue(self, position: Position = Position.Unspecified) -> None:
    """
    Calls Qt's 'void QSequentialIterable::removeValue(Position position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#removeValue

    Parameters
    ----------

    position : Position
      Passed on as its number. May be left out, as in Qt: it is then
      Position.Unspecified.
    """
    #  void QSequentialIterable::removeValue(Position position)
    self.uglySide.call(
        'ritual_ZN19QSequentialIterable11removeValueENS_8PositionE',
        position.value,
    )

  def begin(self) -> QSequentialConstIterator:
    """
    Calls Qt's 'const_iterator QSequentialIterable::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsequentialiterable.html#begin

    Returns
    -------

    QSequentialConstIterator
      A new cute QSequentialConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QSequentialIterable::begin() const
    address = self.uglySide.call('ritual_ZNK19QSequentialIterable5beginEv')
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constBegin(self) -> QSequentialConstIterator:
    """
    Calls Qt's 'const_iterator QSequentialIterable::constBegin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#constBegin

    Returns
    -------

    QSequentialConstIterator
      A new cute QSequentialConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QSequentialIterable::constBegin() const
    address = self.uglySide.call(
        'ritual_ZNK19QSequentialIterable10constBeginEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def constEnd(self) -> QSequentialConstIterator:
    """
    Calls Qt's 'const_iterator QSequentialIterable::constEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsequentialiterable.html#constEnd

    Returns
    -------

    QSequentialConstIterator
      A new cute QSequentialConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QSequentialIterable::constEnd() const
    address = self.uglySide.call(
        'ritual_ZNK19QSequentialIterable8constEndEv',
    )
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def end(self) -> QSequentialConstIterator:
    """
    Calls Qt's 'const_iterator QSequentialIterable::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsequentialiterable.html#end

    Returns
    -------

    QSequentialConstIterator
      A new cute QSequentialConstIterator around the copy Qt gave back.
      Python owns it.
    """
    #  const_iterator QSequentialIterable::end() const
    address = self.uglySide.call('ritual_ZNK19QSequentialIterable3endEv')
    iterator = self._ownConstIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableBegin(self) -> QSequentialIterator:
    """
    Calls Qt's 'iterator QSequentialIterable::mutableBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#mutableBegin

    Returns
    -------

    QSequentialIterator
      A new cute QSequentialIterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QSequentialIterable::mutableBegin()
    address = self.uglySide.call(
        'ritual_ZN19QSequentialIterable12mutableBeginEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator

  def mutableEnd(self) -> QSequentialIterator:
    """
    Calls Qt's 'iterator QSequentialIterable::mutableEnd()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsequentialiterable.html#mutableEnd

    Returns
    -------

    QSequentialIterator
      A new cute QSequentialIterator around the copy Qt gave back. Python
      owns it.
    """
    #  iterator QSequentialIterable::mutableEnd()
    address = self.uglySide.call(
        'ritual_ZN19QSequentialIterable10mutableEndEv',
    )
    iterator = self._ownIterator(address)
    #  Qt's iterator reads its iterable as long as it lives, its
    #  removal included; see 'CuteMixin._standOn'.
    iterator._standOn(self)
    return iterator
