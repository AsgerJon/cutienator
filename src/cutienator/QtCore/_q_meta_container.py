"""
QMetaContainer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetacontainer.h, Qt 6.12.0. Changes made here are lost, save
#  'size', 'begin', 'end', 'constBegin', 'constEnd', 'clear',
#  'compareIterator', 'diffIterator', 'compareConstIterator',
#  'diffConstIterator', 'destroyIterator', 'destroyConstIterator',
#  'copyIterator', 'copyConstIterator', 'advanceIterator',
#  'advanceConstIterator', '_cuteContainer', '_cuteIterator', written by hand
#  on 2026-12-19 and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class QMetaContainer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaContainer: a plain Python object standing in
  front of one C++ QMetaContainer.

  C++ hands a QMetaContainer around as a copy, so every C++ QMetaContainer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaContainer that has a ritual and that Python can
  call so far, 24 names in all: 'hasInputIterator', 'hasForwardIterator',
  'hasBidirectionalIterator', 'hasRandomAccessIterator', 'hasSize', 'size',
  'canClear', 'clear', 'hasIterator', 'begin', 'end', 'destroyIterator',
  'compareIterator', 'copyIterator', 'advanceIterator', 'diffIterator',
  'hasConstIterator', 'constBegin', 'constEnd', 'destroyConstIterator',
  'compareConstIterator', 'copyConstIterator', 'advanceConstIterator',
  'diffConstIterator'. It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMetaContainer::~QMetaContainer()': the destructor: Python removes
    its C++ QMetaContainer by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 28 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QMetaContainer is created by 'QMetaContainer(...)' at once where
    it is handed a cute object, a list, a map or memory, which Qt reads as it
    is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMetaContainer back gives a copy the ritual made for
    Python, in a new cute QMetaContainer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaContainer'

  #  Qt's '~QMetaContainer()'. Naming it makes this a value class: Python
  #  owns every C++ QMetaContainer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QMetaContainerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def hasInputIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasInputIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasInputIterator
    """
    #  bool QMetaContainer::hasInputIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer16hasInputIteratorEv',
    )

  def hasForwardIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasForwardIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasForwardIterator
    """
    #  bool QMetaContainer::hasForwardIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer18hasForwardIteratorEv',
    )

  def hasBidirectionalIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasBidirectionalIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasBidirectionalIterator
    """
    #  bool QMetaContainer::hasBidirectionalIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer24hasBidirectionalIteratorEv',
    )

  def hasRandomAccessIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasRandomAccessIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasRandomAccessIterator
    """
    #  bool QMetaContainer::hasRandomAccessIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer23hasRandomAccessIteratorEv',
    )

  def hasSize(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#hasSize
    """
    #  bool QMetaContainer::hasSize() const
    return self.uglySide.call('ritual_ZNK14QMetaContainer7hasSizeEv')

  @overload(object)
  def size(self, container: object) -> int:
    """
    Calls Qt's 'qsizetype QMetaContainer::size(const void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#size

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
    """
    #  qsizetype QMetaContainer::size(const void *container) const
    container = self._memoryOf(container, None, False)
    self._cuteContainer(container, 'QMetaContainer::size')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer4sizeEPKv', container[0],
    )

  def canClear(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::canClear() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#canClear
    """
    #  bool QMetaContainer::canClear() const
    return self.uglySide.call('ritual_ZNK14QMetaContainer8canClearEv')

  def hasIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasIterator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#hasIterator
    """
    #  bool QMetaContainer::hasIterator() const
    return self.uglySide.call('ritual_ZNK14QMetaContainer11hasIteratorEv')

  @overload(object)
  def begin(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::begin(void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#begin

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void *QMetaContainer::begin(void *container) const
    container = self._memoryOf(container, None, True)
    self._cuteContainer(container, 'QMetaContainer::begin')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer5beginEPv', container[0],
    )

  @overload(object)
  def end(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::end(void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#end

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void *QMetaContainer::end(void *container) const
    container = self._memoryOf(container, None, True)
    self._cuteContainer(container, 'QMetaContainer::end')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer3endEPv', container[0],
    )

  @overload(object, object)
  def compareIterator(self, i: object, j: object) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::compareIterator(const void *i, const
    void *j) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#compareIterator

    Parameters
    ----------

    i : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    j : object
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
    #  bool QMetaContainer::compareIterator(const void *i, const void *j)
    #      const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    self._cuteIterator(i, 'QMetaContainer::compareIterator', 'i')
    self._cuteIterator(j, 'QMetaContainer::compareIterator', 'j')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer15compareIteratorEPKvS1_', i[0], j[0],
    )

  @overload(object, object)
  def diffIterator(self, i: object, j: object) -> int:
    """
    Calls Qt's 'qsizetype QMetaContainer::diffIterator(const void *i, const
    void *j) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#diffIterator

    Parameters
    ----------

    i : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    j : object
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
    #  qsizetype QMetaContainer::diffIterator(const void *i, const void *j)
    #      const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    self._cuteIterator(i, 'QMetaContainer::diffIterator', 'i')
    self._cuteIterator(j, 'QMetaContainer::diffIterator', 'j')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer12diffIteratorEPKvS1_', i[0], j[0],
    )

  def hasConstIterator(self) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::hasConstIterator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#hasConstIterator
    """
    #  bool QMetaContainer::hasConstIterator() const
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer16hasConstIteratorEv',
    )

  @overload(object)
  def constBegin(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::constBegin(const void *container)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#constBegin

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void *QMetaContainer::constBegin(const void *container) const
    container = self._memoryOf(container, None, False)
    self._cuteContainer(container, 'QMetaContainer::constBegin')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer10constBeginEPKv', container[0],
    )

  @overload(object)
  def constEnd(self, container: object) -> Optional[int]:
    """
    Calls Qt's 'void *QMetaContainer::constEnd(const void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#constEnd

    Parameters
    ----------

    container : object
      The address of a container Qt made, as an int, as 'data()' of a
      QVariant holding one gives one: Qt reads and changes it by code of its
      own without a look, so memory of Python is refused. An int is passed on
      as it is, as in C++. None is refused: Qt reads there without a look.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void *QMetaContainer::constEnd(const void *container) const
    container = self._memoryOf(container, None, False)
    self._cuteContainer(container, 'QMetaContainer::constEnd')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer8constEndEPKv', container[0],
    )

  @overload(object, object)
  def compareConstIterator(self, i: object, j: object) -> bool:
    """
    Calls Qt's 'bool QMetaContainer::compareConstIterator(const void *i,
    const void *j) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#compareConstIterator

    Parameters
    ----------

    i : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    j : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  bool QMetaContainer::compareConstIterator(const void *i, const void
    #      *j) const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    self._cuteIterator(i, 'QMetaContainer::compareConstIterator', 'i')
    self._cuteIterator(j, 'QMetaContainer::compareConstIterator', 'j')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer20compareConstIteratorEPKvS1_',
        i[0], j[0],
    )

  @overload(object, object)
  def diffConstIterator(self, i: object, j: object) -> int:
    """
    Calls Qt's 'qsizetype QMetaContainer::diffConstIterator(const void *i,
    const void *j) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#diffConstIterator

    Parameters
    ----------

    i : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    j : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  qsizetype QMetaContainer::diffConstIterator(const void *i, const void
    #      *j) const
    i = self._memoryOf(i, None, False)
    j = self._memoryOf(j, None, False)
    self._cuteIterator(i, 'QMetaContainer::diffConstIterator', 'i')
    self._cuteIterator(j, 'QMetaContainer::diffConstIterator', 'j')
    return self.uglySide.call(
        'ritual_ZNK14QMetaContainer17diffConstIteratorEPKvS1_', i[0], j[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaContainer:
    """
    Gives a new QMetaContainer made by Qt's copy constructor: a C++
    QMetaContainer of its own, which Python owns, holding what this one
    holds.
    """
    return QMetaContainer(self)

  def __deepcopy__(self, memo: dict) -> QMetaContainer:
    """As '__copy__': C++ copies a QMetaContainer whole."""
    return QMetaContainer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaContainer::QMetaContainer()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#QMetaContainer
    """
    #  QMetaContainer::QMetaContainer()
    self._noteCreation(QMetaContainer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMetaContainerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaContainer) -> None:
    """
    Calls Qt's 'QMetaContainer::QMetaContainer(const QMetaContainer &other)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#QMetaContainer

    Parameters
    ----------

    other : QMetaContainer
      Passed on as a value: Qt reads the C++ QMetaContainer, which stays
      Python's own.
    """
    #  QMetaContainer::QMetaContainer(const QMetaContainer &other)
    self._noteCreation(QMetaContainer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN14QMetaContainerC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _cuteContainer(
      given: Tuple[Optional[int], Any],
      function: str,
      name: str = 'container',
  ) -> None:
    """
    Refuses memory of Python, and None, where Qt takes a container it
    made, which it reads and changes without a look. Written by hand on
    2026-12-19 (the ledger's P186).

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave: the address, and what holds the memory.

    function : str
      The function of Qt, as 'QMetaContainer::size'.

    name : str
      The name of the parameter.

    Raises
    ------

    TypeError
      Memory of Python was given.

    ValueError
      None was given.
    """
    from . import QMetaType
    QMetaType._cuteMadeByQt(given, function, name, 'a container')

  @staticmethod
  def _cuteIterator(
      given: Tuple[Optional[int], Any],
      function: str,
      name: str = 'iterator',
      empty: bool = False,
  ) -> None:
    """
    Refuses memory of Python, and None where Qt does not look for it,
    where Qt takes an iterator it made, which it reads and changes without
    a look. Written by hand on 2026-12-19 (the ledger's P186).

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave: the address, and what holds the memory.

    function : str
      The function of Qt, as 'QMetaContainer::advanceIterator'.

    name : str
      The name of the parameter.

    empty : bool
      Whether Qt looks for None, no address, itself.

    Raises
    ------

    TypeError
      Memory of Python was given.

    ValueError
      None was given where Qt does not look for it.
    """
    from . import QMetaType
    QMetaType._cuteMadeByQt(given, function, name, 'an iterator', empty)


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

  @overload(object)
  def clear(self, container: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::clear(void *container) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#clear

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
    """
    #  void QMetaContainer::clear(void *container) const
    container = self._memoryOf(container, None, True)
    self._cuteContainer(container, 'QMetaContainer::clear')
    self.uglySide.call('ritual_ZNK14QMetaContainer5clearEPv', container[0])

  @overload(object)
  def destroyIterator(self, iterator: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::destroyIterator(const void *iterator)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#destroyIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an iterator it made: only the address
      Qt gave is taken there.
    """
    #  void QMetaContainer::destroyIterator(const void *iterator) const
    iterator = self._memoryOf(iterator, None, False)
    self._cuteIterator(
        iterator, 'QMetaContainer::destroyIterator', 'iterator', True)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer15destroyIteratorEPKv', iterator[0],
    )

  @overload(object, object)
  def copyIterator(self, target: object, source: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::copyIterator(void *target, const void
    *source) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetacontainer.html#copyIterator

    Parameters
    ----------

    target : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    source : object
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
    #  void QMetaContainer::copyIterator(void *target, const void *source)
    #      const
    target = self._memoryOf(target, None, True)
    source = self._memoryOf(source, None, False)
    self._cuteIterator(target, 'QMetaContainer::copyIterator', 'target')
    self._cuteIterator(source, 'QMetaContainer::copyIterator', 'source')
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer12copyIteratorEPvPKv',
        target[0], source[0],
    )

  @overload(object, int)
  def advanceIterator(self, iterator: object, step: int) -> None:
    """
    Calls Qt's 'void QMetaContainer::advanceIterator(void *iterator,
    qsizetype step) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#advanceIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'begin()' or 'end()'
      gives one: Qt reads and changes it by code of its own without a look,
      so memory of Python is refused. An int is passed on as it is, as in
      C++. None is refused: Qt reads there without a look.

    step : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void QMetaContainer::advanceIterator(void *iterator, qsizetype step)
    #      const
    iterator = self._memoryOf(iterator, None, True)
    self._cuteIterator(iterator, 'QMetaContainer::advanceIterator')
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer15advanceIteratorEPvx', iterator[0], step,
    )

  @overload(object)
  def destroyConstIterator(self, iterator: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::destroyConstIterator(const void
    *iterator) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#destroyConstIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an iterator it made: only the address
      Qt gave is taken there.
    """
    #  void QMetaContainer::destroyConstIterator(const void *iterator) const
    iterator = self._memoryOf(iterator, None, False)
    self._cuteIterator(
        iterator, 'QMetaContainer::destroyConstIterator', 'iterator', True)
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer20destroyConstIteratorEPKv', iterator[0],
    )

  @overload(object, object)
  def copyConstIterator(self, target: object, source: object) -> None:
    """
    Calls Qt's 'void QMetaContainer::copyConstIterator(void *target, const
    void *source) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#copyConstIterator

    Parameters
    ----------

    target : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    source : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void QMetaContainer::copyConstIterator(void *target, const void
    #      *source) const
    target = self._memoryOf(target, None, True)
    source = self._memoryOf(source, None, False)
    self._cuteIterator(target, 'QMetaContainer::copyConstIterator', 'target')
    self._cuteIterator(source, 'QMetaContainer::copyConstIterator', 'source')
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer17copyConstIteratorEPvPKv',
        target[0], source[0],
    )

  @overload(object, int)
  def advanceConstIterator(self, iterator: object, step: int) -> None:
    """
    Calls Qt's 'void QMetaContainer::advanceConstIterator(void *iterator,
    qsizetype step) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetacontainer.html#advanceConstIterator

    Parameters
    ----------

    iterator : object
      The address of an iterator Qt made, as an int, as 'constBegin()' or
      'constEnd()' gives one: Qt reads and changes it by code of its own
      without a look, so memory of Python is refused. An int is passed on as
      it is, as in C++. None is refused: Qt reads there without a look.

    step : int
      Passed on as it is.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes a container or an iterator it made:
      only the address Qt gave is taken there.

    ValueError
      None is given where Qt reads it without a look.
    """
    #  void QMetaContainer::advanceConstIterator(void *iterator, qsizetype
    #      step) const
    iterator = self._memoryOf(iterator, None, True)
    self._cuteIterator(iterator, 'QMetaContainer::advanceConstIterator')
    self.uglySide.call(
        'ritual_ZNK14QMetaContainer20advanceConstIteratorEPvx',
        iterator[0], step,
    )
