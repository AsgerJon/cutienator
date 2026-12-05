"""
QV4::ScopedValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4scopedvalue_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::ScopedValue to be private: it declares the class in a header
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
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScopedValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::ScopedValue: a plain Python object standing in
  front of one C++ QV4::ScopedValue.

  C++ hands a QV4::ScopedValue around as a copy, so every C++
  QV4::ScopedValue behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::ScopedValue yet. It can be made from Python, in 6
  ways; see '__init__'. The data members of Qt's QV4::ScopedValue that Python
  can read are attributes, 1 in all: 'ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::ScopedValue::ScopedValue(ScopedValue &&a0)': takes a type
    Python has no way to hand over yet.
  - Qt's 'ScopedValue &QV4::ScopedValue::operator=(const Value &v)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'ScopedValue &QV4::ScopedValue::operator=(Heap::Base *o)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'ScopedValue &QV4::ScopedValue::operator=(Managed *m)': assignment:
    Python binds a name and has no operator for it.
  - Qt's 'ScopedValue &QV4::ScopedValue::operator=(const ReturnedValue &v)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'ScopedValue &QV4::ScopedValue::operator=(const ScopedValue
    &other)': assignment: Python binds a name and has no operator for it.
  - Qt's 'Value *QV4::ScopedValue::operator->()': an operator Python has no
    name for.
  - Qt's 'const Value *QV4::ScopedValue::operator->() const': an operator
    Python has no name for.
  - Qt's 'Value *QV4::ScopedValue::operator QV4::Value *()': an operator
    Python has no name for.
  - Qt's 'const Value &QV4::ScopedValue::operator const QV4::Value &()
    const': an operator Python has no name for.
  - Qt's 'QV4::ScopedValue::~ScopedValue()': the destructor: Python removes
    its C++ QV4::ScopedValue by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::ScopedValue is created at the first use, not by
    'QV4::ScopedValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::ScopedValue back gives a copy the ritual made
    for Python, in a new cute QV4::ScopedValue.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ScopedValue'

  #  What C++ makes a QV4::ScopedValue of, unasked, where a QV4::ScopedValue
  #  is taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QV4::ScopedValue is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.Scope',)

  #  Qt's '~QV4::ScopedValue()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::ScopedValue behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN3QV411ScopedValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ScopedValue, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.GET
  def _getPtr(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::ScopedValue::ptr'.
    """
    #  reads the data member Value * QV4::ScopedValue::ptr
    address = self.uglySide.call('ritual_get_3QV411ScopedValue3ptr')
    return QV4.Value._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ptr.SET
  def _setPtr(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::ScopedValue::ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('ptr', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::ScopedValue::ptr
    self.uglySide.call(
        'ritual_set_3QV411ScopedValue3ptr', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScopedValue:
    """
    Gives a new QV4::ScopedValue made by Qt's copy constructor: a C++
    QV4::ScopedValue of its own, which Python owns, holding what this one
    holds.
    """
    return ScopedValue(self)

  def __deepcopy__(self, memo: dict) -> ScopedValue:
    """As '__copy__': C++ copies a QV4::ScopedValue whole."""
    return ScopedValue(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: ScopedValue) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedValue::ScopedValue(const
    ScopedValue &a0)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-scopedvalue.html#ScopedValue

    Parameters
    ----------

    a0 : ScopedValue
      Passed on as a value: Qt reads the C++ QV4::ScopedValue, which stays
      Python's own.
    """
    #  QV4::ScopedValue::ScopedValue(const ScopedValue &a0)
    self._noteCreation(ScopedValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411ScopedValueC1ERKS0_', self._valueOf(a0),
    ))

  @overload(WAIT['QV4.Scope'])
  def __init__(self, scope: QV4.Scope) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedValue::ScopedValue(const Scope
    &scope)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-scopedvalue.html#ScopedValue

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QV4::ScopedValue::ScopedValue(const Scope &scope)
    self._noteCreation(ScopedValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411ScopedValueC1ERKNS_5ScopeE',
        self._addressOf(scope),
    ))

  @overload(WAIT['QV4.Scope'], WAIT['QV4.Value'])
  def __init__(self, scope: QV4.Scope, v: QV4.Value) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedValue::ScopedValue(const Scope
    &scope, const Value &v)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-scopedvalue.html#ScopedValue

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    v : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  QV4::ScopedValue::ScopedValue(const Scope &scope, const Value &v)
    self._noteCreation(ScopedValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411ScopedValueC1ERKNS_5ScopeERKNS_5ValueE',
        self._addressOf(scope), self._valueOf(v),
    ))

  @overload(WAIT['QV4.Scope'], WAIT['QV4.Heap.Base'])
  @overload(WAIT['QV4.Scope'], NoneType)
  def __init__(self, scope: QV4.Scope, o: Optional[QV4.Heap.Base]) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedValue::ScopedValue(const Scope
    &scope, Heap::Base *o)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-scopedvalue.html#ScopedValue

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    o : Optional[QV4.Heap.Base]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::ScopedValue::ScopedValue(const Scope &scope, Heap::Base *o)
    self._noteCreation(ScopedValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411ScopedValueC1ERKNS_5ScopeEPNS_4Heap4BaseE',
        self._addressOf(scope), self._addressOf(o),
    ))

  @overload(WAIT['QV4.Scope'], WAIT['QV4.Managed'])
  def __init__(self, scope: QV4.Scope, m: Optional[QV4.Managed]) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedValue::ScopedValue(const Scope
    &scope, Managed *m)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-scopedvalue.html#ScopedValue

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    m : Optional[QV4.Managed]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::ScopedValue::ScopedValue(const Scope &scope, Managed *m)
    self._noteCreation(ScopedValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411ScopedValueC1ERKNS_5ScopeEPNS_7ManagedE',
        self._addressOf(scope), self._addressOf(m),
    ))

  @overload(WAIT['QV4.Scope'], int)
  def __init__(self, scope: QV4.Scope, v: int) -> None:
    """
    Notes what was given, for Qt's 'QV4::ScopedValue::ScopedValue(const Scope
    &scope, const ReturnedValue &v)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-scopedvalue.html#ScopedValue

    Parameters
    ----------

    scope : QV4.Scope
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    v : int
      Passed on as it is.
    """
    #  QV4::ScopedValue::ScopedValue(const Scope &scope, const ReturnedValue
    #      &v)
    self._noteCreation(ScopedValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV411ScopedValueC1ERKNS_5ScopeERKy',
        self._addressOf(scope), v,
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
