"""
QV4::Compiler::Codegen binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::Compiler::Codegen to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QSOperator, QV4, QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Codegen(QQmlJS.AST.Visitor):
  """
  The cute side of Qt's QV4::Compiler::Codegen: a plain Python object
  standing in front of one C++ QV4::Compiler::Codegen.

  It is built on the cute 'QQmlJS::AST::Visitor', as Qt's
  QV4::Compiler::Codegen is built on Qt's QQmlJS::AST::Visitor, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::Codegen that has a ritual and that
  Python can call so far, 71 names in all: 'isNameGlobal',
  'generateFromProgram', 'generateFromModule', 'enterContext',
  'leaveContext', 'enterBlock', 'leaveBlock', 'unop', 'addCJump',
  'registerString', 'registerConstant', 'registerGetterLookup',
  'registerSetterLookup', 'registerGlobalGetterLookup',
  'registerQmlContextPropertyGetterLookup', 'defineFunction', 'statement',
  'expression', 'accept', 'program', 'statementList', 'variableDeclaration',
  'variableDeclarationList', 'targetForPatternElement',
  'initializeAndDestructureBindingElement', 'destructurePropertyList',
  'destructureElementList', 'destructurePattern', 'referenceForPropertyName',
  'emitReturn', 'visit', 'endVisit',
  'throwSyntaxErrorOnEvalOrArgumentsInStrictMode', 'throwSyntaxError',
  'throwReferenceError', 'throwRecursionDepthError', 'errorType', 'hasError',
  'error', 'url', 'binopHelper', 'jumpBinop', 'pushArgs', 'handleCall',
  'pushTemplateArgs', 'handleTaggedTemplate', 'createTemplateObject',
  'setUseFastLookups', 'handleTryCatch', 'handleTryFinally',
  'referenceForName', 'generateNativeModuleUnitData', 'currentContext',
  'generator', 'loadClosure', 'module', 'setExprResult', 'exprResult',
  'clearExprResultName', 'exprAccept', 'currentExpr', 'pushExpr', 'popExpr',
  'popResult', 'scanVolatileMemoryLocations', 'handleConstruct',
  'throwError', 'traverseOptionalChain', 'optionalChainFinalizer',
  'loadSubscriptForCall', 'generateThrowException'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QV4::Compiler::Codegen that Python can read are attributes, 24 in all:
  '_volatileMemoryLocations', '_module', '_returnAddress', '_context',
  '_functionContext', '_labelledStatement', 'jsUnitGenerator',
  'bytecodeGenerator', '_returnLabel', '_strictMode', 'useFastLookups',
  'requiresReturnValue', 'insideSwitch', 'inFormalParameterList',
  'functionEndsWithReturn', '_tailCallsAreAllowed', 'storeSourceLocations',
  'm_seenOptionalChainNodes', 'm_optionalChainsStates', 'controlFlow',
  '_fileNameIsUrl', '_errorType', '_error', '_interface'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QV4::Compiler::Codegen::forEachGlobalName(qxp::function_ref<void
    (QLatin1StringView)> &&handler)': takes a type Python has no way to hand
    over yet.
  - Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QV4::Compiler::Codegen::generateCompilationUnit(bool generateUnitData)':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QV4::Compiler::Codegen::compileModule(bool debugMode, const QString &url,
    const QString &sourceCode, const QDateTime &sourceTimeStamp,
    QList<QQmlJS::DiagnosticMessage> *diagnostics)': gives a type Python has
    no way to take yet.
  - Qt's 'void QV4::Compiler::Codegen::setExprResult(Reference &&result)':
    takes a type Python has no way to hand over yet.
  - Qt's 'void QV4::Compiler::Codegen::pushExpr(Result &&expr)': takes a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member BytecodeGenerator *
    QV4::Compiler::Codegen::bytecodeGenerator': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member OptionalChainStates *
    QV4::Compiler::Codegen::m_optionalChainsStates': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 176 functions Qt declares: 2 forbidden; 2 the compiler refuses its
  ritual as it would be written here; 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QV4::Compiler::Codegen is created at the first use, not by
    'QV4::Compiler::Codegen(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Compiler::Codegen.
  - Each name of Qt's QV4::Compiler::Codegen that has no cute function yet,
    'compileModule', 'condition', 'forEachGlobalName',
    'generateCompilationUnit', 'leaveLoop', 'returnLabel', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QV4::Compiler::Codegen, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ErrorType(CuteNum):
    """
    The enum 'QV4::Compiler::Codegen::ErrorType' of Qt, with the 3 names Qt
    gives in it.
    """

    NoError = Kee[int](0)
    SyntaxError = Kee[int](1)
    ReferenceError = Kee[int](2)

  class Format(CuteNum):
    """
    The enum 'QV4::Compiler::Codegen::Format' of Qt, with the 3 names Qt
    gives in it.
    """

    ex = Kee[int](0)
    cx = Kee[int](1)
    nx = Kee[int](2)

  class UnaryOperation(CuteNum):
    """
    The enum 'QV4::Compiler::Codegen::UnaryOperation' of Qt, with the 8 names
    Qt gives in it.
    """

    UPlus = Kee[int](0)
    UMinus = Kee[int](1)
    PreIncrement = Kee[int](2)
    PreDecrement = Kee[int](3)
    PostIncrement = Kee[int](4)
    PostDecrement = Kee[int](5)
    Not = Kee[int](6)
    Compl = Kee[int](7)

  #  The classes Qt writes inside QV4::Compiler::Codegen, each a class in
  #  here as in C++.

  class Arguments(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::Arguments: a plain Python
    object standing in front of one C++ QV4::Compiler::Codegen::Arguments.

    C++ hands a QV4::Compiler::Codegen::Arguments around as a copy, so every
    C++ QV4::Compiler::Codegen::Arguments behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QV4::Compiler::Codegen::Arguments yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Codegen::Arguments that Python can read are attributes, 3
    in all: 'argc', 'argv', 'hasSpread'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Codegen::Arguments::~Arguments()': the destructor:
      Python removes its C++ QV4::Compiler::Codegen::Arguments by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::Arguments is created at the first use,
      not by 'QV4::Compiler::Codegen::Arguments(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::Arguments back gives a copy
      the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::Arguments.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::Arguments'

    #  Qt's '~QV4::Compiler::Codegen::Arguments()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Compiler::Codegen::Arguments
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Codegen9ArgumentsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::Arguments, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    argc = Field()
    argv = Field()
    hasSpread = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @argc.GET
    def _getArgc(self) -> int:
      """
      Reads Qt's data member 'int QV4::Compiler::Codegen::Arguments::argc'.
      """
      #  reads the data member int QV4::Compiler::Codegen::Arguments::argc
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Arguments4argc',
      )

    @argv.GET
    def _getArgv(self) -> int:
      """
      Reads Qt's data member 'int QV4::Compiler::Codegen::Arguments::argv'.
      """
      #  reads the data member int QV4::Compiler::Codegen::Arguments::argv
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Arguments4argv',
      )

    @hasSpread.GET
    def _getHasSpread(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Codegen::Arguments::hasSpread'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Codegen::Arguments::hasSpread
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Arguments9hasSpread',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @argc.SET
    def _setArgc(self, value: int) -> None:
      """
      Writes Qt's data member 'int QV4::Compiler::Codegen::Arguments::argc'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('argc', value, int)
      #  writes the data member int QV4::Compiler::Codegen::Arguments::argc
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Arguments4argc', value,
      )

    @argv.SET
    def _setArgv(self, value: int) -> None:
      """
      Writes Qt's data member 'int QV4::Compiler::Codegen::Arguments::argv'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('argv', value, int)
      #  writes the data member int QV4::Compiler::Codegen::Arguments::argv
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Arguments4argv', value,
      )

    @hasSpread.SET
    def _setHasSpread(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Codegen::Arguments::hasSpread'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasSpread', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Codegen::Arguments::hasSpread
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Arguments9hasSpread', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Arguments:
      """
      Gives a new QV4::Compiler::Codegen::Arguments made by Qt's copy
      constructor: a C++ QV4::Compiler::Codegen::Arguments of its own, which
      Python owns, holding what this one holds.
      """
      return Codegen.Arguments(self)

    def __deepcopy__(self, memo: dict) -> Arguments:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::Arguments whole."""
      return Codegen.Arguments(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::Arguments::Arguments()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-arguments.html#Arguments
      """
      #  QV4::Compiler::Codegen::Arguments::Arguments()
      self._noteCreation(Codegen.Arguments, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen9ArgumentsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Codegen.Arguments) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::Arguments::Arguments(const
      QV4::Compiler::Codegen::Arguments &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-arguments.html#Arguments

      Parameters
      ----------

      other : Codegen.Arguments
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::Arguments, which stays Python's own.
      """
      #  QV4::Compiler::Codegen::Arguments::Arguments(const
      #      QV4::Compiler::Codegen::Arguments &other)
      self._noteCreation(Codegen.Arguments, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen9ArgumentsC1ERKS2_',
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

  class ObjectPropertyValue(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::ObjectPropertyValue: a
    plain Python object standing in front of one C++
    QV4::Compiler::Codegen::ObjectPropertyValue.

    C++ hands a QV4::Compiler::Codegen::ObjectPropertyValue around as a copy,
    so every C++ QV4::Compiler::Codegen::ObjectPropertyValue behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Codegen::ObjectPropertyValue that
    has a ritual and that Python can call so far, 2 names in all:
    'hasGetter', 'hasSetter'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QV4::Compiler::Codegen::ObjectPropertyValue that Python can read are
    attributes, 3 in all: 'getter', 'setter', 'keyAsIndex'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::Compiler::Codegen::ObjectPropertyValue::~ObjectPropertyValue()':
      the destructor: Python removes its C++
      QV4::Compiler::Codegen::ObjectPropertyValue by it, and has no other use
      for it.
    - Qt's 'reads the data member Reference
      QV4::Compiler::Codegen::ObjectPropertyValue::rvalue': names
      'QV4::Compiler::Codegen::Reference', which stands beside this class
      inside 'QV4::Compiler::Codegen' and cannot be named from here.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::ObjectPropertyValue is created at the
      first use, not by 'QV4::Compiler::Codegen::ObjectPropertyValue(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::ObjectPropertyValue back
      gives a copy the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::ObjectPropertyValue.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::ObjectPropertyValue'

    #  Qt's '~QV4::Compiler::Codegen::ObjectPropertyValue()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Compiler::Codegen::ObjectPropertyValue behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV48Compiler7Codegen19ObjectPropertyValueD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::ObjectPropertyValue,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    getter = Field()
    setter = Field()
    keyAsIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @getter.GET
    def _getGetter(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Compiler::Codegen::ObjectPropertyValue::getter'.
      """
      #  reads the data member int
      #      QV4::Compiler::Codegen::ObjectPropertyValue::getter
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen19ObjectPropertyValue6getter',
      )

    @setter.GET
    def _getSetter(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Compiler::Codegen::ObjectPropertyValue::setter'.
      """
      #  reads the data member int
      #      QV4::Compiler::Codegen::ObjectPropertyValue::setter
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen19ObjectPropertyValue6setter',
      )

    @keyAsIndex.GET
    def _getKeyAsIndex(self) -> int:
      """
      Reads Qt's data member 'uint
      QV4::Compiler::Codegen::ObjectPropertyValue::keyAsIndex'.
      """
      #  reads the data member uint
      #      QV4::Compiler::Codegen::ObjectPropertyValue::keyAsIndex
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen19ObjectPropertyValue10keyAsInde'
          'x',
      )

    def hasGetter(self) -> bool:
      """
      Calls Qt's 'bool
      QV4::Compiler::Codegen::ObjectPropertyValue::hasGetter() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-objectpropertyvalue.html
      """
      #  bool QV4::Compiler::Codegen::ObjectPropertyValue::hasGetter() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen19ObjectPropertyValue9hasGetterEv',
      )

    def hasSetter(self) -> bool:
      """
      Calls Qt's 'bool
      QV4::Compiler::Codegen::ObjectPropertyValue::hasSetter() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-objectpropertyvalue.html
      """
      #  bool QV4::Compiler::Codegen::ObjectPropertyValue::hasSetter() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen19ObjectPropertyValue9hasSetterEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @getter.SET
    def _setGetter(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Compiler::Codegen::ObjectPropertyValue::getter'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('getter', value, int)
      #  writes the data member int
      #      QV4::Compiler::Codegen::ObjectPropertyValue::getter
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen19ObjectPropertyValue6getter',
          value,
      )

    @setter.SET
    def _setSetter(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Compiler::Codegen::ObjectPropertyValue::setter'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('setter', value, int)
      #  writes the data member int
      #      QV4::Compiler::Codegen::ObjectPropertyValue::setter
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen19ObjectPropertyValue6setter',
          value,
      )

    @keyAsIndex.SET
    def _setKeyAsIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QV4::Compiler::Codegen::ObjectPropertyValue::keyAsIndex'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('keyAsIndex', value, int)
      #  writes the data member uint
      #      QV4::Compiler::Codegen::ObjectPropertyValue::keyAsIndex
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen19ObjectPropertyValue10keyAsInde'
          'x',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ObjectPropertyValue:
      """
      Gives a new QV4::Compiler::Codegen::ObjectPropertyValue made by Qt's
      copy constructor: a C++ QV4::Compiler::Codegen::ObjectPropertyValue of
      its own, which Python owns, holding what this one holds.
      """
      return Codegen.ObjectPropertyValue(self)

    def __deepcopy__(self, memo: dict) -> ObjectPropertyValue:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::ObjectPropertyValue whole."""
      return Codegen.ObjectPropertyValue(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::ObjectPropertyValue::ObjectPropertyValue()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-objectpropertyvalue.html
      """
      #  QV4::Compiler::Codegen::ObjectPropertyValue::ObjectPropertyValue()
      self._noteCreation(
          Codegen.ObjectPropertyValue, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Codegen19ObjectPropertyValueC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Codegen.ObjectPropertyValue) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::ObjectPropertyValue::ObjectPropertyValue(const
      QV4::Compiler::Codegen::ObjectPropertyValue &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-objectpropertyvalue.html

      Parameters
      ----------

      other : Codegen.ObjectPropertyValue
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::ObjectPropertyValue, which stays Python's
        own.
      """
      #  QV4::Compiler::Codegen::ObjectPropertyValue::
      #      ObjectPropertyValue(const
      #      QV4::Compiler::Codegen::ObjectPropertyValue &other)
      self._noteCreation(
          Codegen.ObjectPropertyValue, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Codegen19ObjectPropertyValueC1ERKS2_',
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

  class OptionalChainState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::OptionalChainState: a plain
    Python object standing in front of one C++
    QV4::Compiler::Codegen::OptionalChainState.

    C++ hands a QV4::Compiler::Codegen::OptionalChainState around as a copy,
    so every C++ QV4::Compiler::Codegen::OptionalChainState behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::Compiler::Codegen::OptionalChainState yet. None
    can be made from Python: one comes out of a function of another class
    that gives one back. The data members of Qt's
    QV4::Compiler::Codegen::OptionalChainState that Python can read are
    attributes, 2 in all: 'tailNodeOfChain', 'actuallyHasOptionals'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::Compiler::Codegen::OptionalChainState::~OptionalChainState()':
      the destructor: Python removes its C++
      QV4::Compiler::Codegen::OptionalChainState by it, and has no other use
      for it.

    What has no ritual
    ------------------

    2 of the 3 functions Qt declares: 2 the compiler refuses code it writes
    itself for the class, where the file stands, and names no line of the
    ritual.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::OptionalChainState is created at the
      first use, not by 'QV4::Compiler::Codegen::OptionalChainState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::OptionalChainState back
      gives a copy the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::OptionalChainState.
    - Each name of Qt's QV4::Compiler::Codegen::OptionalChainState that has
      no cute function yet, '__init__', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::OptionalChainState'

    #  Qt's '~QV4::Compiler::Codegen::OptionalChainState()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Compiler::Codegen::OptionalChainState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV48Compiler7Codegen18OptionalChainStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::OptionalChainState,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    tailNodeOfChain = Field()
    actuallyHasOptionals = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @tailNodeOfChain.GET
    def _getTailNodeOfChain(self) -> Optional[QQmlJS.AST.Node]:
      """
      Reads Qt's data member 'QQmlJS::AST::Node *
      QV4::Compiler::Codegen::OptionalChainState::tailNodeOfChain'.
      """
      #  reads the data member QQmlJS::AST::Node *
      #      QV4::Compiler::Codegen::OptionalChainState::tailNodeOfChain
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen18OptionalChainState15tailNodeOf'
          'Chain',
      )
      return QQmlJS.AST.Node._cuteAt(address)

    @actuallyHasOptionals.GET
    def _getActuallyHasOptionals(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Codegen::OptionalChainState::actuallyHasOptionals'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Codegen::OptionalChainState::actuallyHasOptionals
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen18OptionalChainState20actuallyHa'
          'sOptionals',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @tailNodeOfChain.SET
    def _setTailNodeOfChain(self, value: QQmlJS.AST.Node) -> None:
      """
      Writes Qt's data member 'QQmlJS::AST::Node *
      QV4::Compiler::Codegen::OptionalChainState::tailNodeOfChain'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlJS.AST.Node, NoneType)):
        raise TypeException(
            'tailNodeOfChain', value, QQmlJS.AST.Node, NoneType)
      #  writes the data member QQmlJS::AST::Node *
      #      QV4::Compiler::Codegen::OptionalChainState::tailNodeOfChain
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen18OptionalChainState15tailNodeOf'
          'Chain',
          self._addressOf(value),
      )

    @actuallyHasOptionals.SET
    def _setActuallyHasOptionals(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Codegen::OptionalChainState::actuallyHasOptionals'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('actuallyHasOptionals', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Codegen::OptionalChainState::actuallyHasOptionals
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen18OptionalChainState20actuallyHa'
          'sOptionals',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    def __init__(*__, **_) -> Never:
      """
      - Qt's
        'QV4::Compiler::Codegen::OptionalChainState::OptionalChainState(const
        QV4::Compiler::Codegen::OptionalChainState &other)': the compiler
        refuses code it writes itself for the class, where the file stands,
        and names no line of the ritual: call to deleted constructor of
        'QV4::Moth::BytecodeGenerator::Jump'.
      - Qt's
        'QV4::Compiler::Codegen::OptionalChainState::OptionalChainState()':
        the compiler refuses code it writes itself for the class, where the
        file stands, and names no line of the ritual: call to deleted
        constructor of 'QV4::Moth::BytecodeGenerator::Jump'.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.OptionalChainState.__init__' has no cute "
          "function yet. Qt's "
          "'QV4::Compiler::Codegen::OptionalChainState::OptionalChainState(c"
          "onst QV4::Compiler::Codegen::OptionalChainState &other)': the "
          "compiler refuses code it writes itself for the class, where the "
          "file stands, and names no line of the ritual: call to deleted "
          "constructor of 'QV4::Moth::BytecodeGenerator::Jump'. Qt's "
          "'QV4::Compiler::Codegen::OptionalChainState::OptionalChainState()"
          "': the compiler refuses code it writes itself for the class, "
          "where the file stands, and names no line of the ritual: call to "
          "deleted constructor of 'QV4::Moth::BytecodeGenerator::Jump'.")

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

  class RValue(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::RValue: a plain Python
    object standing in front of one C++ QV4::Compiler::Codegen::RValue.

    C++ hands a QV4::Compiler::Codegen::RValue around as a copy, so every C++
    QV4::Compiler::Codegen::RValue behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Codegen::RValue that has a ritual
    and that Python can call so far, 10 names in all: 'fromStackSlot',
    'fromAccumulator', 'fromConst', '__eq__', 'isValid', 'isAccumulator',
    'isStackSlot', 'isConst', 'stackSlot', 'constantValue'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Codegen::RValue that Python can read are attributes, 1 in
    all: 'codegen'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Codegen::RValue::~RValue()': the destructor:
      Python removes its C++ QV4::Compiler::Codegen::RValue by it, and has no
      other use for it.

    What has no ritual
    ------------------

    2 of the 15 functions Qt declares: 2 leans on 'QV4.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::RValue is created at the first use, not
      by 'QV4::Compiler::Codegen::RValue(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::RValue back gives a copy
      the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::RValue.
    - Each name of Qt's QV4::Compiler::Codegen::RValue that has no cute
      function yet, 'loadInAccumulator', 'storeOnStack', holds a function
      that raises 'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      Codegen = WAIT['QV4.Compiler.Codegen']

    #  The enums Qt writes inside QV4::Compiler::Codegen::RValue, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Type(CuteNum):
      """
      The enum 'QV4::Compiler::Codegen::RValue::Type' of Qt, with the 4 names
      Qt gives in it.
      """

      Invalid = Kee[int](0)
      Accumulator = Kee[int](1)
      StackSlot = Kee[int](2)
      Const = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(Codegen, WAIT['QV4.Moth.StackSlot'])
    @overload(NoneType, WAIT['QV4.Moth.StackSlot'])
    def fromStackSlot(
        codegen: Optional[Codegen],
        stackSlot: QV4.Moth.StackSlot,
    ) -> Codegen.RValue:
      """
      Calls Qt's 'RValue
      QV4::Compiler::Codegen::RValue::fromStackSlot(Codegen *codegen,
      Moth::StackSlot stackSlot)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#fromStackSlot

      Parameters
      ----------

      codegen : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      stackSlot : QV4.Moth.StackSlot
        Passed on as a value: Qt reads the C++ QV4::Moth::StackSlot, which
        stays Python's own.

      Returns
      -------

      Codegen.RValue
        A new cute QV4::Compiler::Codegen::RValue around the copy Qt gave
        back. Python owns it.
      """
      #  RValue QV4::Compiler::Codegen::RValue::fromStackSlot(Codegen
      #      *codegen, Moth::StackSlot stackSlot)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen6RValue13fromStackSlotEPS1_NS_4Mot'
          'h9StackSlotE',
          CuteMixin._addressOf(codegen), CuteMixin._valueOf(stackSlot),
      )
      return Codegen.RValue._cuteOwning(address)

    @staticmethod
    @overload(Codegen)
    @overload(NoneType)
    def fromAccumulator(codegen: Optional[Codegen]) -> Codegen.RValue:
      """
      Calls Qt's 'RValue
      QV4::Compiler::Codegen::RValue::fromAccumulator(Codegen *codegen)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#fromAccumulator

      Parameters
      ----------

      codegen : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      Codegen.RValue
        A new cute QV4::Compiler::Codegen::RValue around the copy Qt gave
        back. Python owns it.
      """
      #  RValue QV4::Compiler::Codegen::RValue::fromAccumulator(Codegen
      #      *codegen)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen6RValue15fromAccumulatorEPS1_',
          CuteMixin._addressOf(codegen),
      )
      return Codegen.RValue._cuteOwning(address)

    @staticmethod
    @overload(Codegen, int)
    @overload(NoneType, int)
    def fromConst(codegen: Optional[Codegen], value: int) -> Codegen.RValue:
      """
      Calls Qt's 'RValue QV4::Compiler::Codegen::RValue::fromConst(Codegen
      *codegen, QV4::ReturnedValue value)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#fromConst

      Parameters
      ----------

      codegen : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      value : int
        Passed on as it is.

      Returns
      -------

      Codegen.RValue
        A new cute QV4::Compiler::Codegen::RValue around the copy Qt gave
        back. Python owns it.
      """
      #  RValue QV4::Compiler::Codegen::RValue::fromConst(Codegen *codegen,
      #      QV4::ReturnedValue value)
      address = Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen6RValue9fromConstEPS1_y',
          CuteMixin._addressOf(codegen), value,
      )
      return Codegen.RValue._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::RValue'

    #  Qt's '~QV4::Compiler::Codegen::RValue()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Compiler::Codegen::RValue behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Codegen6RValueD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::RValue, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    codegen = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @codegen.GET
    def _getCodegen(self) -> Optional[Codegen]:
      """
      Reads Qt's data member 'QV4::Compiler::Codegen *
      QV4::Compiler::Codegen::RValue::codegen'.
      """
      #  reads the data member Codegen *
      #      QV4::Compiler::Codegen::RValue::codegen
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen6RValue7codegen',
      )
      return Codegen._cuteAt(address)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::RValue::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#isValid
      """
      #  bool QV4::Compiler::Codegen::RValue::isValid() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6RValue7isValidEv',
      )

    def isAccumulator(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::RValue::isAccumulator()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#isAccumulator
      """
      #  bool QV4::Compiler::Codegen::RValue::isAccumulator() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6RValue13isAccumulatorEv',
      )

    def isStackSlot(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::RValue::isStackSlot() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#isStackSlot
      """
      #  bool QV4::Compiler::Codegen::RValue::isStackSlot() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6RValue11isStackSlotEv',
      )

    def isConst(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::RValue::isConst() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#isConst
      """
      #  bool QV4::Compiler::Codegen::RValue::isConst() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6RValue7isConstEv',
      )

    def stackSlot(self) -> QV4.Moth.StackSlot:
      """
      Calls Qt's 'Moth::StackSlot QV4::Compiler::Codegen::RValue::stackSlot()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#stackSlot

      Returns
      -------

      QV4.Moth.StackSlot
        A new cute QV4::Moth::StackSlot around the copy Qt gave back. Python
        owns it.
      """
      #  Moth::StackSlot QV4::Compiler::Codegen::RValue::stackSlot() const
      address = self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6RValue9stackSlotEv',
      )
      return QV4.Moth.StackSlot._cuteOwning(address)

    def constantValue(self) -> int:
      """
      Calls Qt's 'QV4::ReturnedValue
      QV4::Compiler::Codegen::RValue::constantValue() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#constantValue
      """
      #  QV4::ReturnedValue QV4::Compiler::Codegen::RValue::constantValue()
      #      const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6RValue13constantValueEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @codegen.SET
    def _setCodegen(self, value: Codegen) -> None:
      """
      Writes Qt's data member 'QV4::Compiler::Codegen *
      QV4::Compiler::Codegen::RValue::codegen'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (Codegen, NoneType)):
        raise TypeException('codegen', value, Codegen, NoneType)
      #  writes the data member Codegen *
      #      QV4::Compiler::Codegen::RValue::codegen
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen6RValue7codegen',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RValue:
      """
      Gives a new QV4::Compiler::Codegen::RValue made by Qt's copy
      constructor: a C++ QV4::Compiler::Codegen::RValue of its own, which
      Python owns, holding what this one holds.
      """
      return Codegen.RValue(self)

    def __deepcopy__(self, memo: dict) -> RValue:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::RValue whole."""
      return Codegen.RValue(self)

    @overload(THIS)
    def __eq__(self, other: Codegen.RValue) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::RValue::operator==(const
      RValue &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#operator==

      Parameters
      ----------

      other : Codegen.RValue
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::RValue, which stays Python's own.
      """
      #  bool QV4::Compiler::Codegen::RValue::operator==(const RValue &other)
      #      const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6RValueeqERKS2_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::RValue::RValue()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#RValue
      """
      #  QV4::Compiler::Codegen::RValue::RValue()
      self._noteCreation(Codegen.RValue, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen6RValueC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Codegen.RValue) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::RValue::RValue(const
      QV4::Compiler::Codegen::RValue &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-rvalue.html#RValue

      Parameters
      ----------

      other : Codegen.RValue
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::RValue, which stays Python's own.
      """
      #  QV4::Compiler::Codegen::RValue::RValue(const
      #      QV4::Compiler::Codegen::RValue &other)
      self._noteCreation(Codegen.RValue, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen6RValueC1ERKS2_',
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

    @staticmethod
    def loadInAccumulator(*__, **_) -> Never:
      """
      Qt's 'void QV4::Compiler::Codegen::RValue::loadInAccumulator() const':
      leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.RValue.loadInAccumulator' has no cute "
          "function yet. Qt's 'void "
          "QV4::Compiler::Codegen::RValue::loadInAccumulator() const': "
          "leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which "
          "Qt's source does not mark for use from outside Qt and has no "
          "code for that could be taken.")

    @staticmethod
    def storeOnStack(*__, **_) -> Never:
      """
      Qt's 'RValue QV4::Compiler::Codegen::RValue::storeOnStack() const':
      leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.RValue.storeOnStack' has no cute function "
          "yet. Qt's 'RValue QV4::Compiler::Codegen::RValue::storeOnStack() "
          "const': leans on 'QV4::Moth::BytecodeGenerator::newRegister()', "
          "which Qt's source does not mark for use from outside Qt and has "
          "no code for that could be taken.")

  class Reference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::Reference: a plain Python
    object standing in front of one C++ QV4::Compiler::Codegen::Reference.

    C++ hands a QV4::Compiler::Codegen::Reference around as a copy, so every
    C++ QV4::Compiler::Codegen::Reference behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Codegen::Reference that has a
    ritual and that Python can call so far, 21 names in all: 'isLValue',
    '__eq__', '__ne__', 'isValid', 'loadTriggersSideEffect', 'isConstant',
    'isAccumulator', 'isSuper', 'isSuperProperty', 'isStackSlot',
    'isRegister', 'fromAccumulator', 'fromSuper', 'fromScopedLocal',
    'fromImport', 'fromName', 'fromSuperProperty', 'fromConst',
    'storeWipesAccumulator', 'nameAsIndex', 'stackSlot'. It can be made from
    Python, in 3 ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Codegen::Reference that Python can read are attributes, 19
    in all: 'name', 'codegen', 'isArgOrEval', 'isReadonly',
    'isReferenceToConst', 'requiresTDZCheck', 'subscriptRequiresTDZCheck',
    'stackSlotIsLocalOrArgument', 'isVolatile', 'global_', 'qmlGlobal',
    'throwsReferenceError', 'subscriptLoadedForCall', 'isOptional',
    'hasSavedCallBaseSlot', 'sourceLocation', 'optionalChainJumpsToPatch',
    'savedCallBaseSlot', 'savedCallPropertyNameIndex'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Codegen::Reference::Reference(Reference &&a0)':
      takes a type Python has no way to hand over yet.
    - Qt's 'Reference &QV4::Compiler::Codegen::Reference::operator=(const
      Reference &a0)': assignment: Python binds a name and has no operator
      for it.
    - Qt's 'Reference &QV4::Compiler::Codegen::Reference::operator=(Reference
      &&a0)': assignment: Python binds a name and has no operator for it.
    - Qt's 'QV4::Compiler::Codegen::Reference::~Reference()': the destructor:
      Python removes its C++ QV4::Compiler::Codegen::Reference by it, and has
      no other use for it.
    - Qt's 'writes the data member std::vector<Moth::BytecodeGenerator::Jump>
      * QV4::Compiler::Codegen::Reference::optionalChainJumpsToPatch': a data
      member of a type Python has no way to hand over yet.

    What has no ritual
    ------------------

    19 of the 47 functions Qt declares: 19 leans on 'QV4.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::Reference is created at the first use,
      not by 'QV4::Compiler::Codegen::Reference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::Reference back gives a copy
      the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::Reference.
    - Each name of Qt's QV4::Compiler::Codegen::Reference that has no cute
      function yet, 'asLValue', 'asRValue', 'baseObject', 'doStoreOnStack',
      'fromMember', 'fromStackSlot', 'fromSubscript', 'fromThis',
      'loadInAccumulator', 'storeAccumulator', 'storeConstOnStack',
      'storeConsumeAccumulator', 'storeOnStack', 'storeRetainAccumulator',
      'tdzCheck', 'tdzCheckStackSlot', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      Codegen = WAIT['QV4.Compiler.Codegen']

    #  The enums Qt writes inside QV4::Compiler::Codegen::Reference, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Type(CuteNum):
      """
      The enum 'QV4::Compiler::Codegen::Reference::Type' of Qt, with the 12
      names Qt gives in it.
      """

      Invalid = Kee[int](0)
      Accumulator = Kee[int](1)
      Super = Kee[int](2)
      SuperProperty = Kee[int](3)
      StackSlot = Kee[int](4)
      ScopedLocal = Kee[int](5)
      Name = Kee[int](6)
      Member = Kee[int](7)
      Subscript = Kee[int](8)
      Import = Kee[int](9)
      LastLValue = Kee[int](9)
      Const = Kee[int](10)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(Codegen)
    @overload(NoneType)
    def fromAccumulator(cg: Optional[Codegen]) -> Codegen.Reference:
      """
      Calls Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromAccumulator(Codegen *cg)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      Codegen.Reference
        A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
        back. Python owns it.
      """
      #  Reference QV4::Compiler::Codegen::Reference::fromAccumulator(Codegen
      #      *cg)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen9Reference15fromAccumulatorEPS1_',
          CuteMixin._addressOf(cg),
      )
      return Codegen.Reference._cuteOwning(address)

    @staticmethod
    @overload(Codegen)
    @overload(NoneType)
    def fromSuper(cg: Optional[Codegen]) -> Codegen.Reference:
      """
      Calls Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromSuper(Codegen *cg)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#fromSuper

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      Returns
      -------

      Codegen.Reference
        A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
        back. Python owns it.
      """
      #  Reference QV4::Compiler::Codegen::Reference::fromSuper(Codegen *cg)
      address = Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen9Reference9fromSuperEPS1_',
          CuteMixin._addressOf(cg),
      )
      return Codegen.Reference._cuteOwning(address)

    @staticmethod
    @overload(Codegen, int, int)
    @overload(NoneType, int, int)
    def fromScopedLocal(
        cg: Optional[Codegen],
        index: int,
        scope: int,
    ) -> Codegen.Reference:
      """
      Calls Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromScopedLocal(Codegen *cg, int
      index, int scope)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.

      scope : int
        Passed on as it is.

      Returns
      -------

      Codegen.Reference
        A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
        back. Python owns it.
      """
      #  Reference QV4::Compiler::Codegen::Reference::fromScopedLocal(Codegen
      #      *cg, int index, int scope)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen9Reference15fromScopedLocalEPS1_ii',
          CuteMixin._addressOf(cg), index, scope,
      )
      return Codegen.Reference._cuteOwning(address)

    @staticmethod
    @overload(Codegen, int)
    @overload(NoneType, int)
    def fromImport(cg: Optional[Codegen], index: int) -> Codegen.Reference:
      """
      Calls Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromImport(Codegen *cg, int index)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#fromImport

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      index : int
        Passed on as it is.

      Returns
      -------

      Codegen.Reference
        A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
        back. Python owns it.
      """
      #  Reference QV4::Compiler::Codegen::Reference::fromImport(Codegen *cg,
      #      int index)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen9Reference10fromImportEPS1_i',
          CuteMixin._addressOf(cg), index,
      )
      return Codegen.Reference._cuteOwning(address)

    @staticmethod
    @overload(Codegen, str)
    @overload(NoneType, str)
    def fromName(cg: Optional[Codegen], name: str) -> Codegen.Reference:
      """
      Calls Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromName(Codegen *cg, const QString
      &name)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#fromName

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      name : str
        Passed on as it is: a QString is made of it for the call.

      Returns
      -------

      Codegen.Reference
        A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
        back. Python owns it.
      """
      #  Reference QV4::Compiler::Codegen::Reference::fromName(Codegen *cg,
      #      const QString &name)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen9Reference8fromNameEPS1_RK7QString',
          CuteMixin._addressOf(cg), name,
      )
      return Codegen.Reference._cuteOwning(address)

    @staticmethod
    @overload(THIS)
    def fromSuperProperty(property: Codegen.Reference) -> Codegen.Reference:
      """
      Calls Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromSuperProperty(const Reference
      &property)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html

      Parameters
      ----------

      property : Codegen.Reference
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::Reference, which stays Python's own.

      Returns
      -------

      Codegen.Reference
        A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
        back. Python owns it.
      """
      #  Reference QV4::Compiler::Codegen::Reference::fromSuperProperty(const
      #      Reference &property)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen9Reference17fromSuperPropertyERKS2'
          '_',
          CuteMixin._valueOf(property),
      )
      return Codegen.Reference._cuteOwning(address)

    @staticmethod
    @overload(Codegen, int)
    @overload(NoneType, int)
    def fromConst(cg: Optional[Codegen], constant: int) -> Codegen.Reference:
      """
      Calls Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromConst(Codegen *cg,
      QV4::ReturnedValue constant)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#fromConst

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      constant : int
        Passed on as it is.

      Returns
      -------

      Codegen.Reference
        A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
        back. Python owns it.
      """
      #  Reference QV4::Compiler::Codegen::Reference::fromConst(Codegen *cg,
      #      QV4::ReturnedValue constant)
      address = Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen9Reference9fromConstEPS1_y',
          CuteMixin._addressOf(cg), constant,
      )
      return Codegen.Reference._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::Reference'

    #  What C++ makes a QV4::Compiler::Codegen::Reference of, unasked, where
    #  a QV4::Compiler::Codegen::Reference is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QV4::Compiler::Codegen::Reference is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('QV4.Compiler.Codegen', 'str',)

    #  Qt's '~QV4::Compiler::Codegen::Reference()'. Naming it makes this a
    #  value class: Python owns every C++ QV4::Compiler::Codegen::Reference
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Codegen9ReferenceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::Reference, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    codegen = Field()
    isArgOrEval = Field()
    isReadonly = Field()
    isReferenceToConst = Field()
    requiresTDZCheck = Field()
    subscriptRequiresTDZCheck = Field()
    stackSlotIsLocalOrArgument = Field()
    isVolatile = Field()
    global_ = Field()
    qmlGlobal = Field()
    throwsReferenceError = Field()
    subscriptLoadedForCall = Field()
    isOptional = Field()
    hasSavedCallBaseSlot = Field()
    sourceLocation = Field()
    optionalChainJumpsToPatch = Field()
    savedCallBaseSlot = Field()
    savedCallPropertyNameIndex = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QV4::Compiler::Codegen::Reference::name'.
      """
      #  reads the data member QString
      #      QV4::Compiler::Codegen::Reference::name
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference4name',
      )

    @codegen.GET
    def _getCodegen(self) -> Optional[Codegen]:
      """
      Reads Qt's data member 'QV4::Compiler::Codegen *
      QV4::Compiler::Codegen::Reference::codegen'.
      """
      #  reads the data member Codegen *
      #      QV4::Compiler::Codegen::Reference::codegen
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference7codegen',
      )
      return Codegen._cuteAt(address)

    @isArgOrEval.GET
    def _getIsArgOrEval(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isArgOrEval'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::isArgOrEval
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference11isArgOrEval',
      )

    @isReadonly.GET
    def _getIsReadonly(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isReadonly'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::isReadonly
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference10isReadonly',
      )

    @isReferenceToConst.GET
    def _getIsReferenceToConst(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isReferenceToConst'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::isReferenceToConst
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference18isReferenceToConst',
      )

    @requiresTDZCheck.GET
    def _getRequiresTDZCheck(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::requiresTDZCheck'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::requiresTDZCheck
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference16requiresTDZCheck',
      )

    @subscriptRequiresTDZCheck.GET
    def _getSubscriptRequiresTDZCheck(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::subscriptRequiresTDZCheck'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::subscriptRequiresTDZCheck
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference25subscriptRequiresTDZ'
          'Check',
      )

    @stackSlotIsLocalOrArgument.GET
    def _getStackSlotIsLocalOrArgument(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::stackSlotIsLocalOrArgument'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::stackSlotIsLocalOrArgument
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference26stackSlotIsLocalOrAr'
          'gument',
      )

    @isVolatile.GET
    def _getIsVolatile(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isVolatile'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::isVolatile
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference10isVolatile',
      )

    @global_.GET
    def _getGlobal_(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::global'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::global
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference6global',
      )

    @qmlGlobal.GET
    def _getQmlGlobal(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::qmlGlobal'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::qmlGlobal
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference9qmlGlobal',
      )

    @throwsReferenceError.GET
    def _getThrowsReferenceError(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::throwsReferenceError'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::throwsReferenceError
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference20throwsReferenceError',
      )

    @subscriptLoadedForCall.GET
    def _getSubscriptLoadedForCall(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::subscriptLoadedForCall'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::subscriptLoadedForCall
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference22subscriptLoadedForCa'
          'll',
      )

    @isOptional.GET
    def _getIsOptional(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isOptional'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::isOptional
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference10isOptional',
      )

    @hasSavedCallBaseSlot.GET
    def _getHasSavedCallBaseSlot(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::hasSavedCallBaseSlot'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Codegen::Reference::hasSavedCallBaseSlot
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference20hasSavedCallBaseSlot',
      )

    @sourceLocation.GET
    def _getSourceLocation(self) -> QQmlJS.SourceLocation:
      """
      Reads Qt's data member 'QQmlJS::SourceLocation
      QV4::Compiler::Codegen::Reference::sourceLocation' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QV4::Compiler::Codegen::Reference. It keeps this object
      alive while it is held.
      """
      #  reads the data member QQmlJS::SourceLocation
      #      QV4::Compiler::Codegen::Reference::sourceLocation
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference14sourceLocation',
      )
      return QQmlJS.SourceLocation._cuteInside(address, self)

    @optionalChainJumpsToPatch.GET
    def _getOptionalChainJumpsToPatch(self) -> Optional[int]:
      """
      Reads Qt's data member 'std::vector<QV4::Moth::BytecodeGenerator::Jump>
      * QV4::Compiler::Codegen::Reference::optionalChainJumpsToPatch'.
      """
      #  reads the data member std::vector<Moth::BytecodeGenerator::Jump> *
      #      QV4::Compiler::Codegen::Reference::optionalChainJumpsToPatch
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference25optionalChainJumpsTo'
          'Patch',
      )

    @savedCallBaseSlot.GET
    def _getSavedCallBaseSlot(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Compiler::Codegen::Reference::savedCallBaseSlot'.
      """
      #  reads the data member int
      #      QV4::Compiler::Codegen::Reference::savedCallBaseSlot
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference17savedCallBaseSlot',
      )

    @savedCallPropertyNameIndex.GET
    def _getSavedCallPropertyNameIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Compiler::Codegen::Reference::savedCallPropertyNameIndex'.
      """
      #  reads the data member int
      #      QV4::Compiler::Codegen::Reference::savedCallPropertyNameIndex
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen9Reference26savedCallPropertyNam'
          'eIndex',
      )

    def isLValue(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isLValue() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#isLValue
      """
      #  bool QV4::Compiler::Codegen::Reference::isLValue() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference8isLValueEv',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#isValid
      """
      #  bool QV4::Compiler::Codegen::Reference::isValid() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference7isValidEv',
      )

    def loadTriggersSideEffect(self) -> bool:
      """
      Calls Qt's 'bool
      QV4::Compiler::Codegen::Reference::loadTriggersSideEffect() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html
      """
      #  bool QV4::Compiler::Codegen::Reference::loadTriggersSideEffect()
      #      const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference22loadTriggersSideEffec'
          'tEv',
      )

    def isConstant(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isConstant()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#isConstant
      """
      #  bool QV4::Compiler::Codegen::Reference::isConstant() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference10isConstantEv',
      )

    def isAccumulator(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isAccumulator()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html
      """
      #  bool QV4::Compiler::Codegen::Reference::isAccumulator() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference13isAccumulatorEv',
      )

    def isSuper(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isSuper() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#isSuper
      """
      #  bool QV4::Compiler::Codegen::Reference::isSuper() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference7isSuperEv',
      )

    def isSuperProperty(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isSuperProperty()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html
      """
      #  bool QV4::Compiler::Codegen::Reference::isSuperProperty() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference15isSuperPropertyEv',
      )

    def isStackSlot(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isStackSlot()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#isStackSlot
      """
      #  bool QV4::Compiler::Codegen::Reference::isStackSlot() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference11isStackSlotEv',
      )

    def isRegister(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::isRegister()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#isRegister
      """
      #  bool QV4::Compiler::Codegen::Reference::isRegister() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference10isRegisterEv',
      )

    def storeWipesAccumulator(self) -> bool:
      """
      Calls Qt's 'bool
      QV4::Compiler::Codegen::Reference::storeWipesAccumulator() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html
      """
      #  bool QV4::Compiler::Codegen::Reference::storeWipesAccumulator()
      #      const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference21storeWipesAccumulator'
          'Ev',
      )

    def nameAsIndex(self) -> int:
      """
      Calls Qt's 'int QV4::Compiler::Codegen::Reference::nameAsIndex()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#nameAsIndex
      """
      #  int QV4::Compiler::Codegen::Reference::nameAsIndex() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference11nameAsIndexEv',
      )

    def stackSlot(self) -> QV4.Moth.StackSlot:
      """
      Calls Qt's 'Moth::StackSlot
      QV4::Compiler::Codegen::Reference::stackSlot() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#stackSlot

      Returns
      -------

      QV4.Moth.StackSlot
        A new cute QV4::Moth::StackSlot around the copy Qt gave back. Python
        owns it.
      """
      #  Moth::StackSlot QV4::Compiler::Codegen::Reference::stackSlot() const
      address = self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9Reference9stackSlotEv',
      )
      return QV4.Moth.StackSlot._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QV4::Compiler::Codegen::Reference::name'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QV4::Compiler::Codegen::Reference::name
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference4name', value,
      )

    @codegen.SET
    def _setCodegen(self, value: Codegen) -> None:
      """
      Writes Qt's data member 'QV4::Compiler::Codegen *
      QV4::Compiler::Codegen::Reference::codegen'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (Codegen, NoneType)):
        raise TypeException('codegen', value, Codegen, NoneType)
      #  writes the data member Codegen *
      #      QV4::Compiler::Codegen::Reference::codegen
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference7codegen',
          self._addressOf(value),
      )

    @isArgOrEval.SET
    def _setIsArgOrEval(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isArgOrEval'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isArgOrEval', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::isArgOrEval
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference11isArgOrEval', value,
      )

    @isReadonly.SET
    def _setIsReadonly(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isReadonly'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isReadonly', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::isReadonly
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference10isReadonly', value,
      )

    @isReferenceToConst.SET
    def _setIsReferenceToConst(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isReferenceToConst'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isReferenceToConst', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::isReferenceToConst
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference18isReferenceToConst',
          value,
      )

    @requiresTDZCheck.SET
    def _setRequiresTDZCheck(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::requiresTDZCheck'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('requiresTDZCheck', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::requiresTDZCheck
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference16requiresTDZCheck',
          value,
      )

    @subscriptRequiresTDZCheck.SET
    def _setSubscriptRequiresTDZCheck(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::subscriptRequiresTDZCheck'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('subscriptRequiresTDZCheck', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::subscriptRequiresTDZCheck
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference25subscriptRequiresTDZ'
          'Check',
          value,
      )

    @stackSlotIsLocalOrArgument.SET
    def _setStackSlotIsLocalOrArgument(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::stackSlotIsLocalOrArgument'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('stackSlotIsLocalOrArgument', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::stackSlotIsLocalOrArgument
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference26stackSlotIsLocalOrAr'
          'gument',
          value,
      )

    @isVolatile.SET
    def _setIsVolatile(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isVolatile'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isVolatile', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::isVolatile
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference10isVolatile', value,
      )

    @global_.SET
    def _setGlobal_(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::global'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('global_', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::global
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference6global', value,
      )

    @qmlGlobal.SET
    def _setQmlGlobal(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::qmlGlobal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('qmlGlobal', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::qmlGlobal
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference9qmlGlobal', value,
      )

    @throwsReferenceError.SET
    def _setThrowsReferenceError(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::throwsReferenceError'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('throwsReferenceError', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::throwsReferenceError
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference20throwsReferenceError',
          value,
      )

    @subscriptLoadedForCall.SET
    def _setSubscriptLoadedForCall(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::subscriptLoadedForCall'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('subscriptLoadedForCall', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::subscriptLoadedForCall
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference22subscriptLoadedForCa'
          'll',
          value,
      )

    @isOptional.SET
    def _setIsOptional(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::isOptional'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isOptional', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::isOptional
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference10isOptional', value,
      )

    @hasSavedCallBaseSlot.SET
    def _setHasSavedCallBaseSlot(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Codegen::Reference::hasSavedCallBaseSlot'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hasSavedCallBaseSlot', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Codegen::Reference::hasSavedCallBaseSlot
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference20hasSavedCallBaseSlot',
          value,
      )

    @sourceLocation.SET
    def _setSourceLocation(self, value: QQmlJS.SourceLocation) -> None:
      """
      Writes Qt's data member 'QQmlJS::SourceLocation
      QV4::Compiler::Codegen::Reference::sourceLocation'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.SourceLocation):
        raise TypeException('sourceLocation', value, QQmlJS.SourceLocation)
      #  writes the data member QQmlJS::SourceLocation
      #      QV4::Compiler::Codegen::Reference::sourceLocation
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference14sourceLocation',
          self._valueOf(value),
      )

    @savedCallBaseSlot.SET
    def _setSavedCallBaseSlot(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Compiler::Codegen::Reference::savedCallBaseSlot'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('savedCallBaseSlot', value, int)
      #  writes the data member int
      #      QV4::Compiler::Codegen::Reference::savedCallBaseSlot
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference17savedCallBaseSlot',
          value,
      )

    @savedCallPropertyNameIndex.SET
    def _setSavedCallPropertyNameIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Compiler::Codegen::Reference::savedCallPropertyNameIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('savedCallPropertyNameIndex', value, int)
      #  writes the data member int
      #      QV4::Compiler::Codegen::Reference::savedCallPropertyNameIndex
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen9Reference26savedCallPropertyNam'
          'eIndex',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Reference:
      """
      Gives a new QV4::Compiler::Codegen::Reference made by Qt's copy
      constructor: a C++ QV4::Compiler::Codegen::Reference of its own, which
      Python owns, holding what this one holds.
      """
      return Codegen.Reference(self)

    def __deepcopy__(self, memo: dict) -> Reference:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::Reference whole."""
      return Codegen.Reference(self)

    @overload(THIS)
    def __eq__(self, other: Codegen.Reference) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::operator==(const
      Reference &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#operator==

      Parameters
      ----------

      other : Codegen.Reference
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::Reference, which stays Python's own.
      """
      #  bool QV4::Compiler::Codegen::Reference::operator==(const Reference
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9ReferenceeqERKS2_',
          self._valueOf(other),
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
    def __ne__(self, other: Codegen.Reference) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Codegen::Reference::operator!=(const
      Reference &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#operator!=

      Parameters
      ----------

      other : Codegen.Reference
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::Reference, which stays Python's own.
      """
      #  bool QV4::Compiler::Codegen::Reference::operator!=(const Reference
      #      &other) const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen9ReferenceneERKS2_',
          self._valueOf(other),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(Codegen)
    @overload(NoneType)
    @overload(Codegen, Type)
    @overload(NoneType, Type)
    def __init__(
        self,
        cg: Optional[Codegen],
        t: Type = Type.Invalid,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::Reference::Reference(Codegen *cg, Type t)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#Reference

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      t : Type
        Passed on as its number. May be left out, as in Qt: it is then
        Type.Invalid.
      """
      #  QV4::Compiler::Codegen::Reference::Reference(Codegen *cg, Type t)
      self._noteCreation(Codegen.Reference, lambda: Rituals.callFrom(
          'QtQml',
          'ritual_ZN3QV48Compiler7Codegen9ReferenceC1EPS1_NS2_4TypeE',
          self._addressOf(cg), t.value,
      ))

    @overload()
    @overload(str)
    def __init__(self, name: str = '') -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::Reference::Reference(const QString &name)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#Reference

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then ''.
      """
      #  QV4::Compiler::Codegen::Reference::Reference(const QString &name)
      self._noteCreation(Codegen.Reference, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen9ReferenceC1ERK7QString',
          name,
      ))

    @overload(THIS)
    def __init__(self, a0: Codegen.Reference) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::Reference::Reference(const Reference &a0)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-reference.html#Reference

      Parameters
      ----------

      a0 : Codegen.Reference
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::Reference, which stays Python's own.
      """
      #  QV4::Compiler::Codegen::Reference::Reference(const Reference &a0)
      self._noteCreation(Codegen.Reference, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen9ReferenceC1ERKS2_',
          self._valueOf(a0),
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

    @staticmethod
    def asLValue(*__, **_) -> Never:
      """
      Qt's 'Reference QV4::Compiler::Codegen::Reference::asLValue() const':
      leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.asLValue' has no cute function "
          "yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::asLValue() const': leans on "
          "'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

    @staticmethod
    def asRValue(*__, **_) -> Never:
      """
      Qt's 'RValue QV4::Compiler::Codegen::Reference::asRValue() const':
      leans on
      'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation
      const&)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.asRValue' has no cute function "
          "yet. Qt's 'RValue QV4::Compiler::Codegen::Reference::asRValue() "
          "const': leans on "
          "'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation"
          " const&)', which Qt's source does not mark for use from outside "
          "Qt and has no code for that could be taken.")

    @staticmethod
    def baseObject(*__, **_) -> Never:
      """
      Qt's 'Reference QV4::Compiler::Codegen::Reference::baseObject() const':
      leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.baseObject' has no cute function "
          "yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::baseObject() const': leans on "
          "'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

    @staticmethod
    def doStoreOnStack(*__, **_) -> Never:
      """
      Qt's 'Reference QV4::Compiler::Codegen::Reference::doStoreOnStack(int
      tempIndex) const': leans on
      'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.doStoreOnStack' has no cute "
          "function yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::doStoreOnStack(int tempIndex) "
          "const': leans on 'QV4::Moth::BytecodeGenerator::newRegister()', "
          "which Qt's source does not mark for use from outside Qt and has "
          "no code for that could be taken.")

    @staticmethod
    def fromMember(*__, **_) -> Never:
      """
      Qt's 'Reference QV4::Compiler::Codegen::Reference::fromMember(const
      Reference &baseRef, const QString &name, QQmlJS::SourceLocation
      sourceLocation, bool isOptional,
      std::vector<Moth::BytecodeGenerator::Jump>
      *optionalChainJumpsToPatch)': leans on
      'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation
      const&)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.fromMember' has no cute function "
          "yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::fromMember(const Reference "
          "&baseRef, const QString &name, QQmlJS::SourceLocation "
          "sourceLocation, bool isOptional, "
          "std::vector<Moth::BytecodeGenerator::Jump> "
          "*optionalChainJumpsToPatch)': leans on "
          "'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation"
          " const&)', which Qt's source does not mark for use from outside "
          "Qt and has no code for that could be taken.")

    @staticmethod
    def fromStackSlot(*__, **_) -> Never:
      """
      Qt's 'Reference
      QV4::Compiler::Codegen::Reference::fromStackSlot(Codegen *cg, int
      tempIndex, bool isLocal)': leans on
      'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source does
      not mark for use from outside Qt and has no code for that could be
      taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.fromStackSlot' has no cute "
          "function yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::fromStackSlot(Codegen *cg, "
          "int tempIndex, bool isLocal)': leans on "
          "'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

    @staticmethod
    def fromSubscript(*__, **_) -> Never:
      """
      Qt's 'Reference QV4::Compiler::Codegen::Reference::fromSubscript(const
      Reference &baseRef, const Reference &subscript)': leans on
      'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation
      const&)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.fromSubscript' has no cute "
          "function yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::fromSubscript(const Reference "
          "&baseRef, const Reference &subscript)': leans on "
          "'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation"
          " const&)', which Qt's source does not mark for use from outside "
          "Qt and has no code for that could be taken.")

    @staticmethod
    def fromThis(*__, **_) -> Never:
      """
      Qt's 'Reference QV4::Compiler::Codegen::Reference::fromThis(Codegen
      *cg)': leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which
      Qt's source does not mark for use from outside Qt and has no code for
      that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.fromThis' has no cute function "
          "yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::fromThis(Codegen *cg)': leans "
          "on 'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's "
          "source does not mark for use from outside Qt and has no code for "
          "that could be taken.")

    @staticmethod
    def loadInAccumulator(*__, **_) -> Never:
      """
      Qt's 'void QV4::Compiler::Codegen::Reference::loadInAccumulator()
      const': leans on
      'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation
      const&)', which Qt's source does not mark for use from outside Qt and
      has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.loadInAccumulator' has no cute "
          "function yet. Qt's 'void "
          "QV4::Compiler::Codegen::Reference::loadInAccumulator() const': "
          "leans on "
          "'QV4::Moth::BytecodeGenerator::setLocation(QQmlJS::SourceLocation"
          " const&)', which Qt's source does not mark for use from outside "
          "Qt and has no code for that could be taken.")

    @staticmethod
    def storeAccumulator(*__, **_) -> Never:
      """
      Qt's 'void QV4::Compiler::Codegen::Reference::storeAccumulator()
      const': leans on
      'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
      Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.storeAccumulator' has no cute "
          "function yet. Qt's 'void "
          "QV4::Compiler::Codegen::Reference::storeAccumulator() const': "
          "leans on "
          "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::In"
          "str::Type, QV4::Moth::Instr const&, int)', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

    @staticmethod
    def storeConstOnStack(*__, **_) -> Never:
      """
      - Qt's 'Reference
        QV4::Compiler::Codegen::Reference::storeConstOnStack(Codegen *cg,
        QV4::ReturnedValue constant)': leans on
        'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source does
        not mark for use from outside Qt and has no code for that could be
        taken.
      - Qt's 'void
        QV4::Compiler::Codegen::Reference::storeConstOnStack(Codegen *cg,
        QV4::ReturnedValue constant, int stackSlot)': leans on
        'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source does
        not mark for use from outside Qt and has no code for that could be
        taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.storeConstOnStack' has no cute "
          "function yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::storeConstOnStack(Codegen "
          "*cg, QV4::ReturnedValue constant)': leans on "
          "'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken. Qt's 'void "
          "QV4::Compiler::Codegen::Reference::storeConstOnStack(Codegen "
          "*cg, QV4::ReturnedValue constant, int stackSlot)': leans on "
          "'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

    @staticmethod
    def storeConsumeAccumulator(*__, **_) -> Never:
      """
      Qt's 'Reference
      QV4::Compiler::Codegen::Reference::storeConsumeAccumulator() const':
      leans on
      'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
      Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.storeConsumeAccumulator' has no "
          "cute function yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::storeConsumeAccumulator() "
          "const': leans on "
          "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::In"
          "str::Type, QV4::Moth::Instr const&, int)', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

    @staticmethod
    def storeOnStack(*__, **_) -> Never:
      """
      - Qt's 'Reference QV4::Compiler::Codegen::Reference::storeOnStack()
        const': leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which
        Qt's source does not mark for use from outside Qt and has no code for
        that could be taken.
      - Qt's 'void QV4::Compiler::Codegen::Reference::storeOnStack(int
        tempIndex) const': leans on
        'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source does
        not mark for use from outside Qt and has no code for that could be
        taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.storeOnStack' has no cute "
          "function yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::storeOnStack() const': leans "
          "on 'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's "
          "source does not mark for use from outside Qt and has no code for "
          "that could be taken. Qt's 'void "
          "QV4::Compiler::Codegen::Reference::storeOnStack(int tempIndex) "
          "const': leans on 'QV4::Moth::BytecodeGenerator::newRegister()', "
          "which Qt's source does not mark for use from outside Qt and has "
          "no code for that could be taken.")

    @staticmethod
    def storeRetainAccumulator(*__, **_) -> Never:
      """
      Qt's 'Reference
      QV4::Compiler::Codegen::Reference::storeRetainAccumulator() const':
      leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.storeRetainAccumulator' has no "
          "cute function yet. Qt's 'Reference "
          "QV4::Compiler::Codegen::Reference::storeRetainAccumulator() "
          "const': leans on 'QV4::Moth::BytecodeGenerator::newRegister()', "
          "which Qt's source does not mark for use from outside Qt and has "
          "no code for that could be taken.")

    @staticmethod
    def tdzCheck(*__, **_) -> Never:
      """
      - Qt's 'void QV4::Compiler::Codegen::Reference::tdzCheck() const':
        leans on
        'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::
        Instr::Type, QV4::Moth::Instr const&, int)', which Qt's source does
        not mark for use from outside Qt and has no code for that could be
        taken.
      - Qt's 'void QV4::Compiler::Codegen::Reference::tdzCheck(bool
        requiresCheck, bool throwsReferenceError) const': leans on
        'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::
        Instr::Type, QV4::Moth::Instr const&, int)', which Qt's source does
        not mark for use from outside Qt and has no code for that could be
        taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.tdzCheck' has no cute function "
          "yet. Qt's 'void QV4::Compiler::Codegen::Reference::tdzCheck() "
          "const': leans on "
          "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::In"
          "str::Type, QV4::Moth::Instr const&, int)', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken. Qt's 'void "
          "QV4::Compiler::Codegen::Reference::tdzCheck(bool requiresCheck, "
          "bool throwsReferenceError) const': leans on "
          "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::In"
          "str::Type, QV4::Moth::Instr const&, int)', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

    @staticmethod
    def tdzCheckStackSlot(*__, **_) -> Never:
      """
      Qt's 'void
      QV4::Compiler::Codegen::Reference::tdzCheckStackSlot(Moth::StackSlot
      slot, bool requiresCheck, bool throwsReferenceError) const': leans on
      'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
      Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Reference.tdzCheckStackSlot' has no cute "
          "function yet. Qt's 'void "
          "QV4::Compiler::Codegen::Reference::tdzCheckStackSlot(Moth::StackS"
          "lot slot, bool requiresCheck, bool throwsReferenceError) const': "
          "leans on "
          "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::In"
          "str::Type, QV4::Moth::Instr const&, int)', which Qt's source "
          "does not mark for use from outside Qt and has no code for that "
          "could be taken.")

  class RegisterScope(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::RegisterScope: a plain
    Python object standing in front of one C++
    QV4::Compiler::Codegen::RegisterScope.

    C++ hands a QV4::Compiler::Codegen::RegisterScope around as a copy, so
    every C++ QV4::Compiler::Codegen::RegisterScope behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::Compiler::Codegen::RegisterScope yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Codegen::RegisterScope that Python can read are
    attributes, 2 in all: 'generator', 'regCountForScope'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Codegen::RegisterScope::~RegisterScope()': the
      destructor: Python removes its C++
      QV4::Compiler::Codegen::RegisterScope by it, and has no other use for
      it.
    - Qt's 'writes the data member BytecodeGenerator *
      QV4::Compiler::Codegen::RegisterScope::generator': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::RegisterScope is created at the first
      use, not by 'QV4::Compiler::Codegen::RegisterScope(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::RegisterScope back gives a
      copy the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::RegisterScope.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      Codegen = WAIT['QV4.Compiler.Codegen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::RegisterScope'

    #  What C++ makes a QV4::Compiler::Codegen::RegisterScope of, unasked,
    #  where a QV4::Compiler::Codegen::RegisterScope is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QV4::Compiler::Codegen::RegisterScope is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QV4.Compiler.Codegen',)

    #  Qt's '~QV4::Compiler::Codegen::RegisterScope()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QV4::Compiler::Codegen::RegisterScope behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Codegen13RegisterScopeD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::RegisterScope, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    generator = Field()
    regCountForScope = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @generator.GET
    def _getGenerator(self) -> Optional[QV4.Moth.BytecodeGenerator]:
      """
      Reads Qt's data member 'QV4::Compiler::Codegen::BytecodeGenerator *
      QV4::Compiler::Codegen::RegisterScope::generator'.
      """
      #  reads the data member BytecodeGenerator *
      #      QV4::Compiler::Codegen::RegisterScope::generator
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen13RegisterScope9generator',
      )
      return QV4.Moth.BytecodeGenerator._cuteAt(address)

    @regCountForScope.GET
    def _getRegCountForScope(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Compiler::Codegen::RegisterScope::regCountForScope'.
      """
      #  reads the data member int
      #      QV4::Compiler::Codegen::RegisterScope::regCountForScope
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen13RegisterScope16regCountForScop'
          'e',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @regCountForScope.SET
    def _setRegCountForScope(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Compiler::Codegen::RegisterScope::regCountForScope'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('regCountForScope', value, int)
      #  writes the data member int
      #      QV4::Compiler::Codegen::RegisterScope::regCountForScope
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen13RegisterScope16regCountForScop'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RegisterScope:
      """
      Gives a new QV4::Compiler::Codegen::RegisterScope made by Qt's copy
      constructor: a C++ QV4::Compiler::Codegen::RegisterScope of its own,
      which Python owns, holding what this one holds.
      """
      return Codegen.RegisterScope(self)

    def __deepcopy__(self, memo: dict) -> RegisterScope:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::RegisterScope whole."""
      return Codegen.RegisterScope(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(Codegen)
    @overload(NoneType)
    def __init__(self, cg: Optional[Codegen]) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::RegisterScope::RegisterScope(Codegen *cg)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-registerscope.html

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QV4::Compiler::Codegen::RegisterScope::RegisterScope(Codegen *cg)
      self._noteCreation(Codegen.RegisterScope, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen13RegisterScopeC1EPS1_',
          self._addressOf(cg),
      ))

    @overload(THIS)
    def __init__(self, other: Codegen.RegisterScope) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::RegisterScope::RegisterScope(const
      QV4::Compiler::Codegen::RegisterScope &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-registerscope.html

      Parameters
      ----------

      other : Codegen.RegisterScope
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::RegisterScope, which stays Python's own.
      """
      #  QV4::Compiler::Codegen::RegisterScope::RegisterScope(const
      #      QV4::Compiler::Codegen::RegisterScope &other)
      self._noteCreation(Codegen.RegisterScope, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen13RegisterScopeC1ERKS2_',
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

  class Result(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::Result: a plain Python
    object standing in front of one C++ QV4::Compiler::Codegen::Result.

    C++ hands a QV4::Compiler::Codegen::Result around as a copy, so every C++
    QV4::Compiler::Codegen::Result behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Codegen::Result that has a ritual
    and that Python can call so far, 2 names in all:
    'trueBlockFollowsCondition', 'clearResultName'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Codegen::Result that Python can read are attributes, 1 in
    all: '_trueBlockFollowsCondition'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Codegen::Result::Result(const Reference
      &lrvalue)': names 'QV4::Compiler::Codegen::Reference', which stands
      beside this class inside 'QV4::Compiler::Codegen' and cannot be named
      from here.
    - Qt's 'QV4::Compiler::Codegen::Result::Result(Format requested)': names
      the enum 'QV4::Compiler::Codegen::Format', whose class cannot be named
      here.
    - Qt's 'Format QV4::Compiler::Codegen::Result::format() const': gives the
      enum 'QV4::Compiler::Codegen::Format', whose class cannot be named
      here.
    - Qt's 'bool QV4::Compiler::Codegen::Result::accept(Format f)': names the
      enum 'QV4::Compiler::Codegen::Format', whose class cannot be named
      here.
    - Qt's 'const Reference &QV4::Compiler::Codegen::Result::result() const':
      gives 'QV4::Compiler::Codegen::Reference', which stands beside this
      class inside 'QV4::Compiler::Codegen' and cannot be named from here.
    - Qt's 'void QV4::Compiler::Codegen::Result::setResult(const Reference
      &result)': names 'QV4::Compiler::Codegen::Reference', which stands
      beside this class inside 'QV4::Compiler::Codegen' and cannot be named
      from here.
    - Qt's 'void QV4::Compiler::Codegen::Result::setResult(Reference
      &&result)': takes a type Python has no way to hand over yet.
    - Qt's 'QV4::Compiler::Codegen::Result::~Result()': the destructor:
      Python removes its C++ QV4::Compiler::Codegen::Result by it, and has no
      other use for it.
    - Qt's 'reads the data member Reference
      QV4::Compiler::Codegen::Result::_result': names
      'QV4::Compiler::Codegen::Reference', which stands beside this class
      inside 'QV4::Compiler::Codegen' and cannot be named from here.
    - Qt's 'reads the data member Format
      QV4::Compiler::Codegen::Result::_format': gives the enum
      'QV4::Compiler::Codegen::Format', whose class cannot be named here.
    - Qt's 'reads the data member Format
      QV4::Compiler::Codegen::Result::_requested': gives the enum
      'QV4::Compiler::Codegen::Format', whose class cannot be named here.

    What has no ritual
    ------------------

    3 of the 15 functions Qt declares: 3 the compiler refuses its ritual as
    it would be written here.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::Result is created at the first use, not
      by 'QV4::Compiler::Codegen::Result(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::Result back gives a copy
      the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::Result.
    - Each name of Qt's QV4::Compiler::Codegen::Result that has no cute
      function yet, 'accept', 'format', 'iffalse', 'iftrue', 'result',
      'setResult', holds a function that raises 'NotImplementedError', and
      its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::Result'

    #  Qt's '~QV4::Compiler::Codegen::Result()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Compiler::Codegen::Result behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Codegen6ResultD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::Result, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    _trueBlockFollowsCondition = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_trueBlockFollowsCondition.GET
    def _getTrueBlockFollowsCondition(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Codegen::Result::_trueBlockFollowsCondition'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Codegen::Result::_trueBlockFollowsCondition
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen6Result26_trueBlockFollowsCondit'
          'ion',
      )

    def trueBlockFollowsCondition(self) -> bool:
      """
      Calls Qt's 'bool
      QV4::Compiler::Codegen::Result::trueBlockFollowsCondition() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-result.html
      """
      #  bool QV4::Compiler::Codegen::Result::trueBlockFollowsCondition()
      #      const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen6Result25trueBlockFollowsConditio'
          'nEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_trueBlockFollowsCondition.SET
    def _setTrueBlockFollowsCondition(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Codegen::Result::_trueBlockFollowsCondition'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('_trueBlockFollowsCondition', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Codegen::Result::_trueBlockFollowsCondition
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen6Result26_trueBlockFollowsCondit'
          'ion',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Result:
      """
      Gives a new QV4::Compiler::Codegen::Result made by Qt's copy
      constructor: a C++ QV4::Compiler::Codegen::Result of its own, which
      Python owns, holding what this one holds.
      """
      return Codegen.Result(self)

    def __deepcopy__(self, memo: dict) -> Result:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::Result whole."""
      return Codegen.Result(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str)
    def __init__(self, name: str) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::Result::Result(const QString &name)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-result.html#Result

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QV4::Compiler::Codegen::Result::Result(const QString &name)
      self._noteCreation(Codegen.Result, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen6ResultC1ERK7QString',
          name,
      ))

    @overload(THIS)
    def __init__(self, other: Codegen.Result) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::Result::Result(const
      QV4::Compiler::Codegen::Result &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-result.html#Result

      Parameters
      ----------

      other : Codegen.Result
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::Result, which stays Python's own.
      """
      #  QV4::Compiler::Codegen::Result::Result(const
      #      QV4::Compiler::Codegen::Result &other)
      self._noteCreation(Codegen.Result, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen6ResultC1ERKS2_',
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

    def clearResultName(self) -> None:
      """
      Calls Qt's 'void QV4::Compiler::Codegen::Result::clearResultName()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-result.html#clearResultName
      """
      #  void QV4::Compiler::Codegen::Result::clearResultName()
      self.uglySide.call(
          'ritual_ZN3QV48Compiler7Codegen6Result15clearResultNameEv',
      )

    @staticmethod
    def accept(*__, **_) -> Never:
      """
      Qt's 'bool QV4::Compiler::Codegen::Result::accept(Format f)': names the
      enum 'QV4::Compiler::Codegen::Format', whose class cannot be named
      here.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Result.accept' has no cute function yet. "
          "Qt's 'bool QV4::Compiler::Codegen::Result::accept(Format f)': "
          "names the enum 'QV4::Compiler::Codegen::Format', whose class "
          "cannot be named here.")

    @staticmethod
    def format(*__, **_) -> Never:
      """
      Qt's 'Format QV4::Compiler::Codegen::Result::format() const': gives the
      enum 'QV4::Compiler::Codegen::Format', whose class cannot be named
      here.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Result.format' has no cute function yet. "
          "Qt's 'Format QV4::Compiler::Codegen::Result::format() const': "
          "gives the enum 'QV4::Compiler::Codegen::Format', whose class "
          "cannot be named here.")

    @staticmethod
    def iffalse(*__, **_) -> Never:
      """
      Qt's 'const BytecodeGenerator::Label
      *QV4::Compiler::Codegen::Result::iffalse() const': the compiler refuses
      its ritual as it would be written here: use of undeclared identifier
      'BytecodeGenerator'; did you mean 'QV4::Moth::BytecodeGenerator'?.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Result.iffalse' has no cute function yet. "
          "Qt's 'const BytecodeGenerator::Label "
          "*QV4::Compiler::Codegen::Result::iffalse() const': the compiler "
          "refuses its ritual as it would be written here: use of "
          "undeclared identifier 'BytecodeGenerator'; did you mean "
          "'QV4::Moth::BytecodeGenerator'?.")

    @staticmethod
    def iftrue(*__, **_) -> Never:
      """
      Qt's 'const BytecodeGenerator::Label
      *QV4::Compiler::Codegen::Result::iftrue() const': the compiler refuses
      its ritual as it would be written here: use of undeclared identifier
      'BytecodeGenerator'; did you mean 'QV4::Moth::BytecodeGenerator'?.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Result.iftrue' has no cute function yet. "
          "Qt's 'const BytecodeGenerator::Label "
          "*QV4::Compiler::Codegen::Result::iftrue() const': the compiler "
          "refuses its ritual as it would be written here: use of "
          "undeclared identifier 'BytecodeGenerator'; did you mean "
          "'QV4::Moth::BytecodeGenerator'?.")

    @staticmethod
    def result(*__, **_) -> Never:
      """
      Qt's 'const Reference &QV4::Compiler::Codegen::Result::result() const':
      gives 'QV4::Compiler::Codegen::Reference', which stands beside this
      class inside 'QV4::Compiler::Codegen' and cannot be named from here.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Result.result' has no cute function yet. "
          "Qt's 'const Reference &QV4::Compiler::Codegen::Result::result() "
          "const': gives 'QV4::Compiler::Codegen::Reference', which stands "
          "beside this class inside 'QV4::Compiler::Codegen' and cannot be "
          "named from here.")

    @staticmethod
    def setResult(*__, **_) -> Never:
      """
      - Qt's 'void QV4::Compiler::Codegen::Result::setResult(const Reference
        &result)': names 'QV4::Compiler::Codegen::Reference', which stands
        beside this class inside 'QV4::Compiler::Codegen' and cannot be named
        from here.
      - Qt's 'void QV4::Compiler::Codegen::Result::setResult(Reference
        &&result)': takes a type Python has no way to hand over yet.
      """
      raise NotImplementedError(
          "'QV4.Compiler.Codegen.Result.setResult' has no cute function "
          "yet. Qt's 'void QV4::Compiler::Codegen::Result::setResult(const "
          "Reference &result)': names 'QV4::Compiler::Codegen::Reference', "
          "which stands beside this class inside 'QV4::Compiler::Codegen' "
          "and cannot be named from here. Qt's 'void "
          "QV4::Compiler::Codegen::Result::setResult(Reference &&result)': "
          "takes a type Python has no way to hand over yet.")

  class TailCallBlocker(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::TailCallBlocker: a plain
    Python object standing in front of one C++
    QV4::Compiler::Codegen::TailCallBlocker.

    C++ hands a QV4::Compiler::Codegen::TailCallBlocker around as a copy, so
    every C++ QV4::Compiler::Codegen::TailCallBlocker behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Codegen::TailCallBlocker that has a
    ritual and that Python can call so far, 2 names in all: 'unblock',
    'reblock'. It can be made from Python, in 2 ways; see '__init__'. The
    data members of Qt's QV4::Compiler::Codegen::TailCallBlocker that Python
    can read are attributes, 3 in all: '_cg', '_saved', '_onoff'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Codegen::TailCallBlocker::~TailCallBlocker()': the
      destructor: Python removes its C++
      QV4::Compiler::Codegen::TailCallBlocker by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::TailCallBlocker is created at the first
      use, not by 'QV4::Compiler::Codegen::TailCallBlocker(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::TailCallBlocker back gives
      a copy the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::TailCallBlocker.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      Codegen = WAIT['QV4.Compiler.Codegen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::TailCallBlocker'

    #  What C++ makes a QV4::Compiler::Codegen::TailCallBlocker of, unasked,
    #  where a QV4::Compiler::Codegen::TailCallBlocker is taken: the one
    #  argument of each constructor Qt does not declare 'explicit'. A call
    #  given one of these where a QV4::Compiler::Codegen::TailCallBlocker is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QV4.Compiler.Codegen',)

    #  Qt's '~QV4::Compiler::Codegen::TailCallBlocker()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Compiler::Codegen::TailCallBlocker behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Codegen15TailCallBlockerD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Codegen::TailCallBlocker, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    _cg = Field()
    _saved = Field()
    _onoff = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_cg.GET
    def _getCg(self) -> Optional[Codegen]:
      """
      Reads Qt's data member 'QV4::Compiler::Codegen *
      QV4::Compiler::Codegen::TailCallBlocker::_cg'.
      """
      #  reads the data member Codegen *
      #      QV4::Compiler::Codegen::TailCallBlocker::_cg
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen15TailCallBlocker3_cg',
      )
      return Codegen._cuteAt(address)

    @_saved.GET
    def _getSaved(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Codegen::TailCallBlocker::_saved'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Codegen::TailCallBlocker::_saved
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen15TailCallBlocker6_saved',
      )

    @_onoff.GET
    def _getOnoff(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Codegen::TailCallBlocker::_onoff'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Codegen::TailCallBlocker::_onoff
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen15TailCallBlocker6_onoff',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_cg.SET
    def _setCg(self, value: Codegen) -> None:
      """
      Writes Qt's data member 'QV4::Compiler::Codegen *
      QV4::Compiler::Codegen::TailCallBlocker::_cg'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (Codegen, NoneType)):
        raise TypeException('_cg', value, Codegen, NoneType)
      #  writes the data member Codegen *
      #      QV4::Compiler::Codegen::TailCallBlocker::_cg
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen15TailCallBlocker3_cg',
          self._addressOf(value),
      )

    @_saved.SET
    def _setSaved(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Codegen::TailCallBlocker::_saved'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('_saved', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Codegen::TailCallBlocker::_saved
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen15TailCallBlocker6_saved', value,
      )

    @_onoff.SET
    def _setOnoff(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Codegen::TailCallBlocker::_onoff'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('_onoff', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Codegen::TailCallBlocker::_onoff
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen15TailCallBlocker6_onoff', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TailCallBlocker:
      """
      Gives a new QV4::Compiler::Codegen::TailCallBlocker made by Qt's copy
      constructor: a C++ QV4::Compiler::Codegen::TailCallBlocker of its own,
      which Python owns, holding what this one holds.
      """
      return Codegen.TailCallBlocker(self)

    def __deepcopy__(self, memo: dict) -> TailCallBlocker:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::TailCallBlocker whole."""
      return Codegen.TailCallBlocker(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(Codegen)
    @overload(NoneType)
    @overload(Codegen, bool)
    @overload(NoneType, bool)
    def __init__(self, cg: Optional[Codegen], onoff: bool = False) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::TailCallBlocker::TailCallBlocker(Codegen *cg,
      bool onoff)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-tailcallblocker.html

      Parameters
      ----------

      cg : Optional[Codegen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      onoff : bool
        Passed on as it is. May be left out, as in Qt: it is then False.
      """
      #  QV4::Compiler::Codegen::TailCallBlocker::TailCallBlocker(Codegen
      #      *cg, bool onoff)
      self._noteCreation(Codegen.TailCallBlocker, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen15TailCallBlockerC1EPS1_b',
          self._addressOf(cg), onoff,
      ))

    @overload(THIS)
    def __init__(self, other: Codegen.TailCallBlocker) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::TailCallBlocker::TailCallBlocker(const
      QV4::Compiler::Codegen::TailCallBlocker &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-tailcallblocker.html

      Parameters
      ----------

      other : Codegen.TailCallBlocker
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::TailCallBlocker, which stays Python's own.
      """
      #  QV4::Compiler::Codegen::TailCallBlocker::TailCallBlocker(const
      #      QV4::Compiler::Codegen::TailCallBlocker &other)
      self._noteCreation(Codegen.TailCallBlocker, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Codegen15TailCallBlockerC1ERKS2_',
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

    def unblock(self) -> None:
      """
      Calls Qt's 'void QV4::Compiler::Codegen::TailCallBlocker::unblock()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-tailcallblocker.html
      """
      #  void QV4::Compiler::Codegen::TailCallBlocker::unblock() const
      self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen15TailCallBlocker7unblockEv',
      )

    def reblock(self) -> None:
      """
      Calls Qt's 'void QV4::Compiler::Codegen::TailCallBlocker::reblock()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-tailcallblocker.html
      """
      #  void QV4::Compiler::Codegen::TailCallBlocker::reblock() const
      self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Codegen15TailCallBlocker7reblockEv',
      )

  class VolatileMemoryLocations(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Codegen::VolatileMemoryLocations: a
    plain Python object standing in front of one C++
    QV4::Compiler::Codegen::VolatileMemoryLocations.

    C++ hands a QV4::Compiler::Codegen::VolatileMemoryLocations around as a
    copy, so every C++ QV4::Compiler::Codegen::VolatileMemoryLocations behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Codegen::VolatileMemoryLocations
    that has a ritual and that Python can call so far, 3 names in all:
    'isVolatile', 'add', 'setAllVolatile'. It can be made from Python, in 2
    ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Codegen::VolatileMemoryLocations that Python can read are
    attributes, 2 in all: 'allVolatile', 'specificLocations'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Codegen::VolatileMemoryLocations::
      ~VolatileMemoryLocations()': the destructor: Python removes its C++
      QV4::Compiler::Codegen::VolatileMemoryLocations by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::Compiler::Codegen::VolatileMemoryLocations is created at
      the first use, not by
      'QV4::Compiler::Codegen::VolatileMemoryLocations(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Codegen::VolatileMemoryLocations
      back gives a copy the ritual made for Python, in a new cute
      QV4::Compiler::Codegen::VolatileMemoryLocations.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Codegen::VolatileMemoryLocations'

    #  Qt's '~QV4::Compiler::Codegen::VolatileMemoryLocations()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QV4::Compiler::Codegen::VolatileMemoryLocations behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocationsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QV4::Compiler::Codegen::VolatileMemoryLocations, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    allVolatile = Field()
    specificLocations = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @allVolatile.GET
    def _getAllVolatile(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Codegen::VolatileMemoryLocations::allVolatile'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Codegen::VolatileMemoryLocations::allVolatile
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen23VolatileMemoryLocations11allVo'
          'latile',
      )

    @specificLocations.GET
    def _getSpecificLocations(self) -> QList[QStringView]:
      """
      Reads Qt's data member 'QList<QStringView>
      QV4::Compiler::Codegen::VolatileMemoryLocations::specificLocations' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QV4::Compiler::Codegen::VolatileMemoryLocations. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<QStringView>
      #      QV4::Compiler::Codegen::VolatileMemoryLocations::
      #      specificLocations
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Codegen23VolatileMemoryLocations17speci'
          'ficLocations',
      )
      from ..QtCore import QStringView
      return QList[QStringView]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @allVolatile.SET
    def _setAllVolatile(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Codegen::VolatileMemoryLocations::allVolatile'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('allVolatile', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Codegen::VolatileMemoryLocations::allVolatile
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen23VolatileMemoryLocations11allVo'
          'latile',
          value,
      )

    @specificLocations.SET
    def _setSpecificLocations(self, value: QList[QStringView]) -> None:
      """
      Writes Qt's data member 'QList<QStringView>
      QV4::Compiler::Codegen::VolatileMemoryLocations::specificLocations'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QStringView
      if isinstance(value, (list, tuple)):
        value = QList[QStringView](value)
      if not isinstance(value, QList[QStringView]):
        raise TypeException('specificLocations', value, QList[QStringView])
      #  writes the data member QList<QStringView>
      #      QV4::Compiler::Codegen::VolatileMemoryLocations::
      #      specificLocations
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Codegen23VolatileMemoryLocations17speci'
          'ficLocations',
          self._valueOf(value),
      )

    def setAllVolatile(self) -> None:
      """
      Calls Qt's 'void
      QV4::Compiler::Codegen::VolatileMemoryLocations::setAllVolatile()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-volatilememorylocations.html
      """
      #  void
      #      QV4::Compiler::Codegen::VolatileMemoryLocations::setAllVolatile(
      #      )
      self.uglySide.call(
          'ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocations14setAllV'
          'olatileEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VolatileMemoryLocations:
      """
      Gives a new QV4::Compiler::Codegen::VolatileMemoryLocations made by
      Qt's copy constructor: a C++
      QV4::Compiler::Codegen::VolatileMemoryLocations of its own, which
      Python owns, holding what this one holds.
      """
      return Codegen.VolatileMemoryLocations(self)

    def __deepcopy__(self, memo: dict) -> VolatileMemoryLocations:
      """As '__copy__': C++ copies a QV4::Compiler::Codegen::VolatileMemoryLocations whole."""
      return Codegen.VolatileMemoryLocations(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::VolatileMemoryLocations::
      VolatileMemoryLocations()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-volatilememorylocations.html
      """
      #  QV4::Compiler::Codegen::VolatileMemoryLocations::
      #      VolatileMemoryLocations()
      self._noteCreation(
          Codegen.VolatileMemoryLocations, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocationsC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Codegen.VolatileMemoryLocations) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Codegen::VolatileMemoryLocations::
      VolatileMemoryLocations(const
      QV4::Compiler::Codegen::VolatileMemoryLocations &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-volatilememorylocations.html

      Parameters
      ----------

      other : Codegen.VolatileMemoryLocations
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Codegen::VolatileMemoryLocations, which stays Python's
        own.
      """
      #  QV4::Compiler::Codegen::VolatileMemoryLocations::
      #      VolatileMemoryLocations(const
      #      QV4::Compiler::Codegen::VolatileMemoryLocations &other)
      self._noteCreation(
          Codegen.VolatileMemoryLocations, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocationsC1ERK'
              'S2_',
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

    @overload(str)
    def isVolatile(self, name: str) -> bool:
      """
      Calls Qt's 'bool
      QV4::Compiler::Codegen::VolatileMemoryLocations::isVolatile(QStringView
      name)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-volatilememorylocations.html

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  bool QV4::Compiler::Codegen::VolatileMemoryLocations::isVolatile(
      #      QStringView name)
      return self.uglySide.call(
          'ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocations10isVolat'
          'ileE11QStringView',
          name,
      )

    @overload(str)
    def add(self, name: str) -> None:
      """
      Calls Qt's 'void
      QV4::Compiler::Codegen::VolatileMemoryLocations::add(QStringView
      name)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-codegen-volatilememorylocations.html

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void
      #      QV4::Compiler::Codegen::VolatileMemoryLocations::add(QStringView
      #      name)
      self.uglySide.call(
          'ritual_ZN3QV48Compiler7Codegen23VolatileMemoryLocations3addE11QS'
          'tringView',
          name,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def isNameGlobal(name: str) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::isNameGlobal(QAnyStringView
    name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#isNameGlobal

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QV4::Compiler::Codegen::isNameGlobal(QAnyStringView name)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV48Compiler7Codegen12isNameGlobalE14QAnyStringView',
        name,
    )

  @staticmethod
  @overload(bool, str, WAIT['QV4.Value'])
  def generateNativeModuleUnitData(
      debugMode: bool,
      url: str,
      value: QV4.Value,
  ) -> Optional[QV4.CompiledData.Unit]:
    """
    Calls Qt's 'const QV4::CompiledData::Unit
    *QV4::Compiler::Codegen::generateNativeModuleUnitData(bool debugMode,
    const QString &url, const QV4::Value &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html

    Parameters
    ----------

    debugMode : bool
      Passed on as it is.

    url : str
      Passed on as it is: a QString is made of it for the call.

    value : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    Returns
    -------

    Optional[QV4.CompiledData.Unit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QV4::CompiledData::Unit
    #      *QV4::Compiler::Codegen::generateNativeModuleUnitData(bool
    #      debugMode, const QString &url, const QV4::Value &value)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV48Compiler7Codegen28generateNativeModuleUnitDataEbRK7Q'
        'StringRKNS_5ValueE',
        debugMode, url, CuteMixin._valueOf(value),
    )
    return QV4.CompiledData.Unit._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Compiler::Codegen'

  #  The functions Qt calls itself that QV4::Compiler::Codegen is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'throwSyntaxError': (
          ('_ZN3QV48Compiler7Codegen16throwSyntaxErrorERKN6QQmlJS14SourceLo'
           'cationERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtQml:QQmlJS.SourceLocation'),
               ('address', 'text', ''),
           )),
      ),
      'throwReferenceError': (
          ('_ZN3QV48Compiler7Codegen19throwReferenceErrorERKN6QQmlJS14Sourc'
           'eLocationERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtQml:QQmlJS.SourceLocation'),
               ('address', 'text', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::Codegen, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _volatileMemoryLocations = Field()
  _module = Field()
  _returnAddress = Field()
  _context = Field()
  _functionContext = Field()
  _labelledStatement = Field()
  jsUnitGenerator = Field()
  bytecodeGenerator = Field()
  _returnLabel = Field()
  _strictMode = Field()
  useFastLookups = Field()
  requiresReturnValue = Field()
  insideSwitch = Field()
  inFormalParameterList = Field()
  functionEndsWithReturn = Field()
  _tailCallsAreAllowed = Field()
  storeSourceLocations = Field()
  m_seenOptionalChainNodes = Field()
  m_optionalChainsStates = Field()
  controlFlow = Field()
  _fileNameIsUrl = Field()
  _errorType = Field()
  _error = Field()
  _interface = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_volatileMemoryLocations.GET
  def _getVolatileMemoryLocations(self) -> VolatileMemoryLocations:
    """
    Reads Qt's data member 'QV4::Compiler::Codegen::VolatileMemoryLocations
    QV4::Compiler::Codegen::_volatileMemoryLocations' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Compiler::Codegen. It keeps this object alive while it is held.
    """
    #  reads the data member VolatileMemoryLocations
    #      QV4::Compiler::Codegen::_volatileMemoryLocations
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen24_volatileMemoryLocations',
    )
    return QV4.Compiler.Codegen.VolatileMemoryLocations._cuteInside(address, self)

  @_module.GET
  def _getModule(self) -> Optional[QV4.Compiler.Module]:
    """
    Reads Qt's data member 'QV4::Compiler::Module *
    QV4::Compiler::Codegen::_module'.
    """
    #  reads the data member Module * QV4::Compiler::Codegen::_module
    address = self.uglySide.call('ritual_get_3QV48Compiler7Codegen7_module')
    return QV4.Compiler.Module._cuteAt(address)

  @_returnAddress.GET
  def _getReturnAddress(self) -> int:
    """
    Reads Qt's data member 'int QV4::Compiler::Codegen::_returnAddress'.
    """
    #  reads the data member int QV4::Compiler::Codegen::_returnAddress
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen14_returnAddress',
    )

  @_context.GET
  def _getContext(self) -> Optional[QV4.Compiler.Context]:
    """
    Reads Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Codegen::_context'.
    """
    #  reads the data member Context * QV4::Compiler::Codegen::_context
    address = self.uglySide.call('ritual_get_3QV48Compiler7Codegen8_context')
    return QV4.Compiler.Context._cuteAt(address)

  @_functionContext.GET
  def _getFunctionContext(self) -> Optional[QV4.Compiler.Context]:
    """
    Reads Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Codegen::_functionContext'.
    """
    #  reads the data member Context *
    #      QV4::Compiler::Codegen::_functionContext
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen16_functionContext',
    )
    return QV4.Compiler.Context._cuteAt(address)

  @_labelledStatement.GET
  def _getLabelledStatement(self) -> Optional[QQmlJS.AST.LabelledStatement]:
    """
    Reads Qt's data member 'QQmlJS::AST::LabelledStatement *
    QV4::Compiler::Codegen::_labelledStatement'.
    """
    #  reads the data member QQmlJS::AST::LabelledStatement *
    #      QV4::Compiler::Codegen::_labelledStatement
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen18_labelledStatement',
    )
    return QQmlJS.AST.LabelledStatement._cuteAt(address)

  @jsUnitGenerator.GET
  def _getJsUnitGenerator(self) -> Optional[QV4.Compiler.JSUnitGenerator]:
    """
    Reads Qt's data member 'QV4::Compiler::JSUnitGenerator *
    QV4::Compiler::Codegen::jsUnitGenerator'.
    """
    #  reads the data member QV4::Compiler::JSUnitGenerator *
    #      QV4::Compiler::Codegen::jsUnitGenerator
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen15jsUnitGenerator',
    )
    return QV4.Compiler.JSUnitGenerator._cuteAt(address)

  @bytecodeGenerator.GET
  def _getBytecodeGenerator(self) -> Optional[QV4.Moth.BytecodeGenerator]:
    """
    Reads Qt's data member 'QV4::Compiler::Codegen::BytecodeGenerator *
    QV4::Compiler::Codegen::bytecodeGenerator'.
    """
    #  reads the data member BytecodeGenerator *
    #      QV4::Compiler::Codegen::bytecodeGenerator
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen17bytecodeGenerator',
    )
    return QV4.Moth.BytecodeGenerator._cuteAt(address)

  @_returnLabel.GET
  def _getReturnLabel(self) -> Optional[QV4.Moth.BytecodeGenerator.Label]:
    """
    Reads Qt's data member 'QV4::Moth::BytecodeGenerator::Label *
    QV4::Compiler::Codegen::_returnLabel'.
    """
    #  reads the data member Moth::BytecodeGenerator::Label *
    #      QV4::Compiler::Codegen::_returnLabel
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen12_returnLabel',
    )
    return QV4.Moth.BytecodeGenerator.Label._cuteAt(address)

  @_strictMode.GET
  def _getStrictMode(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Codegen::_strictMode'.
    """
    #  reads the data member bool QV4::Compiler::Codegen::_strictMode
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen11_strictMode',
    )

  @useFastLookups.GET
  def _getUseFastLookups(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Codegen::useFastLookups'.
    """
    #  reads the data member bool QV4::Compiler::Codegen::useFastLookups
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen14useFastLookups',
    )

  @requiresReturnValue.GET
  def _getRequiresReturnValue(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Codegen::requiresReturnValue'.
    """
    #  reads the data member bool QV4::Compiler::Codegen::requiresReturnValue
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen19requiresReturnValue',
    )

  @insideSwitch.GET
  def _getInsideSwitch(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Codegen::insideSwitch'.
    """
    #  reads the data member bool QV4::Compiler::Codegen::insideSwitch
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen12insideSwitch',
    )

  @inFormalParameterList.GET
  def _getInFormalParameterList(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Codegen::inFormalParameterList'.
    """
    #  reads the data member bool
    #      QV4::Compiler::Codegen::inFormalParameterList
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen21inFormalParameterList',
    )

  @functionEndsWithReturn.GET
  def _getFunctionEndsWithReturn(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Codegen::functionEndsWithReturn'.
    """
    #  reads the data member bool
    #      QV4::Compiler::Codegen::functionEndsWithReturn
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen22functionEndsWithReturn',
    )

  @_tailCallsAreAllowed.GET
  def _getTailCallsAreAllowed(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Codegen::_tailCallsAreAllowed'.
    """
    #  reads the data member bool
    #      QV4::Compiler::Codegen::_tailCallsAreAllowed
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen20_tailCallsAreAllowed',
    )

  @storeSourceLocations.GET
  def _getStoreSourceLocations(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Codegen::storeSourceLocations'.
    """
    #  reads the data member bool
    #      QV4::Compiler::Codegen::storeSourceLocations
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen20storeSourceLocations',
    )

  @m_seenOptionalChainNodes.GET
  def _getM_seenOptionalChainNodes(self) -> QSet[QQmlJS.AST.Node]:
    """
    Reads Qt's data member 'QSet<QQmlJS::AST::Node *>
    QV4::Compiler::Codegen::m_seenOptionalChainNodes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::Compiler::Codegen. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QQmlJS::AST::Node *>
    #      QV4::Compiler::Codegen::m_seenOptionalChainNodes
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen24m_seenOptionalChainNodes',
    )
    return QSet[QQmlJS.AST.Node]._cuteInside(address, self)

  @m_optionalChainsStates.GET
  def _getM_optionalChainsStates(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Compiler::Codegen::OptionalChainStates *
    QV4::Compiler::Codegen::m_optionalChainsStates'.
    """
    #  reads the data member OptionalChainStates *
    #      QV4::Compiler::Codegen::m_optionalChainsStates
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen22m_optionalChainsStates',
    )

  @controlFlow.GET
  def _getControlFlow(self) -> Optional[QV4.Compiler.ControlFlow]:
    """
    Reads Qt's data member 'QV4::Compiler::ControlFlow *
    QV4::Compiler::Codegen::controlFlow'.
    """
    #  reads the data member ControlFlow *
    #      QV4::Compiler::Codegen::controlFlow
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen11controlFlow',
    )
    return QV4.Compiler.ControlFlow._cuteAt(address)

  @_fileNameIsUrl.GET
  def _getFileNameIsUrl(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Codegen::_fileNameIsUrl'.
    """
    #  reads the data member bool QV4::Compiler::Codegen::_fileNameIsUrl
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen14_fileNameIsUrl',
    )

  @_errorType.GET
  def _getErrorType(self) -> ErrorType:
    """
    Reads Qt's data member 'QV4::Compiler::Codegen::ErrorType
    QV4::Compiler::Codegen::_errorType'.
    """
    #  reads the data member ErrorType QV4::Compiler::Codegen::_errorType
    return Codegen.ErrorType(self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen10_errorType',
    ))

  @_error.GET
  def _getError(self) -> QQmlJS.DiagnosticMessage:
    """
    Reads Qt's data member 'QQmlJS::DiagnosticMessage
    QV4::Compiler::Codegen::_error' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::Compiler::Codegen. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::DiagnosticMessage
    #      QV4::Compiler::Codegen::_error
    address = self.uglySide.call('ritual_get_3QV48Compiler7Codegen6_error')
    return QQmlJS.DiagnosticMessage._cuteInside(address, self)

  @_interface.GET
  def _getInterface(self) -> Optional[QV4.Compiler.CodegenWarningInterface]:
    """
    Reads Qt's data member 'QV4::Compiler::CodegenWarningInterface *
    QV4::Compiler::Codegen::_interface'.
    """
    #  reads the data member CodegenWarningInterface *
    #      QV4::Compiler::Codegen::_interface
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Codegen10_interface',
    )
    return QV4.Compiler.CodegenWarningInterface._cuteAt(address)

  def errorType(self) -> ErrorType:
    """
    Calls Qt's 'ErrorType QV4::Compiler::Codegen::errorType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#errorType

    Returns
    -------

    ErrorType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ErrorType(number)' gives.
    """
    #  ErrorType QV4::Compiler::Codegen::errorType() const
    return Codegen.ErrorType(self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Codegen9errorTypeEv',
    ))

  def hasError(self) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::hasError() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#hasError
    """
    #  bool QV4::Compiler::Codegen::hasError() const
    return self.uglySide.call('ritual_ZNK3QV48Compiler7Codegen8hasErrorEv')

  def error(self) -> QQmlJS.DiagnosticMessage:
    """
    Calls Qt's 'QQmlJS::DiagnosticMessage QV4::Compiler::Codegen::error()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#error

    Returns
    -------

    QQmlJS.DiagnosticMessage
      A new cute QQmlJS::DiagnosticMessage around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlJS::DiagnosticMessage QV4::Compiler::Codegen::error() const
    address = self.uglySide.call('ritual_ZNK3QV48Compiler7Codegen5errorEv')
    return QQmlJS.DiagnosticMessage._cuteOwning(address)

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QV4::Compiler::Codegen::url() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QV4::Compiler::Codegen::url() const
    address = self.uglySide.call('ritual_ZNK3QV48Compiler7Codegen3urlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def currentContext(self) -> Optional[QV4.Compiler.Context]:
    """
    Calls Qt's 'Context *QV4::Compiler::Codegen::currentContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#currentContext

    Returns
    -------

    Optional[QV4.Compiler.Context]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Context *QV4::Compiler::Codegen::currentContext() const
    address = self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Codegen14currentContextEv',
    )
    return QV4.Compiler.Context._cuteAt(address)

  def generator(self) -> Optional[QV4.Moth.BytecodeGenerator]:
    """
    Calls Qt's 'BytecodeGenerator *QV4::Compiler::Codegen::generator()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#generator

    Returns
    -------

    Optional[QV4.Moth.BytecodeGenerator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  BytecodeGenerator *QV4::Compiler::Codegen::generator() const
    address = self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Codegen9generatorEv',
    )
    return QV4.Moth.BytecodeGenerator._cuteAt(address)

  def module(self) -> Optional[QV4.Compiler.Module]:
    """
    Calls Qt's 'Module *QV4::Compiler::Codegen::module() const'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#module

    Returns
    -------

    Optional[QV4.Compiler.Module]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Module *QV4::Compiler::Codegen::module() const
    address = self.uglySide.call('ritual_ZNK3QV48Compiler7Codegen6moduleEv')
    return QV4.Compiler.Module._cuteAt(address)

  def exprResult(self) -> Reference:
    """
    Calls Qt's 'Reference QV4::Compiler::Codegen::exprResult() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#exprResult

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference QV4::Compiler::Codegen::exprResult() const
    address = self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Codegen10exprResultEv',
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  def currentExpr(self) -> Result:
    """
    Calls Qt's 'const Result &QV4::Compiler::Codegen::currentExpr() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#currentExpr

    Returns
    -------

    Result
      A new cute QV4::Compiler::Codegen::Result around the copy Qt gave back.
      Python owns it.
    """
    #  const Result &QV4::Compiler::Codegen::currentExpr() const
    address = self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Codegen11currentExprEv',
    )
    return QV4.Compiler.Codegen.Result._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_volatileMemoryLocations.SET
  def _setVolatileMemoryLocations(
      self,
      value: VolatileMemoryLocations,
  ) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Codegen::VolatileMemoryLocations
    QV4::Compiler::Codegen::_volatileMemoryLocations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.Compiler.Codegen.VolatileMemoryLocations):
      raise TypeException(
          '_volatileMemoryLocations', value, QV4.Compiler.Codegen.VolatileMemoryLocations)
    #  writes the data member VolatileMemoryLocations
    #      QV4::Compiler::Codegen::_volatileMemoryLocations
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen24_volatileMemoryLocations',
        self._valueOf(value),
    )

  @_module.SET
  def _setModule(self, value: QV4.Compiler.Module) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Module *
    QV4::Compiler::Codegen::_module'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.Module, NoneType)):
      raise TypeException('_module', value, QV4.Compiler.Module, NoneType)
    #  writes the data member Module * QV4::Compiler::Codegen::_module
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen7_module', self._addressOf(value),
    )

  @_returnAddress.SET
  def _setReturnAddress(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Compiler::Codegen::_returnAddress'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_returnAddress', value, int)
    #  writes the data member int QV4::Compiler::Codegen::_returnAddress
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen14_returnAddress', value,
    )

  @_context.SET
  def _setContext(self, value: QV4.Compiler.Context) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Codegen::_context'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.Context, NoneType)):
      raise TypeException('_context', value, QV4.Compiler.Context, NoneType)
    #  writes the data member Context * QV4::Compiler::Codegen::_context
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen8_context', self._addressOf(value),
    )

  @_functionContext.SET
  def _setFunctionContext(self, value: QV4.Compiler.Context) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Codegen::_functionContext'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.Context, NoneType)):
      raise TypeException(
          '_functionContext', value, QV4.Compiler.Context, NoneType)
    #  writes the data member Context *
    #      QV4::Compiler::Codegen::_functionContext
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen16_functionContext',
        self._addressOf(value),
    )

  @_labelledStatement.SET
  def _setLabelledStatement(
      self,
      value: QQmlJS.AST.LabelledStatement,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::LabelledStatement *
    QV4::Compiler::Codegen::_labelledStatement'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.LabelledStatement, NoneType)):
      raise TypeException(
          '_labelledStatement', value, QQmlJS.AST.LabelledStatement, NoneType)
    #  writes the data member QQmlJS::AST::LabelledStatement *
    #      QV4::Compiler::Codegen::_labelledStatement
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen18_labelledStatement',
        self._addressOf(value),
    )

  @jsUnitGenerator.SET
  def _setJsUnitGenerator(self, value: QV4.Compiler.JSUnitGenerator) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::JSUnitGenerator *
    QV4::Compiler::Codegen::jsUnitGenerator'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.JSUnitGenerator, NoneType)):
      raise TypeException(
          'jsUnitGenerator', value, QV4.Compiler.JSUnitGenerator, NoneType)
    #  writes the data member QV4::Compiler::JSUnitGenerator *
    #      QV4::Compiler::Codegen::jsUnitGenerator
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen15jsUnitGenerator',
        self._addressOf(value),
    )

  @_returnLabel.SET
  def _setReturnLabel(self, value: QV4.Moth.BytecodeGenerator.Label) -> None:
    """
    Writes Qt's data member 'QV4::Moth::BytecodeGenerator::Label *
    QV4::Compiler::Codegen::_returnLabel'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Moth.BytecodeGenerator.Label, NoneType)):
      raise TypeException(
          '_returnLabel', value, QV4.Moth.BytecodeGenerator.Label, NoneType)
    #  writes the data member Moth::BytecodeGenerator::Label *
    #      QV4::Compiler::Codegen::_returnLabel
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen12_returnLabel',
        self._addressOf(value),
    )

  @_strictMode.SET
  def _setStrictMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Codegen::_strictMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_strictMode', value, bool)
    #  writes the data member bool QV4::Compiler::Codegen::_strictMode
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen11_strictMode', value,
    )

  @useFastLookups.SET
  def _setUseFastLookups(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Codegen::useFastLookups'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('useFastLookups', value, bool)
    #  writes the data member bool QV4::Compiler::Codegen::useFastLookups
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen14useFastLookups', value,
    )

  @requiresReturnValue.SET
  def _setRequiresReturnValue(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Codegen::requiresReturnValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requiresReturnValue', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Codegen::requiresReturnValue
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen19requiresReturnValue', value,
    )

  @insideSwitch.SET
  def _setInsideSwitch(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Codegen::insideSwitch'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('insideSwitch', value, bool)
    #  writes the data member bool QV4::Compiler::Codegen::insideSwitch
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen12insideSwitch', value,
    )

  @inFormalParameterList.SET
  def _setInFormalParameterList(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Codegen::inFormalParameterList'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inFormalParameterList', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Codegen::inFormalParameterList
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen21inFormalParameterList', value,
    )

  @functionEndsWithReturn.SET
  def _setFunctionEndsWithReturn(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Codegen::functionEndsWithReturn'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('functionEndsWithReturn', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Codegen::functionEndsWithReturn
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen22functionEndsWithReturn', value,
    )

  @_tailCallsAreAllowed.SET
  def _setTailCallsAreAllowed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Codegen::_tailCallsAreAllowed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_tailCallsAreAllowed', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Codegen::_tailCallsAreAllowed
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen20_tailCallsAreAllowed', value,
    )

  @storeSourceLocations.SET
  def _setStoreSourceLocations(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Codegen::storeSourceLocations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('storeSourceLocations', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Codegen::storeSourceLocations
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen20storeSourceLocations', value,
    )

  @m_seenOptionalChainNodes.SET
  def _setM_seenOptionalChainNodes(
      self,
      value: QSet[QQmlJS.AST.Node],
  ) -> None:
    """
    Writes Qt's data member 'QSet<QQmlJS::AST::Node *>
    QV4::Compiler::Codegen::m_seenOptionalChainNodes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[QQmlJS.AST.Node](value)
    if not isinstance(value, QSet[QQmlJS.AST.Node]):
      raise TypeException(
          'm_seenOptionalChainNodes', value, QSet[QQmlJS.AST.Node])
    #  writes the data member QSet<QQmlJS::AST::Node *>
    #      QV4::Compiler::Codegen::m_seenOptionalChainNodes
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen24m_seenOptionalChainNodes',
        self._valueOf(value),
    )

  @controlFlow.SET
  def _setControlFlow(self, value: QV4.Compiler.ControlFlow) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::ControlFlow *
    QV4::Compiler::Codegen::controlFlow'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.ControlFlow, NoneType)):
      raise TypeException(
          'controlFlow', value, QV4.Compiler.ControlFlow, NoneType)
    #  writes the data member ControlFlow *
    #      QV4::Compiler::Codegen::controlFlow
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen11controlFlow',
        self._addressOf(value),
    )

  @_fileNameIsUrl.SET
  def _setFileNameIsUrl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Codegen::_fileNameIsUrl'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('_fileNameIsUrl', value, bool)
    #  writes the data member bool QV4::Compiler::Codegen::_fileNameIsUrl
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen14_fileNameIsUrl', value,
    )

  @_errorType.SET
  def _setErrorType(self, value: ErrorType) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Codegen::ErrorType
    QV4::Compiler::Codegen::_errorType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Codegen.ErrorType):
      raise TypeException('_errorType', value, Codegen.ErrorType)
    #  writes the data member ErrorType QV4::Compiler::Codegen::_errorType
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen10_errorType', value.value,
    )

  @_error.SET
  def _setError(self, value: QQmlJS.DiagnosticMessage) -> None:
    """
    Writes Qt's data member 'QQmlJS::DiagnosticMessage
    QV4::Compiler::Codegen::_error'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.DiagnosticMessage):
      raise TypeException('_error', value, QQmlJS.DiagnosticMessage)
    #  writes the data member QQmlJS::DiagnosticMessage
    #      QV4::Compiler::Codegen::_error
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen6_error', self._valueOf(value),
    )

  @_interface.SET
  def _setInterface(
      self,
      value: QV4.Compiler.CodegenWarningInterface,
  ) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::CodegenWarningInterface *
    QV4::Compiler::Codegen::_interface'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.CodegenWarningInterface, NoneType)):
      raise TypeException(
          '_interface', value, QV4.Compiler.CodegenWarningInterface, NoneType)
    #  writes the data member CodegenWarningInterface *
    #      QV4::Compiler::Codegen::_interface
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Codegen10_interface',
        self._addressOf(value),
    )

  @overload(bool)
  def setUseFastLookups(self, b: bool) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::setUseFastLookups(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#setUseFastLookups

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QV4::Compiler::Codegen::setUseFastLookups(bool b)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen17setUseFastLookupsEb', b,
    )

  @overload(Reference)
  def setExprResult(self, result: Reference) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::setExprResult(const Reference
    &result)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#setExprResult

    Parameters
    ----------

    result : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.
    """
    #  void QV4::Compiler::Codegen::setExprResult(const Reference &result)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen13setExprResultERKNS1_9ReferenceE',
        self._valueOf(result),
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
      WAIT['QV4.Compiler.JSUnitGenerator'], bool,
      WAIT['QV4.Compiler.CodegenWarningInterface'],
  )
  @overload(WAIT['QV4.Compiler.JSUnitGenerator'], bool, NoneType)
  @overload(NoneType, bool, WAIT['QV4.Compiler.CodegenWarningInterface'])
  @overload(NoneType, bool, NoneType)
  @overload(
      WAIT['QV4.Compiler.JSUnitGenerator'], bool,
      WAIT['QV4.Compiler.CodegenWarningInterface'], bool,
  )
  @overload(WAIT['QV4.Compiler.JSUnitGenerator'], bool, NoneType, bool)
  @overload(
      NoneType, bool, WAIT['QV4.Compiler.CodegenWarningInterface'], bool,
  )
  @overload(NoneType, bool, NoneType, bool)
  def __init__(
      self,
      jsUnitGenerator: Optional[QV4.Compiler.JSUnitGenerator],
      strict: bool,
      iface: Optional[QV4.Compiler.CodegenWarningInterface],
      storeSourceLocations: bool = False,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::Compiler::Codegen::Codegen(QV4::Compiler::JSUnitGenerator
    *jsUnitGenerator, bool strict, CodegenWarningInterface *iface, bool
    storeSourceLocations)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#Codegen

    Parameters
    ----------

    jsUnitGenerator : Optional[QV4.Compiler.JSUnitGenerator]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    strict : bool
      Passed on as it is.

    iface : Optional[QV4.Compiler.CodegenWarningInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    storeSourceLocations : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  QV4::Compiler::Codegen::Codegen(QV4::Compiler::JSUnitGenerator
    #      *jsUnitGenerator, bool strict, CodegenWarningInterface *iface,
    #      bool storeSourceLocations)
    self._noteCreation(Codegen, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV48Compiler7CodegenC1EPNS0_15JSUnitGeneratorEbPNS0_23Co'
        'degenWarningInterfaceEb',
        self._addressOf(jsUnitGenerator), strict, self._addressOf(iface),
        storeSourceLocations,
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

  @overload(str, WAIT['QQmlJS.AST.Program'], WAIT['QV4.Compiler.Module'])
  @overload(str, WAIT['QQmlJS.AST.Program'], NoneType)
  @overload(str, NoneType, WAIT['QV4.Compiler.Module'])
  @overload(str, NoneType, NoneType)
  @overload(
      str, WAIT['QQmlJS.AST.Program'], WAIT['QV4.Compiler.Module'],
      QV4.Compiler.ContextType,
  )
  @overload(
      str, WAIT['QQmlJS.AST.Program'], NoneType, QV4.Compiler.ContextType,
  )
  @overload(
      str, NoneType, WAIT['QV4.Compiler.Module'], QV4.Compiler.ContextType,
  )
  @overload(str, NoneType, NoneType, QV4.Compiler.ContextType)
  def generateFromProgram(
      self,
      sourceCode: str,
      ast: Optional[QQmlJS.AST.Program],
      module: Optional[QV4.Compiler.Module],
      contextType: QV4.Compiler.ContextType = (
          QV4.Compiler.ContextType.Global),
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::generateFromProgram(const
    QString &sourceCode, QQmlJS::AST::Program *ast, Module *module,
    ContextType contextType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#generateFromProgram

    Parameters
    ----------

    sourceCode : str
      Passed on as it is: a QString is made of it for the call.

    ast : Optional[QQmlJS.AST.Program]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    module : Optional[QV4.Compiler.Module]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    contextType : QV4.Compiler.ContextType
      Passed on as its number. May be left out, as in Qt: it is then
      QV4.Compiler.ContextType.Global.
    """
    #  void QV4::Compiler::Codegen::generateFromProgram(const QString
    #      &sourceCode, QQmlJS::AST::Program *ast, Module *module,
    #      ContextType contextType)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen19generateFromProgramERK7QStringPN6Q'
        'QmlJS3AST7ProgramEPNS0_6ModuleENS0_11ContextTypeE',
        sourceCode, self._addressOf(ast), self._addressOf(module),
        contextType.value,
    )

  @overload(str, WAIT['QQmlJS.AST.ESModule'], WAIT['QV4.Compiler.Module'])
  @overload(str, WAIT['QQmlJS.AST.ESModule'], NoneType)
  @overload(str, NoneType, WAIT['QV4.Compiler.Module'])
  @overload(str, NoneType, NoneType)
  def generateFromModule(
      self,
      sourceCode: str,
      ast: Optional[QQmlJS.AST.ESModule],
      module: Optional[QV4.Compiler.Module],
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::generateFromModule(const QString
    &sourceCode, QQmlJS::AST::ESModule *ast, Module *module)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#generateFromModule

    Parameters
    ----------

    sourceCode : str
      Passed on as it is: a QString is made of it for the call.

    ast : Optional[QQmlJS.AST.ESModule]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    module : Optional[QV4.Compiler.Module]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::generateFromModule(const QString
    #      &sourceCode, QQmlJS::AST::ESModule *ast, Module *module)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen18generateFromModuleERK7QStringPN6QQ'
        'mlJS3AST8ESModuleEPNS0_6ModuleE',
        sourceCode, self._addressOf(ast), self._addressOf(module),
    )

  @overload(WAIT['QV4.Value'], WAIT['QV4.Compiler.Module'])
  @overload(WAIT['QV4.Value'], NoneType)
  def generateFromModule(
      self,
      value: QV4.Value,
      module: Optional[QV4.Compiler.Module],
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::generateFromModule(const Value
    &value, Module *module)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#generateFromModule

    Parameters
    ----------

    value : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.

    module : Optional[QV4.Compiler.Module]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::generateFromModule(const Value &value,
    #      Module *module)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen18generateFromModuleERKNS_5ValueEPNS'
        '0_6ModuleE',
        self._valueOf(value), self._addressOf(module),
    )

  @overload(WAIT['QQmlJS.AST.Node'])
  @overload(NoneType)
  def enterContext(self, node: Optional[QQmlJS.AST.Node]) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::enterContext(QQmlJS::AST::Node
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#enterContext

    Parameters
    ----------

    node : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::enterContext(QQmlJS::AST::Node *node)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen12enterContextEPN6QQmlJS3AST4NodeE',
        self._addressOf(node),
    )

  def leaveContext(self) -> int:
    """
    Calls Qt's 'int QV4::Compiler::Codegen::leaveContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#leaveContext
    """
    #  int QV4::Compiler::Codegen::leaveContext()
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen12leaveContextEv',
    )

  @overload(WAIT['QQmlJS.AST.Node'])
  @overload(NoneType)
  def enterBlock(
      self,
      node: Optional[QQmlJS.AST.Node],
  ) -> Optional[QV4.Compiler.Context]:
    """
    Calls Qt's 'Context *QV4::Compiler::Codegen::enterBlock(QQmlJS::AST::Node
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#enterBlock

    Parameters
    ----------

    node : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QV4.Compiler.Context]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Context *QV4::Compiler::Codegen::enterBlock(QQmlJS::AST::Node *node)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen10enterBlockEPN6QQmlJS3AST4NodeE',
        self._addressOf(node),
    )
    return QV4.Compiler.Context._cuteAt(address)

  def leaveBlock(self) -> int:
    """
    Calls Qt's 'int QV4::Compiler::Codegen::leaveBlock()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#leaveBlock
    """
    #  int QV4::Compiler::Codegen::leaveBlock()
    return self.uglySide.call('ritual_ZN3QV48Compiler7Codegen10leaveBlockEv')

  @overload(UnaryOperation, Reference)
  def unop(self, op: UnaryOperation, expr: Reference) -> Reference:
    """
    Calls Qt's 'Reference QV4::Compiler::Codegen::unop(UnaryOperation op,
    const Reference &expr)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#unop

    Parameters
    ----------

    op : UnaryOperation
      Passed on as its number.

    expr : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference QV4::Compiler::Codegen::unop(UnaryOperation op, const
    #      Reference &expr)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen4unopENS1_14UnaryOperationERKNS1_9Re'
        'ferenceE',
        op.value, self._valueOf(expr),
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  def addCJump(self) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::addCJump()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#addCJump
    """
    #  void QV4::Compiler::Codegen::addCJump()
    self.uglySide.call('ritual_ZN3QV48Compiler7Codegen8addCJumpEv')

  @overload(str)
  def registerString(self, name: str) -> int:
    """
    Calls Qt's 'int QV4::Compiler::Codegen::registerString(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#registerString

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QV4::Compiler::Codegen::registerString(const QString &name)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen14registerStringERK7QString', name,
    )

  @overload(int)
  def registerConstant(self, v: int) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::Codegen::registerConstant(QV4::ReturnedValue v)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#registerConstant

    Parameters
    ----------

    v : int
      Passed on as it is.
    """
    #  int QV4::Compiler::Codegen::registerConstant(QV4::ReturnedValue v)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen16registerConstantEy', v,
    )

  @overload(int, QV4.Compiler.JSUnitGenerator.LookupMode)
  def registerGetterLookup(
      self,
      nameIndex: int,
      mode: QV4.Compiler.JSUnitGenerator.LookupMode,
  ) -> int:
    """
    Calls Qt's 'int QV4::Compiler::Codegen::registerGetterLookup(int
    nameIndex, JSUnitGenerator::LookupMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#registerGetterLookup

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    mode : QV4.Compiler.JSUnitGenerator.LookupMode
      Passed on as its number.
    """
    #  int QV4::Compiler::Codegen::registerGetterLookup(int nameIndex,
    #      JSUnitGenerator::LookupMode mode)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen20registerGetterLookupEiNS0_15JSUnit'
        'Generator10LookupModeE',
        nameIndex, mode.value,
    )

  @overload(int)
  def registerSetterLookup(self, nameIndex: int) -> int:
    """
    Calls Qt's 'int QV4::Compiler::Codegen::registerSetterLookup(int
    nameIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#registerSetterLookup

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.
    """
    #  int QV4::Compiler::Codegen::registerSetterLookup(int nameIndex)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen20registerSetterLookupEi', nameIndex,
    )

  @overload(int, QV4.Compiler.JSUnitGenerator.LookupMode)
  def registerGlobalGetterLookup(
      self,
      nameIndex: int,
      mode: QV4.Compiler.JSUnitGenerator.LookupMode,
  ) -> int:
    """
    Calls Qt's 'int QV4::Compiler::Codegen::registerGlobalGetterLookup(int
    nameIndex, JSUnitGenerator::LookupMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    mode : QV4.Compiler.JSUnitGenerator.LookupMode
      Passed on as its number.
    """
    #  int QV4::Compiler::Codegen::registerGlobalGetterLookup(int nameIndex,
    #      JSUnitGenerator::LookupMode mode)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen26registerGlobalGetterLookupEiNS0_15'
        'JSUnitGenerator10LookupModeE',
        nameIndex, mode.value,
    )

  @overload(int, QV4.Compiler.JSUnitGenerator.LookupMode)
  def registerQmlContextPropertyGetterLookup(
      self,
      nameIndex: int,
      mode: QV4.Compiler.JSUnitGenerator.LookupMode,
  ) -> int:
    """
    Calls Qt's 'int
    QV4::Compiler::Codegen::registerQmlContextPropertyGetterLookup(int
    nameIndex, JSUnitGenerator::LookupMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    mode : QV4.Compiler.JSUnitGenerator.LookupMode
      Passed on as its number.
    """
    #  int QV4::Compiler::Codegen::registerQmlContextPropertyGetterLookup(int
    #      nameIndex, JSUnitGenerator::LookupMode mode)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen38registerQmlContextPropertyGetterLo'
        'okupEiNS0_15JSUnitGenerator10LookupModeE',
        nameIndex, mode.value,
    )

  @overload(
      str, WAIT['QQmlJS.AST.Node'], WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'],
  )
  @overload(
      str, WAIT['QQmlJS.AST.Node'], WAIT['QQmlJS.AST.FormalParameterList'],
      NoneType,
  )
  @overload(
      str, WAIT['QQmlJS.AST.Node'], NoneType,
      WAIT['QQmlJS.AST.StatementList'],
  )
  @overload(str, WAIT['QQmlJS.AST.Node'], NoneType, NoneType)
  @overload(
      str, NoneType, WAIT['QQmlJS.AST.FormalParameterList'],
      WAIT['QQmlJS.AST.StatementList'],
  )
  @overload(str, NoneType, WAIT['QQmlJS.AST.FormalParameterList'], NoneType)
  @overload(str, NoneType, NoneType, WAIT['QQmlJS.AST.StatementList'])
  @overload(str, NoneType, NoneType, NoneType)
  def defineFunction(
      self,
      name: str,
      ast: Optional[QQmlJS.AST.Node],
      formals: Optional[QQmlJS.AST.FormalParameterList],
      body: Optional[QQmlJS.AST.StatementList],
  ) -> int:
    """
    Calls Qt's 'int QV4::Compiler::Codegen::defineFunction(const QString
    &name, QQmlJS::AST::Node *ast, QQmlJS::AST::FormalParameterList *formals,
    QQmlJS::AST::StatementList *body)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#defineFunction

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    ast : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    formals : Optional[QQmlJS.AST.FormalParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    body : Optional[QQmlJS.AST.StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QV4::Compiler::Codegen::defineFunction(const QString &name,
    #      QQmlJS::AST::Node *ast, QQmlJS::AST::FormalParameterList *formals,
    #      QQmlJS::AST::StatementList *body)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen14defineFunctionERK7QStringPN6QQmlJS'
        '3AST4NodeEPNS6_19FormalParameterListEPNS6_13StatementListE',
        name, self._addressOf(ast), self._addressOf(formals),
        self._addressOf(body),
    )

  @overload(WAIT['QQmlJS.AST.Statement'])
  @overload(NoneType)
  def statement(self, ast: Optional[QQmlJS.AST.Statement]) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::statement(QQmlJS::AST::Statement
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#statement

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Statement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::statement(QQmlJS::AST::Statement *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen9statementEPN6QQmlJS3AST9StatementE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.ExpressionNode'])
  def statement(self, ast: Optional[QQmlJS.AST.ExpressionNode]) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::statement(QQmlJS::AST::ExpressionNode *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#statement

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::statement(QQmlJS::AST::ExpressionNode
    #      *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen9statementEPN6QQmlJS3AST14Expression'
        'NodeE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType)
  @overload(WAIT['QQmlJS.AST.ExpressionNode'], str)
  @overload(NoneType, str)
  def expression(
      self,
      ast: Optional[QQmlJS.AST.ExpressionNode],
      name: str = '',
  ) -> Reference:
    """
    Calls Qt's 'Reference
    QV4::Compiler::Codegen::expression(QQmlJS::AST::ExpressionNode *ast,
    const QString &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#expression

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference
    #      QV4::Compiler::Codegen::expression(QQmlJS::AST::ExpressionNode
    #      *ast, const QString &name)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen10expressionEPN6QQmlJS3AST14Expressi'
        'onNodeERK7QString',
        self._addressOf(ast), name,
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(WAIT['QQmlJS.AST.Node'])
  @overload(NoneType)
  def accept(self, node: Optional[QQmlJS.AST.Node]) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::accept(QQmlJS::AST::Node
    *node)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#accept

    Parameters
    ----------

    node : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::accept(QQmlJS::AST::Node *node)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen6acceptEPN6QQmlJS3AST4NodeE',
        self._addressOf(node),
    )

  @overload(WAIT['QQmlJS.AST.Program'])
  @overload(NoneType)
  def program(self, ast: Optional[QQmlJS.AST.Program]) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::program(QQmlJS::AST::Program
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#program

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Program]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::program(QQmlJS::AST::Program *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen7programEPN6QQmlJS3AST7ProgramE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.StatementList'])
  @overload(NoneType)
  def statementList(self, ast: Optional[QQmlJS.AST.StatementList]) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::statementList(QQmlJS::AST::StatementList *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#statementList

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::statementList(QQmlJS::AST::StatementList
    #      *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen13statementListEPN6QQmlJS3AST13State'
        'mentListE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.PatternElement'])
  @overload(NoneType)
  def variableDeclaration(
      self,
      ast: Optional[QQmlJS.AST.PatternElement],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::variableDeclaration(QQmlJS::AST::PatternElement
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#variableDeclaration

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::variableDeclaration(QQmlJS::AST::
    #      PatternElement *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen19variableDeclarationEPN6QQmlJS3AST1'
        '4PatternElementE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.VariableDeclarationList'])
  @overload(NoneType)
  def variableDeclarationList(
      self,
      ast: Optional[QQmlJS.AST.VariableDeclarationList],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::variableDeclarationList(QQmlJS::AST::
    VariableDeclarationList *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#variableDeclarationList

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.VariableDeclarationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::variableDeclarationList(QQmlJS::AST::
    #      VariableDeclarationList *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen23variableDeclarationListEPN6QQmlJS3'
        'AST23VariableDeclarationListE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.PatternElement'])
  @overload(NoneType)
  def targetForPatternElement(
      self,
      p: Optional[QQmlJS.AST.PatternElement],
  ) -> Reference:
    """
    Calls Qt's 'Reference
    QV4::Compiler::Codegen::targetForPatternElement(QQmlJS::AST::
    PatternElement *p)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#targetForPatternElement

    Parameters
    ----------

    p : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference
    #      QV4::Compiler::Codegen::targetForPatternElement(QQmlJS::AST::
    #      PatternElement *p)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen23targetForPatternElementEPN6QQmlJS3'
        'AST14PatternElementE',
        self._addressOf(p),
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(WAIT['QQmlJS.AST.PatternElement'], Reference)
  @overload(NoneType, Reference)
  @overload(WAIT['QQmlJS.AST.PatternElement'], Reference, bool)
  @overload(NoneType, Reference, bool)
  def initializeAndDestructureBindingElement(
      self,
      e: Optional[QQmlJS.AST.PatternElement],
      baseRef: Reference,
      isDefinition: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::initializeAndDestructureBindingElement(QQmlJS::
    AST::PatternElement *e, const Reference &baseRef, bool isDefinition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html

    Parameters
    ----------

    e : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    baseRef : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    isDefinition : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QV4::Compiler::Codegen::initializeAndDestructureBindingElement(
    #      QQmlJS::AST::PatternElement *e, const Reference &baseRef, bool
    #      isDefinition)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen38initializeAndDestructureBindingEle'
        'mentEPN6QQmlJS3AST14PatternElementERKNS1_9ReferenceEb',
        self._addressOf(e), self._valueOf(baseRef), isDefinition,
    )

  @overload(Reference, WAIT['QQmlJS.AST.PatternPropertyList'])
  @overload(Reference, NoneType)
  @overload(Reference, WAIT['QQmlJS.AST.PatternPropertyList'], bool)
  @overload(Reference, NoneType, bool)
  def destructurePropertyList(
      self,
      object: Reference,
      bindingList: Optional[QQmlJS.AST.PatternPropertyList],
      isDefinition: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::destructurePropertyList(const
    Reference &object, QQmlJS::AST::PatternPropertyList *bindingList, bool
    isDefinition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#destructurePropertyList

    Parameters
    ----------

    object : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    bindingList : Optional[QQmlJS.AST.PatternPropertyList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isDefinition : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QV4::Compiler::Codegen::destructurePropertyList(const Reference
    #      &object, QQmlJS::AST::PatternPropertyList *bindingList, bool
    #      isDefinition)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen23destructurePropertyListERKNS1_9Ref'
        'erenceEPN6QQmlJS3AST19PatternPropertyListEb',
        self._valueOf(object), self._addressOf(bindingList), isDefinition,
    )

  @overload(Reference, WAIT['QQmlJS.AST.PatternElementList'])
  @overload(Reference, NoneType)
  @overload(Reference, WAIT['QQmlJS.AST.PatternElementList'], bool)
  @overload(Reference, NoneType, bool)
  def destructureElementList(
      self,
      array: Reference,
      bindingList: Optional[QQmlJS.AST.PatternElementList],
      isDefinition: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::destructureElementList(const
    Reference &array, QQmlJS::AST::PatternElementList *bindingList, bool
    isDefinition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#destructureElementList

    Parameters
    ----------

    array : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    bindingList : Optional[QQmlJS.AST.PatternElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isDefinition : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QV4::Compiler::Codegen::destructureElementList(const Reference
    #      &array, QQmlJS::AST::PatternElementList *bindingList, bool
    #      isDefinition)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen22destructureElementListERKNS1_9Refe'
        'renceEPN6QQmlJS3AST18PatternElementListEb',
        self._valueOf(array), self._addressOf(bindingList), isDefinition,
    )

  @overload(WAIT['QQmlJS.AST.Pattern'], Reference)
  @overload(NoneType, Reference)
  def destructurePattern(
      self,
      p: Optional[QQmlJS.AST.Pattern],
      rhs: Reference,
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::destructurePattern(QQmlJS::AST::Pattern *p, const
    Reference &rhs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#destructurePattern

    Parameters
    ----------

    p : Optional[QQmlJS.AST.Pattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rhs : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.
    """
    #  void QV4::Compiler::Codegen::destructurePattern(QQmlJS::AST::Pattern
    #      *p, const Reference &rhs)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen18destructurePatternEPN6QQmlJS3AST7P'
        'atternERKNS1_9ReferenceE',
        self._addressOf(p), self._valueOf(rhs),
    )

  @overload(Reference, WAIT['QQmlJS.AST.PropertyName'])
  @overload(Reference, NoneType)
  def referenceForPropertyName(
      self,
      object: Reference,
      name: Optional[QQmlJS.AST.PropertyName],
  ) -> Reference:
    """
    Calls Qt's 'Reference
    QV4::Compiler::Codegen::referenceForPropertyName(const Codegen::Reference
    &object, QQmlJS::AST::PropertyName *name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#referenceForPropertyName

    Parameters
    ----------

    object : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    name : Optional[QQmlJS.AST.PropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference QV4::Compiler::Codegen::referenceForPropertyName(const
    #      Codegen::Reference &object, QQmlJS::AST::PropertyName *name)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen24referenceForPropertyNameERKNS1_9Re'
        'ferenceEPN6QQmlJS3AST12PropertyNameE',
        self._valueOf(object), self._addressOf(name),
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(Reference)
  def emitReturn(self, expr: Reference) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::emitReturn(const Reference
    &expr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#emitReturn

    Parameters
    ----------

    expr : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.
    """
    #  void QV4::Compiler::Codegen::emitReturn(const Reference &expr)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen10emitReturnERKNS1_9ReferenceE',
        self._valueOf(expr),
    )

  @overload(WAIT['QQmlJS.AST.ArgumentList'])
  @overload(NoneType)
  def visit(self, ast: Optional[QQmlJS.AST.ArgumentList]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ArgumentList
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ArgumentList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ArgumentList *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12ArgumentListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12Argument'
          'ListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CaseBlock'])
  def visit(self, ast: Optional[QQmlJS.AST.CaseBlock]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CaseBlock
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseBlock]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CaseBlock *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST9CaseBlockE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST9CaseBlock'
          'E')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CaseClause'])
  def visit(self, ast: Optional[QQmlJS.AST.CaseClause]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CaseClause
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CaseClause *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST10CaseClauseE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST10CaseClau'
          'seE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CaseClauses'])
  def visit(self, ast: Optional[QQmlJS.AST.CaseClauses]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CaseClauses
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CaseClauses]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CaseClauses *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST11CaseClausesE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST11CaseClau'
          'sesE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Catch'])
  def visit(self, ast: Optional[QQmlJS.AST.Catch]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Catch *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Catch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Catch *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST5CatchE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST5CatchE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.DefaultClause'])
  def visit(self, ast: Optional[QQmlJS.AST.DefaultClause]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::DefaultClause
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DefaultClause]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::DefaultClause *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13DefaultClauseE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13DefaultC'
          'lauseE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Elision'])
  def visit(self, ast: Optional[QQmlJS.AST.Elision]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Elision
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Elision]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Elision *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST7ElisionE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST7ElisionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Finally'])
  def visit(self, ast: Optional[QQmlJS.AST.Finally]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Finally
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Finally]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Finally *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST7FinallyE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST7FinallyE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.FormalParameterList'])
  def visit(self, ast: Optional[QQmlJS.AST.FormalParameterList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::FormalParameterList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FormalParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::FormalParameterList
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19FormalParamete'
        'rListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19FormalPa'
          'rameterListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Program'])
  def visit(self, ast: Optional[QQmlJS.AST.Program]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Program
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Program]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Program *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST7ProgramE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST7ProgramE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.StatementList'])
  def visit(self, ast: Optional[QQmlJS.AST.StatementList]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::StatementList
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.StatementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::StatementList *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13StatementListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13Statemen'
          'tListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiArrayMemberList'])
  def visit(self, ast: Optional[QQmlJS.AST.UiArrayMemberList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiArrayMemberList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiArrayMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiArrayMemberList
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17UiArrayMemberL'
        'istE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17UiArrayM'
          'emberListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiImport'])
  def visit(self, ast: Optional[QQmlJS.AST.UiImport]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiImport
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiImport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiImport *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST8UiImportE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST8UiImportE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiHeaderItemList'])
  def visit(self, ast: Optional[QQmlJS.AST.UiHeaderItemList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiHeaderItemList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiHeaderItemList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiHeaderItemList *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16UiHeaderItemLi'
        'stE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16UiHeader'
          'ItemListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiPragmaValueList'])
  def visit(self, ast: Optional[QQmlJS.AST.UiPragmaValueList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiPragmaValueList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiPragmaValueList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiPragmaValueList
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17UiPragmaValueL'
        'istE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17UiPragma'
          'ValueListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiPragma'])
  def visit(self, ast: Optional[QQmlJS.AST.UiPragma]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiPragma
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiPragma]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiPragma *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST8UiPragmaE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST8UiPragmaE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiObjectInitializer'])
  def visit(self, ast: Optional[QQmlJS.AST.UiObjectInitializer]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectInitializer *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectInitializer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectInitializer
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19UiObjectInitia'
        'lizerE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19UiObject'
          'InitializerE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiObjectMemberList'])
  def visit(self, ast: Optional[QQmlJS.AST.UiObjectMemberList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectMemberList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectMemberList
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18UiObjectMember'
        'ListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18UiObject'
          'MemberListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiParameterList'])
  def visit(self, ast: Optional[QQmlJS.AST.UiParameterList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiParameterList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiParameterList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiParameterList *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiParameterLis'
        'tE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiParame'
          'terListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiProgram'])
  def visit(self, ast: Optional[QQmlJS.AST.UiProgram]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiProgram
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiProgram]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiProgram *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST9UiProgramE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST9UiProgram'
          'E')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiQualifiedId'])
  def visit(self, ast: Optional[QQmlJS.AST.UiQualifiedId]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiQualifiedId
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiQualifiedId]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiQualifiedId *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13UiQualifiedIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13UiQualif'
          'iedIdE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.VariableDeclarationList'])
  def visit(self, ast: Optional[QQmlJS.AST.VariableDeclarationList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::VariableDeclarationList
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.VariableDeclarationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool
    #      QV4::Compiler::Codegen::visit(QQmlJS::AST::VariableDeclarationList
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST23VariableDeclar'
        'ationListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST23Variable'
          'DeclarationListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PatternElement'])
  def visit(self, ast: Optional[QQmlJS.AST.PatternElement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternElement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternElement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14PatternElement'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14PatternE'
          'lementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PatternElementList'])
  def visit(self, ast: Optional[QQmlJS.AST.PatternElementList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternElementList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternElementList
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18PatternElement'
        'ListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18PatternE'
          'lementListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PatternProperty'])
  def visit(self, ast: Optional[QQmlJS.AST.PatternProperty]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternProperty *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternProperty]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternProperty *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15PatternPropert'
        'yE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15PatternP'
          'ropertyE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PatternPropertyList'])
  def visit(self, ast: Optional[QQmlJS.AST.PatternPropertyList]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternPropertyList *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PatternPropertyList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::PatternPropertyList
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19PatternPropert'
        'yListE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19PatternP'
          'ropertyListE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ExportDeclaration'])
  def visit(self, ast: Optional[QQmlJS.AST.ExportDeclaration]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ExportDeclaration *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExportDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ExportDeclaration
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17ExportDeclarat'
        'ionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17ExportDe'
          'clarationE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.TypeAnnotation'])
  def visit(self, ast: Optional[QQmlJS.AST.TypeAnnotation]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::TypeAnnotation *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TypeAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TypeAnnotation *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14TypeAnnotation'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14TypeAnno'
          'tationE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ArrayPattern'])
  def visit(self, ast: Optional[QQmlJS.AST.ArrayPattern]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ArrayPattern
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ArrayPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ArrayPattern *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12ArrayPatternE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12ArrayPat'
          'ternE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ArrayMemberExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.ArrayMemberExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ArrayMemberExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ArrayMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ArrayMemberExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST21ArrayMemberExp'
        'ressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST21ArrayMem'
          'berExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.BinaryExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.BinaryExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::BinaryExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.BinaryExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::BinaryExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16BinaryExpressi'
        'onE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16BinaryEx'
          'pressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CallExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.CallExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::CallExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CallExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CallExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14CallExpression'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14CallExpr'
          'essionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CommaExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.CommaExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::CommaExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CommaExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::CommaExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15CommaExpressio'
        'nE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15CommaExp'
          'ressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ConditionalExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.ConditionalExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ConditionalExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ConditionalExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ConditionalExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST21ConditionalExp'
        'ressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST21Conditio'
          'nalExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.DeleteExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.DeleteExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::DeleteExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DeleteExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::DeleteExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16DeleteExpressi'
        'onE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16DeleteEx'
          'pressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.FalseLiteral'])
  def visit(self, ast: Optional[QQmlJS.AST.FalseLiteral]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::FalseLiteral
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FalseLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::FalseLiteral *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12FalseLiteralE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12FalseLit'
          'eralE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.SuperLiteral'])
  def visit(self, ast: Optional[QQmlJS.AST.SuperLiteral]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::SuperLiteral
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.SuperLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::SuperLiteral *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12SuperLiteralE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12SuperLit'
          'eralE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.FieldMemberExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.FieldMemberExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::FieldMemberExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FieldMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::FieldMemberExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST21FieldMemberExp'
        'ressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST21FieldMem'
          'berExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.TaggedTemplate'])
  def visit(self, ast: Optional[QQmlJS.AST.TaggedTemplate]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::TaggedTemplate *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TaggedTemplate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TaggedTemplate *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14TaggedTemplate'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14TaggedTe'
          'mplateE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.FunctionExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.FunctionExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::FunctionExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FunctionExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::FunctionExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18FunctionExpres'
        'sionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18Function'
          'ExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.IdentifierExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.IdentifierExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::IdentifierExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.IdentifierExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::IdentifierExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST20IdentifierExpr'
        'essionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST20Identifi'
          'erExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.NestedExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.NestedExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::NestedExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NestedExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NestedExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16NestedExpressi'
        'onE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16NestedEx'
          'pressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.NewExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.NewExpression]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NewExpression
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NewExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NewExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13NewExpressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13NewExpre'
          'ssionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.NewMemberExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.NewMemberExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::NewMemberExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NewMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NewMemberExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19NewMemberExpre'
        'ssionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19NewMembe'
          'rExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.NotExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.NotExpression]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NotExpression
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NotExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NotExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13NotExpressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13NotExpre'
          'ssionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.NullExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.NullExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::NullExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NullExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NullExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14NullExpression'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14NullExpr'
          'essionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.NumericLiteral'])
  def visit(self, ast: Optional[QQmlJS.AST.NumericLiteral]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::NumericLiteral *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.NumericLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::NumericLiteral *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14NumericLiteral'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14NumericL'
          'iteralE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ObjectPattern'])
  def visit(self, ast: Optional[QQmlJS.AST.ObjectPattern]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ObjectPattern
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ObjectPattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ObjectPattern *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13ObjectPatternE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13ObjectPa'
          'tternE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PostDecrementExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.PostDecrementExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PostDecrementExpression
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PostDecrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool
    #      QV4::Compiler::Codegen::visit(QQmlJS::AST::PostDecrementExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST23PostDecrementE'
        'xpressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST23PostDecr'
          'ementExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PostIncrementExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.PostIncrementExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PostIncrementExpression
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PostIncrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool
    #      QV4::Compiler::Codegen::visit(QQmlJS::AST::PostIncrementExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST23PostIncrementE'
        'xpressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST23PostIncr'
          'ementExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PreDecrementExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.PreDecrementExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PreDecrementExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PreDecrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::PreDecrementExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST22PreDecrementEx'
        'pressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST22PreDecre'
          'mentExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.PreIncrementExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.PreIncrementExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::PreIncrementExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.PreIncrementExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::PreIncrementExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST22PreIncrementEx'
        'pressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST22PreIncre'
          'mentExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.RegExpLiteral'])
  def visit(self, ast: Optional[QQmlJS.AST.RegExpLiteral]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::RegExpLiteral
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.RegExpLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::RegExpLiteral *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13RegExpLiteralE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13RegExpLi'
          'teralE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.StringLiteral'])
  def visit(self, ast: Optional[QQmlJS.AST.StringLiteral]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::StringLiteral
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.StringLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::StringLiteral *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13StringLiteralE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13StringLi'
          'teralE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.TemplateLiteral'])
  def visit(self, ast: Optional[QQmlJS.AST.TemplateLiteral]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::TemplateLiteral *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TemplateLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TemplateLiteral *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15TemplateLitera'
        'lE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15Template'
          'LiteralE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ThisExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.ThisExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ThisExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ThisExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ThisExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14ThisExpression'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14ThisExpr'
          'essionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.TildeExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.TildeExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::TildeExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TildeExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TildeExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15TildeExpressio'
        'nE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15TildeExp'
          'ressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.TrueLiteral'])
  def visit(self, ast: Optional[QQmlJS.AST.TrueLiteral]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TrueLiteral
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TrueLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TrueLiteral *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST11TrueLiteralE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST11TrueLite'
          'ralE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.TypeOfExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.TypeOfExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::TypeOfExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TypeOfExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TypeOfExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16TypeOfExpressi'
        'onE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16TypeOfEx'
          'pressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UnaryMinusExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.UnaryMinusExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UnaryMinusExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UnaryMinusExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UnaryMinusExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST20UnaryMinusExpr'
        'essionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST20UnaryMin'
          'usExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UnaryPlusExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.UnaryPlusExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UnaryPlusExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UnaryPlusExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UnaryPlusExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19UnaryPlusExpre'
        'ssionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19UnaryPlu'
          'sExpressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.VoidExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.VoidExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::VoidExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.VoidExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::VoidExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14VoidExpression'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14VoidExpr'
          'essionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.FunctionDeclaration'])
  def visit(self, ast: Optional[QQmlJS.AST.FunctionDeclaration]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::FunctionDeclaration *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FunctionDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::FunctionDeclaration
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19FunctionDeclar'
        'ationE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19Function'
          'DeclarationE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.YieldExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.YieldExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::YieldExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.YieldExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::YieldExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15YieldExpressio'
        'nE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15YieldExp'
          'ressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ClassExpression'])
  def visit(self, ast: Optional[QQmlJS.AST.ClassExpression]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ClassExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ClassExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15ClassExpressio'
        'nE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15ClassExp'
          'ressionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ClassDeclaration'])
  def visit(self, ast: Optional[QQmlJS.AST.ClassDeclaration]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ClassDeclaration *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ClassDeclaration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ClassDeclaration *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16ClassDeclarati'
        'onE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16ClassDec'
          'larationE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.Block'])
  def visit(self, ast: Optional[QQmlJS.AST.Block]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Block *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Block]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::Block *ast)
    ritual = 'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST5BlockE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST5BlockE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.BreakStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.BreakStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::BreakStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.BreakStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::BreakStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14BreakStatement'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14BreakSta'
          'tementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ContinueStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ContinueStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ContinueStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ContinueStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ContinueStatement
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17ContinueStatem'
        'entE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17Continue'
          'StatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.DebuggerStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.DebuggerStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::DebuggerStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DebuggerStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::DebuggerStatement
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17DebuggerStatem'
        'entE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17Debugger'
          'StatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.DoWhileStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.DoWhileStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::DoWhileStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DoWhileStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::DoWhileStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16DoWhileStateme'
        'ntE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16DoWhileS'
          'tatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.EmptyStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.EmptyStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::EmptyStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.EmptyStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::EmptyStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14EmptyStatement'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14EmptySta'
          'tementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ExpressionStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ExpressionStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ExpressionStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ExpressionStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ExpressionStatement
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19ExpressionStat'
        'ementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST19Expressi'
          'onStatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ForEachStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ForEachStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ForEachStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForEachStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ForEachStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16ForEachStateme'
        'ntE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST16ForEachS'
          'tatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ForStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ForStatement]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ForStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ForStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ForStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12ForStatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12ForState'
          'mentE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.IfStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.IfStatement]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::IfStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.IfStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::IfStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST11IfStatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST11IfStatem'
          'entE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.LabelledStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.LabelledStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::LabelledStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.LabelledStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::LabelledStatement
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17LabelledStatem'
        'entE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17Labelled'
          'StatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ReturnStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ReturnStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ReturnStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ReturnStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ReturnStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15ReturnStatemen'
        'tE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15ReturnSt'
          'atementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.SwitchStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.SwitchStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::SwitchStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.SwitchStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::SwitchStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15SwitchStatemen'
        'tE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15SwitchSt'
          'atementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.ThrowStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.ThrowStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::ThrowStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.ThrowStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::ThrowStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14ThrowStatement'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14ThrowSta'
          'tementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.TryStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.TryStatement]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TryStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TryStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::TryStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12TryStatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST12TryState'
          'mentE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.VariableStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.VariableStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::VariableStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.VariableStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::VariableStatement
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17VariableStatem'
        'entE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST17Variable'
          'StatementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.WhileStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.WhileStatement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::WhileStatement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.WhileStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::WhileStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14WhileStatement'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14WhileSta'
          'tementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.WithStatement'])
  def visit(self, ast: Optional[QQmlJS.AST.WithStatement]) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::visit(QQmlJS::AST::WithStatement
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.WithStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::WithStatement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13WithStatementE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST13WithStat'
          'ementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiArrayBinding'])
  def visit(self, ast: Optional[QQmlJS.AST.UiArrayBinding]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiArrayBinding *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiArrayBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiArrayBinding *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14UiArrayBinding'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14UiArrayB'
          'indingE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiObjectBinding'])
  def visit(self, ast: Optional[QQmlJS.AST.UiObjectBinding]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectBinding *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectBinding *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiObjectBindin'
        'gE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiObject'
          'BindingE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiObjectDefinition'])
  def visit(self, ast: Optional[QQmlJS.AST.UiObjectDefinition]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectDefinition *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiObjectDefinition
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18UiObjectDefini'
        'tionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST18UiObject'
          'DefinitionE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiPublicMember'])
  def visit(self, ast: Optional[QQmlJS.AST.UiPublicMember]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiPublicMember *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiPublicMember]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiPublicMember *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14UiPublicMember'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST14UiPublic'
          'MemberE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiScriptBinding'])
  def visit(self, ast: Optional[QQmlJS.AST.UiScriptBinding]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiScriptBinding *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiScriptBinding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiScriptBinding *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiScriptBindin'
        'gE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiScript'
          'BindingE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.UiSourceElement'])
  def visit(self, ast: Optional[QQmlJS.AST.UiSourceElement]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::visit(QQmlJS::AST::UiSourceElement *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#visit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.UiSourceElement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::visit(QQmlJS::AST::UiSourceElement *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiSourceElemen'
        'tE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen5visitEPN6QQmlJS3AST15UiSource'
          'ElementE')
    return self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.CallExpression'])
  @overload(NoneType)
  def endVisit(self, ast: Optional[QQmlJS.AST.CallExpression]) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::endVisit(QQmlJS::AST::CallExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.CallExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::endVisit(QQmlJS::AST::CallExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen8endVisitEPN6QQmlJS3AST14CallExpress'
        'ionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen8endVisitEPN6QQmlJS3AST14CallE'
          'xpressionE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.DeleteExpression'])
  def endVisit(self, ast: Optional[QQmlJS.AST.DeleteExpression]) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::endVisit(QQmlJS::AST::DeleteExpression *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.DeleteExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::endVisit(QQmlJS::AST::DeleteExpression
    #      *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen8endVisitEPN6QQmlJS3AST16DeleteExpre'
        'ssionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen8endVisitEPN6QQmlJS3AST16Delet'
          'eExpressionE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(WAIT['QQmlJS.AST.FieldMemberExpression'])
  def endVisit(
      self,
      ast: Optional[QQmlJS.AST.FieldMemberExpression],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::endVisit(QQmlJS::AST::FieldMemberExpression
    *ast)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#endVisit

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.FieldMemberExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::endVisit(QQmlJS::AST::
    #      FieldMemberExpression *ast)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen8endVisitEPN6QQmlJS3AST21FieldMember'
        'ExpressionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen8endVisitEPN6QQmlJS3AST21Field'
          'MemberExpressionE')
    self.uglySide.call(ritual, self._addressOf(ast))

  @overload(Reference, WAIT['QQmlJS.SourceLocation'])
  def throwSyntaxErrorOnEvalOrArgumentsInStrictMode(
      self,
      r: Reference,
      loc: QQmlJS.SourceLocation,
  ) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::throwSyntaxErrorOnEvalOrArgumentsInStrictMode(
    const Reference &r, const QQmlJS::SourceLocation &loc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html

    Parameters
    ----------

    r : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    loc : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.
    """
    #  bool QV4::Compiler::Codegen::
    #      throwSyntaxErrorOnEvalOrArgumentsInStrictMode(const Reference &r,
    #      const QQmlJS::SourceLocation &loc)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen45throwSyntaxErrorOnEvalOrArgumentsI'
        'nStrictModeERKNS1_9ReferenceERKN6QQmlJS14SourceLocationE',
        self._valueOf(r), self._valueOf(loc),
    )

  @overload(WAIT['QQmlJS.SourceLocation'], str)
  def throwSyntaxError(
      self,
      loc: QQmlJS.SourceLocation,
      detail: str,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::throwSyntaxError(const
    QQmlJS::SourceLocation &loc, const QString &detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#throwSyntaxError

    Parameters
    ----------

    loc : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    detail : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QV4::Compiler::Codegen::throwSyntaxError(const
    #      QQmlJS::SourceLocation &loc, const QString &detail)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen16throwSyntaxErrorERKN6QQmlJS14Sourc'
        'eLocationERK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen16throwSyntaxErrorERKN6QQmlJS1'
          '4SourceLocationERK7QString')
    self.uglySide.call(ritual, self._valueOf(loc), detail)

  @overload(WAIT['QQmlJS.SourceLocation'], str)
  def throwReferenceError(
      self,
      loc: QQmlJS.SourceLocation,
      detail: str,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::throwReferenceError(const
    QQmlJS::SourceLocation &loc, const QString &detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#throwReferenceError

    Parameters
    ----------

    loc : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    detail : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QV4::Compiler::Codegen::throwReferenceError(const
    #      QQmlJS::SourceLocation &loc, const QString &detail)
    ritual = (
        'ritual_ZN3QV48Compiler7Codegen19throwReferenceErrorERKN6QQmlJS14So'
        'urceLocationERK7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen19throwReferenceErrorERKN6QQml'
          'JS14SourceLocationERK7QString')
    self.uglySide.call(ritual, self._valueOf(loc), detail)

  def throwRecursionDepthError(self) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::throwRecursionDepthError()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#throwRecursionDepthError
    """
    #  void QV4::Compiler::Codegen::throwRecursionDepthError()
    ritual = 'ritual_ZN3QV48Compiler7Codegen24throwRecursionDepthErrorEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN3QV48Compiler7Codegen24throwRecursionDepthErrorEv')
    self.uglySide.call(ritual)

  @overload(
      WAIT['QQmlJS.AST.BinaryExpression'], QSOperator.Op, Reference,
      Reference,
  )
  @overload(NoneType, QSOperator.Op, Reference, Reference)
  def binopHelper(
      self,
      ast: Optional[QQmlJS.AST.BinaryExpression],
      oper: QSOperator.Op,
      left: Reference,
      right: Reference,
  ) -> Reference:
    """
    Calls Qt's 'Reference
    QV4::Compiler::Codegen::binopHelper(QQmlJS::AST::BinaryExpression *ast,
    QSOperator::Op oper, Reference &left, Reference &right)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#binopHelper

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.BinaryExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oper : QSOperator.Op
      Passed on as its number.

    left : Reference
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    right : Reference
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference
    #      QV4::Compiler::Codegen::binopHelper(QQmlJS::AST::BinaryExpression
    #      *ast, QSOperator::Op oper, Reference &left, Reference &right)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen11binopHelperEPN6QQmlJS3AST16BinaryE'
        'xpressionEN10QSOperator2OpERNS1_9ReferenceES9_',
        self._addressOf(ast), oper.value, self._addressOf(left),
        self._addressOf(right),
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(QSOperator.Op, Reference, Reference)
  def jumpBinop(
      self,
      oper: QSOperator.Op,
      left: Reference,
      right: Reference,
  ) -> Reference:
    """
    Calls Qt's 'Reference QV4::Compiler::Codegen::jumpBinop(QSOperator::Op
    oper, Reference &left, Reference &right)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#jumpBinop

    Parameters
    ----------

    oper : QSOperator.Op
      Passed on as its number.

    left : Reference
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    right : Reference
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference QV4::Compiler::Codegen::jumpBinop(QSOperator::Op oper,
    #      Reference &left, Reference &right)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen9jumpBinopEN10QSOperator2OpERNS1_9Re'
        'ferenceES5_',
        oper.value, self._addressOf(left), self._addressOf(right),
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(WAIT['QQmlJS.AST.ArgumentList'])
  @overload(NoneType)
  def pushArgs(self, args: Optional[QQmlJS.AST.ArgumentList]) -> Arguments:
    """
    Calls Qt's 'Arguments
    QV4::Compiler::Codegen::pushArgs(QQmlJS::AST::ArgumentList *args)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#pushArgs

    Parameters
    ----------

    args : Optional[QQmlJS.AST.ArgumentList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Arguments
      A new cute QV4::Compiler::Codegen::Arguments around the copy Qt gave
      back. Python owns it.
    """
    #  Arguments QV4::Compiler::Codegen::pushArgs(QQmlJS::AST::ArgumentList
    #      *args)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen8pushArgsEPN6QQmlJS3AST12ArgumentLis'
        'tE',
        self._addressOf(args),
    )
    return QV4.Compiler.Codegen.Arguments._cuteOwning(address)

  @overload(Reference, Arguments, int, int)
  @overload(Reference, Arguments, int, int, bool)
  def handleCall(
      self,
      base: Reference,
      calldata: Arguments,
      slotForFunction: int,
      slotForThisObject: int,
      optional: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::handleCall(Reference &base,
    Arguments calldata, int slotForFunction, int slotForThisObject, bool
    optional)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#handleCall

    Parameters
    ----------

    base : Reference
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    calldata : Arguments
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Arguments, which stays Python's own.

    slotForFunction : int
      Passed on as it is.

    slotForThisObject : int
      Passed on as it is.

    optional : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QV4::Compiler::Codegen::handleCall(Reference &base, Arguments
    #      calldata, int slotForFunction, int slotForThisObject, bool
    #      optional)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen10handleCallERNS1_9ReferenceENS1_9Ar'
        'gumentsEiib',
        self._addressOf(base), self._valueOf(calldata), slotForFunction,
        slotForThisObject, optional,
    )

  @overload(WAIT['QQmlJS.AST.TemplateLiteral'])
  @overload(NoneType)
  def pushTemplateArgs(
      self,
      args: Optional[QQmlJS.AST.TemplateLiteral],
  ) -> Arguments:
    """
    Calls Qt's 'Arguments
    QV4::Compiler::Codegen::pushTemplateArgs(QQmlJS::AST::TemplateLiteral
    *args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#pushTemplateArgs

    Parameters
    ----------

    args : Optional[QQmlJS.AST.TemplateLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Arguments
      A new cute QV4::Compiler::Codegen::Arguments around the copy Qt gave
      back. Python owns it.
    """
    #  Arguments QV4::Compiler::Codegen::pushTemplateArgs(QQmlJS::AST::
    #      TemplateLiteral *args)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen16pushTemplateArgsEPN6QQmlJS3AST15Te'
        'mplateLiteralE',
        self._addressOf(args),
    )
    return QV4.Compiler.Codegen.Arguments._cuteOwning(address)

  @overload(Reference, WAIT['QQmlJS.AST.TaggedTemplate'])
  @overload(Reference, NoneType)
  def handleTaggedTemplate(
      self,
      base: Reference,
      ast: Optional[QQmlJS.AST.TaggedTemplate],
  ) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::handleTaggedTemplate(Reference
    base, QQmlJS::AST::TaggedTemplate *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#handleTaggedTemplate

    Parameters
    ----------

    base : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    ast : Optional[QQmlJS.AST.TaggedTemplate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::handleTaggedTemplate(Reference base,
    #      QQmlJS::AST::TaggedTemplate *ast)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen20handleTaggedTemplateENS1_9Referenc'
        'eEPN6QQmlJS3AST14TaggedTemplateE',
        self._valueOf(base), self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.TemplateLiteral'])
  @overload(NoneType)
  def createTemplateObject(
      self,
      t: Optional[QQmlJS.AST.TemplateLiteral],
  ) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::createTemplateObject(QQmlJS::AST::TemplateLiteral
    *t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#createTemplateObject

    Parameters
    ----------

    t : Optional[QQmlJS.AST.TemplateLiteral]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::createTemplateObject(QQmlJS::AST::
    #      TemplateLiteral *t)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen20createTemplateObjectEPN6QQmlJS3AST'
        '15TemplateLiteralE',
        self._addressOf(t),
    )

  @overload(WAIT['QQmlJS.AST.TryStatement'])
  @overload(NoneType)
  def handleTryCatch(self, ast: Optional[QQmlJS.AST.TryStatement]) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::handleTryCatch(QQmlJS::AST::TryStatement *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#handleTryCatch

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TryStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::handleTryCatch(QQmlJS::AST::TryStatement
    #      *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen14handleTryCatchEPN6QQmlJS3AST12TryS'
        'tatementE',
        self._addressOf(ast),
    )

  @overload(WAIT['QQmlJS.AST.TryStatement'])
  @overload(NoneType)
  def handleTryFinally(self, ast: Optional[QQmlJS.AST.TryStatement]) -> None:
    """
    Calls Qt's 'void
    QV4::Compiler::Codegen::handleTryFinally(QQmlJS::AST::TryStatement
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#handleTryFinally

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.TryStatement]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QV4::Compiler::Codegen::handleTryFinally(QQmlJS::AST::TryStatement
    #      *ast)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen16handleTryFinallyEPN6QQmlJS3AST12Tr'
        'yStatementE',
        self._addressOf(ast),
    )

  @overload(str, bool, WAIT['QQmlJS.SourceLocation'])
  def referenceForName(
      self,
      name: str,
      lhs: bool,
      accessLocation: QQmlJS.SourceLocation,
  ) -> Reference:
    """
    Calls Qt's 'Reference QV4::Compiler::Codegen::referenceForName(const
    QString &name, bool lhs, const QQmlJS::SourceLocation &accessLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#referenceForName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    lhs : bool
      Passed on as it is.

    accessLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference QV4::Compiler::Codegen::referenceForName(const QString
    #      &name, bool lhs, const QQmlJS::SourceLocation &accessLocation)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen16referenceForNameERK7QStringbRKN6QQ'
        'mlJS14SourceLocationE',
        name, lhs, self._valueOf(accessLocation),
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(int)
  def loadClosure(self, index: int) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::loadClosure(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#loadClosure

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QV4::Compiler::Codegen::loadClosure(int index)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen11loadClosureEi', index,
    )

  def clearExprResultName(self) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::clearExprResultName()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#clearExprResultName
    """
    #  void QV4::Compiler::Codegen::clearExprResultName()
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen19clearExprResultNameEv',
    )

  @overload(Format)
  def exprAccept(self, f: Format) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Codegen::exprAccept(Format f)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#exprAccept

    Parameters
    ----------

    f : Format
      Passed on as its number.
    """
    #  bool QV4::Compiler::Codegen::exprAccept(Format f)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen10exprAcceptENS1_6FormatE', f.value,
    )

  @overload(Result)
  def pushExpr(self, expr: Result) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::pushExpr(const Result &expr)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#pushExpr

    Parameters
    ----------

    expr : Result
      Passed on as a value: Qt reads the C++ QV4::Compiler::Codegen::Result,
      which stays Python's own.
    """
    #  void QV4::Compiler::Codegen::pushExpr(const Result &expr)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen8pushExprERKNS1_6ResultE',
        self._valueOf(expr),
    )

  @overload()
  @overload(str)
  def pushExpr(self, name: str = '') -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::pushExpr(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#pushExpr

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QV4::Compiler::Codegen::pushExpr(const QString &name)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen8pushExprERK7QString', name,
    )

  def popExpr(self) -> Result:
    """
    Calls Qt's 'Result QV4::Compiler::Codegen::popExpr()'.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-codegen.html#popExpr

    Returns
    -------

    Result
      A new cute QV4::Compiler::Codegen::Result around the copy Qt gave back.
      Python owns it.
    """
    #  Result QV4::Compiler::Codegen::popExpr()
    address = self.uglySide.call('ritual_ZN3QV48Compiler7Codegen7popExprEv')
    return QV4.Compiler.Codegen.Result._cuteOwning(address)

  def popResult(self) -> Reference:
    """
    Calls Qt's 'Reference QV4::Compiler::Codegen::popResult()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#popResult

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference QV4::Compiler::Codegen::popResult()
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen9popResultEv',
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(WAIT['QQmlJS.AST.Node'])
  @overload(NoneType)
  def scanVolatileMemoryLocations(
      self,
      ast: Optional[QQmlJS.AST.Node],
  ) -> VolatileMemoryLocations:
    """
    Calls Qt's 'VolatileMemoryLocations
    QV4::Compiler::Codegen::scanVolatileMemoryLocations(QQmlJS::AST::Node
    *ast)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html

    Parameters
    ----------

    ast : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    VolatileMemoryLocations
      A new cute QV4::Compiler::Codegen::VolatileMemoryLocations around the
      copy Qt gave back. Python owns it.
    """
    #  VolatileMemoryLocations
    #      QV4::Compiler::Codegen::scanVolatileMemoryLocations(QQmlJS::AST::
    #      Node *ast)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen27scanVolatileMemoryLocationsEPN6QQm'
        'lJS3AST4NodeE',
        self._addressOf(ast),
    )
    return QV4.Compiler.Codegen.VolatileMemoryLocations._cuteOwning(address)

  @overload(Reference, WAIT['QQmlJS.AST.ArgumentList'])
  @overload(Reference, NoneType)
  def handleConstruct(
      self,
      base: Reference,
      args: Optional[QQmlJS.AST.ArgumentList],
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::handleConstruct(const Reference
    &base, QQmlJS::AST::ArgumentList *args)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#handleConstruct

    Parameters
    ----------

    base : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    args : Optional[QQmlJS.AST.ArgumentList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::Compiler::Codegen::handleConstruct(const Reference &base,
    #      QQmlJS::AST::ArgumentList *args)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen15handleConstructERKNS1_9ReferenceEP'
        'N6QQmlJS3AST12ArgumentListE',
        self._valueOf(base), self._addressOf(args),
    )

  @overload(ErrorType, WAIT['QQmlJS.SourceLocation'], str)
  def throwError(
      self,
      errorType: ErrorType,
      loc: QQmlJS.SourceLocation,
      detail: str,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::throwError(ErrorType errorType,
    const QQmlJS::SourceLocation &loc, const QString &detail)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#throwError

    Parameters
    ----------

    errorType : ErrorType
      Passed on as its number.

    loc : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    detail : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QV4::Compiler::Codegen::throwError(ErrorType errorType, const
    #      QQmlJS::SourceLocation &loc, const QString &detail)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen10throwErrorENS1_9ErrorTypeERKN6QQml'
        'JS14SourceLocationERK7QString',
        errorType.value, self._valueOf(loc), detail,
    )

  @overload(WAIT['QQmlJS.AST.Node'])
  @overload(NoneType)
  def traverseOptionalChain(self, node: Optional[QQmlJS.AST.Node]) -> bool:
    """
    Calls Qt's 'bool
    QV4::Compiler::Codegen::traverseOptionalChain(QQmlJS::AST::Node *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#traverseOptionalChain

    Parameters
    ----------

    node : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QV4::Compiler::Codegen::traverseOptionalChain(QQmlJS::AST::Node
    #      *node)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen21traverseOptionalChainEPN6QQmlJS3AS'
        'T4NodeE',
        self._addressOf(node),
    )

  @overload(Reference, bool)
  @overload(Reference, bool, bool)
  def optionalChainFinalizer(
      self,
      expressionResult: Reference,
      tailOfChain: bool,
      isDeleteExpression: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::optionalChainFinalizer(const
    Reference &expressionResult, bool tailOfChain, bool isDeleteExpression)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#optionalChainFinalizer

    Parameters
    ----------

    expressionResult : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    tailOfChain : bool
      Passed on as it is.

    isDeleteExpression : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QV4::Compiler::Codegen::optionalChainFinalizer(const Reference
    #      &expressionResult, bool tailOfChain, bool isDeleteExpression)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen22optionalChainFinalizerERKNS1_9Refe'
        'renceEbb',
        self._valueOf(expressionResult), tailOfChain, isDeleteExpression,
    )

  @overload(Reference)
  def loadSubscriptForCall(self, base: Reference) -> Reference:
    """
    Calls Qt's 'Reference QV4::Compiler::Codegen::loadSubscriptForCall(const
    Reference &base)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#loadSubscriptForCall

    Parameters
    ----------

    base : Reference
      Passed on as a value: Qt reads the C++
      QV4::Compiler::Codegen::Reference, which stays Python's own.

    Returns
    -------

    Reference
      A new cute QV4::Compiler::Codegen::Reference around the copy Qt gave
      back. Python owns it.
    """
    #  Reference QV4::Compiler::Codegen::loadSubscriptForCall(const Reference
    #      &base)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen20loadSubscriptForCallERKNS1_9Refere'
        'nceE',
        self._valueOf(base),
    )
    return QV4.Compiler.Codegen.Reference._cuteOwning(address)

  @overload(str)
  @overload(str, str)
  def generateThrowException(self, type: str, text: str = '') -> None:
    """
    Calls Qt's 'void QV4::Compiler::Codegen::generateThrowException(const
    QString &type, const QString &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-codegen.html#generateThrowException

    Parameters
    ----------

    type : str
      Passed on as it is: a QString is made of it for the call.

    text : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QV4::Compiler::Codegen::generateThrowException(const QString
    #      &type, const QString &text)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Codegen22generateThrowExceptionERK7QStringS'
        '4_',
        type, text,
    )

  @staticmethod
  def compileModule(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QV4::Compiler::Codegen::compileModule(bool debugMode, const QString &url,
    const QString &sourceCode, const QDateTime &sourceTimeStamp,
    QList<QQmlJS::DiagnosticMessage> *diagnostics)': gives a type Python has
    no way to take yet.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Codegen.compileModule' has no cute function yet. "
        "Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit> "
        "QV4::Compiler::Codegen::compileModule(bool debugMode, const "
        "QString &url, const QString &sourceCode, const QDateTime "
        "&sourceTimeStamp, QList<QQmlJS::DiagnosticMessage> *diagnostics)': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def condition(*__, **_) -> Never:
    """
    Qt's 'void QV4::Compiler::Codegen::condition(QQmlJS::AST::ExpressionNode
    *ast, const BytecodeGenerator::Label *iftrue, const
    BytecodeGenerator::Label *iffalse, bool trueBlockFollowsCondition)': the
    compiler refuses its ritual as it would be written here: use of
    undeclared identifier 'BytecodeGenerator'; did you mean
    'OwnQV4_Compiler_Codegen::BytecodeGenerator'?.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Codegen.condition' has no cute function yet. Qt's "
        "'void "
        "QV4::Compiler::Codegen::condition(QQmlJS::AST::ExpressionNode "
        "*ast, const BytecodeGenerator::Label *iftrue, const "
        "BytecodeGenerator::Label *iffalse, bool "
        "trueBlockFollowsCondition)': the compiler refuses its ritual as it "
        "would be written here: use of undeclared identifier "
        "'BytecodeGenerator'; did you mean "
        "'OwnQV4_Compiler_Codegen::BytecodeGenerator'?.")

  @staticmethod
  def forEachGlobalName(*__, **_) -> Never:
    """
    Qt's 'void
    QV4::Compiler::Codegen::forEachGlobalName(qxp::function_ref<void
    (QLatin1StringView)> &&handler)': takes a type Python has no way to hand
    over yet.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Codegen.forEachGlobalName' has no cute function yet. "
        "Qt's 'void "
        "QV4::Compiler::Codegen::forEachGlobalName(qxp::function_ref<void "
        "(QLatin1StringView)> &&handler)': takes a type Python has no way "
        "to hand over yet.")

  @staticmethod
  def generateCompilationUnit(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QV4::Compiler::Codegen::generateCompilationUnit(bool generateUnitData)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Codegen.generateCompilationUnit' has no cute "
        "function yet. Qt's "
        "'QQmlRefPointer<QV4::CompiledData::CompilationUnit> "
        "QV4::Compiler::Codegen::generateCompilationUnit(bool "
        "generateUnitData)': gives a type Python has no way to take yet.")

  @staticmethod
  def leaveLoop(*__, **_) -> Never:
    """
    Qt's 'void QV4::Compiler::Codegen::leaveLoop()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Codegen.leaveLoop' has no cute function yet. Qt's "
        "'void QV4::Compiler::Codegen::leaveLoop()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def returnLabel(*__, **_) -> Never:
    """
    Qt's 'BytecodeGenerator::Label QV4::Compiler::Codegen::returnLabel()':
    the compiler refuses its ritual as it would be written here: use of
    undeclared identifier 'BytecodeGenerator'; did you mean
    'OwnQV4_Compiler_Codegen::BytecodeGenerator'?.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Codegen.returnLabel' has no cute function yet. Qt's "
        "'BytecodeGenerator::Label QV4::Compiler::Codegen::returnLabel()': "
        "the compiler refuses its ritual as it would be written here: use "
        "of undeclared identifier 'BytecodeGenerator'; did you mean "
        "'OwnQV4_Compiler_Codegen::BytecodeGenerator'?.")
