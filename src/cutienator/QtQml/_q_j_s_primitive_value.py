"""
QJSPrimitiveValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost, save
#  'to', written by hand on 2026-12-06, and '__init__', written by hand on
#  2026-12-19, and '__init__', '__radd__', '__rsub__', '__rmul__',
#  '__rtruediv__', '__rmod__', written by hand on 2026-12-22, and '__doc__',
#  written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, CuteSpace, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QMetaType, QVariant
  from . import QJSPrimitiveNull, QJSPrimitiveUndefined
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QJSPrimitiveNull = WAIT['QJSPrimitiveNull']
  QJSPrimitiveUndefined = WAIT['QJSPrimitiveUndefined']
  QMetaType = WAIT['QMetaType']
  QVariant = WAIT['QVariant']


class QJSPrimitiveValue(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QJSPrimitiveValue: a plain Python object standing in
  front of one C++ QJSPrimitiveValue.

  C++ hands a QJSPrimitiveValue around as a copy, so every C++
  QJSPrimitiveValue behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QJSPrimitiveValue that has a ritual and that Python
  can call so far, 24 names in all: 'type', 'metaType', 'data', 'constData',
  'toBoolean', 'toInteger', 'toDouble', 'toString', 'toVariant', '__add__',
  '__sub__', '__mul__', '__truediv__', '__mod__', '__pos__', '__neg__',
  'strictlyEquals', 'equals', '__eq__', '__ne__', '__lt__', '__gt__',
  '__le__', '__ge__'. It can be made from Python, in 11 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const void *QJSPrimitiveValue::data() const': takes in Python what
    'void *QJSPrimitiveValue::data()' takes.
  - Qt's 'QJSPrimitiveValue &QJSPrimitiveValue::operator++()': an operator
    Python has no name for.
  - Qt's 'QJSPrimitiveValue QJSPrimitiveValue::operator++(int a0)': an
    operator Python has no name for.
  - Qt's 'QJSPrimitiveValue &QJSPrimitiveValue::operator--()': an operator
    Python has no name for.
  - Qt's 'QJSPrimitiveValue QJSPrimitiveValue::operator--(int a0)': an
    operator Python has no name for.
  - Qt's 'QJSPrimitiveValue::~QJSPrimitiveValue()': the destructor: Python
    removes its C++ QJSPrimitiveValue by it, and has no other use for it.

  What has no ritual
  ------------------

  4 of the 53 functions Qt declares: 3 a template; 1 forbidden.

  What to expect
  --------------

  - The C++ QJSPrimitiveValue is created at the first use, not by
    'QJSPrimitiveValue(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QJSPrimitiveValue back gives a copy the ritual made
    for Python, in a new cute QJSPrimitiveValue.
  - Qt's template choosing a type at the call, 'to', is written by hand:
    the type is an argument, as 'to<QJSPrimitiveValue::Integer>()' is
    'to(QJSPrimitiveValue.Type.Integer)'.
  - What C++ makes a QJSPrimitiveValue of by itself, a number or a text,
    stands on either side of '+', '-', '*', '/', '%' and of '<', '>', '<=',
    '>=', as in '1 - value'; but a text on the left of '%' is what Python
    writes the value into. '==' makes nothing of it; 'equals' does.
  """

  #  The enums Qt writes inside QJSPrimitiveValue, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'QJSPrimitiveValue::Type' of Qt, with the 6 names Qt gives in
    it.
    """

    Undefined = Kee[int](0)
    Null = Kee[int](1)
    Boolean = Kee[int](2)
    Integer = Kee[int](3)
    Double = Kee[int](4)
    String = Kee[int](5)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QJSPrimitiveValue'

  #  What C++ makes a QJSPrimitiveValue of, unasked, where a
  #  QJSPrimitiveValue is taken: the one argument of each constructor Qt does
  #  not declare 'explicit'. A call given one of these where a
  #  QJSPrimitiveValue is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = (
      'QJSPrimitiveUndefined', 'QJSPrimitiveNull', 'bool', 'int', 'float',
      'str',
  )

  #  Qt's '~QJSPrimitiveValue()'. Naming it makes this a value class: Python
  #  owns every C++ QJSPrimitiveValue behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QJSPrimitiveValueD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def type(self) -> Type:
    """
    Calls Qt's 'Type QJSPrimitiveValue::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QJSPrimitiveValue::type() const
    return QJSPrimitiveValue.Type(self.uglySide.call(
        'ritual_ZNK17QJSPrimitiveValue4typeEv',
    ))

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QJSPrimitiveValue::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QJSPrimitiveValue::metaType() const
    address = self.uglySide.call('ritual_ZNK17QJSPrimitiveValue8metaTypeEv')
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def constData(self) -> Optional[int]:
    """
    Calls Qt's 'const void *QJSPrimitiveValue::constData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#constData

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const void *', as a number; None when Qt
      gave back no address.
    """
    #  const void *QJSPrimitiveValue::constData() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue9constDataEv')

  def toBoolean(self) -> bool:
    """
    Calls Qt's 'bool QJSPrimitiveValue::toBoolean() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#toBoolean
    """
    #  bool QJSPrimitiveValue::toBoolean() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue9toBooleanEv')

  def toInteger(self) -> int:
    """
    Calls Qt's 'int QJSPrimitiveValue::toInteger() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#toInteger
    """
    #  int QJSPrimitiveValue::toInteger() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue9toIntegerEv')

  def toDouble(self) -> float:
    """
    Calls Qt's 'double QJSPrimitiveValue::toDouble() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#toDouble
    """
    #  double QJSPrimitiveValue::toDouble() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue8toDoubleEv')

  def toString(self) -> str:
    """
    Calls Qt's 'QString QJSPrimitiveValue::toString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#toString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJSPrimitiveValue::toString() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue8toStringEv')

  def toVariant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QJSPrimitiveValue::toVariant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#toVariant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QJSPrimitiveValue::toVariant() const
    address = self.uglySide.call('ritual_ZNK17QJSPrimitiveValue9toVariantEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  @overload(THIS)
  def strictlyEquals(self, other: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool QJSPrimitiveValue::strictlyEquals(const
    QJSPrimitiveValue &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#strictlyEquals

    Parameters
    ----------

    other : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool QJSPrimitiveValue::strictlyEquals(const QJSPrimitiveValue &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QJSPrimitiveValue14strictlyEqualsERKS_',
        self._valueOf(other),
    )

  @overload(THIS)
  def equals(self, other: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool QJSPrimitiveValue::equals(const QJSPrimitiveValue
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#equals

    Parameters
    ----------

    other : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool QJSPrimitiveValue::equals(const QJSPrimitiveValue &other) const
    return self.uglySide.call(
        'ritual_ZNK17QJSPrimitiveValue6equalsERKS_', self._valueOf(other),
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

  def __copy__(self) -> QJSPrimitiveValue:
    """
    Gives a new QJSPrimitiveValue made by Qt's copy constructor: a C++
    QJSPrimitiveValue of its own, which Python owns, holding what this one
    holds.
    """
    return QJSPrimitiveValue(self)

  def __deepcopy__(self, memo: dict) -> QJSPrimitiveValue:
    """As '__copy__': C++ copies a QJSPrimitiveValue whole."""
    return QJSPrimitiveValue(self)

  @overload(THIS)
  def __add__(self, rhs: QJSPrimitiveValue) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue operator+(const QJSPrimitiveValue &lhs,
    const QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator+

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue operator+(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZplRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )
    return QJSPrimitiveValue._cuteOwning(address)

  @overload.fallback
  def __add__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __sub__(self, rhs: QJSPrimitiveValue) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue operator-(const QJSPrimitiveValue &lhs,
    const QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator-

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue operator-(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZmiRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )
    return QJSPrimitiveValue._cuteOwning(address)

  @overload.fallback
  def __sub__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __mul__(self, rhs: QJSPrimitiveValue) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue operator*(const QJSPrimitiveValue &lhs,
    const QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator*

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue operator*(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZmlRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )
    return QJSPrimitiveValue._cuteOwning(address)

  @overload.fallback
  def __mul__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __truediv__(self, rhs: QJSPrimitiveValue) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue operator/(const QJSPrimitiveValue &lhs,
    const QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator/

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue operator/(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZdvRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )
    return QJSPrimitiveValue._cuteOwning(address)

  @overload.fallback
  def __truediv__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __mod__(self, rhs: QJSPrimitiveValue) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue operator%(const QJSPrimitiveValue &lhs,
    const QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator%

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue operator%(const QJSPrimitiveValue &lhs, const
    #      QJSPrimitiveValue &rhs)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZrmRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )
    return QJSPrimitiveValue._cuteOwning(address)

  @overload.fallback
  def __mod__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  def __radd__(self, lhs: object) -> object:
    """
    The same as '__add__' with something else on the left, which C++
    makes a QJSPrimitiveValue of by itself: '1 + value'. Written by
    hand on 2026-12-22.
    """
    left = CuteSpace._fitImplicit(QJSPrimitiveValue, lhs)
    return NotImplemented if left is None else left[0] + self

  def __rsub__(self, lhs: object) -> object:
    """
    The same as '__sub__' with something else on the left, which C++
    makes a QJSPrimitiveValue of by itself: '1 - value'. Written by
    hand on 2026-12-22.
    """
    left = CuteSpace._fitImplicit(QJSPrimitiveValue, lhs)
    return NotImplemented if left is None else left[0] - self

  def __rmul__(self, lhs: object) -> object:
    """
    The same as '__mul__' with something else on the left, which C++
    makes a QJSPrimitiveValue of by itself: '1 * value'. Written by
    hand on 2026-12-22.
    """
    left = CuteSpace._fitImplicit(QJSPrimitiveValue, lhs)
    return NotImplemented if left is None else left[0] * self

  def __rtruediv__(self, lhs: object) -> object:
    """
    The same as '__truediv__' with something else on the left, which C++
    makes a QJSPrimitiveValue of by itself: '1 / value'. Written by
    hand on 2026-12-22.
    """
    left = CuteSpace._fitImplicit(QJSPrimitiveValue, lhs)
    return NotImplemented if left is None else left[0] / self

  def __rmod__(self, lhs: object) -> object:
    """
    The same as '__mod__' with something else on the left, which C++
    makes a QJSPrimitiveValue of by itself: '1 % value'. Written by
    hand on 2026-12-22.
    """
    left = CuteSpace._fitImplicit(QJSPrimitiveValue, lhs)
    return NotImplemented if left is None else left[0] % self

  def __pos__(self) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue QJSPrimitiveValue::operator+()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator+

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue QJSPrimitiveValue::operator+()
    address = self.uglySide.call('ritual_ZN17QJSPrimitiveValuepsEv')
    return QJSPrimitiveValue._cuteOwning(address)

  def __neg__(self) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue QJSPrimitiveValue::operator-()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator-

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue QJSPrimitiveValue::operator-()
    address = self.uglySide.call('ritual_ZN17QJSPrimitiveValuengEv')
    return QJSPrimitiveValue._cuteOwning(address)

  @overload(THIS)
  def __eq__(self, rhs: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool operator==(const QJSPrimitiveValue &lhs, const
    QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator==

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool operator==(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZeqRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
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
  def __ne__(self, rhs: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool operator!=(const QJSPrimitiveValue &lhs, const
    QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator!=

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool operator!=(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZneRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool operator<(const QJSPrimitiveValue &lhs, const
    QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator<

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool operator<(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZltRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool operator>(const QJSPrimitiveValue &lhs, const
    QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator>

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool operator>(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZgtRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool operator<=(const QJSPrimitiveValue &lhs, const
    QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator<=

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool operator<=(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZleRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool operator>=(const QJSPrimitiveValue &lhs, const
    QJSPrimitiveValue &rhs)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#operator>=

    Parameters
    ----------

    rhs : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool operator>=(const QJSPrimitiveValue &lhs, const QJSPrimitiveValue
    #      &rhs)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZgeRK17QJSPrimitiveValueS1_',
        CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QJSPrimitiveValue::QJSPrimitiveValue()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue()
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1Ev',
    ))

  @overload(QJSPrimitiveUndefined)
  def __init__(self, undefined: QJSPrimitiveUndefined) -> None:
    """
    Calls Qt's 'QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveUndefined
    undefined)' at once, as C++ does: Qt reads what it is handed as it is
    now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    undefined : QJSPrimitiveUndefined
      Passed on as a value: Qt reads the C++ QJSPrimitiveUndefined, which
      stays Python's own.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveUndefined undefined)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1E21QJSPrimitiveUndefined',
        self._valueOf(undefined),
    ))
    self._getUglySide()

  @overload(QJSPrimitiveNull)
  def __init__(self, null: QJSPrimitiveNull) -> None:
    """
    Calls Qt's 'QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveNull null)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    null : QJSPrimitiveNull
      Passed on as a value: Qt reads the C++ QJSPrimitiveNull, which stays
      Python's own.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveNull null)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1E16QJSPrimitiveNull',
        self._valueOf(null),
    ))
    self._getUglySide()

  @overload(bool)
  def __init__(self, value: bool) -> None:
    """
    Notes what was given, for Qt's 'QJSPrimitiveValue::QJSPrimitiveValue(bool
    value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(bool value)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1Eb', value,
    ))

  @overload(int)
  def __init__(self, value: int) -> None:
    """
    Notes what was given, for Qt's 'QJSPrimitiveValue::QJSPrimitiveValue(int
    value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(int value)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1Ei', value,
    ))

  @overload(float)
  def __init__(self, value: float) -> None:
    """
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(double value)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    value : float
      Passed on as it is.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(double value)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1Ed', value,
    ))

  @overload(str)
  def __init__(self, string: str) -> None:
    """
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(QString string)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(QString string)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1E7QString', string,
    ))

  @overload(QMetaType)
  def __init__(self, type: QMetaType) -> None:
    """
    Calls Qt's 'QJSPrimitiveValue::QJSPrimitiveValue(QMetaType type)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(QMetaType type)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1E9QMetaType',
        self._valueOf(type),
    ))
    self._getUglySide()

  @overload(QVariant)
  def __init__(self, variant: QVariant) -> None:
    """
    Calls Qt's 'QJSPrimitiveValue::QJSPrimitiveValue(const QVariant
    &variant)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QVariant &variant)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1ERK8QVariant',
        self._valueOf(variant),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QJSPrimitiveValue) -> None:
    """
    Calls Qt's 'QJSPrimitiveValue::QJSPrimitiveValue(const QJSPrimitiveValue
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    other : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QJSPrimitiveValue &other)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QMetaType, object)
  def __init__(self, type: QMetaType, value: object) -> None:
    """
    Makes one of a value of the type named, as Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(const QMetaType type, const void
    *value)' does: 'QJSPrimitiveValue(QMetaType(QMetaType.Type.Int), 5)'.
    Written by hand; since 2026-12-22 a number is the value and never the
    address of one, where Qt read whatever lies there.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    value : object
      The value itself: a bool, an int, a float (an int is taken for one) or
      a str, for the types Bool, Int, Double and QString. For the first three
      also memory that holds one, where Qt reads it: any object with the
      buffer protocol, as bytes, an array.array or 'ctypes.c_int(5)', of at
      least 'sizeOf()' bytes of the type. For any other type Qt reads
      nothing, and the value is null for Nullptr and else undefined, whatever
      is given here.

    Raises
    ------

    TypeError
      The value is none of the type, or no memory.

    ValueError
      The memory holds fewer bytes than the type, or None is given for one of
      the first three types.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QMetaType type, const void
    #      *value)
    #  Bool, Int, Double and QString: the types Qt reads there.
    wanted = {1: bool, 2: int, 6: float, 10: str}.get(type.id(), None)
    if wanted is float and isinstance(value, int) and not isinstance(
        value, bool):
      value = float(value)
    if wanted is not None and isinstance(value, wanted) and (
        wanted is bool or not isinstance(value, bool)):
      QJSPrimitiveValue.__init__(self, value)
      self._getUglySide()
      return
    memory = None, None
    if wanted is not None:
      if wanted is str or isinstance(value, (int, float, str)):
        raise TypeException('value', value, wanted)
      memory = self._memoryOf(value, None, False)
      type._cuteHeld(
          memory, 'QJSPrimitiveValue::QJSPrimitiveValue', 'value', False)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1E9QMetaTypePKv',
        self._valueOf(type), memory[0],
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

  def data(self) -> Optional[int]:
    """
    Calls Qt's 'void *QJSPrimitiveValue::data()'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#data

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void *', as a number; None when Qt gave
      back no address.
    """
    #  void *QJSPrimitiveValue::data()
    return self.uglySide.call('ritual_ZN17QJSPrimitiveValue4dataEv')

  def to(self, type: QJSPrimitiveValue.Type) -> QJSPrimitiveValue:
    """
    Gives the value as a primitive value of another type, as JavaScript
    converts it, as Qt's template 'QJSPrimitiveValue
    QJSPrimitiveValue::to<Type type>() const':
    'to<QJSPrimitiveValue::Integer>()' is
    'to(QJSPrimitiveValue.Type.Integer)'. Written by hand, as Qt's:
    undefined, null, or 'toBoolean', 'toInteger', 'toDouble', 'toString'.

    Raises
    ------

    TypeError
      'type' is no 'QJSPrimitiveValue.Type'.
    """
    from . import QJSPrimitiveNull
    kind = QJSPrimitiveValue.Type
    if not isinstance(type, kind):
      raise TypeException('type', type, kind)
    if type == kind.Undefined:
      return QJSPrimitiveValue()
    if type == kind.Null:
      return QJSPrimitiveValue(QJSPrimitiveNull())
    readers = {kind.Boolean: self.toBoolean, kind.Integer: self.toInteger,
               kind.Double: self.toDouble, kind.String: self.toString}
    return QJSPrimitiveValue(readers[type]())
