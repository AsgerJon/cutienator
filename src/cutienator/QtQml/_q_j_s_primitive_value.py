"""
QJSPrimitiveValue binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qjsprimitivevalue.h, Qt 6.12.0. Changes made here are lost, save
#  'operate', 'operateOnIntegers', 'to', written by hand on 2026-12-06 and
#  kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import builtins
import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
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
  can call so far, 31 names in all: 'type', 'metaType', 'data', 'constData',
  'toBoolean', 'toInteger', 'toDouble', 'toString', 'toVariant', '__add__',
  '__sub__', '__mul__', '__truediv__', '__mod__', '__pos__', '__neg__',
  'strictlyEquals', 'equals', '__eq__', '__ne__', '__lt__', '__gt__',
  '__le__', '__ge__', 'asBoolean', 'asInteger', 'asDouble', 'asString',
  'parsedEquals', 'numberFromString', 'isNanOrUndefined'. It can be made from
  Python, in 11 ways; see '__init__'. The data members of Qt's
  QJSPrimitiveValue that Python can read are attributes, 1 in all: 'd'; see
  the section 'NAMESPACE'.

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
  - Qt's templates choosing a type at the call, 'operate',
    'operateOnIntegers', 'to', are written by hand: the type is an argument,
    as 'to<QJSPrimitiveValue::Integer>()' is
    'to(QJSPrimitiveValue.Type.Integer)'.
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

  #  The classes Qt writes inside QJSPrimitiveValue, each a class in here as
  #  in C++.

  class AddOperators(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QJSPrimitiveValue::AddOperators: a plain Python
    object standing in front of one C++ QJSPrimitiveValue::AddOperators.

    C++ hands a QJSPrimitiveValue::AddOperators around as a copy, so every
    C++ QJSPrimitiveValue::AddOperators behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QJSPrimitiveValue::AddOperators that has a ritual
    and that Python can call so far, 2 names in all: 'op', 'opOverflow'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QJSPrimitiveValue::AddOperators::~AddOperators()': the
      destructor: Python removes its C++ QJSPrimitiveValue::AddOperators by
      it, and has no other use for it.

    What has no ritual
    ------------------

    2 of the 8 functions Qt declares: 2 a template.

    What to expect
    --------------

    - The C++ QJSPrimitiveValue::AddOperators is created at the first use,
      not by 'QJSPrimitiveValue::AddOperators(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJSPrimitiveValue::AddOperators back gives a copy
      the ritual made for Python, in a new cute
      QJSPrimitiveValue::AddOperators.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(float, float)
    def op(lhs: float, rhs: float) -> float:
      """
      Calls Qt's 'double QJSPrimitiveValue::AddOperators::op(double lhs,
      double rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-addoperators.html#op

      Parameters
      ----------

      lhs : float
        Passed on as it is.

      rhs : float
        Passed on as it is.
      """
      #  double QJSPrimitiveValue::AddOperators::op(double lhs, double rhs)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN17QJSPrimitiveValue12AddOperators2opEdd',
          lhs, rhs,
      )

    @staticmethod
    @overload(str, str)
    def op(lhs: str, rhs: str) -> str:
      """
      Calls Qt's 'QString QJSPrimitiveValue::AddOperators::op(const QString
      &lhs, const QString &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-addoperators.html#op

      Parameters
      ----------

      lhs : str
        Passed on as it is: a QString is made of it for the call.

      rhs : str
        Passed on as it is: a QString is made of it for the call.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QJSPrimitiveValue::AddOperators::op(const QString &lhs,
      #      const QString &rhs)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN17QJSPrimitiveValue12AddOperators2opERK7QStringS3_',
          lhs, rhs,
      )

    @staticmethod
    @overload(int, int)
    def opOverflow(lhs: int, rhs: int) -> Tuple[bool, int]:
      """
      Calls Qt's 'bool QJSPrimitiveValue::AddOperators::opOverflow(int lhs,
      int rhs, int *result)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-addoperators.html#opOverflow

      Parameters
      ----------

      lhs : int
        Passed on as it is.

      rhs : int
        Passed on as it is.

      Returns
      -------

      Tuple[bool, int]
        What Qt gave back. Then what Qt left in 'result'.
      """
      #  bool QJSPrimitiveValue::AddOperators::opOverflow(int lhs, int rhs,
      #      int *result)
      result = ctypes.c_int()
      given = Rituals.callFrom(
          'QtQml',
          'ritual_ZN17QJSPrimitiveValue12AddOperators10opOverflowEiiPi',
          lhs, rhs, ctypes.addressof(result),
      )
      return given, result.value

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJSPrimitiveValue::AddOperators'

    #  Qt's '~QJSPrimitiveValue::AddOperators()'. Naming it makes this a
    #  value class: Python owns every C++ QJSPrimitiveValue::AddOperators
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QJSPrimitiveValue12AddOperatorsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AddOperators:
      """
      Gives a new QJSPrimitiveValue::AddOperators made by Qt's copy
      constructor: a C++ QJSPrimitiveValue::AddOperators of its own, which
      Python owns, holding what this one holds.
      """
      return QJSPrimitiveValue.AddOperators(self)

    def __deepcopy__(self, memo: dict) -> AddOperators:
      """As '__copy__': C++ copies a QJSPrimitiveValue::AddOperators whole."""
      return QJSPrimitiveValue.AddOperators(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::AddOperators::AddOperators()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-addoperators.html#AddOperators
      """
      #  QJSPrimitiveValue::AddOperators::AddOperators()
      self._noteCreation(
          QJSPrimitiveValue.AddOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12AddOperatorsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QJSPrimitiveValue.AddOperators) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::AddOperators::AddOperators(const
      QJSPrimitiveValue::AddOperators &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-addoperators.html#AddOperators

      Parameters
      ----------

      other : QJSPrimitiveValue.AddOperators
        Passed on as a value: Qt reads the C++
        QJSPrimitiveValue::AddOperators, which stays Python's own.
      """
      #  QJSPrimitiveValue::AddOperators::AddOperators(const
      #      QJSPrimitiveValue::AddOperators &other)
      self._noteCreation(
          QJSPrimitiveValue.AddOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12AddOperatorsC1ERKS0_',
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

  class DivOperators(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QJSPrimitiveValue::DivOperators: a plain Python
    object standing in front of one C++ QJSPrimitiveValue::DivOperators.

    C++ hands a QJSPrimitiveValue::DivOperators around as a copy, so every
    C++ QJSPrimitiveValue::DivOperators behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QJSPrimitiveValue::DivOperators that has a ritual
    and that Python can call so far, 2 names in all: 'op', 'opOverflow'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QJSPrimitiveValue::DivOperators::~DivOperators()': the
      destructor: Python removes its C++ QJSPrimitiveValue::DivOperators by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QJSPrimitiveValue::DivOperators is created at the first use,
      not by 'QJSPrimitiveValue::DivOperators(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJSPrimitiveValue::DivOperators back gives a copy
      the ritual made for Python, in a new cute
      QJSPrimitiveValue::DivOperators.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(float, float)
    def op(lhs: float, rhs: float) -> float:
      """
      Calls Qt's 'double QJSPrimitiveValue::DivOperators::op(double lhs,
      double rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-divoperators.html#op

      Parameters
      ----------

      lhs : float
        Passed on as it is.

      rhs : float
        Passed on as it is.
      """
      #  double QJSPrimitiveValue::DivOperators::op(double lhs, double rhs)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN17QJSPrimitiveValue12DivOperators2opEdd',
          lhs, rhs,
      )

    @staticmethod
    @overload(int, int)
    def opOverflow(a0: int, a1: int) -> Tuple[bool, int]:
      """
      Calls Qt's 'bool QJSPrimitiveValue::DivOperators::opOverflow(int a0,
      int a1, int *a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-divoperators.html#opOverflow

      Parameters
      ----------

      a0 : int
        Passed on as it is.

      a1 : int
        Passed on as it is.

      Returns
      -------

      Tuple[bool, int]
        What Qt gave back. Then what Qt left in 'a2'.
      """
      #  bool QJSPrimitiveValue::DivOperators::opOverflow(int a0, int a1, int
      #      *a2)
      a2 = ctypes.c_int()
      given = Rituals.callFrom(
          'QtQml',
          'ritual_ZN17QJSPrimitiveValue12DivOperators10opOverflowEiiPi',
          a0, a1, ctypes.addressof(a2),
      )
      return given, a2.value

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJSPrimitiveValue::DivOperators'

    #  Qt's '~QJSPrimitiveValue::DivOperators()'. Naming it makes this a
    #  value class: Python owns every C++ QJSPrimitiveValue::DivOperators
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QJSPrimitiveValue12DivOperatorsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DivOperators:
      """
      Gives a new QJSPrimitiveValue::DivOperators made by Qt's copy
      constructor: a C++ QJSPrimitiveValue::DivOperators of its own, which
      Python owns, holding what this one holds.
      """
      return QJSPrimitiveValue.DivOperators(self)

    def __deepcopy__(self, memo: dict) -> DivOperators:
      """As '__copy__': C++ copies a QJSPrimitiveValue::DivOperators whole."""
      return QJSPrimitiveValue.DivOperators(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::DivOperators::DivOperators()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-divoperators.html#DivOperators
      """
      #  QJSPrimitiveValue::DivOperators::DivOperators()
      self._noteCreation(
          QJSPrimitiveValue.DivOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12DivOperatorsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QJSPrimitiveValue.DivOperators) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::DivOperators::DivOperators(const
      QJSPrimitiveValue::DivOperators &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-divoperators.html#DivOperators

      Parameters
      ----------

      other : QJSPrimitiveValue.DivOperators
        Passed on as a value: Qt reads the C++
        QJSPrimitiveValue::DivOperators, which stays Python's own.
      """
      #  QJSPrimitiveValue::DivOperators::DivOperators(const
      #      QJSPrimitiveValue::DivOperators &other)
      self._noteCreation(
          QJSPrimitiveValue.DivOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12DivOperatorsC1ERKS0_',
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

  class MulOperators(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QJSPrimitiveValue::MulOperators: a plain Python
    object standing in front of one C++ QJSPrimitiveValue::MulOperators.

    C++ hands a QJSPrimitiveValue::MulOperators around as a copy, so every
    C++ QJSPrimitiveValue::MulOperators behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QJSPrimitiveValue::MulOperators that has a ritual
    and that Python can call so far, 2 names in all: 'op', 'opOverflow'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QJSPrimitiveValue::MulOperators::~MulOperators()': the
      destructor: Python removes its C++ QJSPrimitiveValue::MulOperators by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QJSPrimitiveValue::MulOperators is created at the first use,
      not by 'QJSPrimitiveValue::MulOperators(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJSPrimitiveValue::MulOperators back gives a copy
      the ritual made for Python, in a new cute
      QJSPrimitiveValue::MulOperators.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(float, float)
    def op(lhs: float, rhs: float) -> float:
      """
      Calls Qt's 'double QJSPrimitiveValue::MulOperators::op(double lhs,
      double rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-muloperators.html#op

      Parameters
      ----------

      lhs : float
        Passed on as it is.

      rhs : float
        Passed on as it is.
      """
      #  double QJSPrimitiveValue::MulOperators::op(double lhs, double rhs)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN17QJSPrimitiveValue12MulOperators2opEdd',
          lhs, rhs,
      )

    @staticmethod
    @overload(int, int)
    def opOverflow(lhs: int, rhs: int) -> Tuple[bool, int]:
      """
      Calls Qt's 'bool QJSPrimitiveValue::MulOperators::opOverflow(int lhs,
      int rhs, int *result)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-muloperators.html#opOverflow

      Parameters
      ----------

      lhs : int
        Passed on as it is.

      rhs : int
        Passed on as it is.

      Returns
      -------

      Tuple[bool, int]
        What Qt gave back. Then what Qt left in 'result'.
      """
      #  bool QJSPrimitiveValue::MulOperators::opOverflow(int lhs, int rhs,
      #      int *result)
      result = ctypes.c_int()
      given = Rituals.callFrom(
          'QtQml',
          'ritual_ZN17QJSPrimitiveValue12MulOperators10opOverflowEiiPi',
          lhs, rhs, ctypes.addressof(result),
      )
      return given, result.value

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJSPrimitiveValue::MulOperators'

    #  Qt's '~QJSPrimitiveValue::MulOperators()'. Naming it makes this a
    #  value class: Python owns every C++ QJSPrimitiveValue::MulOperators
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QJSPrimitiveValue12MulOperatorsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MulOperators:
      """
      Gives a new QJSPrimitiveValue::MulOperators made by Qt's copy
      constructor: a C++ QJSPrimitiveValue::MulOperators of its own, which
      Python owns, holding what this one holds.
      """
      return QJSPrimitiveValue.MulOperators(self)

    def __deepcopy__(self, memo: dict) -> MulOperators:
      """As '__copy__': C++ copies a QJSPrimitiveValue::MulOperators whole."""
      return QJSPrimitiveValue.MulOperators(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::MulOperators::MulOperators()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-muloperators.html#MulOperators
      """
      #  QJSPrimitiveValue::MulOperators::MulOperators()
      self._noteCreation(
          QJSPrimitiveValue.MulOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12MulOperatorsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QJSPrimitiveValue.MulOperators) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::MulOperators::MulOperators(const
      QJSPrimitiveValue::MulOperators &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-muloperators.html#MulOperators

      Parameters
      ----------

      other : QJSPrimitiveValue.MulOperators
        Passed on as a value: Qt reads the C++
        QJSPrimitiveValue::MulOperators, which stays Python's own.
      """
      #  QJSPrimitiveValue::MulOperators::MulOperators(const
      #      QJSPrimitiveValue::MulOperators &other)
      self._noteCreation(
          QJSPrimitiveValue.MulOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12MulOperatorsC1ERKS0_',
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

  class QJSPrimitiveValuePrivate(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QJSPrimitiveValue::QJSPrimitiveValuePrivate: a
    plain Python object standing in front of one C++
    QJSPrimitiveValue::QJSPrimitiveValuePrivate.

    C++ hands a QJSPrimitiveValue::QJSPrimitiveValuePrivate around as a copy,
    so every C++ QJSPrimitiveValue::QJSPrimitiveValuePrivate behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QJSPrimitiveValue::QJSPrimitiveValuePrivate that
    has a ritual and that Python can call so far, 7 names in all: 'getBool',
    'getInt', 'getDouble', 'getString', 'metaType', 'data', 'assignSimple'.
    It can be made from Python, in 8 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      QJSPrimitiveValuePrivate &&other)': takes a type Python has no way to
      hand over yet.
    - Qt's 'QJSPrimitiveValuePrivate
      &QJSPrimitiveValue::QJSPrimitiveValuePrivate::operator=(const
      QJSPrimitiveValuePrivate &other)': assignment: Python binds a name and
      has no operator for it.
    - Qt's 'QJSPrimitiveValuePrivate
      &QJSPrimitiveValue::QJSPrimitiveValuePrivate::operator=(
      QJSPrimitiveValuePrivate &&other)': assignment: Python binds a name and
      has no operator for it.
    - Qt's 'QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      ~QJSPrimitiveValuePrivate()': the destructor: Python removes its C++
      QJSPrimitiveValue::QJSPrimitiveValuePrivate by it, and has no other use
      for it.
    - Qt's 'Type QJSPrimitiveValue::QJSPrimitiveValuePrivate::type() const':
      gives the enum 'QJSPrimitiveValue::Type', whose class cannot be named
      here.
    - Qt's 'const void *QJSPrimitiveValue::QJSPrimitiveValuePrivate::data()
      const': takes in Python what 'void
      *QJSPrimitiveValue::QJSPrimitiveValuePrivate::data()' takes.
    - Qt's 'reads the data member Type
      QJSPrimitiveValue::QJSPrimitiveValuePrivate::m_type': gives the enum
      'QJSPrimitiveValue::Type', whose class cannot be named here.

    What has no ritual
    ------------------

    1 of the 22 functions Qt declares: 1 a template.

    What to expect
    --------------

    - The C++ QJSPrimitiveValue::QJSPrimitiveValuePrivate is created at the
      first use, not by 'QJSPrimitiveValue::QJSPrimitiveValuePrivate(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJSPrimitiveValue::QJSPrimitiveValuePrivate back
      gives a copy the ritual made for Python, in a new cute
      QJSPrimitiveValue::QJSPrimitiveValuePrivate.
    - Each name of Qt's QJSPrimitiveValue::QJSPrimitiveValuePrivate that has
      no cute function yet, 'get', 'type', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QJSPrimitiveNull = WAIT['QJSPrimitiveNull']
      QJSPrimitiveUndefined = WAIT['QJSPrimitiveUndefined']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJSPrimitiveValue::QJSPrimitiveValuePrivate'

    #  What C++ makes a QJSPrimitiveValue::QJSPrimitiveValuePrivate of,
    #  unasked, where a QJSPrimitiveValue::QJSPrimitiveValuePrivate is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QJSPrimitiveValue::QJSPrimitiveValuePrivate is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = (
        'QJSPrimitiveUndefined', 'QJSPrimitiveNull', 'bool', 'int', 'float',
        'str',
    )

    #  Qt's '~QJSPrimitiveValue::QJSPrimitiveValuePrivate()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QJSPrimitiveValue::QJSPrimitiveValuePrivate behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def getBool(self) -> bool:
      """
      Calls Qt's 'bool QJSPrimitiveValue::QJSPrimitiveValuePrivate::getBool()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html
      """
      #  bool QJSPrimitiveValue::QJSPrimitiveValuePrivate::getBool() const
      return self.uglySide.call(
          'ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate7getBoolE'
          'v',
      )

    def getInt(self) -> int:
      """
      Calls Qt's 'int QJSPrimitiveValue::QJSPrimitiveValuePrivate::getInt()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html
      """
      #  int QJSPrimitiveValue::QJSPrimitiveValuePrivate::getInt() const
      return self.uglySide.call(
          'ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate6getIntEv',
      )

    def getDouble(self) -> float:
      """
      Calls Qt's 'double
      QJSPrimitiveValue::QJSPrimitiveValuePrivate::getDouble() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html
      """
      #  double QJSPrimitiveValue::QJSPrimitiveValuePrivate::getDouble()
      #      const
      return self.uglySide.call(
          'ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate9getDoubl'
          'eEv',
      )

    def getString(self) -> str:
      """
      Calls Qt's 'QString
      QJSPrimitiveValue::QJSPrimitiveValuePrivate::getString() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QJSPrimitiveValue::QJSPrimitiveValuePrivate::getString()
      #      const
      return self.uglySide.call(
          'ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate9getStrin'
          'gEv',
      )

    def metaType(self) -> QMetaType:
      """
      Calls Qt's 'QMetaType
      QJSPrimitiveValue::QJSPrimitiveValuePrivate::metaType() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Returns
      -------

      QMetaType
        A new cute QMetaType around the copy Qt gave back. Python owns it.
      """
      #  QMetaType QJSPrimitiveValue::QJSPrimitiveValuePrivate::metaType()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK17QJSPrimitiveValue24QJSPrimitiveValuePrivate8metaType'
          'Ev',
      )
      from ..QtCore import QMetaType
      return QMetaType._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QJSPrimitiveValuePrivate:
      """
      Gives a new QJSPrimitiveValue::QJSPrimitiveValuePrivate made by Qt's
      copy constructor: a C++ QJSPrimitiveValue::QJSPrimitiveValuePrivate of
      its own, which Python owns, holding what this one holds.
      """
      return QJSPrimitiveValue.QJSPrimitiveValuePrivate(self)

    def __deepcopy__(self, memo: dict) -> QJSPrimitiveValuePrivate:
      """As '__copy__': C++ copies a QJSPrimitiveValue::QJSPrimitiveValuePrivate whole."""
      return QJSPrimitiveValue.QJSPrimitiveValuePrivate(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate()
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Ev',
          ))

    @overload(QJSPrimitiveUndefined)
    def __init__(self, a0: QJSPrimitiveUndefined) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      QJSPrimitiveUndefined a0)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      a0 : QJSPrimitiveUndefined
        Passed on as a value: Qt reads the C++ QJSPrimitiveUndefined, which
        stays Python's own.
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate(QJSPrimitiveUndefined a0)
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1E21Q'
              'JSPrimitiveUndefined',
              self._valueOf(a0),
          ))

    @overload(QJSPrimitiveNull)
    def __init__(self, a0: QJSPrimitiveNull) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      QJSPrimitiveNull a0)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      a0 : QJSPrimitiveNull
        Passed on as a value: Qt reads the C++ QJSPrimitiveNull, which stays
        Python's own.
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate(QJSPrimitiveNull a0)
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1E16Q'
              'JSPrimitiveNull',
              self._valueOf(a0),
          ))

    @overload(bool)
    def __init__(self, b: bool) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      bool b)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate(bool b)
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Eb',
              b,
          ))

    @overload(int)
    def __init__(self, i: int) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      int i)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      i : int
        Passed on as it is.
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate(int i)
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Ei',
              i,
          ))

    @overload(float)
    def __init__(self, d: float) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      double d)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      d : float
        Passed on as it is.
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate(double d)
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1Ed',
              d,
          ))

    @overload(str)
    def __init__(self, s: str) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      QString s)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      s : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate(QString s)
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1E7QS'
              'tring',
              s,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QJSPrimitiveValue.QJSPrimitiveValuePrivate,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::QJSPrimitiveValuePrivate::QJSPrimitiveValuePrivate(
      const QJSPrimitiveValuePrivate &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      other : QJSPrimitiveValue.QJSPrimitiveValuePrivate
        Passed on as a value: Qt reads the C++
        QJSPrimitiveValue::QJSPrimitiveValuePrivate, which stays Python's
        own.
      """
      #  QJSPrimitiveValue::QJSPrimitiveValuePrivate::
      #      QJSPrimitiveValuePrivate(const QJSPrimitiveValuePrivate &other)
      self._noteCreation(
          QJSPrimitiveValue.QJSPrimitiveValuePrivate,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivateC1ERKS'
              '0_',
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

    def data(self) -> Optional[int]:
      """
      Calls Qt's 'void *QJSPrimitiveValue::QJSPrimitiveValuePrivate::data()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Returns
      -------

      Optional[int]
        The address Qt gave back, a 'void *', as a number; None when Qt gave
        back no address.
      """
      #  void *QJSPrimitiveValue::QJSPrimitiveValuePrivate::data()
      return self.uglySide.call(
          'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivate4dataEv',
      )

    @overload(THIS)
    def assignSimple(
        self,
        other: QJSPrimitiveValue.QJSPrimitiveValuePrivate,
    ) -> bool:
      """
      Calls Qt's 'bool
      QJSPrimitiveValue::QJSPrimitiveValuePrivate::assignSimple(const
      QJSPrimitiveValuePrivate &other)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-qjsprimitivevalueprivate.html

      Parameters
      ----------

      other : QJSPrimitiveValue.QJSPrimitiveValuePrivate
        Passed on as a value: Qt reads the C++
        QJSPrimitiveValue::QJSPrimitiveValuePrivate, which stays Python's
        own.
      """
      #  bool QJSPrimitiveValue::QJSPrimitiveValuePrivate::assignSimple(const
      #      QJSPrimitiveValuePrivate &other)
      return self.uglySide.call(
          'ritual_ZN17QJSPrimitiveValue24QJSPrimitiveValuePrivate12assignSi'
          'mpleERKS0_',
          self._valueOf(other),
      )

    @staticmethod
    def get(*__, **_) -> Never:
      """
      Qt's 'QJSPrimitiveValue::QJSPrimitiveValuePrivate::get': a template: a
      pattern and no single function.
      """
      raise NotImplementedError(
          "'QJSPrimitiveValue.QJSPrimitiveValuePrivate.get' has no cute "
          "function yet. Qt's "
          "'QJSPrimitiveValue::QJSPrimitiveValuePrivate::get': a template: "
          "a pattern and no single function.")

    @staticmethod
    def type(*__, **_) -> Never:
      """
      Qt's 'Type QJSPrimitiveValue::QJSPrimitiveValuePrivate::type() const':
      gives the enum 'QJSPrimitiveValue::Type', whose class cannot be named
      here.
      """
      raise NotImplementedError(
          "'QJSPrimitiveValue.QJSPrimitiveValuePrivate.type' has no cute "
          "function yet. Qt's 'Type "
          "QJSPrimitiveValue::QJSPrimitiveValuePrivate::type() const': "
          "gives the enum 'QJSPrimitiveValue::Type', whose class cannot be "
          "named here.")

  class SubOperators(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QJSPrimitiveValue::SubOperators: a plain Python
    object standing in front of one C++ QJSPrimitiveValue::SubOperators.

    C++ hands a QJSPrimitiveValue::SubOperators around as a copy, so every
    C++ QJSPrimitiveValue::SubOperators behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QJSPrimitiveValue::SubOperators that has a ritual
    and that Python can call so far, 2 names in all: 'op', 'opOverflow'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QJSPrimitiveValue::SubOperators::~SubOperators()': the
      destructor: Python removes its C++ QJSPrimitiveValue::SubOperators by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QJSPrimitiveValue::SubOperators is created at the first use,
      not by 'QJSPrimitiveValue::SubOperators(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QJSPrimitiveValue::SubOperators back gives a copy
      the ritual made for Python, in a new cute
      QJSPrimitiveValue::SubOperators.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(float, float)
    def op(lhs: float, rhs: float) -> float:
      """
      Calls Qt's 'double QJSPrimitiveValue::SubOperators::op(double lhs,
      double rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-suboperators.html#op

      Parameters
      ----------

      lhs : float
        Passed on as it is.

      rhs : float
        Passed on as it is.
      """
      #  double QJSPrimitiveValue::SubOperators::op(double lhs, double rhs)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN17QJSPrimitiveValue12SubOperators2opEdd',
          lhs, rhs,
      )

    @staticmethod
    @overload(int, int)
    def opOverflow(lhs: int, rhs: int) -> Tuple[bool, int]:
      """
      Calls Qt's 'bool QJSPrimitiveValue::SubOperators::opOverflow(int lhs,
      int rhs, int *result)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-suboperators.html#opOverflow

      Parameters
      ----------

      lhs : int
        Passed on as it is.

      rhs : int
        Passed on as it is.

      Returns
      -------

      Tuple[bool, int]
        What Qt gave back. Then what Qt left in 'result'.
      """
      #  bool QJSPrimitiveValue::SubOperators::opOverflow(int lhs, int rhs,
      #      int *result)
      result = ctypes.c_int()
      given = Rituals.callFrom(
          'QtQml',
          'ritual_ZN17QJSPrimitiveValue12SubOperators10opOverflowEiiPi',
          lhs, rhs, ctypes.addressof(result),
      )
      return given, result.value

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QJSPrimitiveValue::SubOperators'

    #  Qt's '~QJSPrimitiveValue::SubOperators()'. Naming it makes this a
    #  value class: Python owns every C++ QJSPrimitiveValue::SubOperators
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QJSPrimitiveValue12SubOperatorsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SubOperators:
      """
      Gives a new QJSPrimitiveValue::SubOperators made by Qt's copy
      constructor: a C++ QJSPrimitiveValue::SubOperators of its own, which
      Python owns, holding what this one holds.
      """
      return QJSPrimitiveValue.SubOperators(self)

    def __deepcopy__(self, memo: dict) -> SubOperators:
      """As '__copy__': C++ copies a QJSPrimitiveValue::SubOperators whole."""
      return QJSPrimitiveValue.SubOperators(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::SubOperators::SubOperators()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-suboperators.html#SubOperators
      """
      #  QJSPrimitiveValue::SubOperators::SubOperators()
      self._noteCreation(
          QJSPrimitiveValue.SubOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12SubOperatorsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QJSPrimitiveValue.SubOperators) -> None:
      """
      Notes what was given, for Qt's
      'QJSPrimitiveValue::SubOperators::SubOperators(const
      QJSPrimitiveValue::SubOperators &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qjsprimitivevalue-suboperators.html#SubOperators

      Parameters
      ----------

      other : QJSPrimitiveValue.SubOperators
        Passed on as a value: Qt reads the C++
        QJSPrimitiveValue::SubOperators, which stays Python's own.
      """
      #  QJSPrimitiveValue::SubOperators::SubOperators(const
      #      QJSPrimitiveValue::SubOperators &other)
      self._noteCreation(
          QJSPrimitiveValue.SubOperators, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN17QJSPrimitiveValue12SubOperatorsC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def numberFromString(string: str) -> QJSPrimitiveValue:
    """
    Calls Qt's 'QJSPrimitiveValue QJSPrimitiveValue::numberFromString(const
    QString &string)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#numberFromString

    Parameters
    ----------

    string : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QJSPrimitiveValue
      A new cute QJSPrimitiveValue around the copy Qt gave back. Python owns
      it.
    """
    #  QJSPrimitiveValue QJSPrimitiveValue::numberFromString(const QString
    #      &string)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValue16numberFromStringERK7QString',
        string,
    )
    return QJSPrimitiveValue._cuteOwning(address)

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
  #  The data members of Qt's QJSPrimitiveValue, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> QJSPrimitiveValuePrivate:
    """
    Reads Qt's data member 'QJSPrimitiveValue::QJSPrimitiveValuePrivate
    QJSPrimitiveValue::d' in place: what it gives stands for the member
    itself, and a change made through it changes this QJSPrimitiveValue. It
    keeps this object alive while it is held.
    """
    #  reads the data member QJSPrimitiveValuePrivate QJSPrimitiveValue::d
    address = self.uglySide.call('ritual_get_17QJSPrimitiveValue1d')
    return QJSPrimitiveValue.QJSPrimitiveValuePrivate._cuteInside(address, self)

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

  @overload()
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

  @staticmethod
  @overload(float)
  def toString(d: float) -> str:
    """
    Calls Qt's 'QString QJSPrimitiveValue::toString(double d)'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#toString

    Parameters
    ----------

    d : float
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJSPrimitiveValue::toString(double d)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValue8toStringEd', d,
    )

  @overload(float)
  def toString(self, *args: object, **kwargs: object) -> str:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as 'QJSPrimitiveValue.toString(...)',
    which calls Qt's 'static QString QJSPrimitiveValue::toString(double d)'.
    """
    return QJSPrimitiveValue.toString(*args, **kwargs)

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

  def asBoolean(self) -> bool:
    """
    Calls Qt's 'bool QJSPrimitiveValue::asBoolean() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#asBoolean
    """
    #  bool QJSPrimitiveValue::asBoolean() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue9asBooleanEv')

  def asInteger(self) -> int:
    """
    Calls Qt's 'int QJSPrimitiveValue::asInteger() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#asInteger
    """
    #  int QJSPrimitiveValue::asInteger() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue9asIntegerEv')

  def asDouble(self) -> float:
    """
    Calls Qt's 'double QJSPrimitiveValue::asDouble() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#asDouble
    """
    #  double QJSPrimitiveValue::asDouble() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue8asDoubleEv')

  def asString(self) -> str:
    """
    Calls Qt's 'QString QJSPrimitiveValue::asString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qjsprimitivevalue.html#asString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QJSPrimitiveValue::asString() const
    return self.uglySide.call('ritual_ZNK17QJSPrimitiveValue8asStringEv')

  @overload(THIS)
  def parsedEquals(self, other: QJSPrimitiveValue) -> bool:
    """
    Calls Qt's 'bool QJSPrimitiveValue::parsedEquals(const QJSPrimitiveValue
    &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#parsedEquals

    Parameters
    ----------

    other : QJSPrimitiveValue
      Passed on as a value: Qt reads the C++ QJSPrimitiveValue, which stays
      Python's own.
    """
    #  bool QJSPrimitiveValue::parsedEquals(const QJSPrimitiveValue &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QJSPrimitiveValue12parsedEqualsERKS_',
        self._valueOf(other),
    )

  def isNanOrUndefined(self) -> bool:
    """
    Calls Qt's 'bool QJSPrimitiveValue::isNanOrUndefined() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#isNanOrUndefined
    """
    #  bool QJSPrimitiveValue::isNanOrUndefined() const
    return self.uglySide.call(
        'ritual_ZNK17QJSPrimitiveValue16isNanOrUndefinedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QJSPrimitiveValuePrivate) -> None:
    """
    Writes Qt's data member 'QJSPrimitiveValue::QJSPrimitiveValuePrivate
    QJSPrimitiveValue::d'. Anything but what the member holds is refused with
    'TypeException'.
    """
    if not isinstance(value, QJSPrimitiveValue.QJSPrimitiveValuePrivate):
      raise TypeException(
          'd', value, QJSPrimitiveValue.QJSPrimitiveValuePrivate)
    #  writes the data member QJSPrimitiveValuePrivate QJSPrimitiveValue::d
    self.uglySide.call(
        'ritual_set_17QJSPrimitiveValue1d', self._valueOf(value),
    )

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
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveUndefined undefined)',
    which is called at the first use.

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

  @overload(QJSPrimitiveNull)
  def __init__(self, null: QJSPrimitiveNull) -> None:
    """
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(QJSPrimitiveNull null)', which is
    called at the first use.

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
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(QMetaType type)', which is called
    at the first use.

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

  @overload(QVariant)
  def __init__(self, variant: QVariant) -> None:
    """
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(const QVariant &variant)', which is
    called at the first use.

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

  @overload(THIS)
  def __init__(self, other: QJSPrimitiveValue) -> None:
    """
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(const QJSPrimitiveValue &other)',
    which is called at the first use.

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

  @overload(QMetaType, object)
  def __init__(self, type: QMetaType, value: object) -> None:
    """
    Notes what was given, for Qt's
    'QJSPrimitiveValue::QJSPrimitiveValue(const QMetaType type, const void
    *value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qjsprimitivevalue.html#QJSPrimitiveValue

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    value : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.
    """
    #  QJSPrimitiveValue::QJSPrimitiveValue(const QMetaType type, const void
    #      *value)
    value = self._memoryOf(value, None, False)
    self._noteCreation(QJSPrimitiveValue, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN17QJSPrimitiveValueC1E9QMetaTypePKv',
        self._valueOf(type), value[0],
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

  #  The structs of operators 'operate' and 'operateOnIntegers' take, by
  #  name, and the whole numbers 'operateOnIntegers' reads (by hand,
  #  2026-12-06).
  __operator_names__ = (
      'AddOperators', 'SubOperators', 'MulOperators', 'DivOperators')

  __integer_names__ = {int: 'int', bool: 'bool'}

  @staticmethod
  @overload(THIS, THIS, builtins.type)
  def operate(
      lhs: QJSPrimitiveValue,
      rhs: QJSPrimitiveValue,
      operators: type,
  ) -> QJSPrimitiveValue:
    """
    Applies one of JavaScript's four operators to two primitive values,
    as Qt's template 'static QJSPrimitiveValue
    QJSPrimitiveValue::operate<Operators>(const QJSPrimitiveValue &lhs,
    const QJSPrimitiveValue &rhs)', on which '+', '-', '*' and '/' stand:
    'operate<AddOperators>(a, b)' is 'operate(a, b,
    QJSPrimitiveValue.AddOperators)'. Written by hand, a ritual for each
    of the four.

    Raises
    ------

    TypeError
      'operators' is none of QJSPrimitiveValue.AddOperators,
      SubOperators, MulOperators and DivOperators.
    """
    name = QJSPrimitiveValue._findOperatorName(operators)
    address = Rituals.callFrom(
        'QtQml', 'ritual_cute_operate_%s' % name,
        CuteMixin._addressOf(lhs), CuteMixin._addressOf(rhs))
    return QJSPrimitiveValue._cuteOwning(address)

  @staticmethod
  @overload(THIS, THIS, builtins.type, builtins.type, builtins.type)
  def operateOnIntegers(
      lhs: QJSPrimitiveValue,
      rhs: QJSPrimitiveValue,
      operators: type,
      lhsType: type,
      rhsType: type,
  ) -> QJSPrimitiveValue:
    """
    Applies one of JavaScript's four operators to two whole numbers, a
    whole number back where it fits and a double where it does not, as
    Qt's template 'static QJSPrimitiveValue
    QJSPrimitiveValue::operateOnIntegers<Operators, Lhs, Rhs>(...)':
    'operateOnIntegers<AddOperators, int, bool>(a, b)' is
    'operateOnIntegers(a, b, QJSPrimitiveValue.AddOperators, int, bool)'.
    Written by hand, a ritual for each struct and each of 'int' and
    'bool' on each side, as Qt's 'operate' calls it. As in C++, each
    side is read as the type named.

    Raises
    ------

    TypeError
      'operators' is no struct of operators, or a side is named neither
      int nor bool.
    """
    name = QJSPrimitiveValue._findOperatorName(operators)
    sides = QJSPrimitiveValue.__integer_names__
    if lhsType not in sides or rhsType not in sides:
      infoSpec = """Each side is read as int or as bool, not as '%s' and
      '%s'."""
      info = infoSpec % (lhsType.__name__, rhsType.__name__)
      raise TypeError(' '.join(info.split()))
    ritualName = 'ritual_cute_operate_on_integers_%s_%s_%s' % (
        name, sides[lhsType], sides[rhsType])
    address = Rituals.callFrom(
        'QtQml', ritualName,
        CuteMixin._addressOf(lhs), CuteMixin._addressOf(rhs))
    return QJSPrimitiveValue._cuteOwning(address)

  @staticmethod
  def _findOperatorName(operators: type) -> str:
    """Gives the name of a struct of operators of QJSPrimitiveValue, for
    'operate' and 'operateOnIntegers'. Written by hand."""
    name = getattr(operators, '__name__', None)
    if name not in QJSPrimitiveValue.__operator_names__ or getattr(
        QJSPrimitiveValue, name) is not operators:
      infoSpec = """'%s' is none of QJSPrimitiveValue.AddOperators,
      SubOperators, MulOperators and DivOperators."""
      raise TypeError(' '.join((infoSpec % name).split()))
    return name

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
