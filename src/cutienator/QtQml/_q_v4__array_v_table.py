"""
QV4::ArrayVTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4arraydata_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::ArrayVTable to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class ArrayVTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ArrayVTable: a plain Python object standing in
  front of one C++ QV4::ArrayVTable.

  C++ hands a QV4::ArrayVTable around as a copy, so every C++
  QV4::ArrayVTable behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::ArrayVTable yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QV4::ArrayVTable that Python
  can read are attributes, 12 in all: 'vTable', 'type', 'reallocate', 'get',
  'put', 'putArray', 'del_', 'setAttribute', 'push_front', 'pop_front',
  'truncate', 'length'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::ArrayVTable::~ArrayVTable()': the destructor: Python removes
    its C++ QV4::ArrayVTable by it, and has no other use for it.
  - Qt's 'writes the data member Heap::ArrayData *(*)(Object *, uint, bool)
    QV4::ArrayVTable::reallocate': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member ReturnedValue (*)(const Heap::ArrayData *,
    uint) QV4::ArrayVTable::get': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member bool (*)(Object *, uint, const Value &)
    QV4::ArrayVTable::put': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member bool (*)(Object *, uint, const Value *,
    uint) QV4::ArrayVTable::putArray': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member bool (*)(Object *, uint)
    QV4::ArrayVTable::del': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member void (*)(Object *, uint, PropertyAttributes)
    QV4::ArrayVTable::setAttribute': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void (*)(Object *, const Value *, uint)
    QV4::ArrayVTable::push_front': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member ReturnedValue (*)(Object *)
    QV4::ArrayVTable::pop_front': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member uint (*)(Object *, uint)
    QV4::ArrayVTable::truncate': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member uint (*)(const Heap::ArrayData *)
    QV4::ArrayVTable::length': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QV4::ArrayVTable is created at the first use, not by
    'QV4::ArrayVTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ArrayVTable back gives a copy the ritual made
    for Python, in a new cute QV4::ArrayVTable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ArrayVTable'

  #  Qt's '~QV4::ArrayVTable()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::ArrayVTable behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN3QV411ArrayVTableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ArrayVTable, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  vTable = Field()
  type = Field()
  reallocate = Field()
  get = Field()
  put = Field()
  putArray = Field()
  del_ = Field()
  setAttribute = Field()
  push_front = Field()
  pop_front = Field()
  truncate = Field()
  length = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @vTable.GET
  def _getVTable(self) -> QV4.VTable:
    """
    Reads Qt's data member 'QV4::VTable QV4::ArrayVTable::vTable' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QV4::ArrayVTable. It keeps this object alive while it is
    held.
    """
    #  reads the data member VTable QV4::ArrayVTable::vTable
    address = self.uglySide.call('ritual_get_3QV411ArrayVTable6vTable')
    return QV4.VTable._cuteInside(address, self)

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'uint QV4::ArrayVTable::type'.
    """
    #  reads the data member uint QV4::ArrayVTable::type
    return self.uglySide.call('ritual_get_3QV411ArrayVTable4type')

  @reallocate.GET
  def _getReallocate(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::ArrayData *(*)(QV4::Object *, uint,
    bool) QV4::ArrayVTable::reallocate'.
    """
    #  reads the data member Heap::ArrayData *(*)(Object *, uint, bool)
    #      QV4::ArrayVTable::reallocate
    return self.uglySide.call('ritual_get_3QV411ArrayVTable10reallocate')

  @get.GET
  def _getGet(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::ReturnedValue (*)(const QV4::Heap::ArrayData
    *, uint) QV4::ArrayVTable::get'.
    """
    #  reads the data member ReturnedValue (*)(const Heap::ArrayData *, uint)
    #      QV4::ArrayVTable::get
    return self.uglySide.call('ritual_get_3QV411ArrayVTable3get')

  @put.GET
  def _getPut(self) -> Optional[int]:
    """
    Reads Qt's data member 'bool (*)(QV4::Object *, uint, const QV4::Value &)
    QV4::ArrayVTable::put'.
    """
    #  reads the data member bool (*)(Object *, uint, const Value &)
    #      QV4::ArrayVTable::put
    return self.uglySide.call('ritual_get_3QV411ArrayVTable3put')

  @putArray.GET
  def _getPutArray(self) -> Optional[int]:
    """
    Reads Qt's data member 'bool (*)(QV4::Object *, uint, const QV4::Value *,
    uint) QV4::ArrayVTable::putArray'.
    """
    #  reads the data member bool (*)(Object *, uint, const Value *, uint)
    #      QV4::ArrayVTable::putArray
    return self.uglySide.call('ritual_get_3QV411ArrayVTable8putArray')

  @del_.GET
  def _getDel_(self) -> Optional[int]:
    """
    Reads Qt's data member 'bool (*)(QV4::Object *, uint)
    QV4::ArrayVTable::del'.
    """
    #  reads the data member bool (*)(Object *, uint) QV4::ArrayVTable::del
    return self.uglySide.call('ritual_get_3QV411ArrayVTable3del')

  @setAttribute.GET
  def _getSetAttribute(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(QV4::Object *, uint,
    QV4::PropertyAttributes) QV4::ArrayVTable::setAttribute'.
    """
    #  reads the data member void (*)(Object *, uint, PropertyAttributes)
    #      QV4::ArrayVTable::setAttribute
    return self.uglySide.call('ritual_get_3QV411ArrayVTable12setAttribute')

  @push_front.GET
  def _getPush_front(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(QV4::Object *, const QV4::Value *, uint)
    QV4::ArrayVTable::push_front'.
    """
    #  reads the data member void (*)(Object *, const Value *, uint)
    #      QV4::ArrayVTable::push_front
    return self.uglySide.call('ritual_get_3QV411ArrayVTable10push_front')

  @pop_front.GET
  def _getPop_front(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::ReturnedValue (*)(QV4::Object *)
    QV4::ArrayVTable::pop_front'.
    """
    #  reads the data member ReturnedValue (*)(Object *)
    #      QV4::ArrayVTable::pop_front
    return self.uglySide.call('ritual_get_3QV411ArrayVTable9pop_front')

  @truncate.GET
  def _getTruncate(self) -> Optional[int]:
    """
    Reads Qt's data member 'uint (*)(QV4::Object *, uint)
    QV4::ArrayVTable::truncate'.
    """
    #  reads the data member uint (*)(Object *, uint)
    #      QV4::ArrayVTable::truncate
    return self.uglySide.call('ritual_get_3QV411ArrayVTable8truncate')

  @length.GET
  def _getLength(self) -> Optional[int]:
    """
    Reads Qt's data member 'uint (*)(const QV4::Heap::ArrayData *)
    QV4::ArrayVTable::length'.
    """
    #  reads the data member uint (*)(const Heap::ArrayData *)
    #      QV4::ArrayVTable::length
    return self.uglySide.call('ritual_get_3QV411ArrayVTable6length')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QV4::ArrayVTable::type'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member uint QV4::ArrayVTable::type
    self.uglySide.call('ritual_set_3QV411ArrayVTable4type', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ArrayVTable:
    """
    Gives a new QV4::ArrayVTable made by Qt's copy constructor: a C++
    QV4::ArrayVTable of its own, which Python owns, holding what this one
    holds.
    """
    return ArrayVTable(self)

  def __deepcopy__(self, memo: dict) -> ArrayVTable:
    """As '__copy__': C++ copies a QV4::ArrayVTable whole."""
    return ArrayVTable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: ArrayVTable) -> None:
    """
    Notes what was given, for Qt's 'QV4::ArrayVTable::ArrayVTable(const
    QV4::ArrayVTable &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-arrayvtable.html#ArrayVTable

    Parameters
    ----------

    other : ArrayVTable
      Passed on as a value: Qt reads the C++ QV4::ArrayVTable, which stays
      Python's own.
    """
    #  QV4::ArrayVTable::ArrayVTable(const QV4::ArrayVTable &other)
    self._noteCreation(ArrayVTable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411ArrayVTableC1ERKS0_', self._valueOf(other),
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
