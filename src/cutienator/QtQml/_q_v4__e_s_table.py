"""
QV4::ESTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4estable_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::ESTable to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ESTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ESTable: a plain Python object standing in front
  of one C++ QV4::ESTable.

  C++ hands a QV4::ESTable around as a copy, so every C++ QV4::ESTable behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::ESTable that has a ritual and that Python can
  call so far, 11 names in all: 'markObjects', 'clear', 'set', 'has', 'get',
  'remove', 'size', 'iterate', 'removeUnmarkedKeys', 'observeShifts',
  'stopObservingShifts'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QV4::ESTable that Python can read are
  attributes, 4 in all: 'm_keys', 'm_values', 'm_size', 'm_capacity'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::ESTable::~ESTable()': the destructor: Python removes its C++
    QV4::ESTable by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::ESTable is created at the first use, not by
    'QV4::ESTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ESTable back gives a copy the ritual made for
    Python, in a new cute QV4::ESTable.
  """

  #  The classes Qt writes inside QV4::ESTable, each a class in here as in
  #  C++.

  class ShiftObserver(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::ESTable::ShiftObserver: a plain Python object
    standing in front of one C++ QV4::ESTable::ShiftObserver.

    C++ hands a QV4::ESTable::ShiftObserver around as a copy, so every C++
    QV4::ESTable::ShiftObserver behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::ESTable::ShiftObserver that has a ritual and
    that Python can call so far, 1 name in all: 'next'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::ESTable::ShiftObserver that Python can read are attributes, 1 in
    all: 'pivot'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::ESTable::ShiftObserver::~ShiftObserver()': the destructor:
      Python removes its C++ QV4::ESTable::ShiftObserver by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::ESTable::ShiftObserver is created at the first use, not by
      'QV4::ESTable::ShiftObserver(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::ESTable::ShiftObserver back gives a copy the
      ritual made for Python, in a new cute QV4::ESTable::ShiftObserver.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::ESTable::ShiftObserver'

    #  Qt's '~QV4::ESTable::ShiftObserver()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::ESTable::ShiftObserver behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47ESTable13ShiftObserverD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::ESTable::ShiftObserver, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pivot = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pivot.GET
    def _getPivot(self) -> int:
      """
      Reads Qt's data member 'uint QV4::ESTable::ShiftObserver::pivot'.
      """
      #  reads the data member uint QV4::ESTable::ShiftObserver::pivot
      return self.uglySide.call(
          'ritual_get_3QV47ESTable13ShiftObserver5pivot',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pivot.SET
    def _setPivot(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QV4::ESTable::ShiftObserver::pivot'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pivot', value, int)
      #  writes the data member uint QV4::ESTable::ShiftObserver::pivot
      self.uglySide.call(
          'ritual_set_3QV47ESTable13ShiftObserver5pivot', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ShiftObserver:
      """
      Gives a new QV4::ESTable::ShiftObserver made by Qt's copy constructor:
      a C++ QV4::ESTable::ShiftObserver of its own, which Python owns,
      holding what this one holds.
      """
      return ESTable.ShiftObserver(self)

    def __deepcopy__(self, memo: dict) -> ShiftObserver:
      """As '__copy__': C++ copies a QV4::ESTable::ShiftObserver whole."""
      return ESTable.ShiftObserver(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ESTable::ShiftObserver::ShiftObserver()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-estable-shiftobserver.html#ShiftObserver
      """
      #  QV4::ESTable::ShiftObserver::ShiftObserver()
      self._noteCreation(ESTable.ShiftObserver, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47ESTable13ShiftObserverC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: ESTable.ShiftObserver) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ESTable::ShiftObserver::ShiftObserver(const
      QV4::ESTable::ShiftObserver &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-estable-shiftobserver.html#ShiftObserver

      Parameters
      ----------

      other : ESTable.ShiftObserver
        Passed on as a value: Qt reads the C++ QV4::ESTable::ShiftObserver,
        which stays Python's own.
      """
      #  QV4::ESTable::ShiftObserver::ShiftObserver(const
      #      QV4::ESTable::ShiftObserver &other)
      self._noteCreation(ESTable.ShiftObserver, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47ESTable13ShiftObserverC1ERKS1_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def next(self) -> None:
      """
      Calls Qt's 'void QV4::ESTable::ShiftObserver::next()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-estable-shiftobserver.html#next
      """
      #  void QV4::ESTable::ShiftObserver::next()
      self.uglySide.call('ritual_ZN3QV47ESTable13ShiftObserver4nextEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ESTable'

  #  Qt's '~QV4::ESTable()'. Naming it makes this a value class: Python owns
  #  every C++ QV4::ESTable behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV47ESTableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ESTable, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_keys = Field()
  m_values = Field()
  m_size = Field()
  m_capacity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keys.GET
  def _getM_keys(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::ESTable::m_keys'.
    """
    #  reads the data member Value * QV4::ESTable::m_keys
    address = self.uglySide.call('ritual_get_3QV47ESTable6m_keys')
    return QV4.Value._cuteAt(address)

  @m_values.GET
  def _getM_values(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::ESTable::m_values'.
    """
    #  reads the data member Value * QV4::ESTable::m_values
    address = self.uglySide.call('ritual_get_3QV47ESTable8m_values')
    return QV4.Value._cuteAt(address)

  @m_size.GET
  def _getM_size(self) -> int:
    """
    Reads Qt's data member 'uint QV4::ESTable::m_size'.
    """
    #  reads the data member uint QV4::ESTable::m_size
    return self.uglySide.call('ritual_get_3QV47ESTable6m_size')

  @m_capacity.GET
  def _getM_capacity(self) -> int:
    """
    Reads Qt's data member 'uint QV4::ESTable::m_capacity'.
    """
    #  reads the data member uint QV4::ESTable::m_capacity
    return self.uglySide.call('ritual_get_3QV47ESTable10m_capacity')

  @overload(WAIT['QV4.Value'])
  def has(self, k: QV4.Value) -> bool:
    """
    Calls Qt's 'bool QV4::ESTable::has(const Value &k) const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#has

    Parameters
    ----------

    k : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  bool QV4::ESTable::has(const Value &k) const
    return self.uglySide.call(
        'ritual_ZNK3QV47ESTable3hasERKNS_5ValueE', self._valueOf(k),
    )

  @overload(WAIT['QV4.Value'])
  def get(self, k: QV4.Value) -> Tuple[int, bool]:
    """
    Calls Qt's 'ReturnedValue QV4::ESTable::get(const Value &k, bool
    *hasValue) const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#get

    Parameters
    ----------

    k : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'hasValue'.
    """
    #  ReturnedValue QV4::ESTable::get(const Value &k, bool *hasValue) const
    hasValue = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK3QV47ESTable3getERKNS_5ValueEPb',
        self._valueOf(k), ctypes.addressof(hasValue),
    )
    return given, hasValue.value

  def size(self) -> int:
    """
    Calls Qt's 'uint QV4::ESTable::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#size
    """
    #  uint QV4::ESTable::size() const
    return self.uglySide.call('ritual_ZNK3QV47ESTable4sizeEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_keys.SET
  def _setM_keys(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::ESTable::m_keys'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('m_keys', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::ESTable::m_keys
    self.uglySide.call(
        'ritual_set_3QV47ESTable6m_keys', self._addressOf(value),
    )

  @m_values.SET
  def _setM_values(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::ESTable::m_values'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('m_values', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::ESTable::m_values
    self.uglySide.call(
        'ritual_set_3QV47ESTable8m_values', self._addressOf(value),
    )

  @m_size.SET
  def _setM_size(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::ESTable::m_size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_size', value, int)
    #  writes the data member uint QV4::ESTable::m_size
    self.uglySide.call('ritual_set_3QV47ESTable6m_size', value)

  @m_capacity.SET
  def _setM_capacity(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::ESTable::m_capacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_capacity', value, int)
    #  writes the data member uint QV4::ESTable::m_capacity
    self.uglySide.call('ritual_set_3QV47ESTable10m_capacity', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ESTable:
    """
    Gives a new QV4::ESTable made by Qt's copy constructor: a C++
    QV4::ESTable of its own, which Python owns, holding what this one holds.
    """
    return ESTable(self)

  def __deepcopy__(self, memo: dict) -> ESTable:
    """As '__copy__': C++ copies a QV4::ESTable whole."""
    return ESTable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::ESTable::ESTable()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#ESTable
    """
    #  QV4::ESTable::ESTable()
    self._noteCreation(ESTable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV47ESTableC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ESTable) -> None:
    """
    Notes what was given, for Qt's 'QV4::ESTable::ESTable(const QV4::ESTable
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#ESTable

    Parameters
    ----------

    other : ESTable
      Passed on as a value: Qt reads the C++ QV4::ESTable, which stays
      Python's own.
    """
    #  QV4::ESTable::ESTable(const QV4::ESTable &other)
    self._noteCreation(ESTable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV47ESTableC1ERKS0_', self._valueOf(other),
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

  @overload(WAIT['QV4.MarkStack'], bool)
  @overload(NoneType, bool)
  def markObjects(self, s: Optional[QV4.MarkStack], isWeakMap: bool) -> None:
    """
    Calls Qt's 'void QV4::ESTable::markObjects(MarkStack *s, bool
    isWeakMap)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#markObjects

    Parameters
    ----------

    s : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isWeakMap : bool
      Passed on as it is.
    """
    #  void QV4::ESTable::markObjects(MarkStack *s, bool isWeakMap)
    self.uglySide.call(
        'ritual_ZN3QV47ESTable11markObjectsEPNS_9MarkStackEb',
        self._addressOf(s), isWeakMap,
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QV4::ESTable::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#clear
    """
    #  void QV4::ESTable::clear()
    self.uglySide.call('ritual_ZN3QV47ESTable5clearEv')

  @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
  def set(self, k: QV4.Value, v: QV4.Value) -> None:
    """
    Calls Qt's 'void QV4::ESTable::set(const Value &k, const Value &v)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#set

    Parameters
    ----------

    k : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    v : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  void QV4::ESTable::set(const Value &k, const Value &v)
    self.uglySide.call(
        'ritual_ZN3QV47ESTable3setERKNS_5ValueES3_',
        self._valueOf(k), self._valueOf(v),
    )

  @overload(WAIT['QV4.Value'])
  def remove(self, k: QV4.Value) -> bool:
    """
    Calls Qt's 'bool QV4::ESTable::remove(const Value &k)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#remove

    Parameters
    ----------

    k : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  bool QV4::ESTable::remove(const Value &k)
    return self.uglySide.call(
        'ritual_ZN3QV47ESTable6removeERKNS_5ValueE', self._valueOf(k),
    )

  @overload(int, WAIT['QV4.Value'], WAIT['QV4.Value'])
  @overload(int, WAIT['QV4.Value'], NoneType)
  @overload(int, NoneType, WAIT['QV4.Value'])
  @overload(int, NoneType, NoneType)
  def iterate(
      self,
      idx: int,
      k: Optional[QV4.Value],
      v: Optional[QV4.Value],
  ) -> None:
    """
    Calls Qt's 'void QV4::ESTable::iterate(uint idx, Value *k, Value *v)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#iterate

    Parameters
    ----------

    idx : int
      Passed on as it is.

    k : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    v : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::ESTable::iterate(uint idx, Value *k, Value *v)
    self.uglySide.call(
        'ritual_ZN3QV47ESTable7iterateEjPNS_5ValueES2_',
        idx, self._addressOf(k), self._addressOf(v),
    )

  def removeUnmarkedKeys(self) -> None:
    """
    Calls Qt's 'void QV4::ESTable::removeUnmarkedKeys()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-estable.html#removeUnmarkedKeys
    """
    #  void QV4::ESTable::removeUnmarkedKeys()
    self.uglySide.call('ritual_ZN3QV47ESTable18removeUnmarkedKeysEv')

  @overload(ShiftObserver)
  def observeShifts(self, observer: ShiftObserver) -> None:
    """
    Calls Qt's 'void QV4::ESTable::observeShifts(ShiftObserver &observer)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-estable.html#observeShifts

    Parameters
    ----------

    observer : ShiftObserver
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QV4::ESTable::observeShifts(ShiftObserver &observer)
    self.uglySide.call(
        'ritual_ZN3QV47ESTable13observeShiftsERNS0_13ShiftObserverE',
        self._addressOf(observer),
    )

  @overload(ShiftObserver)
  def stopObservingShifts(self, observer: ShiftObserver) -> None:
    """
    Calls Qt's 'void QV4::ESTable::stopObservingShifts(ShiftObserver
    &observer)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-estable.html#stopObservingShifts

    Parameters
    ----------

    observer : ShiftObserver
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QV4::ESTable::stopObservingShifts(ShiftObserver &observer)
    self.uglySide.call(
        'ritual_ZN3QV47ESTable19stopObservingShiftsERNS0_13ShiftObserverE',
        self._addressOf(observer),
    )
