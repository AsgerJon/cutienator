"""
QV4::Runtime binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4runtimeapi_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Runtime to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Runtime(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Runtime: a plain Python object standing in front
  of one C++ QV4::Runtime.

  C++ hands a QV4::Runtime around as a copy, so every C++ QV4::Runtime behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Runtime yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QHash<const void *, const char *> QV4::Runtime::symbolTable()':
    gives a type Python has no way to take yet.
  - Qt's 'QV4::Runtime::~Runtime()': the destructor: Python removes its C++
    QV4::Runtime by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Runtime is created at the first use, not by
    'QV4::Runtime(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Runtime back gives a copy the ritual made for
    Python, in a new cute QV4::Runtime.
  - Each name of Qt's QV4::Runtime that has no cute function yet,
    'symbolTable', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QV4::Runtime, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ChangesContext(CuteNum, scoped=True):
    """
    The enum 'QV4::Runtime::ChangesContext' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)

  class LastArgumentIsOutputValue(CuteNum, scoped=True):
    """
    The enum 'QV4::Runtime::LastArgumentIsOutputValue' of Qt, with the 2
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)

  class Pure(CuteNum, scoped=True):
    """
    The enum 'QV4::Runtime::Pure' of Qt, with the 2 names Qt gives in it. C++
    keeps these names inside the enum, so the class that holds the enum does
    not have them.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)

  class Throws(CuteNum, scoped=True):
    """
    The enum 'QV4::Runtime::Throws' of Qt, with the 2 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)

  #  The classes Qt writes inside QV4::Runtime, each a class in here as in
  #  C++.

  class Add(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Add: a plain Python object standing
    in front of one C++ QV4::Runtime::Add.

    C++ hands a QV4::Runtime::Add around as a copy, so every C++
    QV4::Runtime::Add behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Add that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Add::~Add()': the destructor: Python removes its
      C++ QV4::Runtime::Add by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Add is created at the first use, not by
      'QV4::Runtime::Add(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Add back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Add.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        left: QV4.Value,
        right: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Add::call(ExecutionEngine *a0,
      const Value &a1, const Value &a2)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-add.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Add::call(ExecutionEngine *a0, const
      #      Value &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime3Add4callEPNS_15ExecutionEngineERKNS_5Value'
          'ES6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(left),
          CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Add'

    #  Qt's '~QV4::Runtime::Add()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Add behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3AddD1Ev'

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

    def __copy__(self) -> Add:
      """
      Gives a new QV4::Runtime::Add made by Qt's copy constructor: a C++
      QV4::Runtime::Add of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Add(self)

    def __deepcopy__(self, memo: dict) -> Add:
      """As '__copy__': C++ copies a QV4::Runtime::Add whole."""
      return Runtime.Add(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Add::Add()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-add.html#Add
      """
      #  QV4::Runtime::Add::Add()
      self._noteCreation(Runtime.Add, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3AddC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Add) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Add::Add(const
      QV4::Runtime::Add &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-add.html#Add

      Parameters
      ----------

      other : Runtime.Add
        Passed on as a value: Qt reads the C++ QV4::Runtime::Add, which stays
        Python's own.
      """
      #  QV4::Runtime::Add::Add(const QV4::Runtime::Add &other)
      self._noteCreation(Runtime.Add, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3AddC1ERKS1_', self._valueOf(other),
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

  class ArrayLiteral(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ArrayLiteral: a plain Python object
    standing in front of one C++ QV4::Runtime::ArrayLiteral.

    C++ hands a QV4::Runtime::ArrayLiteral around as a copy, so every C++
    QV4::Runtime::ArrayLiteral behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ArrayLiteral that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ArrayLiteral::~ArrayLiteral()': the destructor:
      Python removes its C++ QV4::Runtime::ArrayLiteral by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ArrayLiteral is created at the first use, not by
      'QV4::Runtime::ArrayLiteral(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ArrayLiteral back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::ArrayLiteral.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int)
    @overload(WAIT['QV4.ExecutionEngine'], NoneType, int)
    @overload(NoneType, WAIT['QV4.Value'], int)
    @overload(NoneType, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        values: Optional[QV4.Value],
        length: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::ArrayLiteral::call(ExecutionEngine *a0, Value *a1, uint
      a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-arrayliteral.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      values : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      length : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::ArrayLiteral::call(ExecutionEngine *a0,
      #      Value *a1, uint a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime12ArrayLiteral4callEPNS_15ExecutionEngineEP'
          'NS_5ValueEj',
          CuteMixin._addressOf(engine), CuteMixin._addressOf(values), length,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ArrayLiteral'

    #  Qt's '~QV4::Runtime::ArrayLiteral()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::ArrayLiteral behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12ArrayLiteralD1Ev'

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

    def __copy__(self) -> ArrayLiteral:
      """
      Gives a new QV4::Runtime::ArrayLiteral made by Qt's copy constructor: a
      C++ QV4::Runtime::ArrayLiteral of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.ArrayLiteral(self)

    def __deepcopy__(self, memo: dict) -> ArrayLiteral:
      """As '__copy__': C++ copies a QV4::Runtime::ArrayLiteral whole."""
      return Runtime.ArrayLiteral(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ArrayLiteral::ArrayLiteral()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-arrayliteral.html#ArrayLiteral
      """
      #  QV4::Runtime::ArrayLiteral::ArrayLiteral()
      self._noteCreation(Runtime.ArrayLiteral, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12ArrayLiteralC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.ArrayLiteral) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ArrayLiteral::ArrayLiteral(const
      QV4::Runtime::ArrayLiteral &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-arrayliteral.html#ArrayLiteral

      Parameters
      ----------

      other : Runtime.ArrayLiteral
        Passed on as a value: Qt reads the C++ QV4::Runtime::ArrayLiteral,
        which stays Python's own.
      """
      #  QV4::Runtime::ArrayLiteral::ArrayLiteral(const
      #      QV4::Runtime::ArrayLiteral &other)
      self._noteCreation(Runtime.ArrayLiteral, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12ArrayLiteralC1ERKS1_',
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

  class As(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::As: a plain Python object standing in
    front of one C++ QV4::Runtime::As.

    C++ hands a QV4::Runtime::As around as a copy, so every C++
    QV4::Runtime::As behind a cute one is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::As that has a ritual and that Python
    can call so far, 1 name in all: 'call'. It can be made from Python, in 2
    ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::As::~As()': the destructor: Python removes its C++
      QV4::Runtime::As by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::As is created at the first use, not by
      'QV4::Runtime::As(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::As back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::As.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        lval: QV4.Value,
        rval: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::As::call(ExecutionEngine *a0,
      const Value &a1, const Value &a2)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-as.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      lval : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      rval : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::As::call(ExecutionEngine *a0, const
      #      Value &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime2As4callEPNS_15ExecutionEngineERKNS_5ValueE'
          'S6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(lval),
          CuteMixin._valueOf(rval),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::As'

    #  Qt's '~QV4::Runtime::As()'. Naming it makes this a value class: Python
    #  owns every C++ QV4::Runtime::As behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime2AsD1Ev'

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

    def __copy__(self) -> As:
      """
      Gives a new QV4::Runtime::As made by Qt's copy constructor: a C++
      QV4::Runtime::As of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.As(self)

    def __deepcopy__(self, memo: dict) -> As:
      """As '__copy__': C++ copies a QV4::Runtime::As whole."""
      return Runtime.As(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::As::As()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-as.html#As
      """
      #  QV4::Runtime::As::As()
      self._noteCreation(Runtime.As, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime2AsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.As) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::As::As(const
      QV4::Runtime::As &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-as.html#As

      Parameters
      ----------

      other : Runtime.As
        Passed on as a value: Qt reads the C++ QV4::Runtime::As, which stays
        Python's own.
      """
      #  QV4::Runtime::As::As(const QV4::Runtime::As &other)
      self._noteCreation(Runtime.As, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime2AsC1ERKS1_', self._valueOf(other),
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

  class BitAnd(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::BitAnd: a plain Python object
    standing in front of one C++ QV4::Runtime::BitAnd.

    C++ hands a QV4::Runtime::BitAnd around as a copy, so every C++
    QV4::Runtime::BitAnd behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::BitAnd that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::BitAnd::~BitAnd()': the destructor: Python removes
      its C++ QV4::Runtime::BitAnd by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::BitAnd is created at the first use, not by
      'QV4::Runtime::BitAnd(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::BitAnd back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::BitAnd.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::BitAnd::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitand.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::BitAnd::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6BitAnd4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::BitAnd'

    #  Qt's '~QV4::Runtime::BitAnd()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::BitAnd behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime6BitAndD1Ev'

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

    def __copy__(self) -> BitAnd:
      """
      Gives a new QV4::Runtime::BitAnd made by Qt's copy constructor: a C++
      QV4::Runtime::BitAnd of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.BitAnd(self)

    def __deepcopy__(self, memo: dict) -> BitAnd:
      """As '__copy__': C++ copies a QV4::Runtime::BitAnd whole."""
      return Runtime.BitAnd(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::BitAnd::BitAnd()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitand.html#BitAnd
      """
      #  QV4::Runtime::BitAnd::BitAnd()
      self._noteCreation(Runtime.BitAnd, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6BitAndC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.BitAnd) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::BitAnd::BitAnd(const
      QV4::Runtime::BitAnd &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitand.html#BitAnd

      Parameters
      ----------

      other : Runtime.BitAnd
        Passed on as a value: Qt reads the C++ QV4::Runtime::BitAnd, which
        stays Python's own.
      """
      #  QV4::Runtime::BitAnd::BitAnd(const QV4::Runtime::BitAnd &other)
      self._noteCreation(Runtime.BitAnd, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6BitAndC1ERKS1_',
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

  class BitOr(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::BitOr: a plain Python object standing
    in front of one C++ QV4::Runtime::BitOr.

    C++ hands a QV4::Runtime::BitOr around as a copy, so every C++
    QV4::Runtime::BitOr behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::BitOr that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::BitOr::~BitOr()': the destructor: Python removes
      its C++ QV4::Runtime::BitOr by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::BitOr is created at the first use, not by
      'QV4::Runtime::BitOr(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::BitOr back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::BitOr.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::BitOr::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitor.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::BitOr::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime5BitOr4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::BitOr'

    #  Qt's '~QV4::Runtime::BitOr()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::BitOr behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime5BitOrD1Ev'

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

    def __copy__(self) -> BitOr:
      """
      Gives a new QV4::Runtime::BitOr made by Qt's copy constructor: a C++
      QV4::Runtime::BitOr of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.BitOr(self)

    def __deepcopy__(self, memo: dict) -> BitOr:
      """As '__copy__': C++ copies a QV4::Runtime::BitOr whole."""
      return Runtime.BitOr(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::BitOr::BitOr()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitor.html#BitOr
      """
      #  QV4::Runtime::BitOr::BitOr()
      self._noteCreation(Runtime.BitOr, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime5BitOrC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.BitOr) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::BitOr::BitOr(const
      QV4::Runtime::BitOr &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitor.html#BitOr

      Parameters
      ----------

      other : Runtime.BitOr
        Passed on as a value: Qt reads the C++ QV4::Runtime::BitOr, which
        stays Python's own.
      """
      #  QV4::Runtime::BitOr::BitOr(const QV4::Runtime::BitOr &other)
      self._noteCreation(Runtime.BitOr, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime5BitOrC1ERKS1_',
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

  class BitXor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::BitXor: a plain Python object
    standing in front of one C++ QV4::Runtime::BitXor.

    C++ hands a QV4::Runtime::BitXor around as a copy, so every C++
    QV4::Runtime::BitXor behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::BitXor that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::BitXor::~BitXor()': the destructor: Python removes
      its C++ QV4::Runtime::BitXor by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::BitXor is created at the first use, not by
      'QV4::Runtime::BitXor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::BitXor back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::BitXor.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::BitXor::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitxor.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::BitXor::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6BitXor4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::BitXor'

    #  Qt's '~QV4::Runtime::BitXor()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::BitXor behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime6BitXorD1Ev'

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

    def __copy__(self) -> BitXor:
      """
      Gives a new QV4::Runtime::BitXor made by Qt's copy constructor: a C++
      QV4::Runtime::BitXor of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.BitXor(self)

    def __deepcopy__(self, memo: dict) -> BitXor:
      """As '__copy__': C++ copies a QV4::Runtime::BitXor whole."""
      return Runtime.BitXor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::BitXor::BitXor()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitxor.html#BitXor
      """
      #  QV4::Runtime::BitXor::BitXor()
      self._noteCreation(Runtime.BitXor, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6BitXorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.BitXor) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::BitXor::BitXor(const
      QV4::Runtime::BitXor &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-bitxor.html#BitXor

      Parameters
      ----------

      other : Runtime.BitXor
        Passed on as a value: Qt reads the C++ QV4::Runtime::BitXor, which
        stays Python's own.
      """
      #  QV4::Runtime::BitXor::BitXor(const QV4::Runtime::BitXor &other)
      self._noteCreation(Runtime.BitXor, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6BitXorC1ERKS1_',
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

  class CallGlobalLookup(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallGlobalLookup: a plain Python
    object standing in front of one C++ QV4::Runtime::CallGlobalLookup.

    C++ hands a QV4::Runtime::CallGlobalLookup around as a copy, so every C++
    QV4::Runtime::CallGlobalLookup behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallGlobalLookup that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallGlobalLookup::~CallGlobalLookup()': the
      destructor: Python removes its C++ QV4::Runtime::CallGlobalLookup by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallGlobalLookup is created at the first use, not
      by 'QV4::Runtime::CallGlobalLookup(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallGlobalLookup back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CallGlobalLookup.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'], int)
    @overload(WAIT['QV4.ExecutionEngine'], int, NoneType, int)
    @overload(NoneType, int, WAIT['QV4.Value'], int)
    @overload(NoneType, int, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        index: int,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CallGlobalLookup::call(ExecutionEngine *a0, uint a1,
      Value *a2, int a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callgloballookup.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::CallGlobalLookup::call(ExecutionEngine
      #      *a0, uint a1, Value *a2, int a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime16CallGlobalLookup4callEPNS_15ExecutionEngi'
          'neEjPNS_5ValueEi',
          CuteMixin._addressOf(engine), index, CuteMixin._addressOf(argv),
          argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallGlobalLookup'

    #  Qt's '~QV4::Runtime::CallGlobalLookup()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CallGlobalLookup behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime16CallGlobalLookupD1Ev'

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

    def __copy__(self) -> CallGlobalLookup:
      """
      Gives a new QV4::Runtime::CallGlobalLookup made by Qt's copy
      constructor: a C++ QV4::Runtime::CallGlobalLookup of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CallGlobalLookup(self)

    def __deepcopy__(self, memo: dict) -> CallGlobalLookup:
      """As '__copy__': C++ copies a QV4::Runtime::CallGlobalLookup whole."""
      return Runtime.CallGlobalLookup(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallGlobalLookup::CallGlobalLookup()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callgloballookup.html
      """
      #  QV4::Runtime::CallGlobalLookup::CallGlobalLookup()
      self._noteCreation(Runtime.CallGlobalLookup, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16CallGlobalLookupC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallGlobalLookup) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallGlobalLookup::CallGlobalLookup(const
      QV4::Runtime::CallGlobalLookup &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callgloballookup.html

      Parameters
      ----------

      other : Runtime.CallGlobalLookup
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CallGlobalLookup, which stays Python's own.
      """
      #  QV4::Runtime::CallGlobalLookup::CallGlobalLookup(const
      #      QV4::Runtime::CallGlobalLookup &other)
      self._noteCreation(Runtime.CallGlobalLookup, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16CallGlobalLookupC1ERKS1_',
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

  class CallName(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallName: a plain Python object
    standing in front of one C++ QV4::Runtime::CallName.

    C++ hands a QV4::Runtime::CallName around as a copy, so every C++
    QV4::Runtime::CallName behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallName that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallName::~CallName()': the destructor: Python
      removes its C++ QV4::Runtime::CallName by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallName is created at the first use, not by
      'QV4::Runtime::CallName(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallName back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::CallName.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'], int)
    @overload(WAIT['QV4.ExecutionEngine'], int, NoneType, int)
    @overload(NoneType, int, WAIT['QV4.Value'], int)
    @overload(NoneType, int, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        nameIndex: int,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::CallName::call(ExecutionEngine
      *a0, int a1, Value *a2, int a3)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-callname.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      nameIndex : int
        Passed on as it is.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::CallName::call(ExecutionEngine *a0, int
      #      a1, Value *a2, int a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime8CallName4callEPNS_15ExecutionEngineEiPNS_5'
          'ValueEi',
          CuteMixin._addressOf(engine), nameIndex,
          CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallName'

    #  Qt's '~QV4::Runtime::CallName()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::CallName behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime8CallNameD1Ev'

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

    def __copy__(self) -> CallName:
      """
      Gives a new QV4::Runtime::CallName made by Qt's copy constructor: a C++
      QV4::Runtime::CallName of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.CallName(self)

    def __deepcopy__(self, memo: dict) -> CallName:
      """As '__copy__': C++ copies a QV4::Runtime::CallName whole."""
      return Runtime.CallName(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::CallName::CallName()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callname.html#CallName
      """
      #  QV4::Runtime::CallName::CallName()
      self._noteCreation(Runtime.CallName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8CallNameC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallName) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::CallName::CallName(const
      QV4::Runtime::CallName &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callname.html#CallName

      Parameters
      ----------

      other : Runtime.CallName
        Passed on as a value: Qt reads the C++ QV4::Runtime::CallName, which
        stays Python's own.
      """
      #  QV4::Runtime::CallName::CallName(const QV4::Runtime::CallName
      #      &other)
      self._noteCreation(Runtime.CallName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8CallNameC1ERKS1_',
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

  class CallPossiblyDirectEval(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallPossiblyDirectEval: a plain
    Python object standing in front of one C++
    QV4::Runtime::CallPossiblyDirectEval.

    C++ hands a QV4::Runtime::CallPossiblyDirectEval around as a copy, so
    every C++ QV4::Runtime::CallPossiblyDirectEval behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallPossiblyDirectEval that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallPossiblyDirectEval::~CallPossiblyDirectEval()':
      the destructor: Python removes its C++
      QV4::Runtime::CallPossiblyDirectEval by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallPossiblyDirectEval is created at the first
      use, not by 'QV4::Runtime::CallPossiblyDirectEval(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallPossiblyDirectEval back gives a
      copy the ritual made for Python, in a new cute
      QV4::Runtime::CallPossiblyDirectEval.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int)
    @overload(WAIT['QV4.ExecutionEngine'], NoneType, int)
    @overload(NoneType, WAIT['QV4.Value'], int)
    @overload(NoneType, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CallPossiblyDirectEval::call(ExecutionEngine *a0, Value
      *a1, int a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callpossiblydirecteval.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue
      #      QV4::Runtime::CallPossiblyDirectEval::call(ExecutionEngine *a0,
      #      Value *a1, int a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime22CallPossiblyDirectEval4callEPNS_15Executi'
          'onEngineEPNS_5ValueEi',
          CuteMixin._addressOf(engine), CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallPossiblyDirectEval'

    #  Qt's '~QV4::Runtime::CallPossiblyDirectEval()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QV4::Runtime::CallPossiblyDirectEval behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime22CallPossiblyDirectEvalD1Ev'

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

    def __copy__(self) -> CallPossiblyDirectEval:
      """
      Gives a new QV4::Runtime::CallPossiblyDirectEval made by Qt's copy
      constructor: a C++ QV4::Runtime::CallPossiblyDirectEval of its own,
      which Python owns, holding what this one holds.
      """
      return Runtime.CallPossiblyDirectEval(self)

    def __deepcopy__(self, memo: dict) -> CallPossiblyDirectEval:
      """As '__copy__': C++ copies a QV4::Runtime::CallPossiblyDirectEval whole."""
      return Runtime.CallPossiblyDirectEval(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallPossiblyDirectEval::CallPossiblyDirectEval()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callpossiblydirecteval.html
      """
      #  QV4::Runtime::CallPossiblyDirectEval::CallPossiblyDirectEval()
      self._noteCreation(
          Runtime.CallPossiblyDirectEval, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime22CallPossiblyDirectEvalC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallPossiblyDirectEval) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallPossiblyDirectEval::CallPossiblyDirectEval(const
      QV4::Runtime::CallPossiblyDirectEval &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callpossiblydirecteval.html

      Parameters
      ----------

      other : Runtime.CallPossiblyDirectEval
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CallPossiblyDirectEval, which stays Python's own.
      """
      #  QV4::Runtime::CallPossiblyDirectEval::CallPossiblyDirectEval(const
      #      QV4::Runtime::CallPossiblyDirectEval &other)
      self._noteCreation(
          Runtime.CallPossiblyDirectEval, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime22CallPossiblyDirectEvalC1ERKS1_',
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

  class CallProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallProperty: a plain Python object
    standing in front of one C++ QV4::Runtime::CallProperty.

    C++ hands a QV4::Runtime::CallProperty around as a copy, so every C++
    QV4::Runtime::CallProperty behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallProperty that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallProperty::~CallProperty()': the destructor:
      Python removes its C++ QV4::Runtime::CallProperty by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallProperty is created at the first use, not by
      'QV4::Runtime::CallProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallProperty back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CallProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int,
        WAIT['QV4.Value'], int,
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int, NoneType, int,
    )
    @overload(NoneType, WAIT['QV4.Value'], int, WAIT['QV4.Value'], int)
    @overload(NoneType, WAIT['QV4.Value'], int, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        baseRef: QV4.Value,
        nameIndex: int,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CallProperty::call(ExecutionEngine *a0, const Value &a1,
      int a2, Value *a3, int a4)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callproperty.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      baseRef : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      nameIndex : int
        Passed on as it is.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::CallProperty::call(ExecutionEngine *a0,
      #      const Value &a1, int a2, Value *a3, int a4)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime12CallProperty4callEPNS_15ExecutionEngineER'
          'KNS_5ValueEiPS4_i',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(baseRef),
          nameIndex, CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallProperty'

    #  Qt's '~QV4::Runtime::CallProperty()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CallProperty behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12CallPropertyD1Ev'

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

    def __copy__(self) -> CallProperty:
      """
      Gives a new QV4::Runtime::CallProperty made by Qt's copy constructor: a
      C++ QV4::Runtime::CallProperty of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.CallProperty(self)

    def __deepcopy__(self, memo: dict) -> CallProperty:
      """As '__copy__': C++ copies a QV4::Runtime::CallProperty whole."""
      return Runtime.CallProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallProperty::CallProperty()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callproperty.html#CallProperty
      """
      #  QV4::Runtime::CallProperty::CallProperty()
      self._noteCreation(Runtime.CallProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12CallPropertyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallProperty) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallProperty::CallProperty(const
      QV4::Runtime::CallProperty &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callproperty.html#CallProperty

      Parameters
      ----------

      other : Runtime.CallProperty
        Passed on as a value: Qt reads the C++ QV4::Runtime::CallProperty,
        which stays Python's own.
      """
      #  QV4::Runtime::CallProperty::CallProperty(const
      #      QV4::Runtime::CallProperty &other)
      self._noteCreation(Runtime.CallProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12CallPropertyC1ERKS1_',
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

  class CallPropertyLookup(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallPropertyLookup: a plain Python
    object standing in front of one C++ QV4::Runtime::CallPropertyLookup.

    C++ hands a QV4::Runtime::CallPropertyLookup around as a copy, so every
    C++ QV4::Runtime::CallPropertyLookup behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallPropertyLookup that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallPropertyLookup::~CallPropertyLookup()': the
      destructor: Python removes its C++ QV4::Runtime::CallPropertyLookup by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallPropertyLookup is created at the first use,
      not by 'QV4::Runtime::CallPropertyLookup(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallPropertyLookup back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CallPropertyLookup.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int,
        WAIT['QV4.Value'], int,
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int, NoneType, int,
    )
    @overload(NoneType, WAIT['QV4.Value'], int, WAIT['QV4.Value'], int)
    @overload(NoneType, WAIT['QV4.Value'], int, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        base: QV4.Value,
        index: int,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CallPropertyLookup::call(ExecutionEngine *a0, const Value
      &a1, uint a2, Value *a3, int a4)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callpropertylookup.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      base : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : int
        Passed on as it is.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::CallPropertyLookup::call(ExecutionEngine
      #      *a0, const Value &a1, uint a2, Value *a3, int a4)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime18CallPropertyLookup4callEPNS_15ExecutionEn'
          'gineERKNS_5ValueEjPS4_i',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(base), index,
          CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallPropertyLookup'

    #  Qt's '~QV4::Runtime::CallPropertyLookup()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CallPropertyLookup
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime18CallPropertyLookupD1Ev'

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

    def __copy__(self) -> CallPropertyLookup:
      """
      Gives a new QV4::Runtime::CallPropertyLookup made by Qt's copy
      constructor: a C++ QV4::Runtime::CallPropertyLookup of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CallPropertyLookup(self)

    def __deepcopy__(self, memo: dict) -> CallPropertyLookup:
      """As '__copy__': C++ copies a QV4::Runtime::CallPropertyLookup whole."""
      return Runtime.CallPropertyLookup(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallPropertyLookup::CallPropertyLookup()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callpropertylookup.html
      """
      #  QV4::Runtime::CallPropertyLookup::CallPropertyLookup()
      self._noteCreation(
          Runtime.CallPropertyLookup, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18CallPropertyLookupC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallPropertyLookup) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallPropertyLookup::CallPropertyLookup(const
      QV4::Runtime::CallPropertyLookup &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callpropertylookup.html

      Parameters
      ----------

      other : Runtime.CallPropertyLookup
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CallPropertyLookup, which stays Python's own.
      """
      #  QV4::Runtime::CallPropertyLookup::CallPropertyLookup(const
      #      QV4::Runtime::CallPropertyLookup &other)
      self._noteCreation(
          Runtime.CallPropertyLookup, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18CallPropertyLookupC1ERKS1_',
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

  class CallQmlContextPropertyLookup(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallQmlContextPropertyLookup: a plain
    Python object standing in front of one C++
    QV4::Runtime::CallQmlContextPropertyLookup.

    C++ hands a QV4::Runtime::CallQmlContextPropertyLookup around as a copy,
    so every C++ QV4::Runtime::CallQmlContextPropertyLookup behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallQmlContextPropertyLookup that
    has a ritual and that Python can call so far, 1 name in all: 'call'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallQmlContextPropertyLookup::
      ~CallQmlContextPropertyLookup()': the destructor: Python removes its
      C++ QV4::Runtime::CallQmlContextPropertyLookup by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallQmlContextPropertyLookup is created at the
      first use, not by 'QV4::Runtime::CallQmlContextPropertyLookup(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallQmlContextPropertyLookup back
      gives a copy the ritual made for Python, in a new cute
      QV4::Runtime::CallQmlContextPropertyLookup.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'], int)
    @overload(WAIT['QV4.ExecutionEngine'], int, NoneType, int)
    @overload(NoneType, int, WAIT['QV4.Value'], int)
    @overload(NoneType, int, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        index: int,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CallQmlContextPropertyLookup::call(ExecutionEngine *a0,
      uint a1, Value *a2, int a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callqmlcontextpropertylookup.html

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue
      #      QV4::Runtime::CallQmlContextPropertyLookup::call(ExecutionEngine
      #      *a0, uint a1, Value *a2, int a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime28CallQmlContextPropertyLookup4callEPNS_15E'
          'xecutionEngineEjPNS_5ValueEi',
          CuteMixin._addressOf(engine), index, CuteMixin._addressOf(argv),
          argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallQmlContextPropertyLookup'

    #  Qt's '~QV4::Runtime::CallQmlContextPropertyLookup()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Runtime::CallQmlContextPropertyLookup behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV47Runtime28CallQmlContextPropertyLookupD1Ev')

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

    def __copy__(self) -> CallQmlContextPropertyLookup:
      """
      Gives a new QV4::Runtime::CallQmlContextPropertyLookup made by Qt's
      copy constructor: a C++ QV4::Runtime::CallQmlContextPropertyLookup of
      its own, which Python owns, holding what this one holds.
      """
      return Runtime.CallQmlContextPropertyLookup(self)

    def __deepcopy__(self, memo: dict) -> CallQmlContextPropertyLookup:
      """As '__copy__': C++ copies a QV4::Runtime::CallQmlContextPropertyLookup whole."""
      return Runtime.CallQmlContextPropertyLookup(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallQmlContextPropertyLookup::
      CallQmlContextPropertyLookup()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callqmlcontextpropertylookup.html
      """
      #  QV4::Runtime::CallQmlContextPropertyLookup::
      #      CallQmlContextPropertyLookup()
      self._noteCreation(
          Runtime.CallQmlContextPropertyLookup, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime28CallQmlContextPropertyLookupC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallQmlContextPropertyLookup) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallQmlContextPropertyLookup::
      CallQmlContextPropertyLookup(const
      QV4::Runtime::CallQmlContextPropertyLookup &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callqmlcontextpropertylookup.html

      Parameters
      ----------

      other : Runtime.CallQmlContextPropertyLookup
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CallQmlContextPropertyLookup, which stays Python's own.
      """
      #  QV4::Runtime::CallQmlContextPropertyLookup::
      #      CallQmlContextPropertyLookup(const
      #      QV4::Runtime::CallQmlContextPropertyLookup &other)
      self._noteCreation(
          Runtime.CallQmlContextPropertyLookup, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime28CallQmlContextPropertyLookupC1ERKS1_',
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

  class CallValue(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallValue: a plain Python object
    standing in front of one C++ QV4::Runtime::CallValue.

    C++ hands a QV4::Runtime::CallValue around as a copy, so every C++
    QV4::Runtime::CallValue behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallValue that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallValue::~CallValue()': the destructor: Python
      removes its C++ QV4::Runtime::CallValue by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallValue is created at the first use, not by
      'QV4::Runtime::CallValue(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallValue back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CallValue.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        int,
    )
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], NoneType, int)
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], int)
    @overload(NoneType, WAIT['QV4.Value'], NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        func: QV4.Value,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::CallValue::call(ExecutionEngine
      *a0, const Value &a1, Value *a2, int a3)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-callvalue.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      func : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::CallValue::call(ExecutionEngine *a0,
      #      const Value &a1, Value *a2, int a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime9CallValue4callEPNS_15ExecutionEngineERKNS_'
          '5ValueEPS4_i',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(func),
          CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallValue'

    #  Qt's '~QV4::Runtime::CallValue()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::CallValue behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime9CallValueD1Ev'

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

    def __copy__(self) -> CallValue:
      """
      Gives a new QV4::Runtime::CallValue made by Qt's copy constructor: a
      C++ QV4::Runtime::CallValue of its own, which Python owns, holding what
      this one holds.
      """
      return Runtime.CallValue(self)

    def __deepcopy__(self, memo: dict) -> CallValue:
      """As '__copy__': C++ copies a QV4::Runtime::CallValue whole."""
      return Runtime.CallValue(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::CallValue::CallValue()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callvalue.html#CallValue
      """
      #  QV4::Runtime::CallValue::CallValue()
      self._noteCreation(Runtime.CallValue, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9CallValueC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallValue) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallValue::CallValue(const QV4::Runtime::CallValue
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callvalue.html#CallValue

      Parameters
      ----------

      other : Runtime.CallValue
        Passed on as a value: Qt reads the C++ QV4::Runtime::CallValue, which
        stays Python's own.
      """
      #  QV4::Runtime::CallValue::CallValue(const QV4::Runtime::CallValue
      #      &other)
      self._noteCreation(Runtime.CallValue, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9CallValueC1ERKS1_',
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

  class CallWithReceiver(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallWithReceiver: a plain Python
    object standing in front of one C++ QV4::Runtime::CallWithReceiver.

    C++ hands a QV4::Runtime::CallWithReceiver around as a copy, so every C++
    QV4::Runtime::CallWithReceiver behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallWithReceiver that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallWithReceiver::~CallWithReceiver()': the
      destructor: Python removes its C++ QV4::Runtime::CallWithReceiver by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallWithReceiver is created at the first use, not
      by 'QV4::Runtime::CallWithReceiver(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallWithReceiver back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CallWithReceiver.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        WAIT['QV4.Value'], int,
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        NoneType, int,
    )
    @overload(
        NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        int,
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        func: QV4.Value,
        thisObject: QV4.Value,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CallWithReceiver::call(ExecutionEngine *a0, const Value
      &a1, const Value &a2, Value *a3, int a4)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callwithreceiver.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      func : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      thisObject : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::CallWithReceiver::call(ExecutionEngine
      #      *a0, const Value &a1, const Value &a2, Value *a3, int a4)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime16CallWithReceiver4callEPNS_15ExecutionEngi'
          'neERKNS_5ValueES6_PS4_i',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(func),
          CuteMixin._valueOf(thisObject), CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallWithReceiver'

    #  Qt's '~QV4::Runtime::CallWithReceiver()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CallWithReceiver behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime16CallWithReceiverD1Ev'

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

    def __copy__(self) -> CallWithReceiver:
      """
      Gives a new QV4::Runtime::CallWithReceiver made by Qt's copy
      constructor: a C++ QV4::Runtime::CallWithReceiver of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CallWithReceiver(self)

    def __deepcopy__(self, memo: dict) -> CallWithReceiver:
      """As '__copy__': C++ copies a QV4::Runtime::CallWithReceiver whole."""
      return Runtime.CallWithReceiver(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallWithReceiver::CallWithReceiver()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callwithreceiver.html
      """
      #  QV4::Runtime::CallWithReceiver::CallWithReceiver()
      self._noteCreation(Runtime.CallWithReceiver, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16CallWithReceiverC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallWithReceiver) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallWithReceiver::CallWithReceiver(const
      QV4::Runtime::CallWithReceiver &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callwithreceiver.html

      Parameters
      ----------

      other : Runtime.CallWithReceiver
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CallWithReceiver, which stays Python's own.
      """
      #  QV4::Runtime::CallWithReceiver::CallWithReceiver(const
      #      QV4::Runtime::CallWithReceiver &other)
      self._noteCreation(Runtime.CallWithReceiver, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16CallWithReceiverC1ERKS1_',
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

  class CallWithSpread(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CallWithSpread: a plain Python object
    standing in front of one C++ QV4::Runtime::CallWithSpread.

    C++ hands a QV4::Runtime::CallWithSpread around as a copy, so every C++
    QV4::Runtime::CallWithSpread behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CallWithSpread that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CallWithSpread::~CallWithSpread()': the destructor:
      Python removes its C++ QV4::Runtime::CallWithSpread by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CallWithSpread is created at the first use, not
      by 'QV4::Runtime::CallWithSpread(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CallWithSpread back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CallWithSpread.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        WAIT['QV4.Value'], int,
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        NoneType, int,
    )
    @overload(
        NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        int,
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        function: QV4.Value,
        thisObject: QV4.Value,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CallWithSpread::call(ExecutionEngine *a0, const Value
      &a1, const Value &a2, Value *a3, int a4)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callwithspread.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      function : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      thisObject : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::CallWithSpread::call(ExecutionEngine
      #      *a0, const Value &a1, const Value &a2, Value *a3, int a4)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime14CallWithSpread4callEPNS_15ExecutionEngine'
          'ERKNS_5ValueES6_PS4_i',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(function),
          CuteMixin._valueOf(thisObject), CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CallWithSpread'

    #  Qt's '~QV4::Runtime::CallWithSpread()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CallWithSpread behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime14CallWithSpreadD1Ev'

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

    def __copy__(self) -> CallWithSpread:
      """
      Gives a new QV4::Runtime::CallWithSpread made by Qt's copy constructor:
      a C++ QV4::Runtime::CallWithSpread of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.CallWithSpread(self)

    def __deepcopy__(self, memo: dict) -> CallWithSpread:
      """As '__copy__': C++ copies a QV4::Runtime::CallWithSpread whole."""
      return Runtime.CallWithSpread(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallWithSpread::CallWithSpread()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callwithspread.html#CallWithSpread
      """
      #  QV4::Runtime::CallWithSpread::CallWithSpread()
      self._noteCreation(Runtime.CallWithSpread, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14CallWithSpreadC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CallWithSpread) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CallWithSpread::CallWithSpread(const
      QV4::Runtime::CallWithSpread &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-callwithspread.html#CallWithSpread

      Parameters
      ----------

      other : Runtime.CallWithSpread
        Passed on as a value: Qt reads the C++ QV4::Runtime::CallWithSpread,
        which stays Python's own.
      """
      #  QV4::Runtime::CallWithSpread::CallWithSpread(const
      #      QV4::Runtime::CallWithSpread &other)
      self._noteCreation(Runtime.CallWithSpread, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14CallWithSpreadC1ERKS1_',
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

  class CloneBlockContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CloneBlockContext: a plain Python
    object standing in front of one C++ QV4::Runtime::CloneBlockContext.

    C++ hands a QV4::Runtime::CloneBlockContext around as a copy, so every
    C++ QV4::Runtime::CloneBlockContext behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CloneBlockContext that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CloneBlockContext::~CloneBlockContext()': the
      destructor: Python removes its C++ QV4::Runtime::CloneBlockContext by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CloneBlockContext is created at the first use,
      not by 'QV4::Runtime::CloneBlockContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CloneBlockContext back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CloneBlockContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'])
    @overload(NoneType)
    def call(engine: Optional[QV4.ExecutionEngine]) -> None:
      """
      Calls Qt's 'void QV4::Runtime::CloneBlockContext::call(ExecutionEngine
      *a0)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-cloneblockcontext.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QV4::Runtime::CloneBlockContext::call(ExecutionEngine *a0)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime17CloneBlockContext4callEPNS_15ExecutionEng'
          'ineE',
          CuteMixin._addressOf(engine),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CloneBlockContext'

    #  Qt's '~QV4::Runtime::CloneBlockContext()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CloneBlockContext
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime17CloneBlockContextD1Ev'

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

    def __copy__(self) -> CloneBlockContext:
      """
      Gives a new QV4::Runtime::CloneBlockContext made by Qt's copy
      constructor: a C++ QV4::Runtime::CloneBlockContext of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CloneBlockContext(self)

    def __deepcopy__(self, memo: dict) -> CloneBlockContext:
      """As '__copy__': C++ copies a QV4::Runtime::CloneBlockContext whole."""
      return Runtime.CloneBlockContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CloneBlockContext::CloneBlockContext()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-cloneblockcontext.html
      """
      #  QV4::Runtime::CloneBlockContext::CloneBlockContext()
      self._noteCreation(Runtime.CloneBlockContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17CloneBlockContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CloneBlockContext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CloneBlockContext::CloneBlockContext(const
      QV4::Runtime::CloneBlockContext &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-cloneblockcontext.html

      Parameters
      ----------

      other : Runtime.CloneBlockContext
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CloneBlockContext, which stays Python's own.
      """
      #  QV4::Runtime::CloneBlockContext::CloneBlockContext(const
      #      QV4::Runtime::CloneBlockContext &other)
      self._noteCreation(Runtime.CloneBlockContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17CloneBlockContextC1ERKS1_',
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

  class Closure(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Closure: a plain Python object
    standing in front of one C++ QV4::Runtime::Closure.

    C++ hands a QV4::Runtime::Closure around as a copy, so every C++
    QV4::Runtime::Closure behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Closure that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Closure::~Closure()': the destructor: Python
      removes its C++ QV4::Runtime::Closure by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Closure is created at the first use, not by
      'QV4::Runtime::Closure(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Closure back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::Closure.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], functionId: int) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Closure::call(ExecutionEngine
      *a0, int a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-closure.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      functionId : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::Closure::call(ExecutionEngine *a0, int
      #      a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime7Closure4callEPNS_15ExecutionEngineEi',
          CuteMixin._addressOf(engine), functionId,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Closure'

    #  Qt's '~QV4::Runtime::Closure()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Closure behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime7ClosureD1Ev'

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

    def __copy__(self) -> Closure:
      """
      Gives a new QV4::Runtime::Closure made by Qt's copy constructor: a C++
      QV4::Runtime::Closure of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.Closure(self)

    def __deepcopy__(self, memo: dict) -> Closure:
      """As '__copy__': C++ copies a QV4::Runtime::Closure whole."""
      return Runtime.Closure(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Closure::Closure()',
      which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-closure.html#Closure
      """
      #  QV4::Runtime::Closure::Closure()
      self._noteCreation(Runtime.Closure, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime7ClosureC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Closure) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Closure::Closure(const
      QV4::Runtime::Closure &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-closure.html#Closure

      Parameters
      ----------

      other : Runtime.Closure
        Passed on as a value: Qt reads the C++ QV4::Runtime::Closure, which
        stays Python's own.
      """
      #  QV4::Runtime::Closure::Closure(const QV4::Runtime::Closure &other)
      self._noteCreation(Runtime.Closure, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime7ClosureC1ERKS1_',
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

  class CompareEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareEqual: a plain Python object
    standing in front of one C++ QV4::Runtime::CompareEqual.

    C++ hands a QV4::Runtime::CompareEqual around as a copy, so every C++
    QV4::Runtime::CompareEqual behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareEqual that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareEqual::~CompareEqual()': the destructor:
      Python removes its C++ QV4::Runtime::CompareEqual by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareEqual is created at the first use, not by
      'QV4::Runtime::CompareEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareEqual back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CompareEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareEqual::call(const Value &a0,
      const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-compareequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareEqual::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime12CompareEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareEqual'

    #  Qt's '~QV4::Runtime::CompareEqual()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CompareEqual behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12CompareEqualD1Ev'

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

    def __copy__(self) -> CompareEqual:
      """
      Gives a new QV4::Runtime::CompareEqual made by Qt's copy constructor: a
      C++ QV4::Runtime::CompareEqual of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.CompareEqual(self)

    def __deepcopy__(self, memo: dict) -> CompareEqual:
      """As '__copy__': C++ copies a QV4::Runtime::CompareEqual whole."""
      return Runtime.CompareEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareEqual::CompareEqual()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-compareequal.html#CompareEqual
      """
      #  QV4::Runtime::CompareEqual::CompareEqual()
      self._noteCreation(Runtime.CompareEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12CompareEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareEqual::CompareEqual(const
      QV4::Runtime::CompareEqual &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-compareequal.html#CompareEqual

      Parameters
      ----------

      other : Runtime.CompareEqual
        Passed on as a value: Qt reads the C++ QV4::Runtime::CompareEqual,
        which stays Python's own.
      """
      #  QV4::Runtime::CompareEqual::CompareEqual(const
      #      QV4::Runtime::CompareEqual &other)
      self._noteCreation(Runtime.CompareEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12CompareEqualC1ERKS1_',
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

  class CompareGreaterEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareGreaterEqual: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareGreaterEqual.

    C++ hands a QV4::Runtime::CompareGreaterEqual around as a copy, so every
    C++ QV4::Runtime::CompareGreaterEqual behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareGreaterEqual that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareGreaterEqual::~CompareGreaterEqual()': the
      destructor: Python removes its C++ QV4::Runtime::CompareGreaterEqual by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareGreaterEqual is created at the first use,
      not by 'QV4::Runtime::CompareGreaterEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareGreaterEqual back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CompareGreaterEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(l: QV4.Value, r: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareGreaterEqual::call(const Value
      &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparegreaterequal.html#call

      Parameters
      ----------

      l : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      r : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareGreaterEqual::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime19CompareGreaterEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(l), CuteMixin._valueOf(r),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareGreaterEqual'

    #  Qt's '~QV4::Runtime::CompareGreaterEqual()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CompareGreaterEqual
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime19CompareGreaterEqualD1Ev'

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

    def __copy__(self) -> CompareGreaterEqual:
      """
      Gives a new QV4::Runtime::CompareGreaterEqual made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareGreaterEqual of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CompareGreaterEqual(self)

    def __deepcopy__(self, memo: dict) -> CompareGreaterEqual:
      """As '__copy__': C++ copies a QV4::Runtime::CompareGreaterEqual whole."""
      return Runtime.CompareGreaterEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareGreaterEqual::CompareGreaterEqual()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparegreaterequal.html
      """
      #  QV4::Runtime::CompareGreaterEqual::CompareGreaterEqual()
      self._noteCreation(
          Runtime.CompareGreaterEqual, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19CompareGreaterEqualC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareGreaterEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareGreaterEqual::CompareGreaterEqual(const
      QV4::Runtime::CompareGreaterEqual &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparegreaterequal.html

      Parameters
      ----------

      other : Runtime.CompareGreaterEqual
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CompareGreaterEqual, which stays Python's own.
      """
      #  QV4::Runtime::CompareGreaterEqual::CompareGreaterEqual(const
      #      QV4::Runtime::CompareGreaterEqual &other)
      self._noteCreation(
          Runtime.CompareGreaterEqual, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19CompareGreaterEqualC1ERKS1_',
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

  class CompareGreaterThan(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareGreaterThan: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareGreaterThan.

    C++ hands a QV4::Runtime::CompareGreaterThan around as a copy, so every
    C++ QV4::Runtime::CompareGreaterThan behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareGreaterThan that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareGreaterThan::~CompareGreaterThan()': the
      destructor: Python removes its C++ QV4::Runtime::CompareGreaterThan by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareGreaterThan is created at the first use,
      not by 'QV4::Runtime::CompareGreaterThan(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareGreaterThan back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CompareGreaterThan.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(l: QV4.Value, r: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareGreaterThan::call(const Value
      &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparegreaterthan.html#call

      Parameters
      ----------

      l : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      r : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareGreaterThan::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime18CompareGreaterThan4callERKNS_5ValueES4_',
          CuteMixin._valueOf(l), CuteMixin._valueOf(r),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareGreaterThan'

    #  Qt's '~QV4::Runtime::CompareGreaterThan()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CompareGreaterThan
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime18CompareGreaterThanD1Ev'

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

    def __copy__(self) -> CompareGreaterThan:
      """
      Gives a new QV4::Runtime::CompareGreaterThan made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareGreaterThan of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CompareGreaterThan(self)

    def __deepcopy__(self, memo: dict) -> CompareGreaterThan:
      """As '__copy__': C++ copies a QV4::Runtime::CompareGreaterThan whole."""
      return Runtime.CompareGreaterThan(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareGreaterThan::CompareGreaterThan()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparegreaterthan.html
      """
      #  QV4::Runtime::CompareGreaterThan::CompareGreaterThan()
      self._noteCreation(
          Runtime.CompareGreaterThan, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18CompareGreaterThanC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareGreaterThan) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareGreaterThan::CompareGreaterThan(const
      QV4::Runtime::CompareGreaterThan &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparegreaterthan.html

      Parameters
      ----------

      other : Runtime.CompareGreaterThan
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CompareGreaterThan, which stays Python's own.
      """
      #  QV4::Runtime::CompareGreaterThan::CompareGreaterThan(const
      #      QV4::Runtime::CompareGreaterThan &other)
      self._noteCreation(
          Runtime.CompareGreaterThan, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18CompareGreaterThanC1ERKS1_',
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

  class CompareIn(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareIn: a plain Python object
    standing in front of one C++ QV4::Runtime::CompareIn.

    C++ hands a QV4::Runtime::CompareIn around as a copy, so every C++
    QV4::Runtime::CompareIn behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareIn that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareIn::~CompareIn()': the destructor: Python
      removes its C++ QV4::Runtime::CompareIn by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareIn is created at the first use, not by
      'QV4::Runtime::CompareIn(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareIn back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CompareIn.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        left: QV4.Value,
        right: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareIn::call(ExecutionEngine *a0,
      const Value &a1, const Value &a2)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-comparein.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareIn::call(ExecutionEngine *a0, const Value
      #      &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime9CompareIn4callEPNS_15ExecutionEngineERKNS_'
          '5ValueES6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(left),
          CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareIn'

    #  Qt's '~QV4::Runtime::CompareIn()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::CompareIn behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime9CompareInD1Ev'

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

    def __copy__(self) -> CompareIn:
      """
      Gives a new QV4::Runtime::CompareIn made by Qt's copy constructor: a
      C++ QV4::Runtime::CompareIn of its own, which Python owns, holding what
      this one holds.
      """
      return Runtime.CompareIn(self)

    def __deepcopy__(self, memo: dict) -> CompareIn:
      """As '__copy__': C++ copies a QV4::Runtime::CompareIn whole."""
      return Runtime.CompareIn(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::CompareIn::CompareIn()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparein.html#CompareIn
      """
      #  QV4::Runtime::CompareIn::CompareIn()
      self._noteCreation(Runtime.CompareIn, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9CompareInC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareIn) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareIn::CompareIn(const QV4::Runtime::CompareIn
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparein.html#CompareIn

      Parameters
      ----------

      other : Runtime.CompareIn
        Passed on as a value: Qt reads the C++ QV4::Runtime::CompareIn, which
        stays Python's own.
      """
      #  QV4::Runtime::CompareIn::CompareIn(const QV4::Runtime::CompareIn
      #      &other)
      self._noteCreation(Runtime.CompareIn, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9CompareInC1ERKS1_',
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

  class CompareInstanceof(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareInstanceof: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareInstanceof.

    C++ hands a QV4::Runtime::CompareInstanceof around as a copy, so every
    C++ QV4::Runtime::CompareInstanceof behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareInstanceof that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareInstanceof::~CompareInstanceof()': the
      destructor: Python removes its C++ QV4::Runtime::CompareInstanceof by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareInstanceof is created at the first use,
      not by 'QV4::Runtime::CompareInstanceof(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareInstanceof back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CompareInstanceof.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        left: QV4.Value,
        right: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareInstanceof::call(ExecutionEngine
      *a0, const Value &a1, const Value &a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-compareinstanceof.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareInstanceof::call(ExecutionEngine *a0,
      #      const Value &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime17CompareInstanceof4callEPNS_15ExecutionEng'
          'ineERKNS_5ValueES6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(left),
          CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareInstanceof'

    #  Qt's '~QV4::Runtime::CompareInstanceof()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CompareInstanceof
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime17CompareInstanceofD1Ev'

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

    def __copy__(self) -> CompareInstanceof:
      """
      Gives a new QV4::Runtime::CompareInstanceof made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareInstanceof of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CompareInstanceof(self)

    def __deepcopy__(self, memo: dict) -> CompareInstanceof:
      """As '__copy__': C++ copies a QV4::Runtime::CompareInstanceof whole."""
      return Runtime.CompareInstanceof(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareInstanceof::CompareInstanceof()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-compareinstanceof.html
      """
      #  QV4::Runtime::CompareInstanceof::CompareInstanceof()
      self._noteCreation(Runtime.CompareInstanceof, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17CompareInstanceofC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareInstanceof) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareInstanceof::CompareInstanceof(const
      QV4::Runtime::CompareInstanceof &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-compareinstanceof.html

      Parameters
      ----------

      other : Runtime.CompareInstanceof
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CompareInstanceof, which stays Python's own.
      """
      #  QV4::Runtime::CompareInstanceof::CompareInstanceof(const
      #      QV4::Runtime::CompareInstanceof &other)
      self._noteCreation(Runtime.CompareInstanceof, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17CompareInstanceofC1ERKS1_',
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

  class CompareLessEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareLessEqual: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareLessEqual.

    C++ hands a QV4::Runtime::CompareLessEqual around as a copy, so every C++
    QV4::Runtime::CompareLessEqual behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareLessEqual that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareLessEqual::~CompareLessEqual()': the
      destructor: Python removes its C++ QV4::Runtime::CompareLessEqual by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareLessEqual is created at the first use, not
      by 'QV4::Runtime::CompareLessEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareLessEqual back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CompareLessEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(l: QV4.Value, r: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareLessEqual::call(const Value &a0,
      const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparelessequal.html#call

      Parameters
      ----------

      l : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      r : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareLessEqual::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime16CompareLessEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(l), CuteMixin._valueOf(r),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareLessEqual'

    #  Qt's '~QV4::Runtime::CompareLessEqual()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CompareLessEqual behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime16CompareLessEqualD1Ev'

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

    def __copy__(self) -> CompareLessEqual:
      """
      Gives a new QV4::Runtime::CompareLessEqual made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareLessEqual of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CompareLessEqual(self)

    def __deepcopy__(self, memo: dict) -> CompareLessEqual:
      """As '__copy__': C++ copies a QV4::Runtime::CompareLessEqual whole."""
      return Runtime.CompareLessEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareLessEqual::CompareLessEqual()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparelessequal.html
      """
      #  QV4::Runtime::CompareLessEqual::CompareLessEqual()
      self._noteCreation(Runtime.CompareLessEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16CompareLessEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareLessEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareLessEqual::CompareLessEqual(const
      QV4::Runtime::CompareLessEqual &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparelessequal.html

      Parameters
      ----------

      other : Runtime.CompareLessEqual
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CompareLessEqual, which stays Python's own.
      """
      #  QV4::Runtime::CompareLessEqual::CompareLessEqual(const
      #      QV4::Runtime::CompareLessEqual &other)
      self._noteCreation(Runtime.CompareLessEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16CompareLessEqualC1ERKS1_',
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

  class CompareLessThan(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareLessThan: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareLessThan.

    C++ hands a QV4::Runtime::CompareLessThan around as a copy, so every C++
    QV4::Runtime::CompareLessThan behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareLessThan that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareLessThan::~CompareLessThan()': the
      destructor: Python removes its C++ QV4::Runtime::CompareLessThan by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareLessThan is created at the first use, not
      by 'QV4::Runtime::CompareLessThan(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareLessThan back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CompareLessThan.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(l: QV4.Value, r: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareLessThan::call(const Value &a0,
      const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparelessthan.html#call

      Parameters
      ----------

      l : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      r : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareLessThan::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15CompareLessThan4callERKNS_5ValueES4_',
          CuteMixin._valueOf(l), CuteMixin._valueOf(r),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareLessThan'

    #  Qt's '~QV4::Runtime::CompareLessThan()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CompareLessThan behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15CompareLessThanD1Ev'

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

    def __copy__(self) -> CompareLessThan:
      """
      Gives a new QV4::Runtime::CompareLessThan made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareLessThan of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CompareLessThan(self)

    def __deepcopy__(self, memo: dict) -> CompareLessThan:
      """As '__copy__': C++ copies a QV4::Runtime::CompareLessThan whole."""
      return Runtime.CompareLessThan(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareLessThan::CompareLessThan()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparelessthan.html#CompareLessThan
      """
      #  QV4::Runtime::CompareLessThan::CompareLessThan()
      self._noteCreation(Runtime.CompareLessThan, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15CompareLessThanC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareLessThan) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareLessThan::CompareLessThan(const
      QV4::Runtime::CompareLessThan &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparelessthan.html#CompareLessThan

      Parameters
      ----------

      other : Runtime.CompareLessThan
        Passed on as a value: Qt reads the C++ QV4::Runtime::CompareLessThan,
        which stays Python's own.
      """
      #  QV4::Runtime::CompareLessThan::CompareLessThan(const
      #      QV4::Runtime::CompareLessThan &other)
      self._noteCreation(Runtime.CompareLessThan, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15CompareLessThanC1ERKS1_',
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

  class CompareNotEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareNotEqual: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareNotEqual.

    C++ hands a QV4::Runtime::CompareNotEqual around as a copy, so every C++
    QV4::Runtime::CompareNotEqual behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareNotEqual that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareNotEqual::~CompareNotEqual()': the
      destructor: Python removes its C++ QV4::Runtime::CompareNotEqual by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareNotEqual is created at the first use, not
      by 'QV4::Runtime::CompareNotEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareNotEqual back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CompareNotEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareNotEqual::call(const Value &a0,
      const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparenotequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareNotEqual::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15CompareNotEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareNotEqual'

    #  Qt's '~QV4::Runtime::CompareNotEqual()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CompareNotEqual behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15CompareNotEqualD1Ev'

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

    def __copy__(self) -> CompareNotEqual:
      """
      Gives a new QV4::Runtime::CompareNotEqual made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareNotEqual of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CompareNotEqual(self)

    def __deepcopy__(self, memo: dict) -> CompareNotEqual:
      """As '__copy__': C++ copies a QV4::Runtime::CompareNotEqual whole."""
      return Runtime.CompareNotEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareNotEqual::CompareNotEqual()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparenotequal.html#CompareNotEqual
      """
      #  QV4::Runtime::CompareNotEqual::CompareNotEqual()
      self._noteCreation(Runtime.CompareNotEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15CompareNotEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareNotEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareNotEqual::CompareNotEqual(const
      QV4::Runtime::CompareNotEqual &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparenotequal.html#CompareNotEqual

      Parameters
      ----------

      other : Runtime.CompareNotEqual
        Passed on as a value: Qt reads the C++ QV4::Runtime::CompareNotEqual,
        which stays Python's own.
      """
      #  QV4::Runtime::CompareNotEqual::CompareNotEqual(const
      #      QV4::Runtime::CompareNotEqual &other)
      self._noteCreation(Runtime.CompareNotEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15CompareNotEqualC1ERKS1_',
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

  class CompareStrictEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareStrictEqual: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareStrictEqual.

    C++ hands a QV4::Runtime::CompareStrictEqual around as a copy, so every
    C++ QV4::Runtime::CompareStrictEqual behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareStrictEqual that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareStrictEqual::~CompareStrictEqual()': the
      destructor: Python removes its C++ QV4::Runtime::CompareStrictEqual by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareStrictEqual is created at the first use,
      not by 'QV4::Runtime::CompareStrictEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareStrictEqual back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CompareStrictEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareStrictEqual::call(const Value
      &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparestrictequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareStrictEqual::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime18CompareStrictEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareStrictEqual'

    #  Qt's '~QV4::Runtime::CompareStrictEqual()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CompareStrictEqual
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime18CompareStrictEqualD1Ev'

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

    def __copy__(self) -> CompareStrictEqual:
      """
      Gives a new QV4::Runtime::CompareStrictEqual made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareStrictEqual of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CompareStrictEqual(self)

    def __deepcopy__(self, memo: dict) -> CompareStrictEqual:
      """As '__copy__': C++ copies a QV4::Runtime::CompareStrictEqual whole."""
      return Runtime.CompareStrictEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareStrictEqual::CompareStrictEqual()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparestrictequal.html
      """
      #  QV4::Runtime::CompareStrictEqual::CompareStrictEqual()
      self._noteCreation(
          Runtime.CompareStrictEqual, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18CompareStrictEqualC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareStrictEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareStrictEqual::CompareStrictEqual(const
      QV4::Runtime::CompareStrictEqual &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparestrictequal.html

      Parameters
      ----------

      other : Runtime.CompareStrictEqual
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CompareStrictEqual, which stays Python's own.
      """
      #  QV4::Runtime::CompareStrictEqual::CompareStrictEqual(const
      #      QV4::Runtime::CompareStrictEqual &other)
      self._noteCreation(
          Runtime.CompareStrictEqual, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18CompareStrictEqualC1ERKS1_',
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

  class CompareStrictNotEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CompareStrictNotEqual: a plain Python
    object standing in front of one C++ QV4::Runtime::CompareStrictNotEqual.

    C++ hands a QV4::Runtime::CompareStrictNotEqual around as a copy, so
    every C++ QV4::Runtime::CompareStrictNotEqual behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CompareStrictNotEqual that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CompareStrictNotEqual::~CompareStrictNotEqual()':
      the destructor: Python removes its C++
      QV4::Runtime::CompareStrictNotEqual by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CompareStrictNotEqual is created at the first
      use, not by 'QV4::Runtime::CompareStrictNotEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CompareStrictNotEqual back gives a
      copy the ritual made for Python, in a new cute
      QV4::Runtime::CompareStrictNotEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::CompareStrictNotEqual::call(const Value
      &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparestrictnotequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::CompareStrictNotEqual::call(const Value &a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime21CompareStrictNotEqual4callERKNS_5ValueES4'
          '_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CompareStrictNotEqual'

    #  Qt's '~QV4::Runtime::CompareStrictNotEqual()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CompareStrictNotEqual
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime21CompareStrictNotEqualD1Ev'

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

    def __copy__(self) -> CompareStrictNotEqual:
      """
      Gives a new QV4::Runtime::CompareStrictNotEqual made by Qt's copy
      constructor: a C++ QV4::Runtime::CompareStrictNotEqual of its own,
      which Python owns, holding what this one holds.
      """
      return Runtime.CompareStrictNotEqual(self)

    def __deepcopy__(self, memo: dict) -> CompareStrictNotEqual:
      """As '__copy__': C++ copies a QV4::Runtime::CompareStrictNotEqual whole."""
      return Runtime.CompareStrictNotEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareStrictNotEqual::CompareStrictNotEqual()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparestrictnotequal.html
      """
      #  QV4::Runtime::CompareStrictNotEqual::CompareStrictNotEqual()
      self._noteCreation(
          Runtime.CompareStrictNotEqual, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime21CompareStrictNotEqualC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CompareStrictNotEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CompareStrictNotEqual::CompareStrictNotEqual(const
      QV4::Runtime::CompareStrictNotEqual &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-comparestrictnotequal.html

      Parameters
      ----------

      other : Runtime.CompareStrictNotEqual
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CompareStrictNotEqual, which stays Python's own.
      """
      #  QV4::Runtime::CompareStrictNotEqual::CompareStrictNotEqual(const
      #      QV4::Runtime::CompareStrictNotEqual &other)
      self._noteCreation(
          Runtime.CompareStrictNotEqual, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime21CompareStrictNotEqualC1ERKS1_',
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

  class Construct(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Construct: a plain Python object
    standing in front of one C++ QV4::Runtime::Construct.

    C++ hands a QV4::Runtime::Construct around as a copy, so every C++
    QV4::Runtime::Construct behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Construct that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Construct::~Construct()': the destructor: Python
      removes its C++ QV4::Runtime::Construct by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Construct is created at the first use, not by
      'QV4::Runtime::Construct(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Construct back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::Construct.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        WAIT['QV4.Value'], int,
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        NoneType, int,
    )
    @overload(
        NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        int,
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        function: QV4.Value,
        newTarget: QV4.Value,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Construct::call(ExecutionEngine
      *a0, const Value &a1, const Value &a2, Value *a3, int a4)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-construct.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      function : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      newTarget : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::Construct::call(ExecutionEngine *a0,
      #      const Value &a1, const Value &a2, Value *a3, int a4)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime9Construct4callEPNS_15ExecutionEngineERKNS_'
          '5ValueES6_PS4_i',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(function),
          CuteMixin._valueOf(newTarget), CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Construct'

    #  Qt's '~QV4::Runtime::Construct()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Construct behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime9ConstructD1Ev'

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

    def __copy__(self) -> Construct:
      """
      Gives a new QV4::Runtime::Construct made by Qt's copy constructor: a
      C++ QV4::Runtime::Construct of its own, which Python owns, holding what
      this one holds.
      """
      return Runtime.Construct(self)

    def __deepcopy__(self, memo: dict) -> Construct:
      """As '__copy__': C++ copies a QV4::Runtime::Construct whole."""
      return Runtime.Construct(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Construct::Construct()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-construct.html#Construct
      """
      #  QV4::Runtime::Construct::Construct()
      self._noteCreation(Runtime.Construct, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9ConstructC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Construct) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::Construct::Construct(const QV4::Runtime::Construct
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-construct.html#Construct

      Parameters
      ----------

      other : Runtime.Construct
        Passed on as a value: Qt reads the C++ QV4::Runtime::Construct, which
        stays Python's own.
      """
      #  QV4::Runtime::Construct::Construct(const QV4::Runtime::Construct
      #      &other)
      self._noteCreation(Runtime.Construct, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9ConstructC1ERKS1_',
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

  class ConstructWithSpread(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ConstructWithSpread: a plain Python
    object standing in front of one C++ QV4::Runtime::ConstructWithSpread.

    C++ hands a QV4::Runtime::ConstructWithSpread around as a copy, so every
    C++ QV4::Runtime::ConstructWithSpread behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ConstructWithSpread that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ConstructWithSpread::~ConstructWithSpread()': the
      destructor: Python removes its C++ QV4::Runtime::ConstructWithSpread by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ConstructWithSpread is created at the first use,
      not by 'QV4::Runtime::ConstructWithSpread(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ConstructWithSpread back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::ConstructWithSpread.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        WAIT['QV4.Value'], int,
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        NoneType, int,
    )
    @overload(
        NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        int,
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        function: QV4.Value,
        newTarget: QV4.Value,
        argv: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::ConstructWithSpread::call(ExecutionEngine *a0, const
      Value &a1, const Value &a2, Value *a3, int a4)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-constructwithspread.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      function : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      newTarget : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      argv : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue
      #      QV4::Runtime::ConstructWithSpread::call(ExecutionEngine *a0,
      #      const Value &a1, const Value &a2, Value *a3, int a4)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime19ConstructWithSpread4callEPNS_15ExecutionE'
          'ngineERKNS_5ValueES6_PS4_i',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(function),
          CuteMixin._valueOf(newTarget), CuteMixin._addressOf(argv), argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ConstructWithSpread'

    #  Qt's '~QV4::Runtime::ConstructWithSpread()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::ConstructWithSpread
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime19ConstructWithSpreadD1Ev'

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

    def __copy__(self) -> ConstructWithSpread:
      """
      Gives a new QV4::Runtime::ConstructWithSpread made by Qt's copy
      constructor: a C++ QV4::Runtime::ConstructWithSpread of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.ConstructWithSpread(self)

    def __deepcopy__(self, memo: dict) -> ConstructWithSpread:
      """As '__copy__': C++ copies a QV4::Runtime::ConstructWithSpread whole."""
      return Runtime.ConstructWithSpread(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ConstructWithSpread::ConstructWithSpread()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-constructwithspread.html
      """
      #  QV4::Runtime::ConstructWithSpread::ConstructWithSpread()
      self._noteCreation(
          Runtime.ConstructWithSpread, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19ConstructWithSpreadC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.ConstructWithSpread) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ConstructWithSpread::ConstructWithSpread(const
      QV4::Runtime::ConstructWithSpread &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-constructwithspread.html

      Parameters
      ----------

      other : Runtime.ConstructWithSpread
        Passed on as a value: Qt reads the C++
        QV4::Runtime::ConstructWithSpread, which stays Python's own.
      """
      #  QV4::Runtime::ConstructWithSpread::ConstructWithSpread(const
      #      QV4::Runtime::ConstructWithSpread &other)
      self._noteCreation(
          Runtime.ConstructWithSpread, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19ConstructWithSpreadC1ERKS1_',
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

  class ConvertThisToObject(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ConvertThisToObject: a plain Python
    object standing in front of one C++ QV4::Runtime::ConvertThisToObject.

    C++ hands a QV4::Runtime::ConvertThisToObject around as a copy, so every
    C++ QV4::Runtime::ConvertThisToObject behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ConvertThisToObject that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ConvertThisToObject::~ConvertThisToObject()': the
      destructor: Python removes its C++ QV4::Runtime::ConvertThisToObject by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ConvertThisToObject is created at the first use,
      not by 'QV4::Runtime::ConvertThisToObject(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ConvertThisToObject back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::ConvertThisToObject.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(engine: Optional[QV4.ExecutionEngine], t: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::ConvertThisToObject::call(ExecutionEngine *a0, const
      Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-convertthistoobject.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      t : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue
      #      QV4::Runtime::ConvertThisToObject::call(ExecutionEngine *a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime19ConvertThisToObject4callEPNS_15ExecutionE'
          'ngineERKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(t),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ConvertThisToObject'

    #  Qt's '~QV4::Runtime::ConvertThisToObject()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::ConvertThisToObject
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime19ConvertThisToObjectD1Ev'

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

    def __copy__(self) -> ConvertThisToObject:
      """
      Gives a new QV4::Runtime::ConvertThisToObject made by Qt's copy
      constructor: a C++ QV4::Runtime::ConvertThisToObject of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.ConvertThisToObject(self)

    def __deepcopy__(self, memo: dict) -> ConvertThisToObject:
      """As '__copy__': C++ copies a QV4::Runtime::ConvertThisToObject whole."""
      return Runtime.ConvertThisToObject(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ConvertThisToObject::ConvertThisToObject()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-convertthistoobject.html
      """
      #  QV4::Runtime::ConvertThisToObject::ConvertThisToObject()
      self._noteCreation(
          Runtime.ConvertThisToObject, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19ConvertThisToObjectC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.ConvertThisToObject) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ConvertThisToObject::ConvertThisToObject(const
      QV4::Runtime::ConvertThisToObject &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-convertthistoobject.html

      Parameters
      ----------

      other : Runtime.ConvertThisToObject
        Passed on as a value: Qt reads the C++
        QV4::Runtime::ConvertThisToObject, which stays Python's own.
      """
      #  QV4::Runtime::ConvertThisToObject::ConvertThisToObject(const
      #      QV4::Runtime::ConvertThisToObject &other)
      self._noteCreation(
          Runtime.ConvertThisToObject, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19ConvertThisToObjectC1ERKS1_',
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

  class CreateClass(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CreateClass: a plain Python object
    standing in front of one C++ QV4::Runtime::CreateClass.

    C++ hands a QV4::Runtime::CreateClass around as a copy, so every C++
    QV4::Runtime::CreateClass behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CreateClass that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CreateClass::~CreateClass()': the destructor:
      Python removes its C++ QV4::Runtime::CreateClass by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CreateClass is created at the first use, not by
      'QV4::Runtime::CreateClass(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CreateClass back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::CreateClass.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'],
        WAIT['QV4.Value'],
    )
    @overload(WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'], NoneType)
    @overload(NoneType, int, WAIT['QV4.Value'], WAIT['QV4.Value'])
    @overload(NoneType, int, WAIT['QV4.Value'], NoneType)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        classIndex: int,
        superClass: QV4.Value,
        computedNames: Optional[QV4.Value],
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CreateClass::call(ExecutionEngine *a0, int a1, const
      Value &a2, Value *a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createclass.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      classIndex : int
        Passed on as it is.

      superClass : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      computedNames : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  ReturnedValue QV4::Runtime::CreateClass::call(ExecutionEngine *a0,
      #      int a1, const Value &a2, Value *a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime11CreateClass4callEPNS_15ExecutionEngineEiR'
          'KNS_5ValueEPS4_',
          CuteMixin._addressOf(engine), classIndex,
          CuteMixin._valueOf(superClass),
          CuteMixin._addressOf(computedNames),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CreateClass'

    #  Qt's '~QV4::Runtime::CreateClass()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::CreateClass behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime11CreateClassD1Ev'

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

    def __copy__(self) -> CreateClass:
      """
      Gives a new QV4::Runtime::CreateClass made by Qt's copy constructor: a
      C++ QV4::Runtime::CreateClass of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.CreateClass(self)

    def __deepcopy__(self, memo: dict) -> CreateClass:
      """As '__copy__': C++ copies a QV4::Runtime::CreateClass whole."""
      return Runtime.CreateClass(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateClass::CreateClass()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createclass.html#CreateClass
      """
      #  QV4::Runtime::CreateClass::CreateClass()
      self._noteCreation(Runtime.CreateClass, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11CreateClassC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.CreateClass) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateClass::CreateClass(const QV4::Runtime::CreateClass
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createclass.html#CreateClass

      Parameters
      ----------

      other : Runtime.CreateClass
        Passed on as a value: Qt reads the C++ QV4::Runtime::CreateClass,
        which stays Python's own.
      """
      #  QV4::Runtime::CreateClass::CreateClass(const
      #      QV4::Runtime::CreateClass &other)
      self._noteCreation(Runtime.CreateClass, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11CreateClassC1ERKS1_',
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

  class CreateMappedArgumentsObject(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CreateMappedArgumentsObject: a plain
    Python object standing in front of one C++
    QV4::Runtime::CreateMappedArgumentsObject.

    C++ hands a QV4::Runtime::CreateMappedArgumentsObject around as a copy,
    so every C++ QV4::Runtime::CreateMappedArgumentsObject behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CreateMappedArgumentsObject that has
    a ritual and that Python can call so far, 1 name in all: 'call'. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CreateMappedArgumentsObject::
      ~CreateMappedArgumentsObject()': the destructor: Python removes its C++
      QV4::Runtime::CreateMappedArgumentsObject by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CreateMappedArgumentsObject is created at the
      first use, not by 'QV4::Runtime::CreateMappedArgumentsObject(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CreateMappedArgumentsObject back
      gives a copy the ritual made for Python, in a new cute
      QV4::Runtime::CreateMappedArgumentsObject.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'])
    @overload(NoneType)
    def call(engine: Optional[QV4.ExecutionEngine]) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CreateMappedArgumentsObject::call(ExecutionEngine *a0)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createmappedargumentsobject.html

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  ReturnedValue
      #      QV4::Runtime::CreateMappedArgumentsObject::call(ExecutionEngine
      #      *a0)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime27CreateMappedArgumentsObject4callEPNS_15Ex'
          'ecutionEngineE',
          CuteMixin._addressOf(engine),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CreateMappedArgumentsObject'

    #  Qt's '~QV4::Runtime::CreateMappedArgumentsObject()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Runtime::CreateMappedArgumentsObject behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV47Runtime27CreateMappedArgumentsObjectD1Ev')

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

    def __copy__(self) -> CreateMappedArgumentsObject:
      """
      Gives a new QV4::Runtime::CreateMappedArgumentsObject made by Qt's copy
      constructor: a C++ QV4::Runtime::CreateMappedArgumentsObject of its
      own, which Python owns, holding what this one holds.
      """
      return Runtime.CreateMappedArgumentsObject(self)

    def __deepcopy__(self, memo: dict) -> CreateMappedArgumentsObject:
      """As '__copy__': C++ copies a QV4::Runtime::CreateMappedArgumentsObject whole."""
      return Runtime.CreateMappedArgumentsObject(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateMappedArgumentsObject::
      CreateMappedArgumentsObject()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createmappedargumentsobject.html
      """
      #  QV4::Runtime::CreateMappedArgumentsObject::
      #      CreateMappedArgumentsObject()
      self._noteCreation(
          Runtime.CreateMappedArgumentsObject, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime27CreateMappedArgumentsObjectC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CreateMappedArgumentsObject) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateMappedArgumentsObject::
      CreateMappedArgumentsObject(const
      QV4::Runtime::CreateMappedArgumentsObject &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createmappedargumentsobject.html

      Parameters
      ----------

      other : Runtime.CreateMappedArgumentsObject
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CreateMappedArgumentsObject, which stays Python's own.
      """
      #  QV4::Runtime::CreateMappedArgumentsObject::
      #      CreateMappedArgumentsObject(const
      #      QV4::Runtime::CreateMappedArgumentsObject &other)
      self._noteCreation(
          Runtime.CreateMappedArgumentsObject, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime27CreateMappedArgumentsObjectC1ERKS1_',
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

  class CreateRestParameter(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CreateRestParameter: a plain Python
    object standing in front of one C++ QV4::Runtime::CreateRestParameter.

    C++ hands a QV4::Runtime::CreateRestParameter around as a copy, so every
    C++ QV4::Runtime::CreateRestParameter behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CreateRestParameter that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CreateRestParameter::~CreateRestParameter()': the
      destructor: Python removes its C++ QV4::Runtime::CreateRestParameter by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CreateRestParameter is created at the first use,
      not by 'QV4::Runtime::CreateRestParameter(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CreateRestParameter back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::CreateRestParameter.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], argIndex: int) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CreateRestParameter::call(ExecutionEngine *a0, int a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createrestparameter.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argIndex : int
        Passed on as it is.
      """
      #  ReturnedValue
      #      QV4::Runtime::CreateRestParameter::call(ExecutionEngine *a0, int
      #      a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime19CreateRestParameter4callEPNS_15ExecutionE'
          'ngineEi',
          CuteMixin._addressOf(engine), argIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CreateRestParameter'

    #  Qt's '~QV4::Runtime::CreateRestParameter()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::CreateRestParameter
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime19CreateRestParameterD1Ev'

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

    def __copy__(self) -> CreateRestParameter:
      """
      Gives a new QV4::Runtime::CreateRestParameter made by Qt's copy
      constructor: a C++ QV4::Runtime::CreateRestParameter of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.CreateRestParameter(self)

    def __deepcopy__(self, memo: dict) -> CreateRestParameter:
      """As '__copy__': C++ copies a QV4::Runtime::CreateRestParameter whole."""
      return Runtime.CreateRestParameter(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateRestParameter::CreateRestParameter()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createrestparameter.html
      """
      #  QV4::Runtime::CreateRestParameter::CreateRestParameter()
      self._noteCreation(
          Runtime.CreateRestParameter, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19CreateRestParameterC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CreateRestParameter) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateRestParameter::CreateRestParameter(const
      QV4::Runtime::CreateRestParameter &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createrestparameter.html

      Parameters
      ----------

      other : Runtime.CreateRestParameter
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CreateRestParameter, which stays Python's own.
      """
      #  QV4::Runtime::CreateRestParameter::CreateRestParameter(const
      #      QV4::Runtime::CreateRestParameter &other)
      self._noteCreation(
          Runtime.CreateRestParameter, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19CreateRestParameterC1ERKS1_',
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

  class CreateUnmappedArgumentsObject(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::CreateUnmappedArgumentsObject: a
    plain Python object standing in front of one C++
    QV4::Runtime::CreateUnmappedArgumentsObject.

    C++ hands a QV4::Runtime::CreateUnmappedArgumentsObject around as a copy,
    so every C++ QV4::Runtime::CreateUnmappedArgumentsObject behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::CreateUnmappedArgumentsObject that
    has a ritual and that Python can call so far, 1 name in all: 'call'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::CreateUnmappedArgumentsObject::
      ~CreateUnmappedArgumentsObject()': the destructor: Python removes its
      C++ QV4::Runtime::CreateUnmappedArgumentsObject by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::CreateUnmappedArgumentsObject is created at the
      first use, not by 'QV4::Runtime::CreateUnmappedArgumentsObject(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::CreateUnmappedArgumentsObject back
      gives a copy the ritual made for Python, in a new cute
      QV4::Runtime::CreateUnmappedArgumentsObject.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'])
    @overload(NoneType)
    def call(engine: Optional[QV4.ExecutionEngine]) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::CreateUnmappedArgumentsObject::call(ExecutionEngine
      *a0)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createunmappedargumentsobject.html

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  ReturnedValue QV4::Runtime::CreateUnmappedArgumentsObject::call(
      #      ExecutionEngine *a0)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObject4callEPNS_15'
          'ExecutionEngineE',
          CuteMixin._addressOf(engine),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::CreateUnmappedArgumentsObject'

    #  Qt's '~QV4::Runtime::CreateUnmappedArgumentsObject()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Runtime::CreateUnmappedArgumentsObject behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObjectD1Ev')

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

    def __copy__(self) -> CreateUnmappedArgumentsObject:
      """
      Gives a new QV4::Runtime::CreateUnmappedArgumentsObject made by Qt's
      copy constructor: a C++ QV4::Runtime::CreateUnmappedArgumentsObject of
      its own, which Python owns, holding what this one holds.
      """
      return Runtime.CreateUnmappedArgumentsObject(self)

    def __deepcopy__(self, memo: dict) -> CreateUnmappedArgumentsObject:
      """As '__copy__': C++ copies a QV4::Runtime::CreateUnmappedArgumentsObject whole."""
      return Runtime.CreateUnmappedArgumentsObject(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateUnmappedArgumentsObject::
      CreateUnmappedArgumentsObject()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createunmappedargumentsobject.html
      """
      #  QV4::Runtime::CreateUnmappedArgumentsObject::
      #      CreateUnmappedArgumentsObject()
      self._noteCreation(
          Runtime.CreateUnmappedArgumentsObject, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObjectC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.CreateUnmappedArgumentsObject) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::CreateUnmappedArgumentsObject::
      CreateUnmappedArgumentsObject(const
      QV4::Runtime::CreateUnmappedArgumentsObject &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-createunmappedargumentsobject.html

      Parameters
      ----------

      other : Runtime.CreateUnmappedArgumentsObject
        Passed on as a value: Qt reads the C++
        QV4::Runtime::CreateUnmappedArgumentsObject, which stays Python's
        own.
      """
      #  QV4::Runtime::CreateUnmappedArgumentsObject::
      #      CreateUnmappedArgumentsObject(const
      #      QV4::Runtime::CreateUnmappedArgumentsObject &other)
      self._noteCreation(
          Runtime.CreateUnmappedArgumentsObject, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime29CreateUnmappedArgumentsObjectC1ERKS1_',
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

  class DeclareVar(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::DeclareVar: a plain Python object
    standing in front of one C++ QV4::Runtime::DeclareVar.

    C++ hands a QV4::Runtime::DeclareVar around as a copy, so every C++
    QV4::Runtime::DeclareVar behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::DeclareVar that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::DeclareVar::~DeclareVar()': the destructor: Python
      removes its C++ QV4::Runtime::DeclareVar by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::DeclareVar is created at the first use, not by
      'QV4::Runtime::DeclareVar(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::DeclareVar back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::DeclareVar.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, int)
    @overload(NoneType, int, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        deletable: int,
        nameIndex: int,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::DeclareVar::call(ExecutionEngine *a0,
      Bool a1, int a2)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-declarevar.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      deletable : int
        Passed on as it is.

      nameIndex : int
        Passed on as it is.
      """
      #  void QV4::Runtime::DeclareVar::call(ExecutionEngine *a0, Bool a1,
      #      int a2)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime10DeclareVar4callEPNS_15ExecutionEngineEji',
          CuteMixin._addressOf(engine), deletable, nameIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::DeclareVar'

    #  Qt's '~QV4::Runtime::DeclareVar()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::DeclareVar behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime10DeclareVarD1Ev'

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

    def __copy__(self) -> DeclareVar:
      """
      Gives a new QV4::Runtime::DeclareVar made by Qt's copy constructor: a
      C++ QV4::Runtime::DeclareVar of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.DeclareVar(self)

    def __deepcopy__(self, memo: dict) -> DeclareVar:
      """As '__copy__': C++ copies a QV4::Runtime::DeclareVar whole."""
      return Runtime.DeclareVar(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeclareVar::DeclareVar()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-declarevar.html#DeclareVar
      """
      #  QV4::Runtime::DeclareVar::DeclareVar()
      self._noteCreation(Runtime.DeclareVar, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10DeclareVarC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.DeclareVar) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeclareVar::DeclareVar(const QV4::Runtime::DeclareVar
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-declarevar.html#DeclareVar

      Parameters
      ----------

      other : Runtime.DeclareVar
        Passed on as a value: Qt reads the C++ QV4::Runtime::DeclareVar,
        which stays Python's own.
      """
      #  QV4::Runtime::DeclareVar::DeclareVar(const QV4::Runtime::DeclareVar
      #      &other)
      self._noteCreation(Runtime.DeclareVar, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10DeclareVarC1ERKS1_',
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

  class DeleteName(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::DeleteName: a plain Python object
    standing in front of one C++ QV4::Runtime::DeleteName.

    C++ hands a QV4::Runtime::DeleteName around as a copy, so every C++
    QV4::Runtime::DeleteName behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::DeleteName that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::DeleteName::~DeleteName()': the destructor: Python
      removes its C++ QV4::Runtime::DeleteName by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::DeleteName is created at the first use, not by
      'QV4::Runtime::DeleteName(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::DeleteName back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::DeleteName.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Function'], int)
    @overload(WAIT['QV4.ExecutionEngine'], NoneType, int)
    @overload(NoneType, WAIT['QV4.Function'], int)
    @overload(NoneType, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        function: Optional[QV4.Function],
        name: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::DeleteName::call(ExecutionEngine *a0, Function *a1, int
      a2)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-deletename.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      function : Optional[QV4.Function]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      name : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::DeleteName::call(ExecutionEngine *a0,
      #      Function *a1, int a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime10DeleteName4callEPNS_15ExecutionEngineEPNS'
          '_8FunctionEi',
          CuteMixin._addressOf(engine), CuteMixin._addressOf(function), name,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::DeleteName'

    #  Qt's '~QV4::Runtime::DeleteName()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::DeleteName behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime10DeleteNameD1Ev'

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

    def __copy__(self) -> DeleteName:
      """
      Gives a new QV4::Runtime::DeleteName made by Qt's copy constructor: a
      C++ QV4::Runtime::DeleteName of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.DeleteName(self)

    def __deepcopy__(self, memo: dict) -> DeleteName:
      """As '__copy__': C++ copies a QV4::Runtime::DeleteName whole."""
      return Runtime.DeleteName(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteName::DeleteName()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deletename.html#DeleteName
      """
      #  QV4::Runtime::DeleteName::DeleteName()
      self._noteCreation(Runtime.DeleteName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10DeleteNameC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.DeleteName) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteName::DeleteName(const QV4::Runtime::DeleteName
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deletename.html#DeleteName

      Parameters
      ----------

      other : Runtime.DeleteName
        Passed on as a value: Qt reads the C++ QV4::Runtime::DeleteName,
        which stays Python's own.
      """
      #  QV4::Runtime::DeleteName::DeleteName(const QV4::Runtime::DeleteName
      #      &other)
      self._noteCreation(Runtime.DeleteName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10DeleteNameC1ERKS1_',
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

  class DeleteName_NoThrow(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::DeleteName_NoThrow: a plain Python
    object standing in front of one C++ QV4::Runtime::DeleteName_NoThrow.

    C++ hands a QV4::Runtime::DeleteName_NoThrow around as a copy, so every
    C++ QV4::Runtime::DeleteName_NoThrow behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::DeleteName_NoThrow that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::DeleteName_NoThrow::~DeleteName_NoThrow()': the
      destructor: Python removes its C++ QV4::Runtime::DeleteName_NoThrow by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::DeleteName_NoThrow is created at the first use,
      not by 'QV4::Runtime::DeleteName_NoThrow(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::DeleteName_NoThrow back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::DeleteName_NoThrow.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], nameIndex: int) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::DeleteName_NoThrow::call(ExecutionEngine
      *a0, int a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deletename_nothrow.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      nameIndex : int
        Passed on as it is.
      """
      #  Bool QV4::Runtime::DeleteName_NoThrow::call(ExecutionEngine *a0, int
      #      a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime18DeleteName_NoThrow4callEPNS_15ExecutionEn'
          'gineEi',
          CuteMixin._addressOf(engine), nameIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::DeleteName_NoThrow'

    #  Qt's '~QV4::Runtime::DeleteName_NoThrow()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::DeleteName_NoThrow
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime18DeleteName_NoThrowD1Ev'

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

    def __copy__(self) -> DeleteName_NoThrow:
      """
      Gives a new QV4::Runtime::DeleteName_NoThrow made by Qt's copy
      constructor: a C++ QV4::Runtime::DeleteName_NoThrow of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.DeleteName_NoThrow(self)

    def __deepcopy__(self, memo: dict) -> DeleteName_NoThrow:
      """As '__copy__': C++ copies a QV4::Runtime::DeleteName_NoThrow whole."""
      return Runtime.DeleteName_NoThrow(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteName_NoThrow::DeleteName_NoThrow()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deletename_nothrow.html
      """
      #  QV4::Runtime::DeleteName_NoThrow::DeleteName_NoThrow()
      self._noteCreation(
          Runtime.DeleteName_NoThrow, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18DeleteName_NoThrowC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.DeleteName_NoThrow) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteName_NoThrow::DeleteName_NoThrow(const
      QV4::Runtime::DeleteName_NoThrow &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deletename_nothrow.html

      Parameters
      ----------

      other : Runtime.DeleteName_NoThrow
        Passed on as a value: Qt reads the C++
        QV4::Runtime::DeleteName_NoThrow, which stays Python's own.
      """
      #  QV4::Runtime::DeleteName_NoThrow::DeleteName_NoThrow(const
      #      QV4::Runtime::DeleteName_NoThrow &other)
      self._noteCreation(
          Runtime.DeleteName_NoThrow, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18DeleteName_NoThrowC1ERKS1_',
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

  class DeleteProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::DeleteProperty: a plain Python object
    standing in front of one C++ QV4::Runtime::DeleteProperty.

    C++ hands a QV4::Runtime::DeleteProperty around as a copy, so every C++
    QV4::Runtime::DeleteProperty behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::DeleteProperty that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::DeleteProperty::~DeleteProperty()': the destructor:
      Python removes its C++ QV4::Runtime::DeleteProperty by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::DeleteProperty is created at the first use, not
      by 'QV4::Runtime::DeleteProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::DeleteProperty back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::DeleteProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Function'], WAIT['QV4.Value'],
        WAIT['QV4.Value'],
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], NoneType, WAIT['QV4.Value'],
        WAIT['QV4.Value'],
    )
    @overload(
        NoneType, WAIT['QV4.Function'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        function: Optional[QV4.Function],
        base: QV4.Value,
        index: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::DeleteProperty::call(ExecutionEngine *a0, Function *a1,
      const Value &a2, const Value &a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deleteproperty.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      function : Optional[QV4.Function]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      base : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::DeleteProperty::call(ExecutionEngine
      #      *a0, Function *a1, const Value &a2, const Value &a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime14DeleteProperty4callEPNS_15ExecutionEngine'
          'EPNS_8FunctionERKNS_5ValueES8_',
          CuteMixin._addressOf(engine), CuteMixin._addressOf(function),
          CuteMixin._valueOf(base), CuteMixin._valueOf(index),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::DeleteProperty'

    #  Qt's '~QV4::Runtime::DeleteProperty()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::DeleteProperty behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime14DeletePropertyD1Ev'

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

    def __copy__(self) -> DeleteProperty:
      """
      Gives a new QV4::Runtime::DeleteProperty made by Qt's copy constructor:
      a C++ QV4::Runtime::DeleteProperty of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.DeleteProperty(self)

    def __deepcopy__(self, memo: dict) -> DeleteProperty:
      """As '__copy__': C++ copies a QV4::Runtime::DeleteProperty whole."""
      return Runtime.DeleteProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteProperty::DeleteProperty()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deleteproperty.html#DeleteProperty
      """
      #  QV4::Runtime::DeleteProperty::DeleteProperty()
      self._noteCreation(Runtime.DeleteProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14DeletePropertyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.DeleteProperty) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteProperty::DeleteProperty(const
      QV4::Runtime::DeleteProperty &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deleteproperty.html#DeleteProperty

      Parameters
      ----------

      other : Runtime.DeleteProperty
        Passed on as a value: Qt reads the C++ QV4::Runtime::DeleteProperty,
        which stays Python's own.
      """
      #  QV4::Runtime::DeleteProperty::DeleteProperty(const
      #      QV4::Runtime::DeleteProperty &other)
      self._noteCreation(Runtime.DeleteProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14DeletePropertyC1ERKS1_',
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

  class DeleteProperty_NoThrow(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::DeleteProperty_NoThrow: a plain
    Python object standing in front of one C++
    QV4::Runtime::DeleteProperty_NoThrow.

    C++ hands a QV4::Runtime::DeleteProperty_NoThrow around as a copy, so
    every C++ QV4::Runtime::DeleteProperty_NoThrow behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::DeleteProperty_NoThrow that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::DeleteProperty_NoThrow::~DeleteProperty_NoThrow()':
      the destructor: Python removes its C++
      QV4::Runtime::DeleteProperty_NoThrow by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::DeleteProperty_NoThrow is created at the first
      use, not by 'QV4::Runtime::DeleteProperty_NoThrow(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::DeleteProperty_NoThrow back gives a
      copy the ritual made for Python, in a new cute
      QV4::Runtime::DeleteProperty_NoThrow.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        base: QV4.Value,
        index: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'Bool
      QV4::Runtime::DeleteProperty_NoThrow::call(ExecutionEngine *a0, const
      Value &a1, const Value &a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deleteproperty_nothrow.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      base : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::DeleteProperty_NoThrow::call(ExecutionEngine *a0,
      #      const Value &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime22DeleteProperty_NoThrow4callEPNS_15Executi'
          'onEngineERKNS_5ValueES6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(base),
          CuteMixin._valueOf(index),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::DeleteProperty_NoThrow'

    #  Qt's '~QV4::Runtime::DeleteProperty_NoThrow()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QV4::Runtime::DeleteProperty_NoThrow behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime22DeleteProperty_NoThrowD1Ev'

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

    def __copy__(self) -> DeleteProperty_NoThrow:
      """
      Gives a new QV4::Runtime::DeleteProperty_NoThrow made by Qt's copy
      constructor: a C++ QV4::Runtime::DeleteProperty_NoThrow of its own,
      which Python owns, holding what this one holds.
      """
      return Runtime.DeleteProperty_NoThrow(self)

    def __deepcopy__(self, memo: dict) -> DeleteProperty_NoThrow:
      """As '__copy__': C++ copies a QV4::Runtime::DeleteProperty_NoThrow whole."""
      return Runtime.DeleteProperty_NoThrow(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteProperty_NoThrow::DeleteProperty_NoThrow()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deleteproperty_nothrow.html
      """
      #  QV4::Runtime::DeleteProperty_NoThrow::DeleteProperty_NoThrow()
      self._noteCreation(
          Runtime.DeleteProperty_NoThrow, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime22DeleteProperty_NoThrowC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.DeleteProperty_NoThrow) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DeleteProperty_NoThrow::DeleteProperty_NoThrow(const
      QV4::Runtime::DeleteProperty_NoThrow &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-deleteproperty_nothrow.html

      Parameters
      ----------

      other : Runtime.DeleteProperty_NoThrow
        Passed on as a value: Qt reads the C++
        QV4::Runtime::DeleteProperty_NoThrow, which stays Python's own.
      """
      #  QV4::Runtime::DeleteProperty_NoThrow::DeleteProperty_NoThrow(const
      #      QV4::Runtime::DeleteProperty_NoThrow &other)
      self._noteCreation(
          Runtime.DeleteProperty_NoThrow, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime22DeleteProperty_NoThrowC1ERKS1_',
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

  class DestructureRestElement(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::DestructureRestElement: a plain
    Python object standing in front of one C++
    QV4::Runtime::DestructureRestElement.

    C++ hands a QV4::Runtime::DestructureRestElement around as a copy, so
    every C++ QV4::Runtime::DestructureRestElement behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::DestructureRestElement that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::DestructureRestElement::~DestructureRestElement()':
      the destructor: Python removes its C++
      QV4::Runtime::DestructureRestElement by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::DestructureRestElement is created at the first
      use, not by 'QV4::Runtime::DestructureRestElement(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::DestructureRestElement back gives a
      copy the ritual made for Python, in a new cute
      QV4::Runtime::DestructureRestElement.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        iterator: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::DestructureRestElement::call(ExecutionEngine *a0, const
      Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-destructurerestelement.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      iterator : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue
      #      QV4::Runtime::DestructureRestElement::call(ExecutionEngine *a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime22DestructureRestElement4callEPNS_15Executi'
          'onEngineERKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(iterator),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::DestructureRestElement'

    #  Qt's '~QV4::Runtime::DestructureRestElement()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QV4::Runtime::DestructureRestElement behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime22DestructureRestElementD1Ev'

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

    def __copy__(self) -> DestructureRestElement:
      """
      Gives a new QV4::Runtime::DestructureRestElement made by Qt's copy
      constructor: a C++ QV4::Runtime::DestructureRestElement of its own,
      which Python owns, holding what this one holds.
      """
      return Runtime.DestructureRestElement(self)

    def __deepcopy__(self, memo: dict) -> DestructureRestElement:
      """As '__copy__': C++ copies a QV4::Runtime::DestructureRestElement whole."""
      return Runtime.DestructureRestElement(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DestructureRestElement::DestructureRestElement()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-destructurerestelement.html
      """
      #  QV4::Runtime::DestructureRestElement::DestructureRestElement()
      self._noteCreation(
          Runtime.DestructureRestElement, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime22DestructureRestElementC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.DestructureRestElement) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::DestructureRestElement::DestructureRestElement(const
      QV4::Runtime::DestructureRestElement &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-destructurerestelement.html

      Parameters
      ----------

      other : Runtime.DestructureRestElement
        Passed on as a value: Qt reads the C++
        QV4::Runtime::DestructureRestElement, which stays Python's own.
      """
      #  QV4::Runtime::DestructureRestElement::DestructureRestElement(const
      #      QV4::Runtime::DestructureRestElement &other)
      self._noteCreation(
          Runtime.DestructureRestElement, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime22DestructureRestElementC1ERKS1_',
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

  class Div(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Div: a plain Python object standing
    in front of one C++ QV4::Runtime::Div.

    C++ hands a QV4::Runtime::Div around as a copy, so every C++
    QV4::Runtime::Div behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Div that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Div::~Div()': the destructor: Python removes its
      C++ QV4::Runtime::Div by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Div is created at the first use, not by
      'QV4::Runtime::Div(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Div back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Div.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Div::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-div.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Div::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3Div4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Div'

    #  Qt's '~QV4::Runtime::Div()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Div behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3DivD1Ev'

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

    def __copy__(self) -> Div:
      """
      Gives a new QV4::Runtime::Div made by Qt's copy constructor: a C++
      QV4::Runtime::Div of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Div(self)

    def __deepcopy__(self, memo: dict) -> Div:
      """As '__copy__': C++ copies a QV4::Runtime::Div whole."""
      return Runtime.Div(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Div::Div()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-div.html#Div
      """
      #  QV4::Runtime::Div::Div()
      self._noteCreation(Runtime.Div, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3DivC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Div) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Div::Div(const
      QV4::Runtime::Div &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-div.html#Div

      Parameters
      ----------

      other : Runtime.Div
        Passed on as a value: Qt reads the C++ QV4::Runtime::Div, which stays
        Python's own.
      """
      #  QV4::Runtime::Div::Div(const QV4::Runtime::Div &other)
      self._noteCreation(Runtime.Div, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3DivC1ERKS1_', self._valueOf(other),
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

  class Equal(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Equal: a plain Python object standing
    in front of one C++ QV4::Runtime::Equal.

    C++ hands a QV4::Runtime::Equal around as a copy, so every C++
    QV4::Runtime::Equal behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Equal that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Equal::~Equal()': the destructor: Python removes
      its C++ QV4::Runtime::Equal by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Equal is created at the first use, not by
      'QV4::Runtime::Equal(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Equal back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::Equal.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Equal::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-equal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Equal::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime5Equal4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Equal'

    #  Qt's '~QV4::Runtime::Equal()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Equal behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime5EqualD1Ev'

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

    def __copy__(self) -> Equal:
      """
      Gives a new QV4::Runtime::Equal made by Qt's copy constructor: a C++
      QV4::Runtime::Equal of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.Equal(self)

    def __deepcopy__(self, memo: dict) -> Equal:
      """As '__copy__': C++ copies a QV4::Runtime::Equal whole."""
      return Runtime.Equal(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Equal::Equal()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-equal.html#Equal
      """
      #  QV4::Runtime::Equal::Equal()
      self._noteCreation(Runtime.Equal, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime5EqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Equal) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Equal::Equal(const
      QV4::Runtime::Equal &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-equal.html#Equal

      Parameters
      ----------

      other : Runtime.Equal
        Passed on as a value: Qt reads the C++ QV4::Runtime::Equal, which
        stays Python's own.
      """
      #  QV4::Runtime::Equal::Equal(const QV4::Runtime::Equal &other)
      self._noteCreation(Runtime.Equal, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime5EqualC1ERKS1_',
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

  class Exp(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Exp: a plain Python object standing
    in front of one C++ QV4::Runtime::Exp.

    C++ hands a QV4::Runtime::Exp around as a copy, so every C++
    QV4::Runtime::Exp behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Exp that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Exp::~Exp()': the destructor: Python removes its
      C++ QV4::Runtime::Exp by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Exp is created at the first use, not by
      'QV4::Runtime::Exp(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Exp back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Exp.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(base: QV4.Value, exp: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Exp::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-exp.html#call

      Parameters
      ----------

      base : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      exp : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Exp::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3Exp4callERKNS_5ValueES4_',
          CuteMixin._valueOf(base), CuteMixin._valueOf(exp),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Exp'

    #  Qt's '~QV4::Runtime::Exp()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Exp behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3ExpD1Ev'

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

    def __copy__(self) -> Exp:
      """
      Gives a new QV4::Runtime::Exp made by Qt's copy constructor: a C++
      QV4::Runtime::Exp of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Exp(self)

    def __deepcopy__(self, memo: dict) -> Exp:
      """As '__copy__': C++ copies a QV4::Runtime::Exp whole."""
      return Runtime.Exp(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Exp::Exp()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-exp.html#Exp
      """
      #  QV4::Runtime::Exp::Exp()
      self._noteCreation(Runtime.Exp, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ExpC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Exp) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Exp::Exp(const
      QV4::Runtime::Exp &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-exp.html#Exp

      Parameters
      ----------

      other : Runtime.Exp
        Passed on as a value: Qt reads the C++ QV4::Runtime::Exp, which stays
        Python's own.
      """
      #  QV4::Runtime::Exp::Exp(const QV4::Runtime::Exp &other)
      self._noteCreation(Runtime.Exp, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ExpC1ERKS1_', self._valueOf(other),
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

  class GetIterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::GetIterator: a plain Python object
    standing in front of one C++ QV4::Runtime::GetIterator.

    C++ hands a QV4::Runtime::GetIterator around as a copy, so every C++
    QV4::Runtime::GetIterator behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::GetIterator that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::GetIterator::~GetIterator()': the destructor:
      Python removes its C++ QV4::Runtime::GetIterator by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::GetIterator is created at the first use, not by
      'QV4::Runtime::GetIterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::GetIterator back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::GetIterator.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int)
    @overload(NoneType, WAIT['QV4.Value'], int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        in_: QV4.Value,
        iterator: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::GetIterator::call(ExecutionEngine *a0, const Value &a1,
      int a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-getiterator.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      in_ : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      iterator : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::GetIterator::call(ExecutionEngine *a0,
      #      const Value &a1, int a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime11GetIterator4callEPNS_15ExecutionEngineERK'
          'NS_5ValueEi',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(in_), iterator,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::GetIterator'

    #  Qt's '~QV4::Runtime::GetIterator()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::GetIterator behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime11GetIteratorD1Ev'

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

    def __copy__(self) -> GetIterator:
      """
      Gives a new QV4::Runtime::GetIterator made by Qt's copy constructor: a
      C++ QV4::Runtime::GetIterator of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.GetIterator(self)

    def __deepcopy__(self, memo: dict) -> GetIterator:
      """As '__copy__': C++ copies a QV4::Runtime::GetIterator whole."""
      return Runtime.GetIterator(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GetIterator::GetIterator()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-getiterator.html#GetIterator
      """
      #  QV4::Runtime::GetIterator::GetIterator()
      self._noteCreation(Runtime.GetIterator, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11GetIteratorC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.GetIterator) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GetIterator::GetIterator(const QV4::Runtime::GetIterator
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-getiterator.html#GetIterator

      Parameters
      ----------

      other : Runtime.GetIterator
        Passed on as a value: Qt reads the C++ QV4::Runtime::GetIterator,
        which stays Python's own.
      """
      #  QV4::Runtime::GetIterator::GetIterator(const
      #      QV4::Runtime::GetIterator &other)
      self._noteCreation(Runtime.GetIterator, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11GetIteratorC1ERKS1_',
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

  class GetLookup(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::GetLookup: a plain Python object
    standing in front of one C++ QV4::Runtime::GetLookup.

    C++ hands a QV4::Runtime::GetLookup around as a copy, so every C++
    QV4::Runtime::GetLookup behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::GetLookup that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::GetLookup::~GetLookup()': the destructor: Python
      removes its C++ QV4::Runtime::GetLookup by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::GetLookup is created at the first use, not by
      'QV4::Runtime::GetLookup(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::GetLookup back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::GetLookup.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Function'], WAIT['QV4.Value'],
        int,
    )
    @overload(WAIT['QV4.ExecutionEngine'], NoneType, WAIT['QV4.Value'], int)
    @overload(NoneType, WAIT['QV4.Function'], WAIT['QV4.Value'], int)
    @overload(NoneType, NoneType, WAIT['QV4.Value'], int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        f: Optional[QV4.Function],
        base: QV4.Value,
        index: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::GetLookup::call(ExecutionEngine
      *a0, Function *a1, const Value &a2, int a3)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-getlookup.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      f : Optional[QV4.Function]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      base : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::GetLookup::call(ExecutionEngine *a0,
      #      Function *a1, const Value &a2, int a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime9GetLookup4callEPNS_15ExecutionEngineEPNS_8'
          'FunctionERKNS_5ValueEi',
          CuteMixin._addressOf(engine), CuteMixin._addressOf(f),
          CuteMixin._valueOf(base), index,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::GetLookup'

    #  Qt's '~QV4::Runtime::GetLookup()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::GetLookup behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime9GetLookupD1Ev'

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

    def __copy__(self) -> GetLookup:
      """
      Gives a new QV4::Runtime::GetLookup made by Qt's copy constructor: a
      C++ QV4::Runtime::GetLookup of its own, which Python owns, holding what
      this one holds.
      """
      return Runtime.GetLookup(self)

    def __deepcopy__(self, memo: dict) -> GetLookup:
      """As '__copy__': C++ copies a QV4::Runtime::GetLookup whole."""
      return Runtime.GetLookup(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::GetLookup::GetLookup()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-getlookup.html#GetLookup
      """
      #  QV4::Runtime::GetLookup::GetLookup()
      self._noteCreation(Runtime.GetLookup, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9GetLookupC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.GetLookup) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GetLookup::GetLookup(const QV4::Runtime::GetLookup
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-getlookup.html#GetLookup

      Parameters
      ----------

      other : Runtime.GetLookup
        Passed on as a value: Qt reads the C++ QV4::Runtime::GetLookup, which
        stays Python's own.
      """
      #  QV4::Runtime::GetLookup::GetLookup(const QV4::Runtime::GetLookup
      #      &other)
      self._noteCreation(Runtime.GetLookup, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9GetLookupC1ERKS1_',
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

  class GetTemplateObject(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::GetTemplateObject: a plain Python
    object standing in front of one C++ QV4::Runtime::GetTemplateObject.

    C++ hands a QV4::Runtime::GetTemplateObject around as a copy, so every
    C++ QV4::Runtime::GetTemplateObject behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::GetTemplateObject that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::GetTemplateObject::~GetTemplateObject()': the
      destructor: Python removes its C++ QV4::Runtime::GetTemplateObject by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::GetTemplateObject is created at the first use,
      not by 'QV4::Runtime::GetTemplateObject(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::GetTemplateObject back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::GetTemplateObject.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Function'], int)
    @overload(NoneType, int)
    def call(function: Optional[QV4.Function], index: int) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::GetTemplateObject::call(Function *a0, int a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-gettemplateobject.html#call

      Parameters
      ----------

      function : Optional[QV4.Function]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::GetTemplateObject::call(Function *a0,
      #      int a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime17GetTemplateObject4callEPNS_8FunctionEi',
          CuteMixin._addressOf(function), index,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::GetTemplateObject'

    #  Qt's '~QV4::Runtime::GetTemplateObject()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::GetTemplateObject
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime17GetTemplateObjectD1Ev'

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

    def __copy__(self) -> GetTemplateObject:
      """
      Gives a new QV4::Runtime::GetTemplateObject made by Qt's copy
      constructor: a C++ QV4::Runtime::GetTemplateObject of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.GetTemplateObject(self)

    def __deepcopy__(self, memo: dict) -> GetTemplateObject:
      """As '__copy__': C++ copies a QV4::Runtime::GetTemplateObject whole."""
      return Runtime.GetTemplateObject(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GetTemplateObject::GetTemplateObject()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-gettemplateobject.html
      """
      #  QV4::Runtime::GetTemplateObject::GetTemplateObject()
      self._noteCreation(Runtime.GetTemplateObject, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17GetTemplateObjectC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.GetTemplateObject) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GetTemplateObject::GetTemplateObject(const
      QV4::Runtime::GetTemplateObject &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-gettemplateobject.html

      Parameters
      ----------

      other : Runtime.GetTemplateObject
        Passed on as a value: Qt reads the C++
        QV4::Runtime::GetTemplateObject, which stays Python's own.
      """
      #  QV4::Runtime::GetTemplateObject::GetTemplateObject(const
      #      QV4::Runtime::GetTemplateObject &other)
      self._noteCreation(Runtime.GetTemplateObject, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17GetTemplateObjectC1ERKS1_',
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

  class GreaterEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::GreaterEqual: a plain Python object
    standing in front of one C++ QV4::Runtime::GreaterEqual.

    C++ hands a QV4::Runtime::GreaterEqual around as a copy, so every C++
    QV4::Runtime::GreaterEqual behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::GreaterEqual that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::GreaterEqual::~GreaterEqual()': the destructor:
      Python removes its C++ QV4::Runtime::GreaterEqual by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::GreaterEqual is created at the first use, not by
      'QV4::Runtime::GreaterEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::GreaterEqual back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::GreaterEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::GreaterEqual::call(const Value
      &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-greaterequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::GreaterEqual::call(const Value &a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime12GreaterEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::GreaterEqual'

    #  Qt's '~QV4::Runtime::GreaterEqual()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::GreaterEqual behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12GreaterEqualD1Ev'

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

    def __copy__(self) -> GreaterEqual:
      """
      Gives a new QV4::Runtime::GreaterEqual made by Qt's copy constructor: a
      C++ QV4::Runtime::GreaterEqual of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.GreaterEqual(self)

    def __deepcopy__(self, memo: dict) -> GreaterEqual:
      """As '__copy__': C++ copies a QV4::Runtime::GreaterEqual whole."""
      return Runtime.GreaterEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GreaterEqual::GreaterEqual()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-greaterequal.html#GreaterEqual
      """
      #  QV4::Runtime::GreaterEqual::GreaterEqual()
      self._noteCreation(Runtime.GreaterEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12GreaterEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.GreaterEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GreaterEqual::GreaterEqual(const
      QV4::Runtime::GreaterEqual &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-greaterequal.html#GreaterEqual

      Parameters
      ----------

      other : Runtime.GreaterEqual
        Passed on as a value: Qt reads the C++ QV4::Runtime::GreaterEqual,
        which stays Python's own.
      """
      #  QV4::Runtime::GreaterEqual::GreaterEqual(const
      #      QV4::Runtime::GreaterEqual &other)
      self._noteCreation(Runtime.GreaterEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12GreaterEqualC1ERKS1_',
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

  class GreaterThan(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::GreaterThan: a plain Python object
    standing in front of one C++ QV4::Runtime::GreaterThan.

    C++ hands a QV4::Runtime::GreaterThan around as a copy, so every C++
    QV4::Runtime::GreaterThan behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::GreaterThan that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::GreaterThan::~GreaterThan()': the destructor:
      Python removes its C++ QV4::Runtime::GreaterThan by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::GreaterThan is created at the first use, not by
      'QV4::Runtime::GreaterThan(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::GreaterThan back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::GreaterThan.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::GreaterThan::call(const Value
      &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-greaterthan.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::GreaterThan::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11GreaterThan4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::GreaterThan'

    #  Qt's '~QV4::Runtime::GreaterThan()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::GreaterThan behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime11GreaterThanD1Ev'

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

    def __copy__(self) -> GreaterThan:
      """
      Gives a new QV4::Runtime::GreaterThan made by Qt's copy constructor: a
      C++ QV4::Runtime::GreaterThan of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.GreaterThan(self)

    def __deepcopy__(self, memo: dict) -> GreaterThan:
      """As '__copy__': C++ copies a QV4::Runtime::GreaterThan whole."""
      return Runtime.GreaterThan(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GreaterThan::GreaterThan()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-greaterthan.html#GreaterThan
      """
      #  QV4::Runtime::GreaterThan::GreaterThan()
      self._noteCreation(Runtime.GreaterThan, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11GreaterThanC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.GreaterThan) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::GreaterThan::GreaterThan(const QV4::Runtime::GreaterThan
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-greaterthan.html#GreaterThan

      Parameters
      ----------

      other : Runtime.GreaterThan
        Passed on as a value: Qt reads the C++ QV4::Runtime::GreaterThan,
        which stays Python's own.
      """
      #  QV4::Runtime::GreaterThan::GreaterThan(const
      #      QV4::Runtime::GreaterThan &other)
      self._noteCreation(Runtime.GreaterThan, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11GreaterThanC1ERKS1_',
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

  class In(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::In: a plain Python object standing in
    front of one C++ QV4::Runtime::In.

    C++ hands a QV4::Runtime::In around as a copy, so every C++
    QV4::Runtime::In behind a cute one is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::In that has a ritual and that Python
    can call so far, 1 name in all: 'call'. It can be made from Python, in 2
    ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::In::~In()': the destructor: Python removes its C++
      QV4::Runtime::In by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::In is created at the first use, not by
      'QV4::Runtime::In(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::In back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::In.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        left: QV4.Value,
        right: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::In::call(ExecutionEngine *a0,
      const Value &a1, const Value &a2)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-in.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::In::call(ExecutionEngine *a0, const
      #      Value &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime2In4callEPNS_15ExecutionEngineERKNS_5ValueE'
          'S6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(left),
          CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::In'

    #  Qt's '~QV4::Runtime::In()'. Naming it makes this a value class: Python
    #  owns every C++ QV4::Runtime::In behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime2InD1Ev'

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

    def __copy__(self) -> In:
      """
      Gives a new QV4::Runtime::In made by Qt's copy constructor: a C++
      QV4::Runtime::In of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.In(self)

    def __deepcopy__(self, memo: dict) -> In:
      """As '__copy__': C++ copies a QV4::Runtime::In whole."""
      return Runtime.In(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::In::In()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-in.html#In
      """
      #  QV4::Runtime::In::In()
      self._noteCreation(Runtime.In, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime2InC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.In) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::In::In(const
      QV4::Runtime::In &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-in.html#In

      Parameters
      ----------

      other : Runtime.In
        Passed on as a value: Qt reads the C++ QV4::Runtime::In, which stays
        Python's own.
      """
      #  QV4::Runtime::In::In(const QV4::Runtime::In &other)
      self._noteCreation(Runtime.In, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime2InC1ERKS1_', self._valueOf(other),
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

  class Instanceof(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Instanceof: a plain Python object
    standing in front of one C++ QV4::Runtime::Instanceof.

    C++ hands a QV4::Runtime::Instanceof around as a copy, so every C++
    QV4::Runtime::Instanceof behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Instanceof that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Instanceof::~Instanceof()': the destructor: Python
      removes its C++ QV4::Runtime::Instanceof by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Instanceof is created at the first use, not by
      'QV4::Runtime::Instanceof(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Instanceof back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::Instanceof.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        lval: QV4.Value,
        rval: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::Instanceof::call(ExecutionEngine *a0, const Value &a1,
      const Value &a2)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-instanceof.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      lval : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      rval : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Instanceof::call(ExecutionEngine *a0,
      #      const Value &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime10Instanceof4callEPNS_15ExecutionEngineERKN'
          'S_5ValueES6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(lval),
          CuteMixin._valueOf(rval),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Instanceof'

    #  Qt's '~QV4::Runtime::Instanceof()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::Instanceof behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime10InstanceofD1Ev'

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

    def __copy__(self) -> Instanceof:
      """
      Gives a new QV4::Runtime::Instanceof made by Qt's copy constructor: a
      C++ QV4::Runtime::Instanceof of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.Instanceof(self)

    def __deepcopy__(self, memo: dict) -> Instanceof:
      """As '__copy__': C++ copies a QV4::Runtime::Instanceof whole."""
      return Runtime.Instanceof(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::Instanceof::Instanceof()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-instanceof.html#Instanceof
      """
      #  QV4::Runtime::Instanceof::Instanceof()
      self._noteCreation(Runtime.Instanceof, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10InstanceofC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Instanceof) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::Instanceof::Instanceof(const QV4::Runtime::Instanceof
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-instanceof.html#Instanceof

      Parameters
      ----------

      other : Runtime.Instanceof
        Passed on as a value: Qt reads the C++ QV4::Runtime::Instanceof,
        which stays Python's own.
      """
      #  QV4::Runtime::Instanceof::Instanceof(const QV4::Runtime::Instanceof
      #      &other)
      self._noteCreation(Runtime.Instanceof, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10InstanceofC1ERKS1_',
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

  class IteratorClose(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::IteratorClose: a plain Python object
    standing in front of one C++ QV4::Runtime::IteratorClose.

    C++ hands a QV4::Runtime::IteratorClose around as a copy, so every C++
    QV4::Runtime::IteratorClose behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::IteratorClose that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::IteratorClose::~IteratorClose()': the destructor:
      Python removes its C++ QV4::Runtime::IteratorClose by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::IteratorClose is created at the first use, not by
      'QV4::Runtime::IteratorClose(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::IteratorClose back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::IteratorClose.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        iterator: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::IteratorClose::call(ExecutionEngine *a0, const Value
      &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratorclose.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      iterator : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::IteratorClose::call(ExecutionEngine *a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime13IteratorClose4callEPNS_15ExecutionEngineE'
          'RKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(iterator),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::IteratorClose'

    #  Qt's '~QV4::Runtime::IteratorClose()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::IteratorClose behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime13IteratorCloseD1Ev'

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

    def __copy__(self) -> IteratorClose:
      """
      Gives a new QV4::Runtime::IteratorClose made by Qt's copy constructor:
      a C++ QV4::Runtime::IteratorClose of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.IteratorClose(self)

    def __deepcopy__(self, memo: dict) -> IteratorClose:
      """As '__copy__': C++ copies a QV4::Runtime::IteratorClose whole."""
      return Runtime.IteratorClose(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::IteratorClose::IteratorClose()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratorclose.html#IteratorClose
      """
      #  QV4::Runtime::IteratorClose::IteratorClose()
      self._noteCreation(Runtime.IteratorClose, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13IteratorCloseC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.IteratorClose) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::IteratorClose::IteratorClose(const
      QV4::Runtime::IteratorClose &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratorclose.html#IteratorClose

      Parameters
      ----------

      other : Runtime.IteratorClose
        Passed on as a value: Qt reads the C++ QV4::Runtime::IteratorClose,
        which stays Python's own.
      """
      #  QV4::Runtime::IteratorClose::IteratorClose(const
      #      QV4::Runtime::IteratorClose &other)
      self._noteCreation(Runtime.IteratorClose, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13IteratorCloseC1ERKS1_',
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

  class IteratorNext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::IteratorNext: a plain Python object
    standing in front of one C++ QV4::Runtime::IteratorNext.

    C++ hands a QV4::Runtime::IteratorNext around as a copy, so every C++
    QV4::Runtime::IteratorNext behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::IteratorNext that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::IteratorNext::~IteratorNext()': the destructor:
      Python removes its C++ QV4::Runtime::IteratorNext by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::IteratorNext is created at the first use, not by
      'QV4::Runtime::IteratorNext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::IteratorNext back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::IteratorNext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], NoneType)
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'], NoneType)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        iterator: QV4.Value,
        value: Optional[QV4.Value],
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::IteratorNext::call(ExecutionEngine *a0, const Value &a1,
      Value *a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratornext.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      iterator : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      value : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  ReturnedValue QV4::Runtime::IteratorNext::call(ExecutionEngine *a0,
      #      const Value &a1, Value *a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime12IteratorNext4callEPNS_15ExecutionEngineER'
          'KNS_5ValueEPS4_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(iterator),
          CuteMixin._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::IteratorNext'

    #  Qt's '~QV4::Runtime::IteratorNext()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::IteratorNext behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12IteratorNextD1Ev'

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

    def __copy__(self) -> IteratorNext:
      """
      Gives a new QV4::Runtime::IteratorNext made by Qt's copy constructor: a
      C++ QV4::Runtime::IteratorNext of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.IteratorNext(self)

    def __deepcopy__(self, memo: dict) -> IteratorNext:
      """As '__copy__': C++ copies a QV4::Runtime::IteratorNext whole."""
      return Runtime.IteratorNext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::IteratorNext::IteratorNext()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratornext.html#IteratorNext
      """
      #  QV4::Runtime::IteratorNext::IteratorNext()
      self._noteCreation(Runtime.IteratorNext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12IteratorNextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.IteratorNext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::IteratorNext::IteratorNext(const
      QV4::Runtime::IteratorNext &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratornext.html#IteratorNext

      Parameters
      ----------

      other : Runtime.IteratorNext
        Passed on as a value: Qt reads the C++ QV4::Runtime::IteratorNext,
        which stays Python's own.
      """
      #  QV4::Runtime::IteratorNext::IteratorNext(const
      #      QV4::Runtime::IteratorNext &other)
      self._noteCreation(Runtime.IteratorNext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12IteratorNextC1ERKS1_',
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

  class IteratorNextForYieldStar(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::IteratorNextForYieldStar: a plain
    Python object standing in front of one C++
    QV4::Runtime::IteratorNextForYieldStar.

    C++ hands a QV4::Runtime::IteratorNextForYieldStar around as a copy, so
    every C++ QV4::Runtime::IteratorNextForYieldStar behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::IteratorNextForYieldStar that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::Runtime::IteratorNextForYieldStar::~IteratorNextForYieldStar()':
      the destructor: Python removes its C++
      QV4::Runtime::IteratorNextForYieldStar by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::IteratorNextForYieldStar is created at the first
      use, not by 'QV4::Runtime::IteratorNextForYieldStar(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::IteratorNextForYieldStar back gives a
      copy the ritual made for Python, in a new cute
      QV4::Runtime::IteratorNextForYieldStar.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        WAIT['QV4.Value'],
    )
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        NoneType,
    )
    @overload(
        NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], NoneType)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        received: QV4.Value,
        iterator: QV4.Value,
        object: Optional[QV4.Value],
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::IteratorNextForYieldStar::call(ExecutionEngine *a0, const
      Value &a1, const Value &a2, Value *a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratornextforyieldstar.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      received : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      iterator : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      object : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  ReturnedValue
      #      QV4::Runtime::IteratorNextForYieldStar::call(ExecutionEngine
      #      *a0, const Value &a1, const Value &a2, Value *a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime24IteratorNextForYieldStar4callEPNS_15Execu'
          'tionEngineERKNS_5ValueES6_PS4_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(received),
          CuteMixin._valueOf(iterator), CuteMixin._addressOf(object),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::IteratorNextForYieldStar'

    #  Qt's '~QV4::Runtime::IteratorNextForYieldStar()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QV4::Runtime::IteratorNextForYieldStar behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime24IteratorNextForYieldStarD1Ev'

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

    def __copy__(self) -> IteratorNextForYieldStar:
      """
      Gives a new QV4::Runtime::IteratorNextForYieldStar made by Qt's copy
      constructor: a C++ QV4::Runtime::IteratorNextForYieldStar of its own,
      which Python owns, holding what this one holds.
      """
      return Runtime.IteratorNextForYieldStar(self)

    def __deepcopy__(self, memo: dict) -> IteratorNextForYieldStar:
      """As '__copy__': C++ copies a QV4::Runtime::IteratorNextForYieldStar whole."""
      return Runtime.IteratorNextForYieldStar(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::IteratorNextForYieldStar::IteratorNextForYieldStar()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratornextforyieldstar.html
      """
      #  QV4::Runtime::IteratorNextForYieldStar::IteratorNextForYieldStar()
      self._noteCreation(
          Runtime.IteratorNextForYieldStar, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime24IteratorNextForYieldStarC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.IteratorNextForYieldStar) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::IteratorNextForYieldStar::IteratorNextForYieldStar(const
      QV4::Runtime::IteratorNextForYieldStar &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-iteratornextforyieldstar.html

      Parameters
      ----------

      other : Runtime.IteratorNextForYieldStar
        Passed on as a value: Qt reads the C++
        QV4::Runtime::IteratorNextForYieldStar, which stays Python's own.
      """
      #  QV4::Runtime::IteratorNextForYieldStar::
      #      IteratorNextForYieldStar(const
      #      QV4::Runtime::IteratorNextForYieldStar &other)
      self._noteCreation(
          Runtime.IteratorNextForYieldStar, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime24IteratorNextForYieldStarC1ERKS1_',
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

  class LessEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LessEqual: a plain Python object
    standing in front of one C++ QV4::Runtime::LessEqual.

    C++ hands a QV4::Runtime::LessEqual around as a copy, so every C++
    QV4::Runtime::LessEqual behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LessEqual that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LessEqual::~LessEqual()': the destructor: Python
      removes its C++ QV4::Runtime::LessEqual by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LessEqual is created at the first use, not by
      'QV4::Runtime::LessEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LessEqual back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::LessEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::LessEqual::call(const Value
      &a0, const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-lessequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::LessEqual::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9LessEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LessEqual'

    #  Qt's '~QV4::Runtime::LessEqual()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::LessEqual behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime9LessEqualD1Ev'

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

    def __copy__(self) -> LessEqual:
      """
      Gives a new QV4::Runtime::LessEqual made by Qt's copy constructor: a
      C++ QV4::Runtime::LessEqual of its own, which Python owns, holding what
      this one holds.
      """
      return Runtime.LessEqual(self)

    def __deepcopy__(self, memo: dict) -> LessEqual:
      """As '__copy__': C++ copies a QV4::Runtime::LessEqual whole."""
      return Runtime.LessEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::LessEqual::LessEqual()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-lessequal.html#LessEqual
      """
      #  QV4::Runtime::LessEqual::LessEqual()
      self._noteCreation(Runtime.LessEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9LessEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.LessEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LessEqual::LessEqual(const QV4::Runtime::LessEqual
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-lessequal.html#LessEqual

      Parameters
      ----------

      other : Runtime.LessEqual
        Passed on as a value: Qt reads the C++ QV4::Runtime::LessEqual, which
        stays Python's own.
      """
      #  QV4::Runtime::LessEqual::LessEqual(const QV4::Runtime::LessEqual
      #      &other)
      self._noteCreation(Runtime.LessEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9LessEqualC1ERKS1_',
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

  class LessThan(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LessThan: a plain Python object
    standing in front of one C++ QV4::Runtime::LessThan.

    C++ hands a QV4::Runtime::LessThan around as a copy, so every C++
    QV4::Runtime::LessThan behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LessThan that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LessThan::~LessThan()': the destructor: Python
      removes its C++ QV4::Runtime::LessThan by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LessThan is created at the first use, not by
      'QV4::Runtime::LessThan(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LessThan back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::LessThan.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::LessThan::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-lessthan.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::LessThan::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8LessThan4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LessThan'

    #  Qt's '~QV4::Runtime::LessThan()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::LessThan behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime8LessThanD1Ev'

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

    def __copy__(self) -> LessThan:
      """
      Gives a new QV4::Runtime::LessThan made by Qt's copy constructor: a C++
      QV4::Runtime::LessThan of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.LessThan(self)

    def __deepcopy__(self, memo: dict) -> LessThan:
      """As '__copy__': C++ copies a QV4::Runtime::LessThan whole."""
      return Runtime.LessThan(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::LessThan::LessThan()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-lessthan.html#LessThan
      """
      #  QV4::Runtime::LessThan::LessThan()
      self._noteCreation(Runtime.LessThan, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8LessThanC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.LessThan) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::LessThan::LessThan(const
      QV4::Runtime::LessThan &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-lessthan.html#LessThan

      Parameters
      ----------

      other : Runtime.LessThan
        Passed on as a value: Qt reads the C++ QV4::Runtime::LessThan, which
        stays Python's own.
      """
      #  QV4::Runtime::LessThan::LessThan(const QV4::Runtime::LessThan
      #      &other)
      self._noteCreation(Runtime.LessThan, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8LessThanC1ERKS1_',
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

  class LoadElement(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LoadElement: a plain Python object
    standing in front of one C++ QV4::Runtime::LoadElement.

    C++ hands a QV4::Runtime::LoadElement around as a copy, so every C++
    QV4::Runtime::LoadElement behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LoadElement that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LoadElement::~LoadElement()': the destructor:
      Python removes its C++ QV4::Runtime::LoadElement by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LoadElement is created at the first use, not by
      'QV4::Runtime::LoadElement(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LoadElement back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::LoadElement.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        object: QV4.Value,
        index: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::LoadElement::call(ExecutionEngine *a0, const Value &a1,
      const Value &a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadelement.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      object : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::LoadElement::call(ExecutionEngine *a0,
      #      const Value &a1, const Value &a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime11LoadElement4callEPNS_15ExecutionEngineERK'
          'NS_5ValueES6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(object),
          CuteMixin._valueOf(index),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LoadElement'

    #  Qt's '~QV4::Runtime::LoadElement()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::LoadElement behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime11LoadElementD1Ev'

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

    def __copy__(self) -> LoadElement:
      """
      Gives a new QV4::Runtime::LoadElement made by Qt's copy constructor: a
      C++ QV4::Runtime::LoadElement of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.LoadElement(self)

    def __deepcopy__(self, memo: dict) -> LoadElement:
      """As '__copy__': C++ copies a QV4::Runtime::LoadElement whole."""
      return Runtime.LoadElement(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadElement::LoadElement()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadelement.html#LoadElement
      """
      #  QV4::Runtime::LoadElement::LoadElement()
      self._noteCreation(Runtime.LoadElement, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11LoadElementC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.LoadElement) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadElement::LoadElement(const QV4::Runtime::LoadElement
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadelement.html#LoadElement

      Parameters
      ----------

      other : Runtime.LoadElement
        Passed on as a value: Qt reads the C++ QV4::Runtime::LoadElement,
        which stays Python's own.
      """
      #  QV4::Runtime::LoadElement::LoadElement(const
      #      QV4::Runtime::LoadElement &other)
      self._noteCreation(Runtime.LoadElement, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11LoadElementC1ERKS1_',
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

  class LoadGlobalLookup(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LoadGlobalLookup: a plain Python
    object standing in front of one C++ QV4::Runtime::LoadGlobalLookup.

    C++ hands a QV4::Runtime::LoadGlobalLookup around as a copy, so every C++
    QV4::Runtime::LoadGlobalLookup behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LoadGlobalLookup that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LoadGlobalLookup::~LoadGlobalLookup()': the
      destructor: Python removes its C++ QV4::Runtime::LoadGlobalLookup by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LoadGlobalLookup is created at the first use, not
      by 'QV4::Runtime::LoadGlobalLookup(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LoadGlobalLookup back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::LoadGlobalLookup.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Function'], int)
    @overload(WAIT['QV4.ExecutionEngine'], NoneType, int)
    @overload(NoneType, WAIT['QV4.Function'], int)
    @overload(NoneType, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        f: Optional[QV4.Function],
        index: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::LoadGlobalLookup::call(ExecutionEngine *a0, Function *a1,
      int a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadgloballookup.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      f : Optional[QV4.Function]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::LoadGlobalLookup::call(ExecutionEngine
      #      *a0, Function *a1, int a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime16LoadGlobalLookup4callEPNS_15ExecutionEngi'
          'neEPNS_8FunctionEi',
          CuteMixin._addressOf(engine), CuteMixin._addressOf(f), index,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LoadGlobalLookup'

    #  Qt's '~QV4::Runtime::LoadGlobalLookup()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::LoadGlobalLookup behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime16LoadGlobalLookupD1Ev'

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

    def __copy__(self) -> LoadGlobalLookup:
      """
      Gives a new QV4::Runtime::LoadGlobalLookup made by Qt's copy
      constructor: a C++ QV4::Runtime::LoadGlobalLookup of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.LoadGlobalLookup(self)

    def __deepcopy__(self, memo: dict) -> LoadGlobalLookup:
      """As '__copy__': C++ copies a QV4::Runtime::LoadGlobalLookup whole."""
      return Runtime.LoadGlobalLookup(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadGlobalLookup::LoadGlobalLookup()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadgloballookup.html
      """
      #  QV4::Runtime::LoadGlobalLookup::LoadGlobalLookup()
      self._noteCreation(Runtime.LoadGlobalLookup, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16LoadGlobalLookupC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.LoadGlobalLookup) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadGlobalLookup::LoadGlobalLookup(const
      QV4::Runtime::LoadGlobalLookup &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadgloballookup.html

      Parameters
      ----------

      other : Runtime.LoadGlobalLookup
        Passed on as a value: Qt reads the C++
        QV4::Runtime::LoadGlobalLookup, which stays Python's own.
      """
      #  QV4::Runtime::LoadGlobalLookup::LoadGlobalLookup(const
      #      QV4::Runtime::LoadGlobalLookup &other)
      self._noteCreation(Runtime.LoadGlobalLookup, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16LoadGlobalLookupC1ERKS1_',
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

  class LoadName(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LoadName: a plain Python object
    standing in front of one C++ QV4::Runtime::LoadName.

    C++ hands a QV4::Runtime::LoadName around as a copy, so every C++
    QV4::Runtime::LoadName behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LoadName that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LoadName::~LoadName()': the destructor: Python
      removes its C++ QV4::Runtime::LoadName by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LoadName is created at the first use, not by
      'QV4::Runtime::LoadName(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LoadName back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::LoadName.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], nameIndex: int) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::LoadName::call(ExecutionEngine
      *a0, int a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-loadname.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      nameIndex : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::LoadName::call(ExecutionEngine *a0, int
      #      a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime8LoadName4callEPNS_15ExecutionEngineEi',
          CuteMixin._addressOf(engine), nameIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LoadName'

    #  Qt's '~QV4::Runtime::LoadName()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::LoadName behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime8LoadNameD1Ev'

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

    def __copy__(self) -> LoadName:
      """
      Gives a new QV4::Runtime::LoadName made by Qt's copy constructor: a C++
      QV4::Runtime::LoadName of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.LoadName(self)

    def __deepcopy__(self, memo: dict) -> LoadName:
      """As '__copy__': C++ copies a QV4::Runtime::LoadName whole."""
      return Runtime.LoadName(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::LoadName::LoadName()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadname.html#LoadName
      """
      #  QV4::Runtime::LoadName::LoadName()
      self._noteCreation(Runtime.LoadName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8LoadNameC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.LoadName) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::LoadName::LoadName(const
      QV4::Runtime::LoadName &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadname.html#LoadName

      Parameters
      ----------

      other : Runtime.LoadName
        Passed on as a value: Qt reads the C++ QV4::Runtime::LoadName, which
        stays Python's own.
      """
      #  QV4::Runtime::LoadName::LoadName(const QV4::Runtime::LoadName
      #      &other)
      self._noteCreation(Runtime.LoadName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8LoadNameC1ERKS1_',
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

  class LoadProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LoadProperty: a plain Python object
    standing in front of one C++ QV4::Runtime::LoadProperty.

    C++ hands a QV4::Runtime::LoadProperty around as a copy, so every C++
    QV4::Runtime::LoadProperty behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LoadProperty that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LoadProperty::~LoadProperty()': the destructor:
      Python removes its C++ QV4::Runtime::LoadProperty by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LoadProperty is created at the first use, not by
      'QV4::Runtime::LoadProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LoadProperty back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::LoadProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int)
    @overload(NoneType, WAIT['QV4.Value'], int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        object: QV4.Value,
        nameIndex: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::LoadProperty::call(ExecutionEngine *a0, const Value &a1,
      int a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadproperty.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      object : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      nameIndex : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::LoadProperty::call(ExecutionEngine *a0,
      #      const Value &a1, int a2)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime12LoadProperty4callEPNS_15ExecutionEngineER'
          'KNS_5ValueEi',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(object),
          nameIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LoadProperty'

    #  Qt's '~QV4::Runtime::LoadProperty()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::LoadProperty behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12LoadPropertyD1Ev'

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

    def __copy__(self) -> LoadProperty:
      """
      Gives a new QV4::Runtime::LoadProperty made by Qt's copy constructor: a
      C++ QV4::Runtime::LoadProperty of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.LoadProperty(self)

    def __deepcopy__(self, memo: dict) -> LoadProperty:
      """As '__copy__': C++ copies a QV4::Runtime::LoadProperty whole."""
      return Runtime.LoadProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadProperty::LoadProperty()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadproperty.html#LoadProperty
      """
      #  QV4::Runtime::LoadProperty::LoadProperty()
      self._noteCreation(Runtime.LoadProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12LoadPropertyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.LoadProperty) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadProperty::LoadProperty(const
      QV4::Runtime::LoadProperty &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadproperty.html#LoadProperty

      Parameters
      ----------

      other : Runtime.LoadProperty
        Passed on as a value: Qt reads the C++ QV4::Runtime::LoadProperty,
        which stays Python's own.
      """
      #  QV4::Runtime::LoadProperty::LoadProperty(const
      #      QV4::Runtime::LoadProperty &other)
      self._noteCreation(Runtime.LoadProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12LoadPropertyC1ERKS1_',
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

  class LoadQmlContextPropertyLookup(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LoadQmlContextPropertyLookup: a plain
    Python object standing in front of one C++
    QV4::Runtime::LoadQmlContextPropertyLookup.

    C++ hands a QV4::Runtime::LoadQmlContextPropertyLookup around as a copy,
    so every C++ QV4::Runtime::LoadQmlContextPropertyLookup behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LoadQmlContextPropertyLookup that
    has a ritual and that Python can call so far, 1 name in all: 'call'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LoadQmlContextPropertyLookup::
      ~LoadQmlContextPropertyLookup()': the destructor: Python removes its
      C++ QV4::Runtime::LoadQmlContextPropertyLookup by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LoadQmlContextPropertyLookup is created at the
      first use, not by 'QV4::Runtime::LoadQmlContextPropertyLookup(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LoadQmlContextPropertyLookup back
      gives a copy the ritual made for Python, in a new cute
      QV4::Runtime::LoadQmlContextPropertyLookup.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], index: int) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::LoadQmlContextPropertyLookup::call(ExecutionEngine *a0,
      uint a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadqmlcontextpropertylookup.html

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  ReturnedValue
      #      QV4::Runtime::LoadQmlContextPropertyLookup::call(ExecutionEngine
      #      *a0, uint a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookup4callEPNS_15E'
          'xecutionEngineEj',
          CuteMixin._addressOf(engine), index,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LoadQmlContextPropertyLookup'

    #  Qt's '~QV4::Runtime::LoadQmlContextPropertyLookup()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Runtime::LoadQmlContextPropertyLookup behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookupD1Ev')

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

    def __copy__(self) -> LoadQmlContextPropertyLookup:
      """
      Gives a new QV4::Runtime::LoadQmlContextPropertyLookup made by Qt's
      copy constructor: a C++ QV4::Runtime::LoadQmlContextPropertyLookup of
      its own, which Python owns, holding what this one holds.
      """
      return Runtime.LoadQmlContextPropertyLookup(self)

    def __deepcopy__(self, memo: dict) -> LoadQmlContextPropertyLookup:
      """As '__copy__': C++ copies a QV4::Runtime::LoadQmlContextPropertyLookup whole."""
      return Runtime.LoadQmlContextPropertyLookup(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadQmlContextPropertyLookup::
      LoadQmlContextPropertyLookup()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadqmlcontextpropertylookup.html
      """
      #  QV4::Runtime::LoadQmlContextPropertyLookup::
      #      LoadQmlContextPropertyLookup()
      self._noteCreation(
          Runtime.LoadQmlContextPropertyLookup, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookupC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.LoadQmlContextPropertyLookup) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadQmlContextPropertyLookup::
      LoadQmlContextPropertyLookup(const
      QV4::Runtime::LoadQmlContextPropertyLookup &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadqmlcontextpropertylookup.html

      Parameters
      ----------

      other : Runtime.LoadQmlContextPropertyLookup
        Passed on as a value: Qt reads the C++
        QV4::Runtime::LoadQmlContextPropertyLookup, which stays Python's own.
      """
      #  QV4::Runtime::LoadQmlContextPropertyLookup::
      #      LoadQmlContextPropertyLookup(const
      #      QV4::Runtime::LoadQmlContextPropertyLookup &other)
      self._noteCreation(
          Runtime.LoadQmlContextPropertyLookup, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime28LoadQmlContextPropertyLookupC1ERKS1_',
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

  class LoadSuperConstructor(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LoadSuperConstructor: a plain Python
    object standing in front of one C++ QV4::Runtime::LoadSuperConstructor.

    C++ hands a QV4::Runtime::LoadSuperConstructor around as a copy, so every
    C++ QV4::Runtime::LoadSuperConstructor behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LoadSuperConstructor that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LoadSuperConstructor::~LoadSuperConstructor()': the
      destructor: Python removes its C++ QV4::Runtime::LoadSuperConstructor
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LoadSuperConstructor is created at the first use,
      not by 'QV4::Runtime::LoadSuperConstructor(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LoadSuperConstructor back gives a
      copy the ritual made for Python, in a new cute
      QV4::Runtime::LoadSuperConstructor.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(engine: Optional[QV4.ExecutionEngine], t: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::LoadSuperConstructor::call(ExecutionEngine *a0, const
      Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadsuperconstructor.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      t : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue
      #      QV4::Runtime::LoadSuperConstructor::call(ExecutionEngine *a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime20LoadSuperConstructor4callEPNS_15Execution'
          'EngineERKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(t),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LoadSuperConstructor'

    #  Qt's '~QV4::Runtime::LoadSuperConstructor()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::LoadSuperConstructor
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime20LoadSuperConstructorD1Ev'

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

    def __copy__(self) -> LoadSuperConstructor:
      """
      Gives a new QV4::Runtime::LoadSuperConstructor made by Qt's copy
      constructor: a C++ QV4::Runtime::LoadSuperConstructor of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.LoadSuperConstructor(self)

    def __deepcopy__(self, memo: dict) -> LoadSuperConstructor:
      """As '__copy__': C++ copies a QV4::Runtime::LoadSuperConstructor whole."""
      return Runtime.LoadSuperConstructor(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadSuperConstructor::LoadSuperConstructor()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadsuperconstructor.html
      """
      #  QV4::Runtime::LoadSuperConstructor::LoadSuperConstructor()
      self._noteCreation(
          Runtime.LoadSuperConstructor, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime20LoadSuperConstructorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.LoadSuperConstructor) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadSuperConstructor::LoadSuperConstructor(const
      QV4::Runtime::LoadSuperConstructor &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadsuperconstructor.html

      Parameters
      ----------

      other : Runtime.LoadSuperConstructor
        Passed on as a value: Qt reads the C++
        QV4::Runtime::LoadSuperConstructor, which stays Python's own.
      """
      #  QV4::Runtime::LoadSuperConstructor::LoadSuperConstructor(const
      #      QV4::Runtime::LoadSuperConstructor &other)
      self._noteCreation(
          Runtime.LoadSuperConstructor, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime20LoadSuperConstructorC1ERKS1_',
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

  class LoadSuperProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::LoadSuperProperty: a plain Python
    object standing in front of one C++ QV4::Runtime::LoadSuperProperty.

    C++ hands a QV4::Runtime::LoadSuperProperty around as a copy, so every
    C++ QV4::Runtime::LoadSuperProperty behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::LoadSuperProperty that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::LoadSuperProperty::~LoadSuperProperty()': the
      destructor: Python removes its C++ QV4::Runtime::LoadSuperProperty by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::LoadSuperProperty is created at the first use,
      not by 'QV4::Runtime::LoadSuperProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::LoadSuperProperty back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::LoadSuperProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        property: QV4.Value,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::LoadSuperProperty::call(ExecutionEngine *a0, const Value
      &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadsuperproperty.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      property : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::LoadSuperProperty::call(ExecutionEngine
      #      *a0, const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime17LoadSuperProperty4callEPNS_15ExecutionEng'
          'ineERKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(property),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::LoadSuperProperty'

    #  Qt's '~QV4::Runtime::LoadSuperProperty()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::LoadSuperProperty
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime17LoadSuperPropertyD1Ev'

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

    def __copy__(self) -> LoadSuperProperty:
      """
      Gives a new QV4::Runtime::LoadSuperProperty made by Qt's copy
      constructor: a C++ QV4::Runtime::LoadSuperProperty of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.LoadSuperProperty(self)

    def __deepcopy__(self, memo: dict) -> LoadSuperProperty:
      """As '__copy__': C++ copies a QV4::Runtime::LoadSuperProperty whole."""
      return Runtime.LoadSuperProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadSuperProperty::LoadSuperProperty()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadsuperproperty.html
      """
      #  QV4::Runtime::LoadSuperProperty::LoadSuperProperty()
      self._noteCreation(Runtime.LoadSuperProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17LoadSuperPropertyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.LoadSuperProperty) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::LoadSuperProperty::LoadSuperProperty(const
      QV4::Runtime::LoadSuperProperty &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-loadsuperproperty.html

      Parameters
      ----------

      other : Runtime.LoadSuperProperty
        Passed on as a value: Qt reads the C++
        QV4::Runtime::LoadSuperProperty, which stays Python's own.
      """
      #  QV4::Runtime::LoadSuperProperty::LoadSuperProperty(const
      #      QV4::Runtime::LoadSuperProperty &other)
      self._noteCreation(Runtime.LoadSuperProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17LoadSuperPropertyC1ERKS1_',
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

  class MarkCustom(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::MarkCustom: a plain Python object
    standing in front of one C++ QV4::Runtime::MarkCustom.

    C++ hands a QV4::Runtime::MarkCustom around as a copy, so every C++
    QV4::Runtime::MarkCustom behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::MarkCustom that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::MarkCustom::~MarkCustom()': the destructor: Python
      removes its C++ QV4::Runtime::MarkCustom by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::MarkCustom is created at the first use, not by
      'QV4::Runtime::MarkCustom(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::MarkCustom back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::MarkCustom.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'])
    def call(toBeMarked: QV4.Value) -> None:
      """
      Calls Qt's 'void QV4::Runtime::MarkCustom::call(const Value
      &toBeMarked)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-markcustom.html#call

      Parameters
      ----------

      toBeMarked : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::MarkCustom::call(const Value &toBeMarked)
      Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10MarkCustom4callERKNS_5ValueE',
          CuteMixin._valueOf(toBeMarked),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::MarkCustom'

    #  Qt's '~QV4::Runtime::MarkCustom()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::MarkCustom behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime10MarkCustomD1Ev'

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

    def __copy__(self) -> MarkCustom:
      """
      Gives a new QV4::Runtime::MarkCustom made by Qt's copy constructor: a
      C++ QV4::Runtime::MarkCustom of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.MarkCustom(self)

    def __deepcopy__(self, memo: dict) -> MarkCustom:
      """As '__copy__': C++ copies a QV4::Runtime::MarkCustom whole."""
      return Runtime.MarkCustom(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::MarkCustom::MarkCustom()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-markcustom.html#MarkCustom
      """
      #  QV4::Runtime::MarkCustom::MarkCustom()
      self._noteCreation(Runtime.MarkCustom, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10MarkCustomC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.MarkCustom) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::MarkCustom::MarkCustom(const QV4::Runtime::MarkCustom
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-markcustom.html#MarkCustom

      Parameters
      ----------

      other : Runtime.MarkCustom
        Passed on as a value: Qt reads the C++ QV4::Runtime::MarkCustom,
        which stays Python's own.
      """
      #  QV4::Runtime::MarkCustom::MarkCustom(const QV4::Runtime::MarkCustom
      #      &other)
      self._noteCreation(Runtime.MarkCustom, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10MarkCustomC1ERKS1_',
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

  class Mod(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Mod: a plain Python object standing
    in front of one C++ QV4::Runtime::Mod.

    C++ hands a QV4::Runtime::Mod around as a copy, so every C++
    QV4::Runtime::Mod behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Mod that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Mod::~Mod()': the destructor: Python removes its
      C++ QV4::Runtime::Mod by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Mod is created at the first use, not by
      'QV4::Runtime::Mod(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Mod back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Mod.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Mod::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-mod.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Mod::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3Mod4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Mod'

    #  Qt's '~QV4::Runtime::Mod()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Mod behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3ModD1Ev'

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

    def __copy__(self) -> Mod:
      """
      Gives a new QV4::Runtime::Mod made by Qt's copy constructor: a C++
      QV4::Runtime::Mod of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Mod(self)

    def __deepcopy__(self, memo: dict) -> Mod:
      """As '__copy__': C++ copies a QV4::Runtime::Mod whole."""
      return Runtime.Mod(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Mod::Mod()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-mod.html#Mod
      """
      #  QV4::Runtime::Mod::Mod()
      self._noteCreation(Runtime.Mod, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ModC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Mod) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Mod::Mod(const
      QV4::Runtime::Mod &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-mod.html#Mod

      Parameters
      ----------

      other : Runtime.Mod
        Passed on as a value: Qt reads the C++ QV4::Runtime::Mod, which stays
        Python's own.
      """
      #  QV4::Runtime::Mod::Mod(const QV4::Runtime::Mod &other)
      self._noteCreation(Runtime.Mod, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ModC1ERKS1_', self._valueOf(other),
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

  class Mul(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Mul: a plain Python object standing
    in front of one C++ QV4::Runtime::Mul.

    C++ hands a QV4::Runtime::Mul around as a copy, so every C++
    QV4::Runtime::Mul behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Mul that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Mul::~Mul()': the destructor: Python removes its
      C++ QV4::Runtime::Mul by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Mul is created at the first use, not by
      'QV4::Runtime::Mul(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Mul back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Mul.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Mul::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-mul.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Mul::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3Mul4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Mul'

    #  Qt's '~QV4::Runtime::Mul()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Mul behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3MulD1Ev'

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

    def __copy__(self) -> Mul:
      """
      Gives a new QV4::Runtime::Mul made by Qt's copy constructor: a C++
      QV4::Runtime::Mul of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Mul(self)

    def __deepcopy__(self, memo: dict) -> Mul:
      """As '__copy__': C++ copies a QV4::Runtime::Mul whole."""
      return Runtime.Mul(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Mul::Mul()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-mul.html#Mul
      """
      #  QV4::Runtime::Mul::Mul()
      self._noteCreation(Runtime.Mul, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3MulC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Mul) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Mul::Mul(const
      QV4::Runtime::Mul &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-mul.html#Mul

      Parameters
      ----------

      other : Runtime.Mul
        Passed on as a value: Qt reads the C++ QV4::Runtime::Mul, which stays
        Python's own.
      """
      #  QV4::Runtime::Mul::Mul(const QV4::Runtime::Mul &other)
      self._noteCreation(Runtime.Mul, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3MulC1ERKS1_', self._valueOf(other),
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

  class NotEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::NotEqual: a plain Python object
    standing in front of one C++ QV4::Runtime::NotEqual.

    C++ hands a QV4::Runtime::NotEqual around as a copy, so every C++
    QV4::Runtime::NotEqual behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::NotEqual that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::NotEqual::~NotEqual()': the destructor: Python
      removes its C++ QV4::Runtime::NotEqual by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::NotEqual is created at the first use, not by
      'QV4::Runtime::NotEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::NotEqual back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::NotEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::NotEqual::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-notequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::NotEqual::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8NotEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::NotEqual'

    #  Qt's '~QV4::Runtime::NotEqual()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::NotEqual behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime8NotEqualD1Ev'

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

    def __copy__(self) -> NotEqual:
      """
      Gives a new QV4::Runtime::NotEqual made by Qt's copy constructor: a C++
      QV4::Runtime::NotEqual of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.NotEqual(self)

    def __deepcopy__(self, memo: dict) -> NotEqual:
      """As '__copy__': C++ copies a QV4::Runtime::NotEqual whole."""
      return Runtime.NotEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::NotEqual::NotEqual()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-notequal.html#NotEqual
      """
      #  QV4::Runtime::NotEqual::NotEqual()
      self._noteCreation(Runtime.NotEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8NotEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.NotEqual) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::NotEqual::NotEqual(const
      QV4::Runtime::NotEqual &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-notequal.html#NotEqual

      Parameters
      ----------

      other : Runtime.NotEqual
        Passed on as a value: Qt reads the C++ QV4::Runtime::NotEqual, which
        stays Python's own.
      """
      #  QV4::Runtime::NotEqual::NotEqual(const QV4::Runtime::NotEqual
      #      &other)
      self._noteCreation(Runtime.NotEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8NotEqualC1ERKS1_',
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

  class ObjectLiteral(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ObjectLiteral: a plain Python object
    standing in front of one C++ QV4::Runtime::ObjectLiteral.

    C++ hands a QV4::Runtime::ObjectLiteral around as a copy, so every C++
    QV4::Runtime::ObjectLiteral behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ObjectLiteral that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ObjectLiteral::~ObjectLiteral()': the destructor:
      Python removes its C++ QV4::Runtime::ObjectLiteral by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ObjectLiteral is created at the first use, not by
      'QV4::Runtime::ObjectLiteral(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ObjectLiteral back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::ObjectLiteral.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'], int)
    @overload(WAIT['QV4.ExecutionEngine'], int, NoneType, int)
    @overload(NoneType, int, WAIT['QV4.Value'], int)
    @overload(NoneType, int, NoneType, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        classId: int,
        args: Optional[QV4.Value],
        argc: int,
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::ObjectLiteral::call(ExecutionEngine *a0, int a1, Value
      *a2, int a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-objectliteral.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      classId : int
        Passed on as it is.

      args : Optional[QV4.Value]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      argc : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::ObjectLiteral::call(ExecutionEngine *a0,
      #      int a1, Value *a2, int a3)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime13ObjectLiteral4callEPNS_15ExecutionEngineE'
          'iPNS_5ValueEi',
          CuteMixin._addressOf(engine), classId, CuteMixin._addressOf(args),
          argc,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ObjectLiteral'

    #  Qt's '~QV4::Runtime::ObjectLiteral()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::ObjectLiteral behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime13ObjectLiteralD1Ev'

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

    def __copy__(self) -> ObjectLiteral:
      """
      Gives a new QV4::Runtime::ObjectLiteral made by Qt's copy constructor:
      a C++ QV4::Runtime::ObjectLiteral of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.ObjectLiteral(self)

    def __deepcopy__(self, memo: dict) -> ObjectLiteral:
      """As '__copy__': C++ copies a QV4::Runtime::ObjectLiteral whole."""
      return Runtime.ObjectLiteral(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ObjectLiteral::ObjectLiteral()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-objectliteral.html#ObjectLiteral
      """
      #  QV4::Runtime::ObjectLiteral::ObjectLiteral()
      self._noteCreation(Runtime.ObjectLiteral, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13ObjectLiteralC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.ObjectLiteral) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ObjectLiteral::ObjectLiteral(const
      QV4::Runtime::ObjectLiteral &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-objectliteral.html#ObjectLiteral

      Parameters
      ----------

      other : Runtime.ObjectLiteral
        Passed on as a value: Qt reads the C++ QV4::Runtime::ObjectLiteral,
        which stays Python's own.
      """
      #  QV4::Runtime::ObjectLiteral::ObjectLiteral(const
      #      QV4::Runtime::ObjectLiteral &other)
      self._noteCreation(Runtime.ObjectLiteral, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13ObjectLiteralC1ERKS1_',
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

  class PopScriptContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::PopScriptContext: a plain Python
    object standing in front of one C++ QV4::Runtime::PopScriptContext.

    C++ hands a QV4::Runtime::PopScriptContext around as a copy, so every C++
    QV4::Runtime::PopScriptContext behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::PopScriptContext that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::PopScriptContext::~PopScriptContext()': the
      destructor: Python removes its C++ QV4::Runtime::PopScriptContext by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::PopScriptContext is created at the first use, not
      by 'QV4::Runtime::PopScriptContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::PopScriptContext back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::PopScriptContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'])
    @overload(NoneType)
    def call(engine: Optional[QV4.ExecutionEngine]) -> None:
      """
      Calls Qt's 'void QV4::Runtime::PopScriptContext::call(ExecutionEngine
      *a0)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-popscriptcontext.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QV4::Runtime::PopScriptContext::call(ExecutionEngine *a0)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime16PopScriptContext4callEPNS_15ExecutionEngi'
          'neE',
          CuteMixin._addressOf(engine),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::PopScriptContext'

    #  Qt's '~QV4::Runtime::PopScriptContext()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::PopScriptContext behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime16PopScriptContextD1Ev'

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

    def __copy__(self) -> PopScriptContext:
      """
      Gives a new QV4::Runtime::PopScriptContext made by Qt's copy
      constructor: a C++ QV4::Runtime::PopScriptContext of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.PopScriptContext(self)

    def __deepcopy__(self, memo: dict) -> PopScriptContext:
      """As '__copy__': C++ copies a QV4::Runtime::PopScriptContext whole."""
      return Runtime.PopScriptContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PopScriptContext::PopScriptContext()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-popscriptcontext.html
      """
      #  QV4::Runtime::PopScriptContext::PopScriptContext()
      self._noteCreation(Runtime.PopScriptContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16PopScriptContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.PopScriptContext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PopScriptContext::PopScriptContext(const
      QV4::Runtime::PopScriptContext &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-popscriptcontext.html

      Parameters
      ----------

      other : Runtime.PopScriptContext
        Passed on as a value: Qt reads the C++
        QV4::Runtime::PopScriptContext, which stays Python's own.
      """
      #  QV4::Runtime::PopScriptContext::PopScriptContext(const
      #      QV4::Runtime::PopScriptContext &other)
      self._noteCreation(Runtime.PopScriptContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16PopScriptContextC1ERKS1_',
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

  class PushBlockContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::PushBlockContext: a plain Python
    object standing in front of one C++ QV4::Runtime::PushBlockContext.

    C++ hands a QV4::Runtime::PushBlockContext around as a copy, so every C++
    QV4::Runtime::PushBlockContext behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::PushBlockContext that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::PushBlockContext::~PushBlockContext()': the
      destructor: Python removes its C++ QV4::Runtime::PushBlockContext by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::PushBlockContext is created at the first use, not
      by 'QV4::Runtime::PushBlockContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::PushBlockContext back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::PushBlockContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], index: int) -> None:
      """
      Calls Qt's 'void QV4::Runtime::PushBlockContext::call(ExecutionEngine
      *a0, int a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushblockcontext.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  void QV4::Runtime::PushBlockContext::call(ExecutionEngine *a0, int
      #      a1)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime16PushBlockContext4callEPNS_15ExecutionEngi'
          'neEi',
          CuteMixin._addressOf(engine), index,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::PushBlockContext'

    #  Qt's '~QV4::Runtime::PushBlockContext()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::PushBlockContext behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime16PushBlockContextD1Ev'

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

    def __copy__(self) -> PushBlockContext:
      """
      Gives a new QV4::Runtime::PushBlockContext made by Qt's copy
      constructor: a C++ QV4::Runtime::PushBlockContext of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.PushBlockContext(self)

    def __deepcopy__(self, memo: dict) -> PushBlockContext:
      """As '__copy__': C++ copies a QV4::Runtime::PushBlockContext whole."""
      return Runtime.PushBlockContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushBlockContext::PushBlockContext()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushblockcontext.html
      """
      #  QV4::Runtime::PushBlockContext::PushBlockContext()
      self._noteCreation(Runtime.PushBlockContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16PushBlockContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.PushBlockContext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushBlockContext::PushBlockContext(const
      QV4::Runtime::PushBlockContext &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushblockcontext.html

      Parameters
      ----------

      other : Runtime.PushBlockContext
        Passed on as a value: Qt reads the C++
        QV4::Runtime::PushBlockContext, which stays Python's own.
      """
      #  QV4::Runtime::PushBlockContext::PushBlockContext(const
      #      QV4::Runtime::PushBlockContext &other)
      self._noteCreation(Runtime.PushBlockContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16PushBlockContextC1ERKS1_',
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

  class PushCallContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::PushCallContext: a plain Python
    object standing in front of one C++ QV4::Runtime::PushCallContext.

    C++ hands a QV4::Runtime::PushCallContext around as a copy, so every C++
    QV4::Runtime::PushCallContext behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::PushCallContext that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::PushCallContext::~PushCallContext()': the
      destructor: Python removes its C++ QV4::Runtime::PushCallContext by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::PushCallContext is created at the first use, not
      by 'QV4::Runtime::PushCallContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::PushCallContext back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::PushCallContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.JSTypesStackFrame'])
    @overload(NoneType)
    def call(frame: Optional[QV4.JSTypesStackFrame]) -> None:
      """
      Calls Qt's 'void QV4::Runtime::PushCallContext::call(JSTypesStackFrame
      *a0)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushcallcontext.html#call

      Parameters
      ----------

      frame : Optional[QV4.JSTypesStackFrame]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QV4::Runtime::PushCallContext::call(JSTypesStackFrame *a0)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15PushCallContext4callEPNS_17JSTypesStackFr'
          'ameE',
          CuteMixin._addressOf(frame),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::PushCallContext'

    #  Qt's '~QV4::Runtime::PushCallContext()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::PushCallContext behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15PushCallContextD1Ev'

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

    def __copy__(self) -> PushCallContext:
      """
      Gives a new QV4::Runtime::PushCallContext made by Qt's copy
      constructor: a C++ QV4::Runtime::PushCallContext of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.PushCallContext(self)

    def __deepcopy__(self, memo: dict) -> PushCallContext:
      """As '__copy__': C++ copies a QV4::Runtime::PushCallContext whole."""
      return Runtime.PushCallContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushCallContext::PushCallContext()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushcallcontext.html#PushCallContext
      """
      #  QV4::Runtime::PushCallContext::PushCallContext()
      self._noteCreation(Runtime.PushCallContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15PushCallContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.PushCallContext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushCallContext::PushCallContext(const
      QV4::Runtime::PushCallContext &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushcallcontext.html#PushCallContext

      Parameters
      ----------

      other : Runtime.PushCallContext
        Passed on as a value: Qt reads the C++ QV4::Runtime::PushCallContext,
        which stays Python's own.
      """
      #  QV4::Runtime::PushCallContext::PushCallContext(const
      #      QV4::Runtime::PushCallContext &other)
      self._noteCreation(Runtime.PushCallContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15PushCallContextC1ERKS1_',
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

  class PushCatchContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::PushCatchContext: a plain Python
    object standing in front of one C++ QV4::Runtime::PushCatchContext.

    C++ hands a QV4::Runtime::PushCatchContext around as a copy, so every C++
    QV4::Runtime::PushCatchContext behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::PushCatchContext that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::PushCatchContext::~PushCatchContext()': the
      destructor: Python removes its C++ QV4::Runtime::PushCatchContext by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::PushCatchContext is created at the first use, not
      by 'QV4::Runtime::PushCatchContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::PushCatchContext back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::PushCatchContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, int)
    @overload(NoneType, int, int)
    def call(
        engine: Optional[QV4.ExecutionEngine],
        blockIndex: int,
        exceptionVarNameIndex: int,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::PushCatchContext::call(ExecutionEngine
      *a0, int a1, int a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushcatchcontext.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      blockIndex : int
        Passed on as it is.

      exceptionVarNameIndex : int
        Passed on as it is.
      """
      #  void QV4::Runtime::PushCatchContext::call(ExecutionEngine *a0, int
      #      a1, int a2)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime16PushCatchContext4callEPNS_15ExecutionEngi'
          'neEii',
          CuteMixin._addressOf(engine), blockIndex, exceptionVarNameIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::PushCatchContext'

    #  Qt's '~QV4::Runtime::PushCatchContext()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::PushCatchContext behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime16PushCatchContextD1Ev'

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

    def __copy__(self) -> PushCatchContext:
      """
      Gives a new QV4::Runtime::PushCatchContext made by Qt's copy
      constructor: a C++ QV4::Runtime::PushCatchContext of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.PushCatchContext(self)

    def __deepcopy__(self, memo: dict) -> PushCatchContext:
      """As '__copy__': C++ copies a QV4::Runtime::PushCatchContext whole."""
      return Runtime.PushCatchContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushCatchContext::PushCatchContext()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushcatchcontext.html
      """
      #  QV4::Runtime::PushCatchContext::PushCatchContext()
      self._noteCreation(Runtime.PushCatchContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16PushCatchContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.PushCatchContext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushCatchContext::PushCatchContext(const
      QV4::Runtime::PushCatchContext &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushcatchcontext.html

      Parameters
      ----------

      other : Runtime.PushCatchContext
        Passed on as a value: Qt reads the C++
        QV4::Runtime::PushCatchContext, which stays Python's own.
      """
      #  QV4::Runtime::PushCatchContext::PushCatchContext(const
      #      QV4::Runtime::PushCatchContext &other)
      self._noteCreation(Runtime.PushCatchContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime16PushCatchContextC1ERKS1_',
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

  class PushScriptContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::PushScriptContext: a plain Python
    object standing in front of one C++ QV4::Runtime::PushScriptContext.

    C++ hands a QV4::Runtime::PushScriptContext around as a copy, so every
    C++ QV4::Runtime::PushScriptContext behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::PushScriptContext that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::PushScriptContext::~PushScriptContext()': the
      destructor: Python removes its C++ QV4::Runtime::PushScriptContext by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::PushScriptContext is created at the first use,
      not by 'QV4::Runtime::PushScriptContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::PushScriptContext back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::PushScriptContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], index: int) -> None:
      """
      Calls Qt's 'void QV4::Runtime::PushScriptContext::call(ExecutionEngine
      *a0, int a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushscriptcontext.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.
      """
      #  void QV4::Runtime::PushScriptContext::call(ExecutionEngine *a0, int
      #      a1)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime17PushScriptContext4callEPNS_15ExecutionEng'
          'ineEi',
          CuteMixin._addressOf(engine), index,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::PushScriptContext'

    #  Qt's '~QV4::Runtime::PushScriptContext()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::PushScriptContext
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime17PushScriptContextD1Ev'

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

    def __copy__(self) -> PushScriptContext:
      """
      Gives a new QV4::Runtime::PushScriptContext made by Qt's copy
      constructor: a C++ QV4::Runtime::PushScriptContext of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.PushScriptContext(self)

    def __deepcopy__(self, memo: dict) -> PushScriptContext:
      """As '__copy__': C++ copies a QV4::Runtime::PushScriptContext whole."""
      return Runtime.PushScriptContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushScriptContext::PushScriptContext()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushscriptcontext.html
      """
      #  QV4::Runtime::PushScriptContext::PushScriptContext()
      self._noteCreation(Runtime.PushScriptContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17PushScriptContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.PushScriptContext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushScriptContext::PushScriptContext(const
      QV4::Runtime::PushScriptContext &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushscriptcontext.html

      Parameters
      ----------

      other : Runtime.PushScriptContext
        Passed on as a value: Qt reads the C++
        QV4::Runtime::PushScriptContext, which stays Python's own.
      """
      #  QV4::Runtime::PushScriptContext::PushScriptContext(const
      #      QV4::Runtime::PushScriptContext &other)
      self._noteCreation(Runtime.PushScriptContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime17PushScriptContextC1ERKS1_',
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

  class PushWithContext(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::PushWithContext: a plain Python
    object standing in front of one C++ QV4::Runtime::PushWithContext.

    C++ hands a QV4::Runtime::PushWithContext around as a copy, so every C++
    QV4::Runtime::PushWithContext behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::PushWithContext that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::PushWithContext::~PushWithContext()': the
      destructor: Python removes its C++ QV4::Runtime::PushWithContext by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::PushWithContext is created at the first use, not
      by 'QV4::Runtime::PushWithContext(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::PushWithContext back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::PushWithContext.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(engine: Optional[QV4.ExecutionEngine], acc: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::PushWithContext::call(ExecutionEngine *a0, const Value
      &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushwithcontext.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      acc : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::PushWithContext::call(ExecutionEngine
      #      *a0, const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15PushWithContext4callEPNS_15ExecutionEngin'
          'eERKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(acc),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::PushWithContext'

    #  Qt's '~QV4::Runtime::PushWithContext()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::PushWithContext behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15PushWithContextD1Ev'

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

    def __copy__(self) -> PushWithContext:
      """
      Gives a new QV4::Runtime::PushWithContext made by Qt's copy
      constructor: a C++ QV4::Runtime::PushWithContext of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.PushWithContext(self)

    def __deepcopy__(self, memo: dict) -> PushWithContext:
      """As '__copy__': C++ copies a QV4::Runtime::PushWithContext whole."""
      return Runtime.PushWithContext(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushWithContext::PushWithContext()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushwithcontext.html#PushWithContext
      """
      #  QV4::Runtime::PushWithContext::PushWithContext()
      self._noteCreation(Runtime.PushWithContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15PushWithContextC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.PushWithContext) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::PushWithContext::PushWithContext(const
      QV4::Runtime::PushWithContext &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-pushwithcontext.html#PushWithContext

      Parameters
      ----------

      other : Runtime.PushWithContext
        Passed on as a value: Qt reads the C++ QV4::Runtime::PushWithContext,
        which stays Python's own.
      """
      #  QV4::Runtime::PushWithContext::PushWithContext(const
      #      QV4::Runtime::PushWithContext &other)
      self._noteCreation(Runtime.PushWithContext, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15PushWithContextC1ERKS1_',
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

  class RegexpLiteral(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::RegexpLiteral: a plain Python object
    standing in front of one C++ QV4::Runtime::RegexpLiteral.

    C++ hands a QV4::Runtime::RegexpLiteral around as a copy, so every C++
    QV4::Runtime::RegexpLiteral behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::RegexpLiteral that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::RegexpLiteral::~RegexpLiteral()': the destructor:
      Python removes its C++ QV4::Runtime::RegexpLiteral by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::RegexpLiteral is created at the first use, not by
      'QV4::Runtime::RegexpLiteral(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::RegexpLiteral back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::RegexpLiteral.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], id: int) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::RegexpLiteral::call(ExecutionEngine *a0, int a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-regexpliteral.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      id : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::RegexpLiteral::call(ExecutionEngine *a0,
      #      int a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime13RegexpLiteral4callEPNS_15ExecutionEngineE'
          'i',
          CuteMixin._addressOf(engine), id,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::RegexpLiteral'

    #  Qt's '~QV4::Runtime::RegexpLiteral()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::RegexpLiteral behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime13RegexpLiteralD1Ev'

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

    def __copy__(self) -> RegexpLiteral:
      """
      Gives a new QV4::Runtime::RegexpLiteral made by Qt's copy constructor:
      a C++ QV4::Runtime::RegexpLiteral of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.RegexpLiteral(self)

    def __deepcopy__(self, memo: dict) -> RegexpLiteral:
      """As '__copy__': C++ copies a QV4::Runtime::RegexpLiteral whole."""
      return Runtime.RegexpLiteral(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::RegexpLiteral::RegexpLiteral()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-regexpliteral.html#RegexpLiteral
      """
      #  QV4::Runtime::RegexpLiteral::RegexpLiteral()
      self._noteCreation(Runtime.RegexpLiteral, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13RegexpLiteralC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.RegexpLiteral) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::RegexpLiteral::RegexpLiteral(const
      QV4::Runtime::RegexpLiteral &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-regexpliteral.html#RegexpLiteral

      Parameters
      ----------

      other : Runtime.RegexpLiteral
        Passed on as a value: Qt reads the C++ QV4::Runtime::RegexpLiteral,
        which stays Python's own.
      """
      #  QV4::Runtime::RegexpLiteral::RegexpLiteral(const
      #      QV4::Runtime::RegexpLiteral &other)
      self._noteCreation(Runtime.RegexpLiteral, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13RegexpLiteralC1ERKS1_',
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

  class SetLookupSloppy(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::SetLookupSloppy: a plain Python
    object standing in front of one C++ QV4::Runtime::SetLookupSloppy.

    C++ hands a QV4::Runtime::SetLookupSloppy around as a copy, so every C++
    QV4::Runtime::SetLookupSloppy behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::SetLookupSloppy that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::SetLookupSloppy::~SetLookupSloppy()': the
      destructor: Python removes its C++ QV4::Runtime::SetLookupSloppy by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::SetLookupSloppy is created at the first use, not
      by 'QV4::Runtime::SetLookupSloppy(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::SetLookupSloppy back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::SetLookupSloppy.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.Function'], WAIT['QV4.Value'], int, WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], int, WAIT['QV4.Value'])
    def call(
        f: Optional[QV4.Function],
        base: QV4.Value,
        index: int,
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::SetLookupSloppy::call(Function *a0,
      const Value &a1, int a2, const Value &a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-setlookupsloppy.html#call

      Parameters
      ----------

      f : Optional[QV4.Function]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      base : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : int
        Passed on as it is.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::SetLookupSloppy::call(Function *a0, const Value
      #      &a1, int a2, const Value &a3)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15SetLookupSloppy4callEPNS_8FunctionERKNS_5'
          'ValueEiS6_',
          CuteMixin._addressOf(f), CuteMixin._valueOf(base), index,
          CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::SetLookupSloppy'

    #  Qt's '~QV4::Runtime::SetLookupSloppy()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::SetLookupSloppy behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15SetLookupSloppyD1Ev'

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

    def __copy__(self) -> SetLookupSloppy:
      """
      Gives a new QV4::Runtime::SetLookupSloppy made by Qt's copy
      constructor: a C++ QV4::Runtime::SetLookupSloppy of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.SetLookupSloppy(self)

    def __deepcopy__(self, memo: dict) -> SetLookupSloppy:
      """As '__copy__': C++ copies a QV4::Runtime::SetLookupSloppy whole."""
      return Runtime.SetLookupSloppy(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::SetLookupSloppy::SetLookupSloppy()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-setlookupsloppy.html#SetLookupSloppy
      """
      #  QV4::Runtime::SetLookupSloppy::SetLookupSloppy()
      self._noteCreation(Runtime.SetLookupSloppy, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15SetLookupSloppyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.SetLookupSloppy) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::SetLookupSloppy::SetLookupSloppy(const
      QV4::Runtime::SetLookupSloppy &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-setlookupsloppy.html#SetLookupSloppy

      Parameters
      ----------

      other : Runtime.SetLookupSloppy
        Passed on as a value: Qt reads the C++ QV4::Runtime::SetLookupSloppy,
        which stays Python's own.
      """
      #  QV4::Runtime::SetLookupSloppy::SetLookupSloppy(const
      #      QV4::Runtime::SetLookupSloppy &other)
      self._noteCreation(Runtime.SetLookupSloppy, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15SetLookupSloppyC1ERKS1_',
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

  class SetLookupStrict(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::SetLookupStrict: a plain Python
    object standing in front of one C++ QV4::Runtime::SetLookupStrict.

    C++ hands a QV4::Runtime::SetLookupStrict around as a copy, so every C++
    QV4::Runtime::SetLookupStrict behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::SetLookupStrict that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::SetLookupStrict::~SetLookupStrict()': the
      destructor: Python removes its C++ QV4::Runtime::SetLookupStrict by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::SetLookupStrict is created at the first use, not
      by 'QV4::Runtime::SetLookupStrict(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::SetLookupStrict back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::SetLookupStrict.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.Function'], WAIT['QV4.Value'], int, WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], int, WAIT['QV4.Value'])
    def call(
        f: Optional[QV4.Function],
        base: QV4.Value,
        index: int,
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::SetLookupStrict::call(Function *a0,
      const Value &a1, int a2, const Value &a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-setlookupstrict.html#call

      Parameters
      ----------

      f : Optional[QV4.Function]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      base : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : int
        Passed on as it is.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::SetLookupStrict::call(Function *a0, const Value
      #      &a1, int a2, const Value &a3)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15SetLookupStrict4callEPNS_8FunctionERKNS_5'
          'ValueEiS6_',
          CuteMixin._addressOf(f), CuteMixin._valueOf(base), index,
          CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::SetLookupStrict'

    #  Qt's '~QV4::Runtime::SetLookupStrict()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::SetLookupStrict behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15SetLookupStrictD1Ev'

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

    def __copy__(self) -> SetLookupStrict:
      """
      Gives a new QV4::Runtime::SetLookupStrict made by Qt's copy
      constructor: a C++ QV4::Runtime::SetLookupStrict of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.SetLookupStrict(self)

    def __deepcopy__(self, memo: dict) -> SetLookupStrict:
      """As '__copy__': C++ copies a QV4::Runtime::SetLookupStrict whole."""
      return Runtime.SetLookupStrict(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::SetLookupStrict::SetLookupStrict()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-setlookupstrict.html#SetLookupStrict
      """
      #  QV4::Runtime::SetLookupStrict::SetLookupStrict()
      self._noteCreation(Runtime.SetLookupStrict, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15SetLookupStrictC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.SetLookupStrict) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::SetLookupStrict::SetLookupStrict(const
      QV4::Runtime::SetLookupStrict &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-setlookupstrict.html#SetLookupStrict

      Parameters
      ----------

      other : Runtime.SetLookupStrict
        Passed on as a value: Qt reads the C++ QV4::Runtime::SetLookupStrict,
        which stays Python's own.
      """
      #  QV4::Runtime::SetLookupStrict::SetLookupStrict(const
      #      QV4::Runtime::SetLookupStrict &other)
      self._noteCreation(Runtime.SetLookupStrict, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15SetLookupStrictC1ERKS1_',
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

  class Shl(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Shl: a plain Python object standing
    in front of one C++ QV4::Runtime::Shl.

    C++ hands a QV4::Runtime::Shl around as a copy, so every C++
    QV4::Runtime::Shl behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Shl that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Shl::~Shl()': the destructor: Python removes its
      C++ QV4::Runtime::Shl by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Shl is created at the first use, not by
      'QV4::Runtime::Shl(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Shl back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Shl.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Shl::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-shl.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Shl::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3Shl4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Shl'

    #  Qt's '~QV4::Runtime::Shl()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Shl behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3ShlD1Ev'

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

    def __copy__(self) -> Shl:
      """
      Gives a new QV4::Runtime::Shl made by Qt's copy constructor: a C++
      QV4::Runtime::Shl of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Shl(self)

    def __deepcopy__(self, memo: dict) -> Shl:
      """As '__copy__': C++ copies a QV4::Runtime::Shl whole."""
      return Runtime.Shl(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Shl::Shl()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-shl.html#Shl
      """
      #  QV4::Runtime::Shl::Shl()
      self._noteCreation(Runtime.Shl, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ShlC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Shl) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Shl::Shl(const
      QV4::Runtime::Shl &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-shl.html#Shl

      Parameters
      ----------

      other : Runtime.Shl
        Passed on as a value: Qt reads the C++ QV4::Runtime::Shl, which stays
        Python's own.
      """
      #  QV4::Runtime::Shl::Shl(const QV4::Runtime::Shl &other)
      self._noteCreation(Runtime.Shl, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ShlC1ERKS1_', self._valueOf(other),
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

  class Shr(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Shr: a plain Python object standing
    in front of one C++ QV4::Runtime::Shr.

    C++ hands a QV4::Runtime::Shr around as a copy, so every C++
    QV4::Runtime::Shr behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Shr that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Shr::~Shr()': the destructor: Python removes its
      C++ QV4::Runtime::Shr by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Shr is created at the first use, not by
      'QV4::Runtime::Shr(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Shr back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Shr.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Shr::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-shr.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Shr::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3Shr4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Shr'

    #  Qt's '~QV4::Runtime::Shr()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Shr behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3ShrD1Ev'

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

    def __copy__(self) -> Shr:
      """
      Gives a new QV4::Runtime::Shr made by Qt's copy constructor: a C++
      QV4::Runtime::Shr of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Shr(self)

    def __deepcopy__(self, memo: dict) -> Shr:
      """As '__copy__': C++ copies a QV4::Runtime::Shr whole."""
      return Runtime.Shr(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Shr::Shr()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-shr.html#Shr
      """
      #  QV4::Runtime::Shr::Shr()
      self._noteCreation(Runtime.Shr, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ShrC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Shr) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Shr::Shr(const
      QV4::Runtime::Shr &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-shr.html#Shr

      Parameters
      ----------

      other : Runtime.Shr
        Passed on as a value: Qt reads the C++ QV4::Runtime::Shr, which stays
        Python's own.
      """
      #  QV4::Runtime::Shr::Shr(const QV4::Runtime::Shr &other)
      self._noteCreation(Runtime.Shr, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3ShrC1ERKS1_', self._valueOf(other),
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

  class StackOffsets(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StackOffsets: a plain Python object
    standing in front of one C++ QV4::Runtime::StackOffsets.

    C++ hands a QV4::Runtime::StackOffsets around as a copy, so every C++
    QV4::Runtime::StackOffsets behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QV4::Runtime::StackOffsets yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StackOffsets::~StackOffsets()': the destructor:
      Python removes its C++ QV4::Runtime::StackOffsets by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StackOffsets is created at the first use, not by
      'QV4::Runtime::StackOffsets(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StackOffsets back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::StackOffsets.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StackOffsets'

    #  Qt's '~QV4::Runtime::StackOffsets()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::StackOffsets behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12StackOffsetsD1Ev'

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

    def __copy__(self) -> StackOffsets:
      """
      Gives a new QV4::Runtime::StackOffsets made by Qt's copy constructor: a
      C++ QV4::Runtime::StackOffsets of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.StackOffsets(self)

    def __deepcopy__(self, memo: dict) -> StackOffsets:
      """As '__copy__': C++ copies a QV4::Runtime::StackOffsets whole."""
      return Runtime.StackOffsets(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StackOffsets::StackOffsets()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-stackoffsets.html#StackOffsets
      """
      #  QV4::Runtime::StackOffsets::StackOffsets()
      self._noteCreation(Runtime.StackOffsets, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12StackOffsetsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.StackOffsets) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StackOffsets::StackOffsets(const
      QV4::Runtime::StackOffsets &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-stackoffsets.html#StackOffsets

      Parameters
      ----------

      other : Runtime.StackOffsets
        Passed on as a value: Qt reads the C++ QV4::Runtime::StackOffsets,
        which stays Python's own.
      """
      #  QV4::Runtime::StackOffsets::StackOffsets(const
      #      QV4::Runtime::StackOffsets &other)
      self._noteCreation(Runtime.StackOffsets, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12StackOffsetsC1ERKS1_',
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

  class StoreElement(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StoreElement: a plain Python object
    standing in front of one C++ QV4::Runtime::StoreElement.

    C++ hands a QV4::Runtime::StoreElement around as a copy, so every C++
    QV4::Runtime::StoreElement behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::StoreElement that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StoreElement::~StoreElement()': the destructor:
      Python removes its C++ QV4::Runtime::StoreElement by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StoreElement is created at the first use, not by
      'QV4::Runtime::StoreElement(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StoreElement back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::StoreElement.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
        WAIT['QV4.Value'],
    )
    @overload(
        NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    def call(
        engine: Optional[QV4.ExecutionEngine],
        object: QV4.Value,
        index: QV4.Value,
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::StoreElement::call(ExecutionEngine *a0,
      const Value &a1, const Value &a2, const Value &a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storeelement.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      object : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      index : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::StoreElement::call(ExecutionEngine *a0, const
      #      Value &a1, const Value &a2, const Value &a3)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime12StoreElement4callEPNS_15ExecutionEngineER'
          'KNS_5ValueES6_S6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(object),
          CuteMixin._valueOf(index), CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StoreElement'

    #  Qt's '~QV4::Runtime::StoreElement()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::StoreElement behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime12StoreElementD1Ev'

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

    def __copy__(self) -> StoreElement:
      """
      Gives a new QV4::Runtime::StoreElement made by Qt's copy constructor: a
      C++ QV4::Runtime::StoreElement of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.StoreElement(self)

    def __deepcopy__(self, memo: dict) -> StoreElement:
      """As '__copy__': C++ copies a QV4::Runtime::StoreElement whole."""
      return Runtime.StoreElement(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreElement::StoreElement()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storeelement.html#StoreElement
      """
      #  QV4::Runtime::StoreElement::StoreElement()
      self._noteCreation(Runtime.StoreElement, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12StoreElementC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.StoreElement) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreElement::StoreElement(const
      QV4::Runtime::StoreElement &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storeelement.html#StoreElement

      Parameters
      ----------

      other : Runtime.StoreElement
        Passed on as a value: Qt reads the C++ QV4::Runtime::StoreElement,
        which stays Python's own.
      """
      #  QV4::Runtime::StoreElement::StoreElement(const
      #      QV4::Runtime::StoreElement &other)
      self._noteCreation(Runtime.StoreElement, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime12StoreElementC1ERKS1_',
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

  class StoreNameSloppy(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StoreNameSloppy: a plain Python
    object standing in front of one C++ QV4::Runtime::StoreNameSloppy.

    C++ hands a QV4::Runtime::StoreNameSloppy around as a copy, so every C++
    QV4::Runtime::StoreNameSloppy behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::StoreNameSloppy that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StoreNameSloppy::~StoreNameSloppy()': the
      destructor: Python removes its C++ QV4::Runtime::StoreNameSloppy by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StoreNameSloppy is created at the first use, not
      by 'QV4::Runtime::StoreNameSloppy(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StoreNameSloppy back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::StoreNameSloppy.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'])
    @overload(NoneType, int, WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        nameIndex: int,
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::StoreNameSloppy::call(ExecutionEngine
      *a0, int a1, const Value &a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storenamesloppy.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      nameIndex : int
        Passed on as it is.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::StoreNameSloppy::call(ExecutionEngine *a0, int
      #      a1, const Value &a2)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15StoreNameSloppy4callEPNS_15ExecutionEngin'
          'eEiRKNS_5ValueE',
          CuteMixin._addressOf(engine), nameIndex, CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StoreNameSloppy'

    #  Qt's '~QV4::Runtime::StoreNameSloppy()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::StoreNameSloppy behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15StoreNameSloppyD1Ev'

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

    def __copy__(self) -> StoreNameSloppy:
      """
      Gives a new QV4::Runtime::StoreNameSloppy made by Qt's copy
      constructor: a C++ QV4::Runtime::StoreNameSloppy of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.StoreNameSloppy(self)

    def __deepcopy__(self, memo: dict) -> StoreNameSloppy:
      """As '__copy__': C++ copies a QV4::Runtime::StoreNameSloppy whole."""
      return Runtime.StoreNameSloppy(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreNameSloppy::StoreNameSloppy()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storenamesloppy.html#StoreNameSloppy
      """
      #  QV4::Runtime::StoreNameSloppy::StoreNameSloppy()
      self._noteCreation(Runtime.StoreNameSloppy, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15StoreNameSloppyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.StoreNameSloppy) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreNameSloppy::StoreNameSloppy(const
      QV4::Runtime::StoreNameSloppy &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storenamesloppy.html#StoreNameSloppy

      Parameters
      ----------

      other : Runtime.StoreNameSloppy
        Passed on as a value: Qt reads the C++ QV4::Runtime::StoreNameSloppy,
        which stays Python's own.
      """
      #  QV4::Runtime::StoreNameSloppy::StoreNameSloppy(const
      #      QV4::Runtime::StoreNameSloppy &other)
      self._noteCreation(Runtime.StoreNameSloppy, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15StoreNameSloppyC1ERKS1_',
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

  class StoreNameStrict(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StoreNameStrict: a plain Python
    object standing in front of one C++ QV4::Runtime::StoreNameStrict.

    C++ hands a QV4::Runtime::StoreNameStrict around as a copy, so every C++
    QV4::Runtime::StoreNameStrict behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::StoreNameStrict that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StoreNameStrict::~StoreNameStrict()': the
      destructor: Python removes its C++ QV4::Runtime::StoreNameStrict by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StoreNameStrict is created at the first use, not
      by 'QV4::Runtime::StoreNameStrict(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StoreNameStrict back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::StoreNameStrict.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int, WAIT['QV4.Value'])
    @overload(NoneType, int, WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        nameIndex: int,
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::StoreNameStrict::call(ExecutionEngine
      *a0, int a1, const Value &a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storenamestrict.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      nameIndex : int
        Passed on as it is.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::StoreNameStrict::call(ExecutionEngine *a0, int
      #      a1, const Value &a2)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime15StoreNameStrict4callEPNS_15ExecutionEngin'
          'eEiRKNS_5ValueE',
          CuteMixin._addressOf(engine), nameIndex, CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StoreNameStrict'

    #  Qt's '~QV4::Runtime::StoreNameStrict()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::StoreNameStrict behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime15StoreNameStrictD1Ev'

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

    def __copy__(self) -> StoreNameStrict:
      """
      Gives a new QV4::Runtime::StoreNameStrict made by Qt's copy
      constructor: a C++ QV4::Runtime::StoreNameStrict of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.StoreNameStrict(self)

    def __deepcopy__(self, memo: dict) -> StoreNameStrict:
      """As '__copy__': C++ copies a QV4::Runtime::StoreNameStrict whole."""
      return Runtime.StoreNameStrict(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreNameStrict::StoreNameStrict()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storenamestrict.html#StoreNameStrict
      """
      #  QV4::Runtime::StoreNameStrict::StoreNameStrict()
      self._noteCreation(Runtime.StoreNameStrict, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15StoreNameStrictC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.StoreNameStrict) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreNameStrict::StoreNameStrict(const
      QV4::Runtime::StoreNameStrict &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storenamestrict.html#StoreNameStrict

      Parameters
      ----------

      other : Runtime.StoreNameStrict
        Passed on as a value: Qt reads the C++ QV4::Runtime::StoreNameStrict,
        which stays Python's own.
      """
      #  QV4::Runtime::StoreNameStrict::StoreNameStrict(const
      #      QV4::Runtime::StoreNameStrict &other)
      self._noteCreation(Runtime.StoreNameStrict, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime15StoreNameStrictC1ERKS1_',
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

  class StoreProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StoreProperty: a plain Python object
    standing in front of one C++ QV4::Runtime::StoreProperty.

    C++ hands a QV4::Runtime::StoreProperty around as a copy, so every C++
    QV4::Runtime::StoreProperty behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::StoreProperty that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StoreProperty::~StoreProperty()': the destructor:
      Python removes its C++ QV4::Runtime::StoreProperty by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StoreProperty is created at the first use, not by
      'QV4::Runtime::StoreProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StoreProperty back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::StoreProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], int,
        WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], int, WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        object: QV4.Value,
        nameIndex: int,
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::StoreProperty::call(ExecutionEngine *a0,
      const Value &a1, int a2, const Value &a3)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storeproperty.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      object : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      nameIndex : int
        Passed on as it is.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::StoreProperty::call(ExecutionEngine *a0, const
      #      Value &a1, int a2, const Value &a3)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime13StoreProperty4callEPNS_15ExecutionEngineE'
          'RKNS_5ValueEiS6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(object),
          nameIndex, CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StoreProperty'

    #  Qt's '~QV4::Runtime::StoreProperty()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::StoreProperty behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime13StorePropertyD1Ev'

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

    def __copy__(self) -> StoreProperty:
      """
      Gives a new QV4::Runtime::StoreProperty made by Qt's copy constructor:
      a C++ QV4::Runtime::StoreProperty of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.StoreProperty(self)

    def __deepcopy__(self, memo: dict) -> StoreProperty:
      """As '__copy__': C++ copies a QV4::Runtime::StoreProperty whole."""
      return Runtime.StoreProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreProperty::StoreProperty()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storeproperty.html#StoreProperty
      """
      #  QV4::Runtime::StoreProperty::StoreProperty()
      self._noteCreation(Runtime.StoreProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13StorePropertyC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.StoreProperty) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreProperty::StoreProperty(const
      QV4::Runtime::StoreProperty &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storeproperty.html#StoreProperty

      Parameters
      ----------

      other : Runtime.StoreProperty
        Passed on as a value: Qt reads the C++ QV4::Runtime::StoreProperty,
        which stays Python's own.
      """
      #  QV4::Runtime::StoreProperty::StoreProperty(const
      #      QV4::Runtime::StoreProperty &other)
      self._noteCreation(Runtime.StoreProperty, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime13StorePropertyC1ERKS1_',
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

  class StoreSuperProperty(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StoreSuperProperty: a plain Python
    object standing in front of one C++ QV4::Runtime::StoreSuperProperty.

    C++ hands a QV4::Runtime::StoreSuperProperty around as a copy, so every
    C++ QV4::Runtime::StoreSuperProperty behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::StoreSuperProperty that has a ritual
    and that Python can call so far, 1 name in all: 'call'. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StoreSuperProperty::~StoreSuperProperty()': the
      destructor: Python removes its C++ QV4::Runtime::StoreSuperProperty by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StoreSuperProperty is created at the first use,
      not by 'QV4::Runtime::StoreSuperProperty(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StoreSuperProperty back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::StoreSuperProperty.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(
        WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'], WAIT['QV4.Value'],
    )
    @overload(NoneType, WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        property: QV4.Value,
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::StoreSuperProperty::call(ExecutionEngine
      *a0, const Value &a1, const Value &a2)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storesuperproperty.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      property : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::StoreSuperProperty::call(ExecutionEngine *a0,
      #      const Value &a1, const Value &a2)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime18StoreSuperProperty4callEPNS_15ExecutionEn'
          'gineERKNS_5ValueES6_',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(property),
          CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StoreSuperProperty'

    #  Qt's '~QV4::Runtime::StoreSuperProperty()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::StoreSuperProperty
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime18StoreSuperPropertyD1Ev'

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

    def __copy__(self) -> StoreSuperProperty:
      """
      Gives a new QV4::Runtime::StoreSuperProperty made by Qt's copy
      constructor: a C++ QV4::Runtime::StoreSuperProperty of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.StoreSuperProperty(self)

    def __deepcopy__(self, memo: dict) -> StoreSuperProperty:
      """As '__copy__': C++ copies a QV4::Runtime::StoreSuperProperty whole."""
      return Runtime.StoreSuperProperty(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreSuperProperty::StoreSuperProperty()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storesuperproperty.html
      """
      #  QV4::Runtime::StoreSuperProperty::StoreSuperProperty()
      self._noteCreation(
          Runtime.StoreSuperProperty, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18StoreSuperPropertyC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.StoreSuperProperty) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StoreSuperProperty::StoreSuperProperty(const
      QV4::Runtime::StoreSuperProperty &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-storesuperproperty.html

      Parameters
      ----------

      other : Runtime.StoreSuperProperty
        Passed on as a value: Qt reads the C++
        QV4::Runtime::StoreSuperProperty, which stays Python's own.
      """
      #  QV4::Runtime::StoreSuperProperty::StoreSuperProperty(const
      #      QV4::Runtime::StoreSuperProperty &other)
      self._noteCreation(
          Runtime.StoreSuperProperty, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime18StoreSuperPropertyC1ERKS1_',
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

  class StrictEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StrictEqual: a plain Python object
    standing in front of one C++ QV4::Runtime::StrictEqual.

    C++ hands a QV4::Runtime::StrictEqual around as a copy, so every C++
    QV4::Runtime::StrictEqual behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::StrictEqual that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StrictEqual::~StrictEqual()': the destructor:
      Python removes its C++ QV4::Runtime::StrictEqual by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StrictEqual is created at the first use, not by
      'QV4::Runtime::StrictEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StrictEqual back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::StrictEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::StrictEqual::call(const Value
      &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-strictequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::StrictEqual::call(const Value &a0, const
      #      Value &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11StrictEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StrictEqual'

    #  Qt's '~QV4::Runtime::StrictEqual()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::StrictEqual behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime11StrictEqualD1Ev'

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

    def __copy__(self) -> StrictEqual:
      """
      Gives a new QV4::Runtime::StrictEqual made by Qt's copy constructor: a
      C++ QV4::Runtime::StrictEqual of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.StrictEqual(self)

    def __deepcopy__(self, memo: dict) -> StrictEqual:
      """As '__copy__': C++ copies a QV4::Runtime::StrictEqual whole."""
      return Runtime.StrictEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StrictEqual::StrictEqual()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-strictequal.html#StrictEqual
      """
      #  QV4::Runtime::StrictEqual::StrictEqual()
      self._noteCreation(Runtime.StrictEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11StrictEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.StrictEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StrictEqual::StrictEqual(const QV4::Runtime::StrictEqual
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-strictequal.html#StrictEqual

      Parameters
      ----------

      other : Runtime.StrictEqual
        Passed on as a value: Qt reads the C++ QV4::Runtime::StrictEqual,
        which stays Python's own.
      """
      #  QV4::Runtime::StrictEqual::StrictEqual(const
      #      QV4::Runtime::StrictEqual &other)
      self._noteCreation(Runtime.StrictEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11StrictEqualC1ERKS1_',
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

  class StrictNotEqual(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::StrictNotEqual: a plain Python object
    standing in front of one C++ QV4::Runtime::StrictNotEqual.

    C++ hands a QV4::Runtime::StrictNotEqual around as a copy, so every C++
    QV4::Runtime::StrictNotEqual behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::StrictNotEqual that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::StrictNotEqual::~StrictNotEqual()': the destructor:
      Python removes its C++ QV4::Runtime::StrictNotEqual by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::StrictNotEqual is created at the first use, not
      by 'QV4::Runtime::StrictNotEqual(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::StrictNotEqual back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::StrictNotEqual.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::StrictNotEqual::call(const
      Value &a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-strictnotequal.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::StrictNotEqual::call(const Value &a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime14StrictNotEqual4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::StrictNotEqual'

    #  Qt's '~QV4::Runtime::StrictNotEqual()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::StrictNotEqual behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime14StrictNotEqualD1Ev'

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

    def __copy__(self) -> StrictNotEqual:
      """
      Gives a new QV4::Runtime::StrictNotEqual made by Qt's copy constructor:
      a C++ QV4::Runtime::StrictNotEqual of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.StrictNotEqual(self)

    def __deepcopy__(self, memo: dict) -> StrictNotEqual:
      """As '__copy__': C++ copies a QV4::Runtime::StrictNotEqual whole."""
      return Runtime.StrictNotEqual(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StrictNotEqual::StrictNotEqual()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-strictnotequal.html#StrictNotEqual
      """
      #  QV4::Runtime::StrictNotEqual::StrictNotEqual()
      self._noteCreation(Runtime.StrictNotEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14StrictNotEqualC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.StrictNotEqual) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::StrictNotEqual::StrictNotEqual(const
      QV4::Runtime::StrictNotEqual &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-strictnotequal.html#StrictNotEqual

      Parameters
      ----------

      other : Runtime.StrictNotEqual
        Passed on as a value: Qt reads the C++ QV4::Runtime::StrictNotEqual,
        which stays Python's own.
      """
      #  QV4::Runtime::StrictNotEqual::StrictNotEqual(const
      #      QV4::Runtime::StrictNotEqual &other)
      self._noteCreation(Runtime.StrictNotEqual, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14StrictNotEqualC1ERKS1_',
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

  class Sub(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::Sub: a plain Python object standing
    in front of one C++ QV4::Runtime::Sub.

    C++ hands a QV4::Runtime::Sub around as a copy, so every C++
    QV4::Runtime::Sub behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::Sub that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::Sub::~Sub()': the destructor: Python removes its
      C++ QV4::Runtime::Sub by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::Sub is created at the first use, not by
      'QV4::Runtime::Sub(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::Sub back gives a copy the ritual made
      for Python, in a new cute QV4::Runtime::Sub.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::Sub::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-sub.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::Sub::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3Sub4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::Sub'

    #  Qt's '~QV4::Runtime::Sub()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::Sub behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime3SubD1Ev'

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

    def __copy__(self) -> Sub:
      """
      Gives a new QV4::Runtime::Sub made by Qt's copy constructor: a C++
      QV4::Runtime::Sub of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.Sub(self)

    def __deepcopy__(self, memo: dict) -> Sub:
      """As '__copy__': C++ copies a QV4::Runtime::Sub whole."""
      return Runtime.Sub(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Sub::Sub()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-sub.html#Sub
      """
      #  QV4::Runtime::Sub::Sub()
      self._noteCreation(Runtime.Sub, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3SubC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.Sub) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::Sub::Sub(const
      QV4::Runtime::Sub &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-sub.html#Sub

      Parameters
      ----------

      other : Runtime.Sub
        Passed on as a value: Qt reads the C++ QV4::Runtime::Sub, which stays
        Python's own.
      """
      #  QV4::Runtime::Sub::Sub(const QV4::Runtime::Sub &other)
      self._noteCreation(Runtime.Sub, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime3SubC1ERKS1_', self._valueOf(other),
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

  class TailCall(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::TailCall: a plain Python object
    standing in front of one C++ QV4::Runtime::TailCall.

    C++ hands a QV4::Runtime::TailCall around as a copy, so every C++
    QV4::Runtime::TailCall behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::TailCall that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::TailCall::~TailCall()': the destructor: Python
      removes its C++ QV4::Runtime::TailCall by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::TailCall is created at the first use, not by
      'QV4::Runtime::TailCall(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::TailCall back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::TailCall.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.JSTypesStackFrame'], WAIT['QV4.ExecutionEngine'])
    @overload(WAIT['QV4.JSTypesStackFrame'], NoneType)
    @overload(NoneType, WAIT['QV4.ExecutionEngine'])
    @overload(NoneType, NoneType)
    def call(
        frame: Optional[QV4.JSTypesStackFrame],
        engine: Optional[QV4.ExecutionEngine],
    ) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::TailCall::call(JSTypesStackFrame *a0, ExecutionEngine
      *engine)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-tailcall.html#call

      Parameters
      ----------

      frame : Optional[QV4.JSTypesStackFrame]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  ReturnedValue QV4::Runtime::TailCall::call(JSTypesStackFrame *a0,
      #      ExecutionEngine *engine)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime8TailCall4callEPNS_17JSTypesStackFrameEPNS_'
          '15ExecutionEngineE',
          CuteMixin._addressOf(frame), CuteMixin._addressOf(engine),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::TailCall'

    #  Qt's '~QV4::Runtime::TailCall()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::TailCall behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime8TailCallD1Ev'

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

    def __copy__(self) -> TailCall:
      """
      Gives a new QV4::Runtime::TailCall made by Qt's copy constructor: a C++
      QV4::Runtime::TailCall of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.TailCall(self)

    def __deepcopy__(self, memo: dict) -> TailCall:
      """As '__copy__': C++ copies a QV4::Runtime::TailCall whole."""
      return Runtime.TailCall(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::TailCall::TailCall()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-tailcall.html#TailCall
      """
      #  QV4::Runtime::TailCall::TailCall()
      self._noteCreation(Runtime.TailCall, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8TailCallC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.TailCall) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::TailCall::TailCall(const
      QV4::Runtime::TailCall &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-tailcall.html#TailCall

      Parameters
      ----------

      other : Runtime.TailCall
        Passed on as a value: Qt reads the C++ QV4::Runtime::TailCall, which
        stays Python's own.
      """
      #  QV4::Runtime::TailCall::TailCall(const QV4::Runtime::TailCall
      #      &other)
      self._noteCreation(Runtime.TailCall, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8TailCallC1ERKS1_',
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

  class ThrowException(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ThrowException: a plain Python object
    standing in front of one C++ QV4::Runtime::ThrowException.

    C++ hands a QV4::Runtime::ThrowException around as a copy, so every C++
    QV4::Runtime::ThrowException behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ThrowException that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ThrowException::~ThrowException()': the destructor:
      Python removes its C++ QV4::Runtime::ThrowException by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ThrowException is created at the first use, not
      by 'QV4::Runtime::ThrowException(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ThrowException back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::ThrowException.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(
        engine: Optional[QV4.ExecutionEngine],
        value: QV4.Value,
    ) -> None:
      """
      Calls Qt's 'void QV4::Runtime::ThrowException::call(ExecutionEngine
      *a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwexception.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::ThrowException::call(ExecutionEngine *a0, const
      #      Value &a1)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime14ThrowException4callEPNS_15ExecutionEngine'
          'ERKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ThrowException'

    #  Qt's '~QV4::Runtime::ThrowException()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::ThrowException behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime14ThrowExceptionD1Ev'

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

    def __copy__(self) -> ThrowException:
      """
      Gives a new QV4::Runtime::ThrowException made by Qt's copy constructor:
      a C++ QV4::Runtime::ThrowException of its own, which Python owns,
      holding what this one holds.
      """
      return Runtime.ThrowException(self)

    def __deepcopy__(self, memo: dict) -> ThrowException:
      """As '__copy__': C++ copies a QV4::Runtime::ThrowException whole."""
      return Runtime.ThrowException(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ThrowException::ThrowException()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwexception.html#ThrowException
      """
      #  QV4::Runtime::ThrowException::ThrowException()
      self._noteCreation(Runtime.ThrowException, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14ThrowExceptionC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.ThrowException) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ThrowException::ThrowException(const
      QV4::Runtime::ThrowException &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwexception.html#ThrowException

      Parameters
      ----------

      other : Runtime.ThrowException
        Passed on as a value: Qt reads the C++ QV4::Runtime::ThrowException,
        which stays Python's own.
      """
      #  QV4::Runtime::ThrowException::ThrowException(const
      #      QV4::Runtime::ThrowException &other)
      self._noteCreation(Runtime.ThrowException, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime14ThrowExceptionC1ERKS1_',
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

  class ThrowOnNullOrUndefined(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ThrowOnNullOrUndefined: a plain
    Python object standing in front of one C++
    QV4::Runtime::ThrowOnNullOrUndefined.

    C++ hands a QV4::Runtime::ThrowOnNullOrUndefined around as a copy, so
    every C++ QV4::Runtime::ThrowOnNullOrUndefined behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ThrowOnNullOrUndefined that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ThrowOnNullOrUndefined::~ThrowOnNullOrUndefined()':
      the destructor: Python removes its C++
      QV4::Runtime::ThrowOnNullOrUndefined by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ThrowOnNullOrUndefined is created at the first
      use, not by 'QV4::Runtime::ThrowOnNullOrUndefined(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ThrowOnNullOrUndefined back gives a
      copy the ritual made for Python, in a new cute
      QV4::Runtime::ThrowOnNullOrUndefined.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(engine: Optional[QV4.ExecutionEngine], v: QV4.Value) -> None:
      """
      Calls Qt's 'void
      QV4::Runtime::ThrowOnNullOrUndefined::call(ExecutionEngine *a0, const
      Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwonnullorundefined.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      v : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  void QV4::Runtime::ThrowOnNullOrUndefined::call(ExecutionEngine *a0,
      #      const Value &a1)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime22ThrowOnNullOrUndefined4callEPNS_15Executi'
          'onEngineERKNS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(v),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ThrowOnNullOrUndefined'

    #  Qt's '~QV4::Runtime::ThrowOnNullOrUndefined()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QV4::Runtime::ThrowOnNullOrUndefined behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime22ThrowOnNullOrUndefinedD1Ev'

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

    def __copy__(self) -> ThrowOnNullOrUndefined:
      """
      Gives a new QV4::Runtime::ThrowOnNullOrUndefined made by Qt's copy
      constructor: a C++ QV4::Runtime::ThrowOnNullOrUndefined of its own,
      which Python owns, holding what this one holds.
      """
      return Runtime.ThrowOnNullOrUndefined(self)

    def __deepcopy__(self, memo: dict) -> ThrowOnNullOrUndefined:
      """As '__copy__': C++ copies a QV4::Runtime::ThrowOnNullOrUndefined whole."""
      return Runtime.ThrowOnNullOrUndefined(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ThrowOnNullOrUndefined::ThrowOnNullOrUndefined()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwonnullorundefined.html
      """
      #  QV4::Runtime::ThrowOnNullOrUndefined::ThrowOnNullOrUndefined()
      self._noteCreation(
          Runtime.ThrowOnNullOrUndefined, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime22ThrowOnNullOrUndefinedC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.ThrowOnNullOrUndefined) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ThrowOnNullOrUndefined::ThrowOnNullOrUndefined(const
      QV4::Runtime::ThrowOnNullOrUndefined &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwonnullorundefined.html

      Parameters
      ----------

      other : Runtime.ThrowOnNullOrUndefined
        Passed on as a value: Qt reads the C++
        QV4::Runtime::ThrowOnNullOrUndefined, which stays Python's own.
      """
      #  QV4::Runtime::ThrowOnNullOrUndefined::ThrowOnNullOrUndefined(const
      #      QV4::Runtime::ThrowOnNullOrUndefined &other)
      self._noteCreation(
          Runtime.ThrowOnNullOrUndefined, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV47Runtime22ThrowOnNullOrUndefinedC1ERKS1_',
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

  class ThrowReferenceError(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ThrowReferenceError: a plain Python
    object standing in front of one C++ QV4::Runtime::ThrowReferenceError.

    C++ hands a QV4::Runtime::ThrowReferenceError around as a copy, so every
    C++ QV4::Runtime::ThrowReferenceError behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ThrowReferenceError that has a
    ritual and that Python can call so far, 1 name in all: 'call'. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ThrowReferenceError::~ThrowReferenceError()': the
      destructor: Python removes its C++ QV4::Runtime::ThrowReferenceError by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ThrowReferenceError is created at the first use,
      not by 'QV4::Runtime::ThrowReferenceError(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ThrowReferenceError back gives a copy
      the ritual made for Python, in a new cute
      QV4::Runtime::ThrowReferenceError.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], nameIndex: int) -> None:
      """
      Calls Qt's 'void
      QV4::Runtime::ThrowReferenceError::call(ExecutionEngine *a0, int a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwreferenceerror.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      nameIndex : int
        Passed on as it is.
      """
      #  void QV4::Runtime::ThrowReferenceError::call(ExecutionEngine *a0,
      #      int a1)
      Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime19ThrowReferenceError4callEPNS_15ExecutionE'
          'ngineEi',
          CuteMixin._addressOf(engine), nameIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ThrowReferenceError'

    #  Qt's '~QV4::Runtime::ThrowReferenceError()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Runtime::ThrowReferenceError
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime19ThrowReferenceErrorD1Ev'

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

    def __copy__(self) -> ThrowReferenceError:
      """
      Gives a new QV4::Runtime::ThrowReferenceError made by Qt's copy
      constructor: a C++ QV4::Runtime::ThrowReferenceError of its own, which
      Python owns, holding what this one holds.
      """
      return Runtime.ThrowReferenceError(self)

    def __deepcopy__(self, memo: dict) -> ThrowReferenceError:
      """As '__copy__': C++ copies a QV4::Runtime::ThrowReferenceError whole."""
      return Runtime.ThrowReferenceError(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ThrowReferenceError::ThrowReferenceError()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwreferenceerror.html
      """
      #  QV4::Runtime::ThrowReferenceError::ThrowReferenceError()
      self._noteCreation(
          Runtime.ThrowReferenceError, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19ThrowReferenceErrorC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Runtime.ThrowReferenceError) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ThrowReferenceError::ThrowReferenceError(const
      QV4::Runtime::ThrowReferenceError &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-throwreferenceerror.html

      Parameters
      ----------

      other : Runtime.ThrowReferenceError
        Passed on as a value: Qt reads the C++
        QV4::Runtime::ThrowReferenceError, which stays Python's own.
      """
      #  QV4::Runtime::ThrowReferenceError::ThrowReferenceError(const
      #      QV4::Runtime::ThrowReferenceError &other)
      self._noteCreation(
          Runtime.ThrowReferenceError, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV47Runtime19ThrowReferenceErrorC1ERKS1_',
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

  class ToBoolean(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ToBoolean: a plain Python object
    standing in front of one C++ QV4::Runtime::ToBoolean.

    C++ hands a QV4::Runtime::ToBoolean around as a copy, so every C++
    QV4::Runtime::ToBoolean behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ToBoolean that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ToBoolean::~ToBoolean()': the destructor: Python
      removes its C++ QV4::Runtime::ToBoolean by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ToBoolean is created at the first use, not by
      'QV4::Runtime::ToBoolean(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ToBoolean back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::ToBoolean.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'])
    def call(obj: QV4.Value) -> int:
      """
      Calls Qt's 'Bool QV4::Runtime::ToBoolean::call(const Value &a0)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-toboolean.html#call

      Parameters
      ----------

      obj : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  Bool QV4::Runtime::ToBoolean::call(const Value &a0)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9ToBoolean4callERKNS_5ValueE',
          CuteMixin._valueOf(obj),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ToBoolean'

    #  Qt's '~QV4::Runtime::ToBoolean()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::ToBoolean behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime9ToBooleanD1Ev'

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

    def __copy__(self) -> ToBoolean:
      """
      Gives a new QV4::Runtime::ToBoolean made by Qt's copy constructor: a
      C++ QV4::Runtime::ToBoolean of its own, which Python owns, holding what
      this one holds.
      """
      return Runtime.ToBoolean(self)

    def __deepcopy__(self, memo: dict) -> ToBoolean:
      """As '__copy__': C++ copies a QV4::Runtime::ToBoolean whole."""
      return Runtime.ToBoolean(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::ToBoolean::ToBoolean()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-toboolean.html#ToBoolean
      """
      #  QV4::Runtime::ToBoolean::ToBoolean()
      self._noteCreation(Runtime.ToBoolean, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9ToBooleanC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.ToBoolean) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::ToBoolean::ToBoolean(const QV4::Runtime::ToBoolean
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-toboolean.html#ToBoolean

      Parameters
      ----------

      other : Runtime.ToBoolean
        Passed on as a value: Qt reads the C++ QV4::Runtime::ToBoolean, which
        stays Python's own.
      """
      #  QV4::Runtime::ToBoolean::ToBoolean(const QV4::Runtime::ToBoolean
      #      &other)
      self._noteCreation(Runtime.ToBoolean, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime9ToBooleanC1ERKS1_',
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

  class ToNumber(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ToNumber: a plain Python object
    standing in front of one C++ QV4::Runtime::ToNumber.

    C++ hands a QV4::Runtime::ToNumber around as a copy, so every C++
    QV4::Runtime::ToNumber behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ToNumber that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ToNumber::~ToNumber()': the destructor: Python
      removes its C++ QV4::Runtime::ToNumber by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ToNumber is created at the first use, not by
      'QV4::Runtime::ToNumber(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ToNumber back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::ToNumber.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(a0: Optional[QV4.ExecutionEngine], v: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::ToNumber::call(ExecutionEngine
      *a0, const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-tonumber.html#call

      Parameters
      ----------

      a0 : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      v : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::ToNumber::call(ExecutionEngine *a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime8ToNumber4callEPNS_15ExecutionEngineERKNS_5'
          'ValueE',
          CuteMixin._addressOf(a0), CuteMixin._valueOf(v),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ToNumber'

    #  Qt's '~QV4::Runtime::ToNumber()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::ToNumber behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime8ToNumberD1Ev'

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

    def __copy__(self) -> ToNumber:
      """
      Gives a new QV4::Runtime::ToNumber made by Qt's copy constructor: a C++
      QV4::Runtime::ToNumber of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.ToNumber(self)

    def __deepcopy__(self, memo: dict) -> ToNumber:
      """As '__copy__': C++ copies a QV4::Runtime::ToNumber whole."""
      return Runtime.ToNumber(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::ToNumber::ToNumber()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-tonumber.html#ToNumber
      """
      #  QV4::Runtime::ToNumber::ToNumber()
      self._noteCreation(Runtime.ToNumber, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8ToNumberC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.ToNumber) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::ToNumber::ToNumber(const
      QV4::Runtime::ToNumber &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-tonumber.html#ToNumber

      Parameters
      ----------

      other : Runtime.ToNumber
        Passed on as a value: Qt reads the C++ QV4::Runtime::ToNumber, which
        stays Python's own.
      """
      #  QV4::Runtime::ToNumber::ToNumber(const QV4::Runtime::ToNumber
      #      &other)
      self._noteCreation(Runtime.ToNumber, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8ToNumberC1ERKS1_',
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

  class ToObject(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::ToObject: a plain Python object
    standing in front of one C++ QV4::Runtime::ToObject.

    C++ hands a QV4::Runtime::ToObject around as a copy, so every C++
    QV4::Runtime::ToObject behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::ToObject that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::ToObject::~ToObject()': the destructor: Python
      removes its C++ QV4::Runtime::ToObject by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Runtime::ToObject is created at the first use, not by
      'QV4::Runtime::ToObject(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::ToObject back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::ToObject.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(engine: Optional[QV4.ExecutionEngine], obj: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::ToObject::call(ExecutionEngine
      *a0, const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-toobject.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      obj : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::ToObject::call(ExecutionEngine *a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime8ToObject4callEPNS_15ExecutionEngineERKNS_5'
          'ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(obj),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::ToObject'

    #  Qt's '~QV4::Runtime::ToObject()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::ToObject behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime8ToObjectD1Ev'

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

    def __copy__(self) -> ToObject:
      """
      Gives a new QV4::Runtime::ToObject made by Qt's copy constructor: a C++
      QV4::Runtime::ToObject of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.ToObject(self)

    def __deepcopy__(self, memo: dict) -> ToObject:
      """As '__copy__': C++ copies a QV4::Runtime::ToObject whole."""
      return Runtime.ToObject(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::ToObject::ToObject()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-toobject.html#ToObject
      """
      #  QV4::Runtime::ToObject::ToObject()
      self._noteCreation(Runtime.ToObject, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8ToObjectC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.ToObject) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::ToObject::ToObject(const
      QV4::Runtime::ToObject &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-toobject.html#ToObject

      Parameters
      ----------

      other : Runtime.ToObject
        Passed on as a value: Qt reads the C++ QV4::Runtime::ToObject, which
        stays Python's own.
      """
      #  QV4::Runtime::ToObject::ToObject(const QV4::Runtime::ToObject
      #      &other)
      self._noteCreation(Runtime.ToObject, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime8ToObjectC1ERKS1_',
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

  class TypeofName(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::TypeofName: a plain Python object
    standing in front of one C++ QV4::Runtime::TypeofName.

    C++ hands a QV4::Runtime::TypeofName around as a copy, so every C++
    QV4::Runtime::TypeofName behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::TypeofName that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::TypeofName::~TypeofName()': the destructor: Python
      removes its C++ QV4::Runtime::TypeofName by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::TypeofName is created at the first use, not by
      'QV4::Runtime::TypeofName(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::TypeofName back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::TypeofName.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], int)
    @overload(NoneType, int)
    def call(engine: Optional[QV4.ExecutionEngine], nameIndex: int) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::TypeofName::call(ExecutionEngine *a0, int a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-typeofname.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      nameIndex : int
        Passed on as it is.
      """
      #  ReturnedValue QV4::Runtime::TypeofName::call(ExecutionEngine *a0,
      #      int a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime10TypeofName4callEPNS_15ExecutionEngineEi',
          CuteMixin._addressOf(engine), nameIndex,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::TypeofName'

    #  Qt's '~QV4::Runtime::TypeofName()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::TypeofName behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime10TypeofNameD1Ev'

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

    def __copy__(self) -> TypeofName:
      """
      Gives a new QV4::Runtime::TypeofName made by Qt's copy constructor: a
      C++ QV4::Runtime::TypeofName of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.TypeofName(self)

    def __deepcopy__(self, memo: dict) -> TypeofName:
      """As '__copy__': C++ copies a QV4::Runtime::TypeofName whole."""
      return Runtime.TypeofName(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::TypeofName::TypeofName()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-typeofname.html#TypeofName
      """
      #  QV4::Runtime::TypeofName::TypeofName()
      self._noteCreation(Runtime.TypeofName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10TypeofNameC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.TypeofName) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::TypeofName::TypeofName(const QV4::Runtime::TypeofName
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-typeofname.html#TypeofName

      Parameters
      ----------

      other : Runtime.TypeofName
        Passed on as a value: Qt reads the C++ QV4::Runtime::TypeofName,
        which stays Python's own.
      """
      #  QV4::Runtime::TypeofName::TypeofName(const QV4::Runtime::TypeofName
      #      &other)
      self._noteCreation(Runtime.TypeofName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime10TypeofNameC1ERKS1_',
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

  class TypeofValue(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::TypeofValue: a plain Python object
    standing in front of one C++ QV4::Runtime::TypeofValue.

    C++ hands a QV4::Runtime::TypeofValue around as a copy, so every C++
    QV4::Runtime::TypeofValue behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::TypeofValue that has a ritual and
    that Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::TypeofValue::~TypeofValue()': the destructor:
      Python removes its C++ QV4::Runtime::TypeofValue by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::TypeofValue is created at the first use, not by
      'QV4::Runtime::TypeofValue(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::TypeofValue back gives a copy the
      ritual made for Python, in a new cute QV4::Runtime::TypeofValue.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.ExecutionEngine'], WAIT['QV4.Value'])
    @overload(NoneType, WAIT['QV4.Value'])
    def call(engine: Optional[QV4.ExecutionEngine], value: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue
      QV4::Runtime::TypeofValue::call(ExecutionEngine *a0, const Value &a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-typeofvalue.html#call

      Parameters
      ----------

      engine : Optional[QV4.ExecutionEngine]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::TypeofValue::call(ExecutionEngine *a0,
      #      const Value &a1)
      return Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV47Runtime11TypeofValue4callEPNS_15ExecutionEngineERK'
          'NS_5ValueE',
          CuteMixin._addressOf(engine), CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::TypeofValue'

    #  Qt's '~QV4::Runtime::TypeofValue()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Runtime::TypeofValue behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime11TypeofValueD1Ev'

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

    def __copy__(self) -> TypeofValue:
      """
      Gives a new QV4::Runtime::TypeofValue made by Qt's copy constructor: a
      C++ QV4::Runtime::TypeofValue of its own, which Python owns, holding
      what this one holds.
      """
      return Runtime.TypeofValue(self)

    def __deepcopy__(self, memo: dict) -> TypeofValue:
      """As '__copy__': C++ copies a QV4::Runtime::TypeofValue whole."""
      return Runtime.TypeofValue(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::TypeofValue::TypeofValue()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-typeofvalue.html#TypeofValue
      """
      #  QV4::Runtime::TypeofValue::TypeofValue()
      self._noteCreation(Runtime.TypeofValue, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11TypeofValueC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.TypeofValue) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Runtime::TypeofValue::TypeofValue(const QV4::Runtime::TypeofValue
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-runtime-typeofvalue.html#TypeofValue

      Parameters
      ----------

      other : Runtime.TypeofValue
        Passed on as a value: Qt reads the C++ QV4::Runtime::TypeofValue,
        which stays Python's own.
      """
      #  QV4::Runtime::TypeofValue::TypeofValue(const
      #      QV4::Runtime::TypeofValue &other)
      self._noteCreation(Runtime.TypeofValue, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime11TypeofValueC1ERKS1_',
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

  class UMinus(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::UMinus: a plain Python object
    standing in front of one C++ QV4::Runtime::UMinus.

    C++ hands a QV4::Runtime::UMinus around as a copy, so every C++
    QV4::Runtime::UMinus behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::UMinus that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::UMinus::~UMinus()': the destructor: Python removes
      its C++ QV4::Runtime::UMinus by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::UMinus is created at the first use, not by
      'QV4::Runtime::UMinus(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::UMinus back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::UMinus.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'])
    def call(value: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::UMinus::call(const Value &a0)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-uminus.html#call

      Parameters
      ----------

      value : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::UMinus::call(const Value &a0)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6UMinus4callERKNS_5ValueE',
          CuteMixin._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::UMinus'

    #  Qt's '~QV4::Runtime::UMinus()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::UMinus behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime6UMinusD1Ev'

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

    def __copy__(self) -> UMinus:
      """
      Gives a new QV4::Runtime::UMinus made by Qt's copy constructor: a C++
      QV4::Runtime::UMinus of its own, which Python owns, holding what this
      one holds.
      """
      return Runtime.UMinus(self)

    def __deepcopy__(self, memo: dict) -> UMinus:
      """As '__copy__': C++ copies a QV4::Runtime::UMinus whole."""
      return Runtime.UMinus(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::UMinus::UMinus()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-uminus.html#UMinus
      """
      #  QV4::Runtime::UMinus::UMinus()
      self._noteCreation(Runtime.UMinus, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6UMinusC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.UMinus) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::UMinus::UMinus(const
      QV4::Runtime::UMinus &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-uminus.html#UMinus

      Parameters
      ----------

      other : Runtime.UMinus
        Passed on as a value: Qt reads the C++ QV4::Runtime::UMinus, which
        stays Python's own.
      """
      #  QV4::Runtime::UMinus::UMinus(const QV4::Runtime::UMinus &other)
      self._noteCreation(Runtime.UMinus, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime6UMinusC1ERKS1_',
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

  class UShr(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Runtime::UShr: a plain Python object standing
    in front of one C++ QV4::Runtime::UShr.

    C++ hands a QV4::Runtime::UShr around as a copy, so every C++
    QV4::Runtime::UShr behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Runtime::UShr that has a ritual and that
    Python can call so far, 1 name in all: 'call'. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Runtime::UShr::~UShr()': the destructor: Python removes its
      C++ QV4::Runtime::UShr by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Runtime::UShr is created at the first use, not by
      'QV4::Runtime::UShr(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Runtime::UShr back gives a copy the ritual
      made for Python, in a new cute QV4::Runtime::UShr.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(WAIT['QV4.Value'], WAIT['QV4.Value'])
    def call(left: QV4.Value, right: QV4.Value) -> int:
      """
      Calls Qt's 'ReturnedValue QV4::Runtime::UShr::call(const Value &a0,
      const Value &a1)'.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-ushr.html#call

      Parameters
      ----------

      left : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.

      right : QV4.Value
        Passed on as a value: Qt reads the C++ QV4::Value, which stays
        Python's own.
      """
      #  ReturnedValue QV4::Runtime::UShr::call(const Value &a0, const Value
      #      &a1)
      return Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime4UShr4callERKNS_5ValueES4_',
          CuteMixin._valueOf(left), CuteMixin._valueOf(right),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Runtime::UShr'

    #  Qt's '~QV4::Runtime::UShr()'. Naming it makes this a value class:
    #  Python owns every C++ QV4::Runtime::UShr behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV47Runtime4UShrD1Ev'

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

    def __copy__(self) -> UShr:
      """
      Gives a new QV4::Runtime::UShr made by Qt's copy constructor: a C++
      QV4::Runtime::UShr of its own, which Python owns, holding what this one
      holds.
      """
      return Runtime.UShr(self)

    def __deepcopy__(self, memo: dict) -> UShr:
      """As '__copy__': C++ copies a QV4::Runtime::UShr whole."""
      return Runtime.UShr(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::UShr::UShr()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-ushr.html#UShr
      """
      #  QV4::Runtime::UShr::UShr()
      self._noteCreation(Runtime.UShr, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime4UShrC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Runtime.UShr) -> None:
      """
      Notes what was given, for Qt's 'QV4::Runtime::UShr::UShr(const
      QV4::Runtime::UShr &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qv4-runtime-ushr.html#UShr

      Parameters
      ----------

      other : Runtime.UShr
        Passed on as a value: Qt reads the C++ QV4::Runtime::UShr, which
        stays Python's own.
      """
      #  QV4::Runtime::UShr::UShr(const QV4::Runtime::UShr &other)
      self._noteCreation(Runtime.UShr, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV47Runtime4UShrC1ERKS1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Runtime'

  #  Qt's '~QV4::Runtime()'. Naming it makes this a value class: Python owns
  #  every C++ QV4::Runtime behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV47RuntimeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Runtime:
    """
    Gives a new QV4::Runtime made by Qt's copy constructor: a C++
    QV4::Runtime of its own, which Python owns, holding what this one holds.
    """
    return Runtime(self)

  def __deepcopy__(self, memo: dict) -> Runtime:
    """As '__copy__': C++ copies a QV4::Runtime whole."""
    return Runtime(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::Runtime::Runtime()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-runtime.html#Runtime
    """
    #  QV4::Runtime::Runtime()
    self._noteCreation(Runtime, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV47RuntimeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Runtime) -> None:
    """
    Notes what was given, for Qt's 'QV4::Runtime::Runtime(const QV4::Runtime
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-runtime.html#Runtime

    Parameters
    ----------

    other : Runtime
      Passed on as a value: Qt reads the C++ QV4::Runtime, which stays
      Python's own.
    """
    #  QV4::Runtime::Runtime(const QV4::Runtime &other)
    self._noteCreation(Runtime, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV47RuntimeC1ERKS0_', self._valueOf(other),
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

  @staticmethod
  def symbolTable(*__, **_) -> Never:
    """
    Qt's 'QHash<const void *, const char *> QV4::Runtime::symbolTable()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QV4.Runtime.symbolTable' has no cute function yet. Qt's "
        "'QHash<const void *, const char *> QV4::Runtime::symbolTable()': "
        "gives a type Python has no way to take yet.")
