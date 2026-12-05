"""
QV4::Function binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4function_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Function to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQmlPrivate, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray, QMetaType, QObject, QUrl
  from . import QQmlSourceLocation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Function(QV4.FunctionData):
  """
  The cute side of Qt's QV4::Function: a plain Python object standing in
  front of one C++ QV4::Function.

  It is built on the cute 'QV4::FunctionData', as Qt's QV4::Function is built
  on Qt's QV4::FunctionData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Function that has a ritual and that Python can
  call so far, 18 names in all: 'executableCompilationUnit', 'runtimeString',
  'call', 'create', 'destroy', 'mark', 'updateInternalClass', 'name',
  'prettyName', 'sourceFile', 'finalUrl', 'isStrict', 'isArrowFunction',
  'isGenerator', 'isClosureWrapper', 'sourceLocation', 'nestedFunction',
  'isJittable'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QV4::Function that Python can read are attributes, 7
  in all: 'compiledFunction', 'codeData', 'codeRef', 'interpreterCallCount',
  'nFormals', 'kind', 'detectedInjectedParameters'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Function::~Function()': the destructor: Python never removes a
    C++ QV4::Function.
  - Qt's 'writes the data member JSC::MacroAssemblerCodeRef *
    QV4::Function::codeRef': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QV4::Function is created at the first use, not by
    'QV4::Function(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Function.
  """

  #  The enums Qt writes inside QV4::Function, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Kind(CuteNum):
    """
    The enum 'QV4::Function::Kind' of Qt, with the 4 names Qt gives in it.
    """

    JsUntyped = Kee[int](0)
    JsTyped = Kee[int](1)
    AotCompiled = Kee[int](2)
    Eval = Kee[int](3)

  #  The classes Qt writes inside QV4::Function, each a class in here as in
  #  C++.

  class AOTCompiledFunction(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Function::AOTCompiledFunction: a plain Python
    object standing in front of one C++ QV4::Function::AOTCompiledFunction.

    C++ hands a QV4::Function::AOTCompiledFunction around as a copy, so every
    C++ QV4::Function::AOTCompiledFunction behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QV4::Function::AOTCompiledFunction yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Function::AOTCompiledFunction::~AOTCompiledFunction()': the
      destructor: Python removes its C++ QV4::Function::AOTCompiledFunction
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Function::AOTCompiledFunction is created at the first use,
      not by 'QV4::Function::AOTCompiledFunction(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Function::AOTCompiledFunction back gives a
      copy the ritual made for Python, in a new cute
      QV4::Function::AOTCompiledFunction.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Function::AOTCompiledFunction'

    #  Qt's '~QV4::Function::AOTCompiledFunction()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Function::AOTCompiledFunction
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Function19AOTCompiledFunctionD1Ev'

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

    def __copy__(self) -> AOTCompiledFunction:
      """
      Gives a new QV4::Function::AOTCompiledFunction made by Qt's copy
      constructor: a C++ QV4::Function::AOTCompiledFunction of its own, which
      Python owns, holding what this one holds.
      """
      return Function.AOTCompiledFunction(self)

    def __deepcopy__(self, memo: dict) -> AOTCompiledFunction:
      """As '__copy__': C++ copies a QV4::Function::AOTCompiledFunction whole."""
      return Function.AOTCompiledFunction(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Function::AOTCompiledFunction::AOTCompiledFunction()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-function-aotcompiledfunction.html
      """
      #  QV4::Function::AOTCompiledFunction::AOTCompiledFunction()
      self._noteCreation(
          Function.AOTCompiledFunction, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV48Function19AOTCompiledFunctionC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Function.AOTCompiledFunction) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Function::AOTCompiledFunction::AOTCompiledFunction(const
      QV4::Function::AOTCompiledFunction &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-function-aotcompiledfunction.html

      Parameters
      ----------

      other : Function.AOTCompiledFunction
        Passed on as a value: Qt reads the C++
        QV4::Function::AOTCompiledFunction, which stays Python's own.
      """
      #  QV4::Function::AOTCompiledFunction::AOTCompiledFunction(const
      #      QV4::Function::AOTCompiledFunction &other)
      self._noteCreation(
          Function.AOTCompiledFunction, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN3QV48Function19AOTCompiledFunctionC1ERKS1_',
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

  class JSTypedFunction(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Function::JSTypedFunction: a plain Python
    object standing in front of one C++ QV4::Function::JSTypedFunction.

    C++ hands a QV4::Function::JSTypedFunction around as a copy, so every C++
    QV4::Function::JSTypedFunction behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QV4::Function::JSTypedFunction yet. It can be made
    from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Function::JSTypedFunction::~JSTypedFunction()': the
      destructor: Python removes its C++ QV4::Function::JSTypedFunction by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Function::JSTypedFunction is created at the first use, not
      by 'QV4::Function::JSTypedFunction(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Function::JSTypedFunction back gives a copy
      the ritual made for Python, in a new cute
      QV4::Function::JSTypedFunction.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Function::JSTypedFunction'

    #  Qt's '~QV4::Function::JSTypedFunction()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Function::JSTypedFunction behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Function15JSTypedFunctionD1Ev'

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

    def __copy__(self) -> JSTypedFunction:
      """
      Gives a new QV4::Function::JSTypedFunction made by Qt's copy
      constructor: a C++ QV4::Function::JSTypedFunction of its own, which
      Python owns, holding what this one holds.
      """
      return Function.JSTypedFunction(self)

    def __deepcopy__(self, memo: dict) -> JSTypedFunction:
      """As '__copy__': C++ copies a QV4::Function::JSTypedFunction whole."""
      return Function.JSTypedFunction(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Function::JSTypedFunction::JSTypedFunction()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-function-jstypedfunction.html
      """
      #  QV4::Function::JSTypedFunction::JSTypedFunction()
      self._noteCreation(Function.JSTypedFunction, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Function15JSTypedFunctionC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Function.JSTypedFunction) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Function::JSTypedFunction::JSTypedFunction(const
      QV4::Function::JSTypedFunction &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-function-jstypedfunction.html

      Parameters
      ----------

      other : Function.JSTypedFunction
        Passed on as a value: Qt reads the C++
        QV4::Function::JSTypedFunction, which stays Python's own.
      """
      #  QV4::Function::JSTypedFunction::JSTypedFunction(const
      #      QV4::Function::JSTypedFunction &other)
      self._noteCreation(Function.JSTypedFunction, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Function15JSTypedFunctionC1ERKS1_',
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
  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'], NoneType,
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      NoneType, NoneType,
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], NoneType,
      WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], NoneType,
      WAIT['QV4.CompiledData.Function'], NoneType,
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], NoneType, NoneType,
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'], NoneType,
  )
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'], NoneType,
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'], NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(NoneType, NoneType, WAIT['QV4.CompiledData.Function'], NoneType)
  @overload(
      NoneType, NoneType, NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(NoneType, NoneType, NoneType, NoneType)
  def create(
      engine: Optional[QV4.ExecutionEngine],
      unit: Optional[QV4.ExecutableCompilationUnit],
      function: Optional[QV4.CompiledData.Function],
      aotFunction: Optional[QQmlPrivate.AOTCompiledFunction],
  ) -> Optional[Function]:
    """
    Calls Qt's 'Function *QV4::Function::create(ExecutionEngine *engine,
    ExecutableCompilationUnit *unit, const CompiledData::Function *function,
    const QQmlPrivate::AOTCompiledFunction *aotFunction)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#create

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    unit : Optional[QV4.ExecutableCompilationUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    function : Optional[QV4.CompiledData.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    aotFunction : Optional[QQmlPrivate.AOTCompiledFunction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[Function]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Function *QV4::Function::create(ExecutionEngine *engine,
    #      ExecutableCompilationUnit *unit, const CompiledData::Function
    #      *function, const QQmlPrivate::AOTCompiledFunction *aotFunction)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV48Function6createEPNS_15ExecutionEngineEPNS_25Executab'
        'leCompilationUnitEPKNS_12CompiledData8FunctionEPKN11QQmlPrivate19A'
        'OTCompiledFunctionE',
        CuteMixin._addressOf(engine), CuteMixin._addressOf(unit),
        CuteMixin._addressOf(function), CuteMixin._addressOf(aotFunction),
    )
    return Function._cuteAt(address)

  @staticmethod
  @overload(THIS, object)
  @overload(NoneType, object)
  def prettyName(function: Optional[Function], address: object) -> str:
    """
    Calls Qt's 'QString QV4::Function::prettyName(const Function *function,
    const void *address)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#prettyName

    Parameters
    ----------

    function : Optional[Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    address : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. An int is taken as an address
      and passed on as it is, and None as no address.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::Function::prettyName(const Function *function, const void
    #      *address)
    address = CuteMixin._memoryOf(address, None, False)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Function10prettyNameEPKS0_PKv',
        CuteMixin._addressOf(function), address[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Function'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Function, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  compiledFunction = Field()
  codeData = Field()
  codeRef = Field()
  interpreterCallCount = Field()
  nFormals = Field()
  kind = Field()
  detectedInjectedParameters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @compiledFunction.GET
  def _getCompiledFunction(self) -> Optional[QV4.CompiledData.Function]:
    """
    Reads Qt's data member 'const QV4::CompiledData::Function *
    QV4::Function::compiledFunction'.
    """
    #  reads the data member const CompiledData::Function *
    #      QV4::Function::compiledFunction
    address = self.uglySide.call(
        'ritual_get_3QV48Function16compiledFunction',
    )
    return QV4.CompiledData.Function._cuteAt(address)

  @codeData.GET
  def _getCodeData(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QV4::Function::codeData'.
    """
    #  reads the data member const char * QV4::Function::codeData
    chars = self.uglySide.call('ritual_get_3QV48Function8codeData')
    return None if not chars else ctypes.string_at(chars).decode()

  @codeRef.GET
  def _getCodeRef(self) -> Optional[int]:
    """
    Reads Qt's data member 'JSC::MacroAssemblerCodeRef *
    QV4::Function::codeRef'.
    """
    #  reads the data member JSC::MacroAssemblerCodeRef *
    #      QV4::Function::codeRef
    return self.uglySide.call('ritual_get_3QV48Function7codeRef')

  @interpreterCallCount.GET
  def _getInterpreterCallCount(self) -> int:
    """
    Reads Qt's data member 'int QV4::Function::interpreterCallCount'.
    """
    #  reads the data member int QV4::Function::interpreterCallCount
    return self.uglySide.call(
        'ritual_get_3QV48Function20interpreterCallCount',
    )

  @nFormals.GET
  def _getNFormals(self) -> int:
    """
    Reads Qt's data member 'quint16 QV4::Function::nFormals'.
    """
    #  reads the data member quint16 QV4::Function::nFormals
    return self.uglySide.call('ritual_get_3QV48Function8nFormals')

  @kind.GET
  def _getKind(self) -> Kind:
    """
    Reads Qt's data member 'QV4::Function::Kind QV4::Function::kind'.
    """
    #  reads the data member Kind QV4::Function::kind
    return Function.Kind(self.uglySide.call('ritual_get_3QV48Function4kind'))

  @detectedInjectedParameters.GET
  def _getDetectedInjectedParameters(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Function::detectedInjectedParameters'.
    """
    #  reads the data member bool QV4::Function::detectedInjectedParameters
    return self.uglySide.call(
        'ritual_get_3QV48Function26detectedInjectedParameters',
    )

  def executableCompilationUnit(
      self,
  ) -> Optional[QV4.ExecutableCompilationUnit]:
    """
    Calls Qt's 'QV4::ExecutableCompilationUnit
    *QV4::Function::executableCompilationUnit() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-function.html#executableCompilationUnit

    Returns
    -------

    Optional[QV4.ExecutableCompilationUnit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::ExecutableCompilationUnit
    #      *QV4::Function::executableCompilationUnit() const
    address = self.uglySide.call(
        'ritual_ZNK3QV48Function25executableCompilationUnitEv',
    )
    return QV4.ExecutableCompilationUnit._cuteAt(address)

  @overload(int)
  def runtimeString(self, i: int) -> Optional[QV4.Heap.String]:
    """
    Calls Qt's 'QV4::Heap::String *QV4::Function::runtimeString(uint i)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#runtimeString

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.Heap.String]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Heap::String *QV4::Function::runtimeString(uint i) const
    address = self.uglySide.call(
        'ritual_ZNK3QV48Function13runtimeStringEj', i,
    )
    return QV4.Heap.String._cuteAt(address)

  def name(self) -> Optional[QV4.Heap.String]:
    """
    Calls Qt's 'Heap::String *QV4::Function::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#name

    Returns
    -------

    Optional[QV4.Heap.String]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::String *QV4::Function::name() const
    address = self.uglySide.call('ritual_ZNK3QV48Function4nameEv')
    return QV4.Heap.String._cuteAt(address)

  def sourceFile(self) -> str:
    """
    Calls Qt's 'QString QV4::Function::sourceFile() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#sourceFile

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::Function::sourceFile() const
    return self.uglySide.call('ritual_ZNK3QV48Function10sourceFileEv')

  def finalUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QV4::Function::finalUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#finalUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QV4::Function::finalUrl() const
    address = self.uglySide.call('ritual_ZNK3QV48Function8finalUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def isStrict(self) -> bool:
    """
    Calls Qt's 'bool QV4::Function::isStrict() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#isStrict
    """
    #  bool QV4::Function::isStrict() const
    return self.uglySide.call('ritual_ZNK3QV48Function8isStrictEv')

  def isArrowFunction(self) -> bool:
    """
    Calls Qt's 'bool QV4::Function::isArrowFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#isArrowFunction
    """
    #  bool QV4::Function::isArrowFunction() const
    return self.uglySide.call('ritual_ZNK3QV48Function15isArrowFunctionEv')

  def isGenerator(self) -> bool:
    """
    Calls Qt's 'bool QV4::Function::isGenerator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#isGenerator
    """
    #  bool QV4::Function::isGenerator() const
    return self.uglySide.call('ritual_ZNK3QV48Function11isGeneratorEv')

  def isClosureWrapper(self) -> bool:
    """
    Calls Qt's 'bool QV4::Function::isClosureWrapper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#isClosureWrapper
    """
    #  bool QV4::Function::isClosureWrapper() const
    return self.uglySide.call('ritual_ZNK3QV48Function16isClosureWrapperEv')

  def sourceLocation(self) -> QQmlSourceLocation:
    """
    Calls Qt's 'QQmlSourceLocation QV4::Function::sourceLocation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#sourceLocation

    Returns
    -------

    QQmlSourceLocation
      A new cute QQmlSourceLocation around the copy Qt gave back. Python owns
      it.
    """
    #  QQmlSourceLocation QV4::Function::sourceLocation() const
    address = self.uglySide.call('ritual_ZNK3QV48Function14sourceLocationEv')
    from . import QQmlSourceLocation
    return QQmlSourceLocation._cuteOwning(address)

  def nestedFunction(self) -> Optional[Function]:
    """
    Calls Qt's 'Function *QV4::Function::nestedFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#nestedFunction

    Returns
    -------

    Optional[Function]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Function *QV4::Function::nestedFunction() const
    address = self.uglySide.call('ritual_ZNK3QV48Function14nestedFunctionEv')
    return Function._cuteAt(address)

  def isJittable(self) -> bool:
    """
    Calls Qt's 'bool QV4::Function::isJittable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#isJittable
    """
    #  bool QV4::Function::isJittable() const
    return self.uglySide.call('ritual_ZNK3QV48Function10isJittableEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @compiledFunction.SET
  def _setCompiledFunction(self, value: QV4.CompiledData.Function) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::Function *
    QV4::Function::compiledFunction'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.Function, NoneType)):
      raise TypeException(
          'compiledFunction', value, QV4.CompiledData.Function, NoneType)
    #  writes the data member const CompiledData::Function *
    #      QV4::Function::compiledFunction
    self.uglySide.call(
        'ritual_set_3QV48Function16compiledFunction', self._addressOf(value),
    )

  @codeData.SET
  def _setCodeData(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QV4::Function::codeData'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('codeData', value, str)
    #  writes the data member const char * QV4::Function::codeData
    self.uglySide.call(
        'ritual_set_3QV48Function8codeData', self._bytesOf(value),
    )

  @interpreterCallCount.SET
  def _setInterpreterCallCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Function::interpreterCallCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('interpreterCallCount', value, int)
    #  writes the data member int QV4::Function::interpreterCallCount
    self.uglySide.call(
        'ritual_set_3QV48Function20interpreterCallCount', value,
    )

  @nFormals.SET
  def _setNFormals(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QV4::Function::nFormals'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nFormals', value, int)
    #  writes the data member quint16 QV4::Function::nFormals
    self.uglySide.call('ritual_set_3QV48Function8nFormals', value)

  @kind.SET
  def _setKind(self, value: Kind) -> None:
    """
    Writes Qt's data member 'QV4::Function::Kind QV4::Function::kind'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Function.Kind):
      raise TypeException('kind', value, Function.Kind)
    #  writes the data member Kind QV4::Function::kind
    self.uglySide.call('ritual_set_3QV48Function4kind', value.value)

  @detectedInjectedParameters.SET
  def _setDetectedInjectedParameters(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Function::detectedInjectedParameters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('detectedInjectedParameters', value, bool)
    #  writes the data member bool QV4::Function::detectedInjectedParameters
    self.uglySide.call(
        'ritual_set_3QV48Function26detectedInjectedParameters', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'], NoneType,
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], WAIT['QV4.ExecutableCompilationUnit'],
      NoneType, NoneType,
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], NoneType,
      WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], NoneType,
      WAIT['QV4.CompiledData.Function'], NoneType,
  )
  @overload(
      WAIT['QV4.ExecutionEngine'], NoneType, NoneType,
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(WAIT['QV4.ExecutionEngine'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'],
      WAIT['QV4.CompiledData.Function'], NoneType,
  )
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'], NoneType,
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(
      NoneType, WAIT['QV4.ExecutableCompilationUnit'], NoneType, NoneType,
  )
  @overload(
      NoneType, NoneType, WAIT['QV4.CompiledData.Function'],
      WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(NoneType, NoneType, WAIT['QV4.CompiledData.Function'], NoneType)
  @overload(
      NoneType, NoneType, NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'],
  )
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      engine: Optional[QV4.ExecutionEngine],
      unit: Optional[QV4.ExecutableCompilationUnit],
      function: Optional[QV4.CompiledData.Function],
      aotFunction: Optional[QQmlPrivate.AOTCompiledFunction],
  ) -> None:
    """
    Notes what was given, for Qt's 'QV4::Function::Function(ExecutionEngine
    *engine, ExecutableCompilationUnit *unit, const CompiledData::Function
    *function, const QQmlPrivate::AOTCompiledFunction *aotFunction)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#Function

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    unit : Optional[QV4.ExecutableCompilationUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    function : Optional[QV4.CompiledData.Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    aotFunction : Optional[QQmlPrivate.AOTCompiledFunction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::Function::Function(ExecutionEngine *engine,
    #      ExecutableCompilationUnit *unit, const CompiledData::Function
    #      *function, const QQmlPrivate::AOTCompiledFunction *aotFunction)
    self._noteCreation(Function, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV48FunctionC1EPNS_15ExecutionEngineEPNS_25ExecutableCom'
        'pilationUnitEPKNS_12CompiledData8FunctionEPKN11QQmlPrivate19AOTCom'
        'piledFunctionE',
        self._addressOf(engine), self._addressOf(unit),
        self._addressOf(function), self._addressOf(aotFunction),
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

  @overload(
      WAIT['QV4.Value'], WAIT['QV4.Value'], int,
      WAIT['QV4.ExecutionContext'],
  )
  @overload(WAIT['QV4.Value'], WAIT['QV4.Value'], int, NoneType)
  @overload(WAIT['QV4.Value'], NoneType, int, WAIT['QV4.ExecutionContext'])
  @overload(WAIT['QV4.Value'], NoneType, int, NoneType)
  @overload(NoneType, WAIT['QV4.Value'], int, WAIT['QV4.ExecutionContext'])
  @overload(NoneType, WAIT['QV4.Value'], int, NoneType)
  @overload(NoneType, NoneType, int, WAIT['QV4.ExecutionContext'])
  @overload(NoneType, NoneType, int, NoneType)
  def call(
      self,
      thisObject: Optional[QV4.Value],
      argv: Optional[QV4.Value],
      argc: int,
      context: Optional[QV4.ExecutionContext],
  ) -> int:
    """
    Calls Qt's 'ReturnedValue QV4::Function::call(const Value *thisObject,
    const Value *argv, int argc, ExecutionContext *context)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#call

    Parameters
    ----------

    thisObject : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argv : Optional[QV4.Value]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.

    context : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  ReturnedValue QV4::Function::call(const Value *thisObject, const Value
    #      *argv, int argc, ExecutionContext *context)
    return self.uglySide.call(
        'ritual_ZN3QV48Function4callEPKNS_5ValueES3_iPNS_16ExecutionContext'
        'E',
        self._addressOf(thisObject), self._addressOf(argv), argc,
        self._addressOf(context),
    )

  @overload(QObject, object, QMetaType, int, WAIT['QV4.ExecutionContext'])
  @overload(QObject, object, QMetaType, int, NoneType)
  @overload(QObject, object, NoneType, int, WAIT['QV4.ExecutionContext'])
  @overload(QObject, object, NoneType, int, NoneType)
  @overload(NoneType, object, QMetaType, int, WAIT['QV4.ExecutionContext'])
  @overload(NoneType, object, QMetaType, int, NoneType)
  @overload(NoneType, object, NoneType, int, WAIT['QV4.ExecutionContext'])
  @overload(NoneType, object, NoneType, int, NoneType)
  def call(
      self,
      thisObject: Optional[QObject],
      a: object,
      types: Optional[QMetaType],
      argc: int,
      context: Optional[QV4.ExecutionContext],
  ) -> bool:
    """
    Calls Qt's 'bool QV4::Function::call(QObject *thisObject, void **a, const
    QMetaType *types, int argc, ExecutionContext *context)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#call

    Parameters
    ----------

    thisObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    types : Optional[QMetaType]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    argc : int
      Passed on as it is.

    context : Optional[QV4.ExecutionContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Function::call(QObject *thisObject, void **a, const
    #      QMetaType *types, int argc, ExecutionContext *context)
    a = self._memoryOf(a, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN3QV48Function4callEP7QObjectPPvPK9QMetaTypeiPNS_16Executi'
        'onContextE',
        self._addressOf(thisObject, 'QObject'), a[0], self._addressOf(types),
        argc, self._addressOf(context),
    )

  def destroy(self) -> None:
    """
    Calls Qt's 'void QV4::Function::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#destroy
    """
    #  void QV4::Function::destroy()
    self.uglySide.call('ritual_ZN3QV48Function7destroyEv')

  @overload(WAIT['QV4.MarkStack'])
  @overload(NoneType)
  def mark(self, ms: Optional[QV4.MarkStack]) -> None:
    """
    Calls Qt's 'void QV4::Function::mark(QV4::MarkStack *ms)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-function.html#mark

    Parameters
    ----------

    ms : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Function::mark(QV4::MarkStack *ms)
    self.uglySide.call(
        'ritual_ZN3QV48Function4markEPNS_9MarkStackE', self._addressOf(ms),
    )

  @overload(WAIT['QV4.ExecutionEngine'], QList[QByteArray])
  @overload(NoneType, QList[QByteArray])
  def updateInternalClass(
      self,
      engine: Optional[QV4.ExecutionEngine],
      parameters: QList[QByteArray],
  ) -> None:
    """
    Calls Qt's 'void QV4::Function::updateInternalClass(ExecutionEngine
    *engine, const QList<QByteArray> &parameters)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-function.html#updateInternalClass

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parameters : QList[QByteArray]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QV4::Function::updateInternalClass(ExecutionEngine *engine, const
    #      QList<QByteArray> &parameters)
    self.uglySide.call(
        'ritual_ZN3QV48Function19updateInternalClassEPNS_15ExecutionEngineE'
        'RK5QListI10QByteArrayE',
        self._addressOf(engine), self._valueOf(parameters),
    )


#  Qt's 'QList<QV4::Function *>': the list of QV4::Function, which
#  'QList[Function]' gives. It is made here, so that there is one as soon as
#  there can be a QV4::Function.
QList.createSpecialization(
    Function, 'address',
    make='ritual_list_make_QV4__Function_ptr',
    add='ritual_list_add_QV4__Function_ptr',
    size='ritual_list_size_QV4__Function_ptr',
    at='ritual_list_at_QV4__Function_ptr',
    drop='ritual_list_drop_QV4__Function_ptr',
)
