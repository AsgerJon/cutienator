"""
QMetaSequence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost, save
#  'fromContainer', written by hand on 2026-12-06, and '__eq__', '__ne__',
#  written by hand on 2026-12-17, and 'fromContainer', written by hand on
#  2026-12-17, and 'setValueAtIndex', 'valueAtIndex', 'setValueAtIterator',
#  'addValueAtBegin', 'addValueAtEnd', 'addValue', 'removeValueAtBegin',
#  'removeValueAtEnd', 'removeValue', 'valueAtIterator',
#  'valueAtConstIterator', 'insertValueAtIterator', 'eraseValueAtIterator',
#  'eraseRangeAtIterator', '_cuteIndexIn', '_cuteNotEmpty', written by hand
#  on 2026-12-19, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from ..cute import WAIT
from ..cute import CuteContainer

from ..occult import Rituals
from . import QMetaContainer
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Tuple

  from . import QMetaType


class QMetaSequence(QMetaContainer):
  """
  The cute side of Qt's QMetaSequence: a plain Python object standing in
  front of one C++ QMetaSequence.

  It is built on the cute 'QMetaContainer', as Qt's QMetaSequence is built on
  Qt's QMetaContainer, and has everything that class has.

  C++ hands a QMetaSequence around as a copy, so every C++ QMetaSequence
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaSequence that has a ritual and that Python can
  call so far, 32 names in all: 'valueMetaType', 'isSortable',
  'canAddValueAtBegin', 'addValueAtBegin', 'canAddValueAtEnd',
  'addValueAtEnd', 'canRemoveValueAtBegin', 'removeValueAtBegin',
  'canRemoveValueAtEnd', 'removeValueAtEnd', 'canGetValueAtIndex',
  'valueAtIndex', 'canSetValueAtIndex', 'setValueAtIndex', 'canAddValue',
  'addValue', 'canRemoveValue', 'removeValue', 'canGetValueAtIterator',
  'valueAtIterator', 'canSetValueAtIterator', 'setValueAtIterator',
  'canInsertValueAtIterator', 'insertValueAtIterator',
  'canEraseValueAtIterator', 'eraseValueAtIterator',
  'canEraseRangeAtIterator', 'eraseRangeAtIterator',
  'canGetValueAtConstIterator', 'valueAtConstIterator', '__eq__', '__ne__'.
  It can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaSequence::~QMetaSequence()': the destructor: Python removes
    its C++ QMetaSequence by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 39 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QMetaSequence is created at the first use, not by
    'QMetaSequence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaSequence back gives a copy the ritual made for
    Python, in a new cute QMetaSequence.
  - Qt's templates choosing a type at the call, 'fromContainer', are written
    by hand: the type is an argument, as 'fromContainer<QList<QUrl>>()' is
    'fromContainer(QList[QUrl])'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaSequence'

  #  Qt's '~QMetaSequence()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaSequence behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QMetaSequenceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def valueMetaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaSequence::valueMetaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#valueMetaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaSequence::valueMetaType() const
    address = self.uglySide.call(
        'ritual_ZNK13QMetaSequence13valueMetaTypeEv',
    )
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def isSortable(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::isSortable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#isSortable
    """
    #  bool QMetaSequence::isSortable() const
    return self.uglySide.call('ritual_ZNK13QMetaSequence10isSortableEv')

  def canAddValueAtBegin(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canAddValueAtBegin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canAddValueAtBegin
    """
    #  bool QMetaSequence::canAddValueAtBegin() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence18canAddValueAtBeginEv',
    )

  def canAddValueAtEnd(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canAddValueAtEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canAddValueAtEnd
    """
    #  bool QMetaSequence::canAddValueAtEnd() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence16canAddValueAtEndEv',
    )

  def canRemoveValueAtBegin(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canRemoveValueAtBegin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canRemoveValueAtBegin
    """
    #  bool QMetaSequence::canRemoveValueAtBegin() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence21canRemoveValueAtBeginEv',
    )

  def canRemoveValueAtEnd(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canRemoveValueAtEnd() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canRemoveValueAtEnd
    """
    #  bool QMetaSequence::canRemoveValueAtEnd() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence19canRemoveValueAtEndEv',
    )

  def canGetValueAtIndex(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canGetValueAtIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canGetValueAtIndex
    """
    #  bool QMetaSequence::canGetValueAtIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence18canGetValueAtIndexEv',
    )

  def canSetValueAtIndex(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canSetValueAtIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canSetValueAtIndex
    """
    #  bool QMetaSequence::canSetValueAtIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence18canSetValueAtIndexEv',
    )

  def canAddValue(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canAddValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#canAddValue
    """
    #  bool QMetaSequence::canAddValue() const
    return self.uglySide.call('ritual_ZNK13QMetaSequence11canAddValueEv')

  def canRemoveValue(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canRemoveValue() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#canRemoveValue
    """
    #  bool QMetaSequence::canRemoveValue() const
    return self.uglySide.call('ritual_ZNK13QMetaSequence14canRemoveValueEv')

  def canGetValueAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canGetValueAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canGetValueAtIterator
    """
    #  bool QMetaSequence::canGetValueAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence21canGetValueAtIteratorEv',
    )

  def canSetValueAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canSetValueAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canSetValueAtIterator
    """
    #  bool QMetaSequence::canSetValueAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence21canSetValueAtIteratorEv',
    )

  def canInsertValueAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canInsertValueAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canInsertValueAtIterator
    """
    #  bool QMetaSequence::canInsertValueAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence24canInsertValueAtIteratorEv',
    )

  def canEraseValueAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canEraseValueAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canEraseValueAtIterator
    """
    #  bool QMetaSequence::canEraseValueAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence23canEraseValueAtIteratorEv',
    )

  def canEraseRangeAtIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canEraseRangeAtIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canEraseRangeAtIterator
    """
    #  bool QMetaSequence::canEraseRangeAtIterator() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence23canEraseRangeAtIteratorEv',
    )

  def canGetValueAtConstIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaSequence::canGetValueAtConstIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#canGetValueAtConstIterator
    """
    #  bool QMetaSequence::canGetValueAtConstIterator() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaSequence26canGetValueAtConstIteratorEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(object, int, object)
  def setValueAtIndex(
      self,
      container: object,
      index: int,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaSequence::setValueAtIndex(void *container,
    qsizetype index, const void *value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#setValueAtIndex

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    index : int
      Passed on as it is.

    value : object
      Memory Qt reads as a value of 'valueMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.

    IndexError
      'index' is below 0 or past the last value of the container, where Qt
      reads or writes without a look.
    """
    #  void QMetaSequence::setValueAtIndex(void *container, qsizetype index,
    #      const void *value) const
    container = self._memoryOf(container, None, True)
    value = self._memoryOf(value, None, False)
    self._cuteContainer(container, 'QMetaSequence::setValueAtIndex')
    self.valueMetaType()._cuteHeld(
        value, 'QMetaSequence::setValueAtIndex', 'value', False)
    self._cuteIndexIn(container, index, 'QMetaSequence::setValueAtIndex')
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence15setValueAtIndexEPvxPKv',
        container[0], index, value[0],
    )

  @overload(object, object)
  def setValueAtIterator(self, iterator: object, value: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::setValueAtIterator(const void *iterator,
    const void *value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#setValueAtIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    value : object
      Memory Qt reads as a value of 'valueMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaSequence::setValueAtIterator(const void *iterator, const
    #      void *value) const
    iterator = self._memoryOf(iterator, None, False)
    value = self._memoryOf(value, None, False)
    self._cuteIterator(
        iterator, 'QMetaSequence::setValueAtIterator', 'iterator')
    self.valueMetaType()._cuteHeld(
        value, 'QMetaSequence::setValueAtIterator', 'value', False)
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence18setValueAtIteratorEPKvS1_',
        iterator[0], value[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaSequence:
    """
    Gives a new QMetaSequence made by Qt's copy constructor: a C++
    QMetaSequence of its own, which Python owns, holding what this one holds.
    """
    return QMetaSequence(self)

  def __deepcopy__(self, memo: dict) -> QMetaSequence:
    """As '__copy__': C++ copies a QMetaSequence whole."""
    return QMetaSequence(self)

  @overload(THIS)
  def __eq__(self, rhs: QMetaSequence) -> bool:
    """
    Calls Qt's 'bool operator==(const QMetaSequence &lhs, const QMetaSequence
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#operator==

    Parameters
    ----------

    rhs : QMetaSequence
      Passed on as a value: Qt reads the C++ QMetaSequence, which stays
      Python's own.
    """
    #  bool operator==(const QMetaSequence &lhs, const QMetaSequence &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZeqRK13QMetaSequenceS1_',
        self._valueOf(self), self._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, rhs: QMetaSequence) -> bool:
    """
    Calls Qt's 'bool operator!=(const QMetaSequence &lhs, const QMetaSequence
    &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#operator!=

    Parameters
    ----------

    rhs : QMetaSequence
      Passed on as a value: Qt reads the C++ QMetaSequence, which stays
      Python's own.
    """
    #  bool operator!=(const QMetaSequence &lhs, const QMetaSequence &rhs)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZneRK13QMetaSequenceS1_',
        self._valueOf(self), self._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaSequence::QMetaSequence()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#QMetaSequence
    """
    #  QMetaSequence::QMetaSequence()
    self._noteCreation(QMetaSequence, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMetaSequenceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaSequence) -> None:
    """
    Calls Qt's 'QMetaSequence::QMetaSequence(const QMetaSequence &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#QMetaSequence

    Parameters
    ----------

    other : QMetaSequence
      Passed on as a value: Qt reads the C++ QMetaSequence, which stays
      Python's own.
    """
    #  QMetaSequence::QMetaSequence(const QMetaSequence &other)
    self._noteCreation(QMetaSequence, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMetaSequenceC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _cuteIndexIn(
      self,
      container: Tuple[Optional[int], Any],
      index: int,
      function: str,
  ) -> None:
    """
    Refuses an index Qt reads or writes a container at without a look:
    below 0, or at its size or past it. A container whose size Qt does
    not know is left alone. Written by hand on 2026-12-19 (found beside
    the ledger's P186): a far index ended the program.

    Parameters
    ----------

    container : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the container: its address.

    index : int
      The index the program gave.

    function : str
      The function of Qt, as 'QMetaSequence::valueAtIndex'.

    Raises
    ------

    IndexError
      The index is below 0, or at the size of the container or past it.
    """
    if not self.hasSize():
      return
    size = self.size(container[0])
    if 0 <= index < size:
      return
    infoSpec = """Qt's '%s' reaches the container at %d without a look,
    and it holds %d values."""
    raise IndexError(' '.join((infoSpec % (function, index, size)).split()))

  def _cuteNotEmpty(
      self,
      container: Tuple[Optional[int], Any],
      function: str,
  ) -> None:
    """
    Refuses to remove a value of an empty container, which Qt does without
    a look. A container whose size Qt does not know is left alone. Written
    by hand on 2026-12-19 (found beside the ledger's P186): it ended the
    program.

    Parameters
    ----------

    container : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the container: its address.

    function : str
      The function of Qt, as 'QMetaSequence::removeValueAtEnd'.

    Raises
    ------

    IndexError
      The container holds no value.
    """
    if not self.hasSize() or self.size(container[0]) > 0:
      return
    infoSpec = """Qt's '%s' removes a value of the container without a
    look, and it holds none."""
    raise IndexError(' '.join((infoSpec % function).split()))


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

  @overload(object, object)
  def addValueAtBegin(self, container: object, value: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::addValueAtBegin(void *container, const
    void *value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#addValueAtBegin

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    value : object
      Memory Qt reads as a value of 'valueMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaSequence::addValueAtBegin(void *container, const void
    #      *value) const
    container = self._memoryOf(container, None, True)
    value = self._memoryOf(value, None, False)
    self._cuteContainer(container, 'QMetaSequence::addValueAtBegin')
    self.valueMetaType()._cuteHeld(
        value, 'QMetaSequence::addValueAtBegin', 'value', False)
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence15addValueAtBeginEPvPKv',
        container[0], value[0],
    )

  @overload(object, object)
  def addValueAtEnd(self, container: object, value: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::addValueAtEnd(void *container, const void
    *value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#addValueAtEnd

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    value : object
      Memory Qt reads as a value of 'valueMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaSequence::addValueAtEnd(void *container, const void *value)
    #      const
    container = self._memoryOf(container, None, True)
    value = self._memoryOf(value, None, False)
    self._cuteContainer(container, 'QMetaSequence::addValueAtEnd')
    self.valueMetaType()._cuteHeld(
        value, 'QMetaSequence::addValueAtEnd', 'value', False)
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence13addValueAtEndEPvPKv',
        container[0], value[0],
    )

  @overload(object)
  def removeValueAtBegin(self, container: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::removeValueAtBegin(void *container)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#removeValueAtBegin

    Parameters
    ----------

    container : object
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

    IndexError
      The container holds no value, and Qt removes one without a look.
    """
    #  void QMetaSequence::removeValueAtBegin(void *container) const
    container = self._memoryOf(container, None, True)
    self._cuteContainer(container, 'QMetaSequence::removeValueAtBegin')
    self._cuteNotEmpty(container, 'QMetaSequence::removeValueAtBegin')
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence18removeValueAtBeginEPv', container[0],
    )

  @overload(object)
  def removeValueAtEnd(self, container: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::removeValueAtEnd(void *container) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#removeValueAtEnd

    Parameters
    ----------

    container : object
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

    IndexError
      The container holds no value, and Qt removes one without a look.
    """
    #  void QMetaSequence::removeValueAtEnd(void *container) const
    container = self._memoryOf(container, None, True)
    self._cuteContainer(container, 'QMetaSequence::removeValueAtEnd')
    self._cuteNotEmpty(container, 'QMetaSequence::removeValueAtEnd')
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence16removeValueAtEndEPv', container[0],
    )

  @overload(object, int, object)
  def valueAtIndex(
      self,
      container: object,
      index: int,
      result: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaSequence::valueAtIndex(const void *container,
    qsizetype index, void *result) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#valueAtIndex

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    index : int
      Passed on as it is.

    result : object
      Memory Qt writes into, without a look, as a value of 'valueMetaType()'
      that is there. For a type of plain values (numbers, QPoint, QSize, a
      pointer...): a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'sizeOf()' bytes of the type; a smaller one is refused. For a type Qt
      copies, moves and removes by code of its own (QString, QList...), only
      the address of one Qt made is taken, as an int ('QMetaType.create()'
      gives one), and memory of Python is refused. An int is taken as an
      address and passed on as it is, as in C++. None is refused: Qt writes
      there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.

    IndexError
      'index' is below 0 or past the last value of the container, where Qt
      reads or writes without a look.
    """
    #  void QMetaSequence::valueAtIndex(const void *container, qsizetype
    #      index, void *result) const
    container = self._memoryOf(container, None, False)
    result = self._memoryOf(result, None, True)
    self._cuteContainer(container, 'QMetaSequence::valueAtIndex')
    self.valueMetaType()._cuteHeld(
        result, 'QMetaSequence::valueAtIndex', 'result', False)
    self._cuteIndexIn(container, index, 'QMetaSequence::valueAtIndex')
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence12valueAtIndexEPKvxPv',
        container[0], index, result[0],
    )

  @overload(object, object)
  def addValue(self, container: object, value: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::addValue(void *container, const void
    *value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#addValue

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    value : object
      Memory Qt reads as a value of 'valueMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaSequence::addValue(void *container, const void *value) const
    container = self._memoryOf(container, None, True)
    value = self._memoryOf(value, None, False)
    self._cuteContainer(container, 'QMetaSequence::addValue')
    self.valueMetaType()._cuteHeld(
        value, 'QMetaSequence::addValue', 'value', False)
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence8addValueEPvPKv', container[0], value[0],
    )

  @overload(object)
  def removeValue(self, container: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::removeValue(void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#removeValue

    Parameters
    ----------

    container : object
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

    IndexError
      The container holds no value, and Qt removes one without a look.
    """
    #  void QMetaSequence::removeValue(void *container) const
    container = self._memoryOf(container, None, True)
    self._cuteContainer(container, 'QMetaSequence::removeValue')
    self._cuteNotEmpty(container, 'QMetaSequence::removeValue')
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence11removeValueEPv', container[0],
    )

  @overload(object, object)
  def valueAtIterator(self, iterator: object, result: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::valueAtIterator(const void *iterator,
    void *result) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetasequence.html#valueAtIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    result : object
      Memory Qt writes into, without a look, as a value of 'valueMetaType()'
      that is there. For a type of plain values (numbers, QPoint, QSize, a
      pointer...): a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'sizeOf()' bytes of the type; a smaller one is refused. For a type Qt
      copies, moves and removes by code of its own (QString, QList...), only
      the address of one Qt made is taken, as an int ('QMetaType.create()'
      gives one), and memory of Python is refused. An int is taken as an
      address and passed on as it is, as in C++. None is refused: Qt writes
      there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaSequence::valueAtIterator(const void *iterator, void
    #      *result) const
    iterator = self._memoryOf(iterator, None, False)
    result = self._memoryOf(result, None, True)
    self._cuteIterator(
        iterator, 'QMetaSequence::valueAtIterator', 'iterator')
    self.valueMetaType()._cuteHeld(
        result, 'QMetaSequence::valueAtIterator', 'result', False)
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence15valueAtIteratorEPKvPv',
        iterator[0], result[0],
    )

  @overload(object, object, object)
  def insertValueAtIterator(
      self,
      container: object,
      iterator: object,
      value: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaSequence::insertValueAtIterator(void *container,
    const void *iterator, const void *value) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#insertValueAtIterator

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    value : object
      Memory Qt reads as a value of 'valueMetaType()', without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaSequence::insertValueAtIterator(void *container, const void
    #      *iterator, const void *value) const
    container = self._memoryOf(container, None, True)
    iterator = self._memoryOf(iterator, None, False)
    value = self._memoryOf(value, None, False)
    self._cuteContainer(container, 'QMetaSequence::insertValueAtIterator')
    self._cuteIterator(
        iterator, 'QMetaSequence::insertValueAtIterator', 'iterator')
    self.valueMetaType()._cuteHeld(
        value, 'QMetaSequence::insertValueAtIterator', 'value', False)
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence21insertValueAtIteratorEPvPKvS2_',
        container[0], iterator[0], value[0],
    )

  @overload(object, object)
  def eraseValueAtIterator(
      self,
      container: object,
      iterator: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaSequence::eraseValueAtIterator(void *container,
    const void *iterator) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#eraseValueAtIterator

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void QMetaSequence::eraseValueAtIterator(void *container, const void
    #      *iterator) const
    container = self._memoryOf(container, None, True)
    iterator = self._memoryOf(iterator, None, False)
    self._cuteContainer(container, 'QMetaSequence::eraseValueAtIterator')
    self._cuteIterator(
        iterator, 'QMetaSequence::eraseValueAtIterator', 'iterator')
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence20eraseValueAtIteratorEPvPKv',
        container[0], iterator[0],
    )

  @overload(object, object, object)
  def eraseRangeAtIterator(
      self,
      container: object,
      iterator1: object,
      iterator2: object,
  ) -> None:
    """
    Calls Qt's 'void QMetaSequence::eraseRangeAtIterator(void *container,
    const void *iterator1, const void *iterator2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#eraseRangeAtIterator

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    iterator1 : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    iterator2 : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void QMetaSequence::eraseRangeAtIterator(void *container, const void
    #      *iterator1, const void *iterator2) const
    container = self._memoryOf(container, None, True)
    iterator1 = self._memoryOf(iterator1, None, False)
    iterator2 = self._memoryOf(iterator2, None, False)
    self._cuteContainer(container, 'QMetaSequence::eraseRangeAtIterator')
    self._cuteIterator(
        iterator1, 'QMetaSequence::eraseRangeAtIterator', 'iterator1')
    self._cuteIterator(
        iterator2, 'QMetaSequence::eraseRangeAtIterator', 'iterator2')
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence20eraseRangeAtIteratorEPvPKvS2_',
        container[0], iterator1[0], iterator2[0],
    )

  @overload(object, object)
  def valueAtConstIterator(self, iterator: object, result: object) -> None:
    """
    Calls Qt's 'void QMetaSequence::valueAtConstIterator(const void
    *iterator, void *result) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#valueAtConstIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    result : object
      Memory Qt writes into, without a look, as a value of 'valueMetaType()'
      that is there. For a type of plain values (numbers, QPoint, QSize, a
      pointer...): a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, of at least
      'sizeOf()' bytes of the type; a smaller one is refused. For a type Qt
      copies, moves and removes by code of its own (QString, QList...), only
      the address of one Qt made is taken, as an int ('QMetaType.create()'
      gives one), and memory of Python is refused. An int is taken as an
      address and passed on as it is, as in C++. None is refused: Qt writes
      there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made, or
      an object of a type it copies, moves and removes by code of its own, or
      of a type Qt does not know: only an address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  void QMetaSequence::valueAtConstIterator(const void *iterator, void
    #      *result) const
    iterator = self._memoryOf(iterator, None, False)
    result = self._memoryOf(result, None, True)
    self._cuteIterator(
        iterator, 'QMetaSequence::valueAtConstIterator', 'iterator')
    self.valueMetaType()._cuteHeld(
        result, 'QMetaSequence::valueAtConstIterator', 'result', False)
    self.uglySide.call(
        'ritual_ZNK13QMetaSequence20valueAtConstIteratorEPKvPv',
        iterator[0], result[0],
    )

  @staticmethod
  @overload(type)
  def fromContainer(kind: type) -> QMetaSequence:
    """
    Gives what Qt's meta-type system knows of a specialization as a
    sequence, as Qt's template 'QMetaSequence
    QMetaSequence::fromContainer<C>()': 'fromContainer<QList<QUrl>>()' is
    'fromContainer(QList[QUrl])'. A set is a sequence as well:
    'fromContainer(QSet[QUrl])'. Written by hand: a template is no
    single function the generator can call; it stands on the ritual of
    the specialization ('ritual_list_meta_sequence_QUrl'), which the
    compiler fills in as in C++; see MetaTypeExpert.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetasequence.html#fromContainer

    Parameters
    ----------

    kind : type
      The specialization.

    Returns
    -------

    QMetaSequence
      A new cute QMetaSequence. Python owns it.

    Raises
    ------

    TypeError
      'kind' is no specialization of a sequence.
    """
    rituals = getattr(kind, '__list_rituals__', None) or getattr(
        kind, '__set_rituals__', None)
    if not rituals:
      infoSpec = """'%s' is no specialization of a sequence of Qt."""
      raise TypeError(' '.join((infoSpec % kind.__name__).split()))
    ritualName = CuteContainer.getMetaRitual(
        rituals['make'], 'meta_sequence')
    address = Rituals.callFrom(kind._getPartName(), ritualName)
    return QMetaSequence._cuteOwning(address)
