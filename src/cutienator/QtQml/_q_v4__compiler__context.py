"""
QV4::Compiler::Context binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compilercontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::Compiler::Context to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
from ..QtCore import QList, QSet, QStringList
from . import QQmlJS, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Context(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Compiler::Context: a plain Python object
  standing in front of one C++ QV4::Compiler::Context.

  What exists
  -----------

  Every function of Qt's QV4::Compiler::Context that has a ritual and that
  Python can call so far, 10 names in all: 'hasArgument', 'findArgument',
  'findMember', 'memberInfo', 'requiresImplicitReturnValue',
  'addUsedVariable', 'addLocalVar', 'resolveName', 'canHaveTailCalls',
  'isCaseBlock'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QV4::Compiler::Context that Python can read are
  attributes, 43 in all: 'parent', 'name', 'line', 'column',
  'registerCountInFunction', 'functionIndex', 'blockIndex', 'usedVariables',
  'formals', 'arguments', 'returnType', 'locals', 'moduleRequests',
  'importEntries', 'exportEntries', 'localNameForDefaultExport',
  'nestedContexts', 'controlFlow', 'code', 'lineAndStatementNumberMapping',
  'nRegisters', 'registerOffset', 'sizeOfLocalTemporalDeadZone',
  'firstTemporalDeadZoneRegister', 'sizeOfRegisterTemporalDeadZone',
  'hasDirectEval', 'allVarsEscape', 'hasNestedFunctions', 'isStrict',
  'isArrowFunction', 'isGenerator', 'usesThis', 'innerFunctionAccessesThis',
  'innerFunctionAccessesNewTarget', 'returnsClosure', 'argumentsCanEscape',
  'requiresExecutionContext', 'isWithBlock', 'isCatchBlock',
  'caughtVariable', 'lastBlockInitializerLocation', 'usesArgumentsObject',
  'contextType'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  3 of the 14 functions Qt declares: 3 leans on 'QV4.

  What to expect
  --------------

  - The C++ QV4::Compiler::Context is created at the first use, not by
    'QV4::Compiler::Context(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::Compiler::Context.
  - Each name of Qt's QV4::Compiler::Context that has no cute function yet,
    'emitBlockFooter', 'emitBlockHeader', 'setupFunctionIndices', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QV4::Compiler::Context, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class MemberType(CuteNum):
    """
    The enum 'QV4::Compiler::Context::MemberType' of Qt, with the 5 names Qt
    gives in it.
    """

    UndefinedMember = Kee[int](0)
    ThisFunctionName = Kee[int](1)
    VariableDefinition = Kee[int](2)
    VariableDeclaration = Kee[int](3)
    FunctionDefinition = Kee[int](4)

  class UsesArgumentsObject(CuteNum, scoped=True):
    """
    The enum 'QV4::Compiler::Context::UsesArgumentsObject' of Qt, with the 3
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Unknown = Kee[int](0)
    NotUsed = Kee[int](1)
    Used = Kee[int](2)

  #  The classes Qt writes inside QV4::Compiler::Context, each a class in
  #  here as in C++.

  class KeyValuePair(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Context::KeyValuePair: a plain
    Python object standing in front of one C++
    QV4::Compiler::Context::KeyValuePair.

    C++ hands a QV4::Compiler::Context::KeyValuePair around as a copy, so
    every C++ QV4::Compiler::Context::KeyValuePair behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Context::KeyValuePair that has a
    ritual and that Python can call so far, 2 names in all: 'key', 'value'.
    It can be made from Python, in 3 ways; see '__init__'. The data members
    of Qt's QV4::Compiler::Context::KeyValuePair that Python can read are
    attributes, 2 in all: '_key', '_value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Context::KeyValuePair::~KeyValuePair()': the
      destructor: Python removes its C++ QV4::Compiler::Context::KeyValuePair
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QV4::Compiler::Context::KeyValuePair is created at the first
      use, not by 'QV4::Compiler::Context::KeyValuePair(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Context::KeyValuePair back gives a
      copy the ritual made for Python, in a new cute
      QV4::Compiler::Context::KeyValuePair.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Context::KeyValuePair'

    #  Qt's '~QV4::Compiler::Context::KeyValuePair()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QV4::Compiler::Context::KeyValuePair behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Context12KeyValuePairD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Context::KeyValuePair, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    _key = Field()
    _value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_key.GET
    def _getKey(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Context::KeyValuePair::_key'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Context::KeyValuePair::_key
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12KeyValuePair4_key',
      )

    @_value.GET
    def _getValue(self) -> int:
      """
      Reads Qt's data member 'quint32
      QV4::Compiler::Context::KeyValuePair::_value'.
      """
      #  reads the data member quint32
      #      QV4::Compiler::Context::KeyValuePair::_value
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12KeyValuePair6_value',
      )

    def key(self) -> int:
      """
      Calls Qt's 'quint32 QV4::Compiler::Context::KeyValuePair::key() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-keyvaluepair.html#key
      """
      #  quint32 QV4::Compiler::Context::KeyValuePair::key() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Context12KeyValuePair3keyEv',
      )

    def value(self) -> int:
      """
      Calls Qt's 'quint32 QV4::Compiler::Context::KeyValuePair::value()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-keyvaluepair.html#value
      """
      #  quint32 QV4::Compiler::Context::KeyValuePair::value() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Context12KeyValuePair5valueEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @_key.SET
    def _setKey(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Context::KeyValuePair::_key'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('_key', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Context::KeyValuePair::_key
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12KeyValuePair4_key', value,
      )

    @_value.SET
    def _setValue(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QV4::Compiler::Context::KeyValuePair::_value'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('_value', value, int)
      #  writes the data member quint32
      #      QV4::Compiler::Context::KeyValuePair::_value
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12KeyValuePair6_value', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> KeyValuePair:
      """
      Gives a new QV4::Compiler::Context::KeyValuePair made by Qt's copy
      constructor: a C++ QV4::Compiler::Context::KeyValuePair of its own,
      which Python owns, holding what this one holds.
      """
      return Context.KeyValuePair(self)

    def __deepcopy__(self, memo: dict) -> KeyValuePair:
      """As '__copy__': C++ copies a QV4::Compiler::Context::KeyValuePair whole."""
      return Context.KeyValuePair(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::KeyValuePair::KeyValuePair()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-keyvaluepair.html
      """
      #  QV4::Compiler::Context::KeyValuePair::KeyValuePair()
      self._noteCreation(Context.KeyValuePair, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Context12KeyValuePairC1Ev',
      ))

    @overload(int, int)
    def __init__(self, key: int, value: int) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::KeyValuePair::KeyValuePair(quint32 key,
      quint32 value)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-keyvaluepair.html

      Parameters
      ----------

      key : int
        Passed on as it is.

      value : int
        Passed on as it is.
      """
      #  QV4::Compiler::Context::KeyValuePair::KeyValuePair(quint32 key,
      #      quint32 value)
      self._noteCreation(Context.KeyValuePair, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Context12KeyValuePairC1Ejj',
          key, value,
      ))

    @overload(THIS)
    def __init__(self, other: Context.KeyValuePair) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::KeyValuePair::KeyValuePair(const
      QV4::Compiler::Context::KeyValuePair &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-keyvaluepair.html

      Parameters
      ----------

      other : Context.KeyValuePair
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Context::KeyValuePair, which stays Python's own.
      """
      #  QV4::Compiler::Context::KeyValuePair::KeyValuePair(const
      #      QV4::Compiler::Context::KeyValuePair &other)
      self._noteCreation(Context.KeyValuePair, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Context12KeyValuePairC1ERKS2_',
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

  class Member(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Context::Member: a plain Python
    object standing in front of one C++ QV4::Compiler::Context::Member.

    C++ hands a QV4::Compiler::Context::Member around as a copy, so every C++
    QV4::Compiler::Context::Member behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Context::Member that has a ritual
    and that Python can call so far, 2 names in all: 'isLexicallyScoped',
    'requiresTDZCheck'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QV4::Compiler::Context::Member that
    Python can read are attributes, 6 in all: 'index', 'scope', 'canEscape',
    'isInjected', 'function', 'declarationLocation'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Context::Member::~Member()': the destructor:
      Python removes its C++ QV4::Compiler::Context::Member by it, and has no
      other use for it.
    - Qt's 'reads the data member MemberType
      QV4::Compiler::Context::Member::type': gives the enum
      'QV4::Compiler::Context::MemberType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QV4::Compiler::Context::Member is created at the first use, not
      by 'QV4::Compiler::Context::Member(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Context::Member back gives a copy
      the ritual made for Python, in a new cute
      QV4::Compiler::Context::Member.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Context::Member'

    #  Qt's '~QV4::Compiler::Context::Member()'. Naming it makes this a value
    #  class: Python owns every C++ QV4::Compiler::Context::Member behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Context6MemberD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Context::Member, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    index = Field()
    scope = Field()
    canEscape = Field()
    isInjected = Field()
    function = Field()
    declarationLocation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int QV4::Compiler::Context::Member::index'.
      """
      #  reads the data member int QV4::Compiler::Context::Member::index
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context6Member5index',
      )

    @scope.GET
    def _getScope(self) -> QQmlJS.AST.VariableScope:
      """
      Reads Qt's data member 'QQmlJS::AST::VariableScope
      QV4::Compiler::Context::Member::scope'.
      """
      #  reads the data member QQmlJS::AST::VariableScope
      #      QV4::Compiler::Context::Member::scope
      return QQmlJS.AST.VariableScope(self.uglySide.call(
          'ritual_get_3QV48Compiler7Context6Member5scope',
      ))

    @canEscape.GET
    def _getCanEscape(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Context::Member::canEscape'.
      """
      #  reads the data member bool QV4::Compiler::Context::Member::canEscape
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context6Member9canEscape',
      )

    @isInjected.GET
    def _getIsInjected(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Context::Member::isInjected'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Context::Member::isInjected
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context6Member10isInjected',
      )

    @function.GET
    def _getFunction(self) -> Optional[QQmlJS.AST.FunctionExpression]:
      """
      Reads Qt's data member 'QQmlJS::AST::FunctionExpression *
      QV4::Compiler::Context::Member::function'.
      """
      #  reads the data member QQmlJS::AST::FunctionExpression *
      #      QV4::Compiler::Context::Member::function
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Context6Member8function',
      )
      return QQmlJS.AST.FunctionExpression._cuteAt(address)

    @declarationLocation.GET
    def _getDeclarationLocation(self) -> QQmlJS.SourceLocation:
      """
      Reads Qt's data member 'QQmlJS::SourceLocation
      QV4::Compiler::Context::Member::declarationLocation' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QV4::Compiler::Context::Member. It keeps this object alive
      while it is held.
      """
      #  reads the data member QQmlJS::SourceLocation
      #      QV4::Compiler::Context::Member::declarationLocation
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Context6Member19declarationLocation',
      )
      return QQmlJS.SourceLocation._cuteInside(address, self)

    def isLexicallyScoped(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Context::Member::isLexicallyScoped()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-member.html
      """
      #  bool QV4::Compiler::Context::Member::isLexicallyScoped() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Context6Member17isLexicallyScopedEv',
      )

    @overload(WAIT['QQmlJS.SourceLocation'], bool)
    def requiresTDZCheck(
        self,
        accessLocation: QQmlJS.SourceLocation,
        accessAcrossContextBoundaries: bool,
    ) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Context::Member::requiresTDZCheck(const
      QQmlJS::SourceLocation &accessLocation, bool
      accessAcrossContextBoundaries) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-member.html

      Parameters
      ----------

      accessLocation : QQmlJS.SourceLocation
        Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
        stays Python's own.

      accessAcrossContextBoundaries : bool
        Passed on as it is.
      """
      #  bool QV4::Compiler::Context::Member::requiresTDZCheck(const
      #      QQmlJS::SourceLocation &accessLocation, bool
      #      accessAcrossContextBoundaries) const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Context6Member16requiresTDZCheckERKN6QQm'
          'lJS14SourceLocationEb',
          self._valueOf(accessLocation), accessAcrossContextBoundaries,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int QV4::Compiler::Context::Member::index'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int QV4::Compiler::Context::Member::index
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context6Member5index', value,
      )

    @scope.SET
    def _setScope(self, value: QQmlJS.AST.VariableScope) -> None:
      """
      Writes Qt's data member 'QQmlJS::AST::VariableScope
      QV4::Compiler::Context::Member::scope'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.AST.VariableScope):
        raise TypeException('scope', value, QQmlJS.AST.VariableScope)
      #  writes the data member QQmlJS::AST::VariableScope
      #      QV4::Compiler::Context::Member::scope
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context6Member5scope', value.value,
      )

    @canEscape.SET
    def _setCanEscape(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Context::Member::canEscape'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('canEscape', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Context::Member::canEscape
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context6Member9canEscape', value,
      )

    @isInjected.SET
    def _setIsInjected(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Context::Member::isInjected'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isInjected', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Context::Member::isInjected
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context6Member10isInjected', value,
      )

    @function.SET
    def _setFunction(self, value: QQmlJS.AST.FunctionExpression) -> None:
      """
      Writes Qt's data member 'QQmlJS::AST::FunctionExpression *
      QV4::Compiler::Context::Member::function'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QQmlJS.AST.FunctionExpression, NoneType)):
        raise TypeException(
            'function', value, QQmlJS.AST.FunctionExpression, NoneType)
      #  writes the data member QQmlJS::AST::FunctionExpression *
      #      QV4::Compiler::Context::Member::function
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context6Member8function',
          self._addressOf(value),
      )

    @declarationLocation.SET
    def _setDeclarationLocation(self, value: QQmlJS.SourceLocation) -> None:
      """
      Writes Qt's data member 'QQmlJS::SourceLocation
      QV4::Compiler::Context::Member::declarationLocation'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.SourceLocation):
        raise TypeException(
            'declarationLocation', value, QQmlJS.SourceLocation)
      #  writes the data member QQmlJS::SourceLocation
      #      QV4::Compiler::Context::Member::declarationLocation
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context6Member19declarationLocation',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Member:
      """
      Gives a new QV4::Compiler::Context::Member made by Qt's copy
      constructor: a C++ QV4::Compiler::Context::Member of its own, which
      Python owns, holding what this one holds.
      """
      return Context.Member(self)

    def __deepcopy__(self, memo: dict) -> Member:
      """As '__copy__': C++ copies a QV4::Compiler::Context::Member whole."""
      return Context.Member(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::Member::Member()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-member.html#Member
      """
      #  QV4::Compiler::Context::Member::Member()
      self._noteCreation(Context.Member, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Context6MemberC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Context.Member) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::Member::Member(const
      QV4::Compiler::Context::Member &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-member.html#Member

      Parameters
      ----------

      other : Context.Member
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Context::Member, which stays Python's own.
      """
      #  QV4::Compiler::Context::Member::Member(const
      #      QV4::Compiler::Context::Member &other)
      self._noteCreation(Context.Member, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Context6MemberC1ERKS2_',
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

  class PropertyDependencyMap(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Context::PropertyDependencyMap: a
    plain Python object standing in front of one C++
    QV4::Compiler::Context::PropertyDependencyMap.

    C++ hands a QV4::Compiler::Context::PropertyDependencyMap around as a
    copy, so every C++ QV4::Compiler::Context::PropertyDependencyMap behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Context::PropertyDependencyMap that
    has a ritual and that Python can call so far, 1 name in all: 'insert'. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::Compiler::Context::PropertyDependencyMap::~PropertyDependencyMap(
      )': the destructor: Python removes its C++
      QV4::Compiler::Context::PropertyDependencyMap by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::Compiler::Context::PropertyDependencyMap is created at the
      first use, not by 'QV4::Compiler::Context::PropertyDependencyMap(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Context::PropertyDependencyMap back
      gives a copy the ritual made for Python, in a new cute
      QV4::Compiler::Context::PropertyDependencyMap.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Context::PropertyDependencyMap'

    #  Qt's '~QV4::Compiler::Context::PropertyDependencyMap()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QV4::Compiler::Context::PropertyDependencyMap behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV48Compiler7Context21PropertyDependencyMapD1Ev')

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

    def __copy__(self) -> PropertyDependencyMap:
      """
      Gives a new QV4::Compiler::Context::PropertyDependencyMap made by Qt's
      copy constructor: a C++ QV4::Compiler::Context::PropertyDependencyMap
      of its own, which Python owns, holding what this one holds.
      """
      return Context.PropertyDependencyMap(self)

    def __deepcopy__(self, memo: dict) -> PropertyDependencyMap:
      """As '__copy__': C++ copies a QV4::Compiler::Context::PropertyDependencyMap whole."""
      return Context.PropertyDependencyMap(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::PropertyDependencyMap::PropertyDependencyMap(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-propertydependencymap.html
      """
      #  QV4::Compiler::Context::PropertyDependencyMap::
      #      PropertyDependencyMap()
      self._noteCreation(
          Context.PropertyDependencyMap, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Context21PropertyDependencyMapC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Context.PropertyDependencyMap) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::PropertyDependencyMap::PropertyDependencyMap(
      const QV4::Compiler::Context::PropertyDependencyMap &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-propertydependencymap.html

      Parameters
      ----------

      other : Context.PropertyDependencyMap
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Context::PropertyDependencyMap, which stays Python's
        own.
      """
      #  QV4::Compiler::Context::PropertyDependencyMap::
      #      PropertyDependencyMap(const
      #      QV4::Compiler::Context::PropertyDependencyMap &other)
      self._noteCreation(
          Context.PropertyDependencyMap, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Context21PropertyDependencyMapC1ERKS2'
              '_',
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

    @overload(int, int)
    def insert(self, key: int, value: int) -> None:
      """
      Calls Qt's 'void
      QV4::Compiler::Context::PropertyDependencyMap::insert(quint32 key,
      quint32 value)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-propertydependencymap.html

      Parameters
      ----------

      key : int
        Passed on as it is.

      value : int
        Passed on as it is.
      """
      #  void QV4::Compiler::Context::PropertyDependencyMap::insert(quint32
      #      key, quint32 value)
      self.uglySide.call(
          'ritual_ZN3QV48Compiler7Context21PropertyDependencyMap6insertEjj',
          key, value,
      )

  class ResolvedName(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Context::ResolvedName: a plain
    Python object standing in front of one C++
    QV4::Compiler::Context::ResolvedName.

    C++ hands a QV4::Compiler::Context::ResolvedName around as a copy, so
    every C++ QV4::Compiler::Context::ResolvedName behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::Compiler::Context::ResolvedName that has a
    ritual and that Python can call so far, 1 name in all: 'isValid'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QV4::Compiler::Context::ResolvedName that Python can read are attributes,
    8 in all: 'type', 'isArgOrEval', 'isConst', 'requiresTDZCheck',
    'isInjected', 'scope', 'index', 'declarationLocation'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::Compiler::Context::ResolvedName::~ResolvedName()': the
      destructor: Python removes its C++ QV4::Compiler::Context::ResolvedName
      by it, and has no other use for it.
    - Qt's 'reads the data member Context::MemberType
      QV4::Compiler::Context::ResolvedName::memberType': gives the enum
      'QV4::Compiler::Context::MemberType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QV4::Compiler::Context::ResolvedName is created at the first
      use, not by 'QV4::Compiler::Context::ResolvedName(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Context::ResolvedName back gives a
      copy the ritual made for Python, in a new cute
      QV4::Compiler::Context::ResolvedName.
    """

    #  The enums Qt writes inside QV4::Compiler::Context::ResolvedName, each
    #  a class in here as in C++, and the names Qt has for the combinations
    #  of its flags enums.

    class Type(CuteNum):
      """
      The enum 'QV4::Compiler::Context::ResolvedName::Type' of Qt, with the 6
      names Qt gives in it.
      """

      Unresolved = Kee[int](0)
      QmlGlobal = Kee[int](1)
      Global = Kee[int](2)
      Local = Kee[int](3)
      Stack = Kee[int](4)
      Import = Kee[int](5)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Context::ResolvedName'

    #  Qt's '~QV4::Compiler::Context::ResolvedName()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QV4::Compiler::Context::ResolvedName behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN3QV48Compiler7Context12ResolvedNameD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Context::ResolvedName, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    type = Field()
    isArgOrEval = Field()
    isConst = Field()
    requiresTDZCheck = Field()
    isInjected = Field()
    scope = Field()
    index = Field()
    declarationLocation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QV4::Compiler::Context::ResolvedName::Type
      QV4::Compiler::Context::ResolvedName::type'.
      """
      #  reads the data member Type
      #      QV4::Compiler::Context::ResolvedName::type
      return Context.ResolvedName.Type(self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName4type',
      ))

    @isArgOrEval.GET
    def _getIsArgOrEval(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::isArgOrEval'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Context::ResolvedName::isArgOrEval
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName11isArgOrEval',
      )

    @isConst.GET
    def _getIsConst(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::isConst'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Context::ResolvedName::isConst
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName7isConst',
      )

    @requiresTDZCheck.GET
    def _getRequiresTDZCheck(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::requiresTDZCheck'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Context::ResolvedName::requiresTDZCheck
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName16requiresTDZCheck',
      )

    @isInjected.GET
    def _getIsInjected(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::isInjected'.
      """
      #  reads the data member bool
      #      QV4::Compiler::Context::ResolvedName::isInjected
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName10isInjected',
      )

    @scope.GET
    def _getScope(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Compiler::Context::ResolvedName::scope'.
      """
      #  reads the data member int
      #      QV4::Compiler::Context::ResolvedName::scope
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName5scope',
      )

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::Compiler::Context::ResolvedName::index'.
      """
      #  reads the data member int
      #      QV4::Compiler::Context::ResolvedName::index
      return self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName5index',
      )

    @declarationLocation.GET
    def _getDeclarationLocation(self) -> QQmlJS.SourceLocation:
      """
      Reads Qt's data member 'QQmlJS::SourceLocation
      QV4::Compiler::Context::ResolvedName::declarationLocation' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QV4::Compiler::Context::ResolvedName. It keeps this
      object alive while it is held.
      """
      #  reads the data member QQmlJS::SourceLocation
      #      QV4::Compiler::Context::ResolvedName::declarationLocation
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Context12ResolvedName19declarationLocat'
          'ion',
      )
      return QQmlJS.SourceLocation._cuteInside(address, self)

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QV4::Compiler::Context::ResolvedName::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-resolvedname.html#isValid
      """
      #  bool QV4::Compiler::Context::ResolvedName::isValid() const
      return self.uglySide.call(
          'ritual_ZNK3QV48Compiler7Context12ResolvedName7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QV4::Compiler::Context::ResolvedName::Type
      QV4::Compiler::Context::ResolvedName::type'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Context.ResolvedName.Type):
        raise TypeException('type', value, Context.ResolvedName.Type)
      #  writes the data member Type
      #      QV4::Compiler::Context::ResolvedName::type
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName4type', value.value,
      )

    @isArgOrEval.SET
    def _setIsArgOrEval(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::isArgOrEval'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isArgOrEval', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Context::ResolvedName::isArgOrEval
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName11isArgOrEval',
          value,
      )

    @isConst.SET
    def _setIsConst(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::isConst'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isConst', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Context::ResolvedName::isConst
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName7isConst', value,
      )

    @requiresTDZCheck.SET
    def _setRequiresTDZCheck(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::requiresTDZCheck'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('requiresTDZCheck', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Context::ResolvedName::requiresTDZCheck
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName16requiresTDZCheck',
          value,
      )

    @isInjected.SET
    def _setIsInjected(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::Compiler::Context::ResolvedName::isInjected'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isInjected', value, bool)
      #  writes the data member bool
      #      QV4::Compiler::Context::ResolvedName::isInjected
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName10isInjected',
          value,
      )

    @scope.SET
    def _setScope(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Compiler::Context::ResolvedName::scope'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('scope', value, int)
      #  writes the data member int
      #      QV4::Compiler::Context::ResolvedName::scope
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName5scope', value,
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::Compiler::Context::ResolvedName::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int
      #      QV4::Compiler::Context::ResolvedName::index
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName5index', value,
      )

    @declarationLocation.SET
    def _setDeclarationLocation(self, value: QQmlJS.SourceLocation) -> None:
      """
      Writes Qt's data member 'QQmlJS::SourceLocation
      QV4::Compiler::Context::ResolvedName::declarationLocation'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.SourceLocation):
        raise TypeException(
            'declarationLocation', value, QQmlJS.SourceLocation)
      #  writes the data member QQmlJS::SourceLocation
      #      QV4::Compiler::Context::ResolvedName::declarationLocation
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context12ResolvedName19declarationLocat'
          'ion',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ResolvedName:
      """
      Gives a new QV4::Compiler::Context::ResolvedName made by Qt's copy
      constructor: a C++ QV4::Compiler::Context::ResolvedName of its own,
      which Python owns, holding what this one holds.
      """
      return Context.ResolvedName(self)

    def __deepcopy__(self, memo: dict) -> ResolvedName:
      """As '__copy__': C++ copies a QV4::Compiler::Context::ResolvedName whole."""
      return Context.ResolvedName(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::ResolvedName::ResolvedName()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-resolvedname.html
      """
      #  QV4::Compiler::Context::ResolvedName::ResolvedName()
      self._noteCreation(Context.ResolvedName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Context12ResolvedNameC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: Context.ResolvedName) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::ResolvedName::ResolvedName(const
      QV4::Compiler::Context::ResolvedName &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-resolvedname.html

      Parameters
      ----------

      other : Context.ResolvedName
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Context::ResolvedName, which stays Python's own.
      """
      #  QV4::Compiler::Context::ResolvedName::ResolvedName(const
      #      QV4::Compiler::Context::ResolvedName &other)
      self._noteCreation(Context.ResolvedName, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN3QV48Compiler7Context12ResolvedNameC1ERKS2_',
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

  class SourceLocationTable(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::Compiler::Context::SourceLocationTable: a
    plain Python object standing in front of one C++
    QV4::Compiler::Context::SourceLocationTable.

    C++ hands a QV4::Compiler::Context::SourceLocationTable around as a copy,
    so every C++ QV4::Compiler::Context::SourceLocationTable behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::Compiler::Context::SourceLocationTable yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QV4::Compiler::Context::SourceLocationTable that Python can read are
    attributes, 1 in all: 'entries'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::Compiler::Context::SourceLocationTable::~SourceLocationTable()':
      the destructor: Python removes its C++
      QV4::Compiler::Context::SourceLocationTable by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QV4::Compiler::Context::SourceLocationTable is created at the
      first use, not by 'QV4::Compiler::Context::SourceLocationTable(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::Compiler::Context::SourceLocationTable back
      gives a copy the ritual made for Python, in a new cute
      QV4::Compiler::Context::SourceLocationTable.
    """

    #  The classes Qt writes inside
    #  QV4::Compiler::Context::SourceLocationTable, each a class in here as
    #  in C++.

    class Entry(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      QV4::Compiler::Context::SourceLocationTable::Entry: a plain Python
      object standing in front of one C++
      QV4::Compiler::Context::SourceLocationTable::Entry.

      C++ hands a QV4::Compiler::Context::SourceLocationTable::Entry around
      as a copy, so every C++
      QV4::Compiler::Context::SourceLocationTable::Entry behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QV4::Compiler::Context::SourceLocationTable::Entry
      yet. It can be made from Python, in 2 ways; see '__init__'. The data
      members of Qt's QV4::Compiler::Context::SourceLocationTable::Entry that
      Python can read are attributes, 2 in all: 'offset', 'location'; see the
      section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QV4::Compiler::Context::SourceLocationTable::Entry::~Entry()':
        the destructor: Python removes its C++
        QV4::Compiler::Context::SourceLocationTable::Entry by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QV4::Compiler::Context::SourceLocationTable::Entry is created
        at the first use, not by
        'QV4::Compiler::Context::SourceLocationTable::Entry(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        QV4::Compiler::Context::SourceLocationTable::Entry back gives a copy
        the ritual made for Python, in a new cute
        QV4::Compiler::Context::SourceLocationTable::Entry.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QV4::Compiler::Context::SourceLocationTable::Entry'

      #  Qt's '~QV4::Compiler::Context::SourceLocationTable::Entry()'. Naming
      #  it makes this a value class: Python owns every C++
      #  QV4::Compiler::Context::SourceLocationTable::Entry behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN3QV48Compiler7Context19SourceLocationTable5EntryD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  QV4::Compiler::Context::SourceLocationTable::Entry, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      offset = Field()
      location = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @offset.GET
      def _getOffset(self) -> int:
        """
        Reads Qt's data member 'quint32
        QV4::Compiler::Context::SourceLocationTable::Entry::offset'.
        """
        #  reads the data member quint32
        #      QV4::Compiler::Context::SourceLocationTable::Entry::offset
        return self.uglySide.call(
            'ritual_get_3QV48Compiler7Context19SourceLocationTable5Entry6of'
            'fset',
        )

      @location.GET
      def _getLocation(self) -> QQmlJS.SourceLocation:
        """
        Reads Qt's data member 'QQmlJS::SourceLocation
        QV4::Compiler::Context::SourceLocationTable::Entry::location' in
        place: what it gives stands for the member itself, and a change made
        through it changes this
        QV4::Compiler::Context::SourceLocationTable::Entry. It keeps this
        object alive while it is held.
        """
        #  reads the data member QQmlJS::SourceLocation
        #      QV4::Compiler::Context::SourceLocationTable::Entry::location
        address = self.uglySide.call(
            'ritual_get_3QV48Compiler7Context19SourceLocationTable5Entry8lo'
            'cation',
        )
        return QQmlJS.SourceLocation._cuteInside(address, self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @offset.SET
      def _setOffset(self, value: int) -> None:
        """
        Writes Qt's data member 'quint32
        QV4::Compiler::Context::SourceLocationTable::Entry::offset'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('offset', value, int)
        #  writes the data member quint32
        #      QV4::Compiler::Context::SourceLocationTable::Entry::offset
        self.uglySide.call(
            'ritual_set_3QV48Compiler7Context19SourceLocationTable5Entry6of'
            'fset',
            value,
        )

      @location.SET
      def _setLocation(self, value: QQmlJS.SourceLocation) -> None:
        """
        Writes Qt's data member 'QQmlJS::SourceLocation
        QV4::Compiler::Context::SourceLocationTable::Entry::location'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QQmlJS.SourceLocation):
          raise TypeException('location', value, QQmlJS.SourceLocation)
        #  writes the data member QQmlJS::SourceLocation
        #      QV4::Compiler::Context::SourceLocationTable::Entry::location
        self.uglySide.call(
            'ritual_set_3QV48Compiler7Context19SourceLocationTable5Entry8lo'
            'cation',
            self._valueOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Entry:
        """
        Gives a new QV4::Compiler::Context::SourceLocationTable::Entry made
        by Qt's copy constructor: a C++
        QV4::Compiler::Context::SourceLocationTable::Entry of its own, which
        Python owns, holding what this one holds.
        """
        return Context.SourceLocationTable.Entry(self)

      def __deepcopy__(self, memo: dict) -> Entry:
        """As '__copy__': C++ copies a QV4::Compiler::Context::SourceLocationTable::Entry whole."""
        return Context.SourceLocationTable.Entry(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QV4::Compiler::Context::SourceLocationTable::Entry::Entry()', which
        is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qv4-compiler-context-sourcelocationtable-entry.html
        """
        #  QV4::Compiler::Context::SourceLocationTable::Entry::Entry()
        self._noteCreation(
            Context.SourceLocationTable.Entry, lambda: Rituals.callFrom(
                'QtQml',
                'ritual_ZN3QV48Compiler7Context19SourceLocationTable5EntryC'
                '1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: Context.SourceLocationTable.Entry) -> None:
        """
        Notes what was given, for Qt's
        'QV4::Compiler::Context::SourceLocationTable::Entry::Entry(const
        QV4::Compiler::Context::SourceLocationTable::Entry &other)', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qv4-compiler-context-sourcelocationtable-entry.html

        Parameters
        ----------

        other : Context.SourceLocationTable.Entry
          Passed on as a value: Qt reads the C++
          QV4::Compiler::Context::SourceLocationTable::Entry, which stays
          Python's own.
        """
        #  QV4::Compiler::Context::SourceLocationTable::Entry::Entry(const
        #      QV4::Compiler::Context::SourceLocationTable::Entry &other)
        self._noteCreation(
            Context.SourceLocationTable.Entry, lambda: Rituals.callFrom(
                'QtQml',
                'ritual_ZN3QV48Compiler7Context19SourceLocationTable5EntryC'
                '1ERKS3_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Qt's 'QList<QV4::Compiler::Context::SourceLocationTable::Entry>': the
    #  list of QV4::Compiler::Context::SourceLocationTable::Entry, which
    #  'QList[Entry]' gives. It is made here, so that there is one as soon as
    #  there can be a QV4::Compiler::Context::SourceLocationTable::Entry.
    QList.createSpecialization(
        Entry, 'value',
        make='ritual_list_make_QV4__Compiler__Context__SourceLocationTable__Entry',
        add='ritual_list_add_QV4__Compiler__Context__SourceLocationTable__Entry',
        size='ritual_list_size_QV4__Compiler__Context__SourceLocationTable__Entry',
        at='ritual_list_at_QV4__Compiler__Context__SourceLocationTable__Entry',
        drop='ritual_list_drop_QV4__Compiler__Context__SourceLocationTable__Entry',
    )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::Compiler::Context::SourceLocationTable'

    #  Qt's '~QV4::Compiler::Context::SourceLocationTable()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QV4::Compiler::Context::SourceLocationTable behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV48Compiler7Context19SourceLocationTableD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QV4::Compiler::Context::SourceLocationTable,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    entries = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @entries.GET
    def _getEntries(self) -> QList[Entry]:
      """
      Reads Qt's data member
      'QList<QV4::Compiler::Context::SourceLocationTable::Entry>
      QV4::Compiler::Context::SourceLocationTable::entries' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QV4::Compiler::Context::SourceLocationTable. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<Entry>
      #      QV4::Compiler::Context::SourceLocationTable::entries
      address = self.uglySide.call(
          'ritual_get_3QV48Compiler7Context19SourceLocationTable7entries',
      )
      return QList[QV4.Compiler.Context.SourceLocationTable.Entry]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @entries.SET
    def _setEntries(self, value: QList[Entry]) -> None:
      """
      Writes Qt's data member
      'QList<QV4::Compiler::Context::SourceLocationTable::Entry>
      QV4::Compiler::Context::SourceLocationTable::entries'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QV4.Compiler.Context.SourceLocationTable.Entry](value)
      if not isinstance(value, QList[QV4.Compiler.Context.SourceLocationTable.Entry]):
        raise TypeException(
            'entries', value, QList[QV4.Compiler.Context.SourceLocationTable.Entry])
      #  writes the data member QList<Entry>
      #      QV4::Compiler::Context::SourceLocationTable::entries
      self.uglySide.call(
          'ritual_set_3QV48Compiler7Context19SourceLocationTable7entries',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SourceLocationTable:
      """
      Gives a new QV4::Compiler::Context::SourceLocationTable made by Qt's
      copy constructor: a C++ QV4::Compiler::Context::SourceLocationTable of
      its own, which Python owns, holding what this one holds.
      """
      return Context.SourceLocationTable(self)

    def __deepcopy__(self, memo: dict) -> SourceLocationTable:
      """As '__copy__': C++ copies a QV4::Compiler::Context::SourceLocationTable whole."""
      return Context.SourceLocationTable(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::SourceLocationTable::SourceLocationTable()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-sourcelocationtable.html
      """
      #  QV4::Compiler::Context::SourceLocationTable::SourceLocationTable()
      self._noteCreation(
          Context.SourceLocationTable, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Context19SourceLocationTableC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: Context.SourceLocationTable) -> None:
      """
      Notes what was given, for Qt's
      'QV4::Compiler::Context::SourceLocationTable::SourceLocationTable(const
      QV4::Compiler::Context::SourceLocationTable &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compiler-context-sourcelocationtable.html

      Parameters
      ----------

      other : Context.SourceLocationTable
        Passed on as a value: Qt reads the C++
        QV4::Compiler::Context::SourceLocationTable, which stays Python's
        own.
      """
      #  QV4::Compiler::Context::SourceLocationTable::
      #      SourceLocationTable(const
      #      QV4::Compiler::Context::SourceLocationTable &other)
      self._noteCreation(
          Context.SourceLocationTable, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV48Compiler7Context19SourceLocationTableC1ERKS2_',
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
  __qt_class__ = 'QV4::Compiler::Context'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Compiler::Context, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  parent = Field()
  name = Field()
  line = Field()
  column = Field()
  registerCountInFunction = Field()
  functionIndex = Field()
  blockIndex = Field()
  usedVariables = Field()
  formals = Field()
  arguments = Field()
  returnType = Field()
  locals = Field()
  moduleRequests = Field()
  importEntries = Field()
  exportEntries = Field()
  localNameForDefaultExport = Field()
  nestedContexts = Field()
  controlFlow = Field()
  code = Field()
  lineAndStatementNumberMapping = Field()
  nRegisters = Field()
  registerOffset = Field()
  sizeOfLocalTemporalDeadZone = Field()
  firstTemporalDeadZoneRegister = Field()
  sizeOfRegisterTemporalDeadZone = Field()
  hasDirectEval = Field()
  allVarsEscape = Field()
  hasNestedFunctions = Field()
  isStrict = Field()
  isArrowFunction = Field()
  isGenerator = Field()
  usesThis = Field()
  innerFunctionAccessesThis = Field()
  innerFunctionAccessesNewTarget = Field()
  returnsClosure = Field()
  argumentsCanEscape = Field()
  requiresExecutionContext = Field()
  isWithBlock = Field()
  isCatchBlock = Field()
  caughtVariable = Field()
  lastBlockInitializerLocation = Field()
  usesArgumentsObject = Field()
  contextType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.GET
  def _getParent(self) -> Optional[Context]:
    """
    Reads Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Context::parent'.
    """
    #  reads the data member Context * QV4::Compiler::Context::parent
    address = self.uglySide.call('ritual_get_3QV48Compiler7Context6parent')
    return Context._cuteAt(address)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::Context::name'.
    """
    #  reads the data member QString QV4::Compiler::Context::name
    return self.uglySide.call('ritual_get_3QV48Compiler7Context4name')

  @line.GET
  def _getLine(self) -> int:
    """
    Reads Qt's data member 'int QV4::Compiler::Context::line'.
    """
    #  reads the data member int QV4::Compiler::Context::line
    return self.uglySide.call('ritual_get_3QV48Compiler7Context4line')

  @column.GET
  def _getColumn(self) -> int:
    """
    Reads Qt's data member 'int QV4::Compiler::Context::column'.
    """
    #  reads the data member int QV4::Compiler::Context::column
    return self.uglySide.call('ritual_get_3QV48Compiler7Context6column')

  @registerCountInFunction.GET
  def _getRegisterCountInFunction(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::Compiler::Context::registerCountInFunction'.
    """
    #  reads the data member int
    #      QV4::Compiler::Context::registerCountInFunction
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context23registerCountInFunction',
    )

  @functionIndex.GET
  def _getFunctionIndex(self) -> int:
    """
    Reads Qt's data member 'int QV4::Compiler::Context::functionIndex'.
    """
    #  reads the data member int QV4::Compiler::Context::functionIndex
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context13functionIndex',
    )

  @blockIndex.GET
  def _getBlockIndex(self) -> int:
    """
    Reads Qt's data member 'int QV4::Compiler::Context::blockIndex'.
    """
    #  reads the data member int QV4::Compiler::Context::blockIndex
    return self.uglySide.call('ritual_get_3QV48Compiler7Context10blockIndex')

  @usedVariables.GET
  def _getUsedVariables(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString>
    QV4::Compiler::Context::usedVariables' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member QSet<QString>
    #      QV4::Compiler::Context::usedVariables
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context13usedVariables',
    )
    return QSet[str]._cuteInside(address, self)

  @formals.GET
  def _getFormals(self) -> Optional[QQmlJS.AST.FormalParameterList]:
    """
    Reads Qt's data member 'QQmlJS::AST::FormalParameterList *
    QV4::Compiler::Context::formals'.
    """
    #  reads the data member QQmlJS::AST::FormalParameterList *
    #      QV4::Compiler::Context::formals
    address = self.uglySide.call('ritual_get_3QV48Compiler7Context7formals')
    return QQmlJS.AST.FormalParameterList._cuteAt(address)

  @arguments.GET
  def _getArguments(self) -> QQmlJS.AST.BoundNames:
    """
    Reads Qt's data member 'QQmlJS::AST::BoundNames
    QV4::Compiler::Context::arguments' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::AST::BoundNames
    #      QV4::Compiler::Context::arguments
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context9arguments',
    )
    return QQmlJS.AST.BoundNames._cuteInside(address, self)

  @returnType.GET
  def _getReturnType(self) -> Optional[QQmlJS.AST.Type]:
    """
    Reads Qt's data member 'QQmlJS::AST::Type *
    QV4::Compiler::Context::returnType'.
    """
    #  reads the data member QQmlJS::AST::Type *
    #      QV4::Compiler::Context::returnType
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context10returnType',
    )
    return QQmlJS.AST.Type._cuteAt(address)

  @locals.GET
  def _getLocals(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QV4::Compiler::Context::locals' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::Compiler::Context. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList QV4::Compiler::Context::locals
    address = self.uglySide.call('ritual_get_3QV48Compiler7Context6locals')
    return QStringList._cuteInside(address, self)

  @moduleRequests.GET
  def _getModuleRequests(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QV4::Compiler::Context::moduleRequests' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList
    #      QV4::Compiler::Context::moduleRequests
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context14moduleRequests',
    )
    return QStringList._cuteInside(address, self)

  @importEntries.GET
  def _getImportEntries(self) -> QList[QV4.Compiler.ImportEntry]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::ImportEntry>
    QV4::Compiler::Context::importEntries' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ImportEntry>
    #      QV4::Compiler::Context::importEntries
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context13importEntries',
    )
    return QList[QV4.Compiler.ImportEntry]._cuteInside(address, self)

  @exportEntries.GET
  def _getExportEntries(self) -> QList[QV4.Compiler.ExportEntry]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Context::exportEntries' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ExportEntry>
    #      QV4::Compiler::Context::exportEntries
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context13exportEntries',
    )
    return QList[QV4.Compiler.ExportEntry]._cuteInside(address, self)

  @localNameForDefaultExport.GET
  def _getLocalNameForDefaultExport(self) -> str:
    """
    Reads Qt's data member 'QString
    QV4::Compiler::Context::localNameForDefaultExport'.
    """
    #  reads the data member QString
    #      QV4::Compiler::Context::localNameForDefaultExport
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context25localNameForDefaultExport',
    )

  @nestedContexts.GET
  def _getNestedContexts(self) -> QList[Context]:
    """
    Reads Qt's data member 'QList<QV4::Compiler::Context *>
    QV4::Compiler::Context::nestedContexts' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Context *>
    #      QV4::Compiler::Context::nestedContexts
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context14nestedContexts',
    )
    return QList[Context]._cuteInside(address, self)

  @controlFlow.GET
  def _getControlFlow(self) -> Optional[QV4.Compiler.ControlFlow]:
    """
    Reads Qt's data member 'QV4::Compiler::ControlFlow *
    QV4::Compiler::Context::controlFlow'.
    """
    #  reads the data member ControlFlow *
    #      QV4::Compiler::Context::controlFlow
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context11controlFlow',
    )
    return QV4.Compiler.ControlFlow._cuteAt(address)

  @code.GET
  def _getCode(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QV4::Compiler::Context::code' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QV4::Compiler::Context. It keeps this object
    alive while it is held.
    """
    #  reads the data member QByteArray QV4::Compiler::Context::code
    address = self.uglySide.call('ritual_get_3QV48Compiler7Context4code')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @lineAndStatementNumberMapping.GET
  def _getLineAndStatementNumberMapping(
      self,
  ) -> QList[QV4.CompiledData.CodeOffsetToLineAndStatement]:
    """
    Reads Qt's data member
    'QList<QV4::CompiledData::CodeOffsetToLineAndStatement>
    QV4::Compiler::Context::lineAndStatementNumberMapping' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member
    #      QList<CompiledData::CodeOffsetToLineAndStatement>
    #      QV4::Compiler::Context::lineAndStatementNumberMapping
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context29lineAndStatementNumberMapping',
    )
    return QList[QV4.CompiledData.CodeOffsetToLineAndStatement]._cuteInside(address, self)

  @nRegisters.GET
  def _getNRegisters(self) -> int:
    """
    Reads Qt's data member 'int QV4::Compiler::Context::nRegisters'.
    """
    #  reads the data member int QV4::Compiler::Context::nRegisters
    return self.uglySide.call('ritual_get_3QV48Compiler7Context10nRegisters')

  @registerOffset.GET
  def _getRegisterOffset(self) -> int:
    """
    Reads Qt's data member 'int QV4::Compiler::Context::registerOffset'.
    """
    #  reads the data member int QV4::Compiler::Context::registerOffset
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context14registerOffset',
    )

  @sizeOfLocalTemporalDeadZone.GET
  def _getSizeOfLocalTemporalDeadZone(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::Compiler::Context::sizeOfLocalTemporalDeadZone'.
    """
    #  reads the data member int
    #      QV4::Compiler::Context::sizeOfLocalTemporalDeadZone
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context27sizeOfLocalTemporalDeadZone',
    )

  @firstTemporalDeadZoneRegister.GET
  def _getFirstTemporalDeadZoneRegister(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::Compiler::Context::firstTemporalDeadZoneRegister'.
    """
    #  reads the data member int
    #      QV4::Compiler::Context::firstTemporalDeadZoneRegister
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context29firstTemporalDeadZoneRegister',
    )

  @sizeOfRegisterTemporalDeadZone.GET
  def _getSizeOfRegisterTemporalDeadZone(self) -> int:
    """
    Reads Qt's data member 'int
    QV4::Compiler::Context::sizeOfRegisterTemporalDeadZone'.
    """
    #  reads the data member int
    #      QV4::Compiler::Context::sizeOfRegisterTemporalDeadZone
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context30sizeOfRegisterTemporalDeadZone',
    )

  @hasDirectEval.GET
  def _getHasDirectEval(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::hasDirectEval'.
    """
    #  reads the data member bool QV4::Compiler::Context::hasDirectEval
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context13hasDirectEval',
    )

  @allVarsEscape.GET
  def _getAllVarsEscape(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::allVarsEscape'.
    """
    #  reads the data member bool QV4::Compiler::Context::allVarsEscape
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context13allVarsEscape',
    )

  @hasNestedFunctions.GET
  def _getHasNestedFunctions(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::hasNestedFunctions'.
    """
    #  reads the data member bool QV4::Compiler::Context::hasNestedFunctions
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context18hasNestedFunctions',
    )

  @isStrict.GET
  def _getIsStrict(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::isStrict'.
    """
    #  reads the data member bool QV4::Compiler::Context::isStrict
    return self.uglySide.call('ritual_get_3QV48Compiler7Context8isStrict')

  @isArrowFunction.GET
  def _getIsArrowFunction(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::isArrowFunction'.
    """
    #  reads the data member bool QV4::Compiler::Context::isArrowFunction
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context15isArrowFunction',
    )

  @isGenerator.GET
  def _getIsGenerator(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::isGenerator'.
    """
    #  reads the data member bool QV4::Compiler::Context::isGenerator
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context11isGenerator',
    )

  @usesThis.GET
  def _getUsesThis(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::usesThis'.
    """
    #  reads the data member bool QV4::Compiler::Context::usesThis
    return self.uglySide.call('ritual_get_3QV48Compiler7Context8usesThis')

  @innerFunctionAccessesThis.GET
  def _getInnerFunctionAccessesThis(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Context::innerFunctionAccessesThis'.
    """
    #  reads the data member bool
    #      QV4::Compiler::Context::innerFunctionAccessesThis
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context25innerFunctionAccessesThis',
    )

  @innerFunctionAccessesNewTarget.GET
  def _getInnerFunctionAccessesNewTarget(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Context::innerFunctionAccessesNewTarget'.
    """
    #  reads the data member bool
    #      QV4::Compiler::Context::innerFunctionAccessesNewTarget
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context30innerFunctionAccessesNewTarget',
    )

  @returnsClosure.GET
  def _getReturnsClosure(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::returnsClosure'.
    """
    #  reads the data member bool QV4::Compiler::Context::returnsClosure
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context14returnsClosure',
    )

  @argumentsCanEscape.GET
  def _getArgumentsCanEscape(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::argumentsCanEscape'.
    """
    #  reads the data member bool QV4::Compiler::Context::argumentsCanEscape
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context18argumentsCanEscape',
    )

  @requiresExecutionContext.GET
  def _getRequiresExecutionContext(self) -> bool:
    """
    Reads Qt's data member 'bool
    QV4::Compiler::Context::requiresExecutionContext'.
    """
    #  reads the data member bool
    #      QV4::Compiler::Context::requiresExecutionContext
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context24requiresExecutionContext',
    )

  @isWithBlock.GET
  def _getIsWithBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::isWithBlock'.
    """
    #  reads the data member bool QV4::Compiler::Context::isWithBlock
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context11isWithBlock',
    )

  @isCatchBlock.GET
  def _getIsCatchBlock(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Compiler::Context::isCatchBlock'.
    """
    #  reads the data member bool QV4::Compiler::Context::isCatchBlock
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context12isCatchBlock',
    )

  @caughtVariable.GET
  def _getCaughtVariable(self) -> str:
    """
    Reads Qt's data member 'QString QV4::Compiler::Context::caughtVariable'.
    """
    #  reads the data member QString QV4::Compiler::Context::caughtVariable
    return self.uglySide.call(
        'ritual_get_3QV48Compiler7Context14caughtVariable',
    )

  @lastBlockInitializerLocation.GET
  def _getLastBlockInitializerLocation(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QV4::Compiler::Context::lastBlockInitializerLocation' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QV4::Compiler::Context. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlJS::SourceLocation
    #      QV4::Compiler::Context::lastBlockInitializerLocation
    address = self.uglySide.call(
        'ritual_get_3QV48Compiler7Context28lastBlockInitializerLocation',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @usesArgumentsObject.GET
  def _getUsesArgumentsObject(self) -> UsesArgumentsObject:
    """
    Reads Qt's data member 'QV4::Compiler::Context::UsesArgumentsObject
    QV4::Compiler::Context::usesArgumentsObject'.
    """
    #  reads the data member UsesArgumentsObject
    #      QV4::Compiler::Context::usesArgumentsObject
    return Context.UsesArgumentsObject(self.uglySide.call(
        'ritual_get_3QV48Compiler7Context19usesArgumentsObject',
    ))

  @contextType.GET
  def _getContextType(self) -> QV4.Compiler.ContextType:
    """
    Reads Qt's data member 'QV4::Compiler::ContextType
    QV4::Compiler::Context::contextType'.
    """
    #  reads the data member ContextType QV4::Compiler::Context::contextType
    return QV4.Compiler.ContextType(self.uglySide.call(
        'ritual_get_3QV48Compiler7Context11contextType',
    ))

  @overload(str)
  def hasArgument(self, name: str) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Context::hasArgument(const QString &name)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#hasArgument

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QV4::Compiler::Context::hasArgument(const QString &name) const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Context11hasArgumentERK7QString', name,
    )

  @overload(str)
  def findArgument(self, name: str) -> Tuple[int, bool]:
    """
    Calls Qt's 'int QV4::Compiler::Context::findArgument(const QString &name,
    bool *isInjected) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#findArgument

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[int, bool]
      What Qt gave back. Then what Qt left in 'isInjected'.
    """
    #  int QV4::Compiler::Context::findArgument(const QString &name, bool
    #      *isInjected) const
    isInjected = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Context12findArgumentERK7QStringPb',
        name, ctypes.addressof(isInjected),
    )
    return given, isInjected.value

  @overload(str)
  def findMember(self, name: str) -> Member:
    """
    Calls Qt's 'Member QV4::Compiler::Context::findMember(const QString
    &name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#findMember

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Member
      A new cute QV4::Compiler::Context::Member around the copy Qt gave back.
      Python owns it.
    """
    #  Member QV4::Compiler::Context::findMember(const QString &name) const
    address = self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Context10findMemberERK7QString', name,
    )
    return QV4.Compiler.Context.Member._cuteOwning(address)

  @overload(str, object)
  def memberInfo(self, name: str, m: object) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Context::memberInfo(const QString &name,
    const Member **m) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#memberInfo

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    m : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  bool QV4::Compiler::Context::memberInfo(const QString &name, const
    #      Member **m) const
    m = self._memoryOf(m, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Context10memberInfoERK7QStringPPKNS1_6Memb'
        'erE',
        name, m[0],
    )

  def requiresImplicitReturnValue(self) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Context::requiresImplicitReturnValue()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html
    """
    #  bool QV4::Compiler::Context::requiresImplicitReturnValue() const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Context27requiresImplicitReturnValueEv',
    )

  def canHaveTailCalls(self) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Context::canHaveTailCalls() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#canHaveTailCalls
    """
    #  bool QV4::Compiler::Context::canHaveTailCalls() const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Context16canHaveTailCallsEv',
    )

  def isCaseBlock(self) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Context::isCaseBlock() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#isCaseBlock
    """
    #  bool QV4::Compiler::Context::isCaseBlock() const
    return self.uglySide.call(
        'ritual_ZNK3QV48Compiler7Context11isCaseBlockEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.SET
  def _setParent(self, value: Context) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Context *
    QV4::Compiler::Context::parent'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Context, NoneType)):
      raise TypeException('parent', value, Context, NoneType)
    #  writes the data member Context * QV4::Compiler::Context::parent
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context6parent', self._addressOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::Context::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QV4::Compiler::Context::name
    self.uglySide.call('ritual_set_3QV48Compiler7Context4name', value)

  @line.SET
  def _setLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Compiler::Context::line'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('line', value, int)
    #  writes the data member int QV4::Compiler::Context::line
    self.uglySide.call('ritual_set_3QV48Compiler7Context4line', value)

  @column.SET
  def _setColumn(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Compiler::Context::column'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('column', value, int)
    #  writes the data member int QV4::Compiler::Context::column
    self.uglySide.call('ritual_set_3QV48Compiler7Context6column', value)

  @registerCountInFunction.SET
  def _setRegisterCountInFunction(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Compiler::Context::registerCountInFunction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('registerCountInFunction', value, int)
    #  writes the data member int
    #      QV4::Compiler::Context::registerCountInFunction
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context23registerCountInFunction', value,
    )

  @functionIndex.SET
  def _setFunctionIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Compiler::Context::functionIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('functionIndex', value, int)
    #  writes the data member int QV4::Compiler::Context::functionIndex
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context13functionIndex', value,
    )

  @blockIndex.SET
  def _setBlockIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Compiler::Context::blockIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockIndex', value, int)
    #  writes the data member int QV4::Compiler::Context::blockIndex
    self.uglySide.call('ritual_set_3QV48Compiler7Context10blockIndex', value)

  @usedVariables.SET
  def _setUsedVariables(self, value: QSet[str]) -> None:
    """
    Writes Qt's data member 'QSet<QString>
    QV4::Compiler::Context::usedVariables'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException('usedVariables', value, QSet[str])
    #  writes the data member QSet<QString>
    #      QV4::Compiler::Context::usedVariables
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context13usedVariables',
        self._valueOf(value),
    )

  @formals.SET
  def _setFormals(self, value: QQmlJS.AST.FormalParameterList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::FormalParameterList *
    QV4::Compiler::Context::formals'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.FormalParameterList, NoneType)):
      raise TypeException(
          'formals', value, QQmlJS.AST.FormalParameterList, NoneType)
    #  writes the data member QQmlJS::AST::FormalParameterList *
    #      QV4::Compiler::Context::formals
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context7formals', self._addressOf(value),
    )

  @arguments.SET
  def _setArguments(self, value: QQmlJS.AST.BoundNames) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::BoundNames
    QV4::Compiler::Context::arguments'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.AST.BoundNames):
      raise TypeException('arguments', value, QQmlJS.AST.BoundNames)
    #  writes the data member QQmlJS::AST::BoundNames
    #      QV4::Compiler::Context::arguments
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context9arguments', self._valueOf(value),
    )

  @returnType.SET
  def _setReturnType(self, value: QQmlJS.AST.Type) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Type *
    QV4::Compiler::Context::returnType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Type, NoneType)):
      raise TypeException('returnType', value, QQmlJS.AST.Type, NoneType)
    #  writes the data member QQmlJS::AST::Type *
    #      QV4::Compiler::Context::returnType
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context10returnType',
        self._addressOf(value),
    )

  @locals.SET
  def _setLocals(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QV4::Compiler::Context::locals'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('locals', value, QStringList)
    #  writes the data member QStringList QV4::Compiler::Context::locals
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context6locals', self._valueOf(value),
    )

  @moduleRequests.SET
  def _setModuleRequests(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QV4::Compiler::Context::moduleRequests'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('moduleRequests', value, QStringList)
    #  writes the data member QStringList
    #      QV4::Compiler::Context::moduleRequests
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context14moduleRequests',
        self._valueOf(value),
    )

  @importEntries.SET
  def _setImportEntries(
      self,
      value: QList[QV4.Compiler.ImportEntry],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::ImportEntry>
    QV4::Compiler::Context::importEntries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.ImportEntry](value)
    if not isinstance(value, QList[QV4.Compiler.ImportEntry]):
      raise TypeException(
          'importEntries', value, QList[QV4.Compiler.ImportEntry])
    #  writes the data member QList<ImportEntry>
    #      QV4::Compiler::Context::importEntries
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context13importEntries',
        self._valueOf(value),
    )

  @exportEntries.SET
  def _setExportEntries(
      self,
      value: QList[QV4.Compiler.ExportEntry],
  ) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::ExportEntry>
    QV4::Compiler::Context::exportEntries'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Compiler.ExportEntry](value)
    if not isinstance(value, QList[QV4.Compiler.ExportEntry]):
      raise TypeException(
          'exportEntries', value, QList[QV4.Compiler.ExportEntry])
    #  writes the data member QList<ExportEntry>
    #      QV4::Compiler::Context::exportEntries
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context13exportEntries',
        self._valueOf(value),
    )

  @localNameForDefaultExport.SET
  def _setLocalNameForDefaultExport(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QV4::Compiler::Context::localNameForDefaultExport'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('localNameForDefaultExport', value, str)
    #  writes the data member QString
    #      QV4::Compiler::Context::localNameForDefaultExport
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context25localNameForDefaultExport', value,
    )

  @nestedContexts.SET
  def _setNestedContexts(self, value: QList[Context]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Compiler::Context *>
    QV4::Compiler::Context::nestedContexts'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Context](value)
    if not isinstance(value, QList[Context]):
      raise TypeException('nestedContexts', value, QList[Context])
    #  writes the data member QList<Context *>
    #      QV4::Compiler::Context::nestedContexts
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context14nestedContexts',
        self._valueOf(value),
    )

  @controlFlow.SET
  def _setControlFlow(self, value: QV4.Compiler.ControlFlow) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::ControlFlow *
    QV4::Compiler::Context::controlFlow'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.ControlFlow, NoneType)):
      raise TypeException(
          'controlFlow', value, QV4.Compiler.ControlFlow, NoneType)
    #  writes the data member ControlFlow *
    #      QV4::Compiler::Context::controlFlow
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context11controlFlow',
        self._addressOf(value),
    )

  @code.SET
  def _setCode(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QV4::Compiler::Context::code'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('code', value, QByteArray)
    #  writes the data member QByteArray QV4::Compiler::Context::code
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context4code', self._valueOf(value),
    )

  @lineAndStatementNumberMapping.SET
  def _setLineAndStatementNumberMapping(
      self,
      value: QList[QV4.CompiledData.CodeOffsetToLineAndStatement],
  ) -> None:
    """
    Writes Qt's data member
    'QList<QV4::CompiledData::CodeOffsetToLineAndStatement>
    QV4::Compiler::Context::lineAndStatementNumberMapping'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.CompiledData.CodeOffsetToLineAndStatement](value)
    if not isinstance(value, QList[QV4.CompiledData.CodeOffsetToLineAndStatement]):
      raise TypeException(
          'lineAndStatementNumberMapping', value, QList[QV4.CompiledData.CodeOffsetToLineAndStatement])
    #  writes the data member
    #      QList<CompiledData::CodeOffsetToLineAndStatement>
    #      QV4::Compiler::Context::lineAndStatementNumberMapping
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context29lineAndStatementNumberMapping',
        self._valueOf(value),
    )

  @nRegisters.SET
  def _setNRegisters(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Compiler::Context::nRegisters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nRegisters', value, int)
    #  writes the data member int QV4::Compiler::Context::nRegisters
    self.uglySide.call('ritual_set_3QV48Compiler7Context10nRegisters', value)

  @registerOffset.SET
  def _setRegisterOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::Compiler::Context::registerOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('registerOffset', value, int)
    #  writes the data member int QV4::Compiler::Context::registerOffset
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context14registerOffset', value,
    )

  @sizeOfLocalTemporalDeadZone.SET
  def _setSizeOfLocalTemporalDeadZone(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Compiler::Context::sizeOfLocalTemporalDeadZone'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeOfLocalTemporalDeadZone', value, int)
    #  writes the data member int
    #      QV4::Compiler::Context::sizeOfLocalTemporalDeadZone
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context27sizeOfLocalTemporalDeadZone',
        value,
    )

  @firstTemporalDeadZoneRegister.SET
  def _setFirstTemporalDeadZoneRegister(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Compiler::Context::firstTemporalDeadZoneRegister'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('firstTemporalDeadZoneRegister', value, int)
    #  writes the data member int
    #      QV4::Compiler::Context::firstTemporalDeadZoneRegister
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context29firstTemporalDeadZoneRegister',
        value,
    )

  @sizeOfRegisterTemporalDeadZone.SET
  def _setSizeOfRegisterTemporalDeadZone(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QV4::Compiler::Context::sizeOfRegisterTemporalDeadZone'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sizeOfRegisterTemporalDeadZone', value, int)
    #  writes the data member int
    #      QV4::Compiler::Context::sizeOfRegisterTemporalDeadZone
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context30sizeOfRegisterTemporalDeadZone',
        value,
    )

  @hasDirectEval.SET
  def _setHasDirectEval(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::hasDirectEval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasDirectEval', value, bool)
    #  writes the data member bool QV4::Compiler::Context::hasDirectEval
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context13hasDirectEval', value,
    )

  @allVarsEscape.SET
  def _setAllVarsEscape(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::allVarsEscape'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allVarsEscape', value, bool)
    #  writes the data member bool QV4::Compiler::Context::allVarsEscape
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context13allVarsEscape', value,
    )

  @hasNestedFunctions.SET
  def _setHasNestedFunctions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Context::hasNestedFunctions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasNestedFunctions', value, bool)
    #  writes the data member bool QV4::Compiler::Context::hasNestedFunctions
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context18hasNestedFunctions', value,
    )

  @isStrict.SET
  def _setIsStrict(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::isStrict'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isStrict', value, bool)
    #  writes the data member bool QV4::Compiler::Context::isStrict
    self.uglySide.call('ritual_set_3QV48Compiler7Context8isStrict', value)

  @isArrowFunction.SET
  def _setIsArrowFunction(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::isArrowFunction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isArrowFunction', value, bool)
    #  writes the data member bool QV4::Compiler::Context::isArrowFunction
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context15isArrowFunction', value,
    )

  @isGenerator.SET
  def _setIsGenerator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::isGenerator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isGenerator', value, bool)
    #  writes the data member bool QV4::Compiler::Context::isGenerator
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context11isGenerator', value,
    )

  @usesThis.SET
  def _setUsesThis(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::usesThis'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('usesThis', value, bool)
    #  writes the data member bool QV4::Compiler::Context::usesThis
    self.uglySide.call('ritual_set_3QV48Compiler7Context8usesThis', value)

  @innerFunctionAccessesThis.SET
  def _setInnerFunctionAccessesThis(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Context::innerFunctionAccessesThis'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('innerFunctionAccessesThis', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Context::innerFunctionAccessesThis
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context25innerFunctionAccessesThis', value,
    )

  @innerFunctionAccessesNewTarget.SET
  def _setInnerFunctionAccessesNewTarget(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Context::innerFunctionAccessesNewTarget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('innerFunctionAccessesNewTarget', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Context::innerFunctionAccessesNewTarget
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context30innerFunctionAccessesNewTarget',
        value,
    )

  @returnsClosure.SET
  def _setReturnsClosure(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::returnsClosure'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('returnsClosure', value, bool)
    #  writes the data member bool QV4::Compiler::Context::returnsClosure
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context14returnsClosure', value,
    )

  @argumentsCanEscape.SET
  def _setArgumentsCanEscape(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Context::argumentsCanEscape'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('argumentsCanEscape', value, bool)
    #  writes the data member bool QV4::Compiler::Context::argumentsCanEscape
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context18argumentsCanEscape', value,
    )

  @requiresExecutionContext.SET
  def _setRequiresExecutionContext(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QV4::Compiler::Context::requiresExecutionContext'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('requiresExecutionContext', value, bool)
    #  writes the data member bool
    #      QV4::Compiler::Context::requiresExecutionContext
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context24requiresExecutionContext', value,
    )

  @isWithBlock.SET
  def _setIsWithBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::isWithBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isWithBlock', value, bool)
    #  writes the data member bool QV4::Compiler::Context::isWithBlock
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context11isWithBlock', value,
    )

  @isCatchBlock.SET
  def _setIsCatchBlock(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Compiler::Context::isCatchBlock'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isCatchBlock', value, bool)
    #  writes the data member bool QV4::Compiler::Context::isCatchBlock
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context12isCatchBlock', value,
    )

  @caughtVariable.SET
  def _setCaughtVariable(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QV4::Compiler::Context::caughtVariable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('caughtVariable', value, str)
    #  writes the data member QString QV4::Compiler::Context::caughtVariable
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context14caughtVariable', value,
    )

  @lastBlockInitializerLocation.SET
  def _setLastBlockInitializerLocation(
      self,
      value: QQmlJS.SourceLocation,
  ) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QV4::Compiler::Context::lastBlockInitializerLocation'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException(
          'lastBlockInitializerLocation', value, QQmlJS.SourceLocation)
    #  writes the data member QQmlJS::SourceLocation
    #      QV4::Compiler::Context::lastBlockInitializerLocation
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context28lastBlockInitializerLocation',
        self._valueOf(value),
    )

  @usesArgumentsObject.SET
  def _setUsesArgumentsObject(self, value: UsesArgumentsObject) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::Context::UsesArgumentsObject
    QV4::Compiler::Context::usesArgumentsObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Context.UsesArgumentsObject):
      raise TypeException(
          'usesArgumentsObject', value, Context.UsesArgumentsObject)
    #  writes the data member UsesArgumentsObject
    #      QV4::Compiler::Context::usesArgumentsObject
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context19usesArgumentsObject', value.value,
    )

  @contextType.SET
  def _setContextType(self, value: QV4.Compiler.ContextType) -> None:
    """
    Writes Qt's data member 'QV4::Compiler::ContextType
    QV4::Compiler::Context::contextType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.Compiler.ContextType):
      raise TypeException('contextType', value, QV4.Compiler.ContextType)
    #  writes the data member ContextType QV4::Compiler::Context::contextType
    self.uglySide.call(
        'ritual_set_3QV48Compiler7Context11contextType', value.value,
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

  @overload(THIS, QV4.Compiler.ContextType)
  @overload(NoneType, QV4.Compiler.ContextType)
  def __init__(
      self,
      parent: Optional[Context],
      type: QV4.Compiler.ContextType,
  ) -> None:
    """
    Notes what was given, for Qt's 'QV4::Compiler::Context::Context(Context
    *parent, ContextType type)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-compiler-context.html#Context

    Parameters
    ----------

    parent : Optional[Context]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QV4.Compiler.ContextType
      Passed on as its number.
    """
    #  QV4::Compiler::Context::Context(Context *parent, ContextType type)
    self._noteCreation(Context, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV48Compiler7ContextC1EPS1_NS0_11ContextTypeE',
        self._addressOf(parent), type.value,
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

  @overload(str)
  def addUsedVariable(self, name: str) -> None:
    """
    Calls Qt's 'void QV4::Compiler::Context::addUsedVariable(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#addUsedVariable

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QV4::Compiler::Context::addUsedVariable(const QString &name)
    self.uglySide.call(
        'ritual_ZN3QV48Compiler7Context15addUsedVariableERK7QString', name,
    )

  @overload(
      str, MemberType, QQmlJS.AST.VariableScope,
      WAIT['QQmlJS.AST.FunctionExpression'], WAIT['QQmlJS.SourceLocation'],
  )
  @overload(
      str, MemberType, QQmlJS.AST.VariableScope, NoneType,
      WAIT['QQmlJS.SourceLocation'],
  )
  @overload(
      str, MemberType, QQmlJS.AST.VariableScope,
      WAIT['QQmlJS.AST.FunctionExpression'], WAIT['QQmlJS.SourceLocation'],
      bool,
  )
  @overload(
      str, MemberType, QQmlJS.AST.VariableScope, NoneType,
      WAIT['QQmlJS.SourceLocation'], bool,
  )
  def addLocalVar(
      self,
      name: str,
      contextType: MemberType,
      scope: QQmlJS.AST.VariableScope,
      function: Optional[QQmlJS.AST.FunctionExpression],
      declarationLocation: QQmlJS.SourceLocation,
      isInjected: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QV4::Compiler::Context::addLocalVar(const QString &name,
    MemberType contextType, QQmlJS::AST::VariableScope scope,
    QQmlJS::AST::FunctionExpression *function, const QQmlJS::SourceLocation
    &declarationLocation, bool isInjected)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#addLocalVar

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    contextType : MemberType
      Passed on as its number.

    scope : QQmlJS.AST.VariableScope
      Passed on as its number.

    function : Optional[QQmlJS.AST.FunctionExpression]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    declarationLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    isInjected : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QV4::Compiler::Context::addLocalVar(const QString &name,
    #      MemberType contextType, QQmlJS::AST::VariableScope scope,
    #      QQmlJS::AST::FunctionExpression *function, const
    #      QQmlJS::SourceLocation &declarationLocation, bool isInjected)
    return self.uglySide.call(
        'ritual_ZN3QV48Compiler7Context11addLocalVarERK7QStringNS1_10Member'
        'TypeEN6QQmlJS3AST13VariableScopeEPNS7_18FunctionExpressionERKNS6_1'
        '4SourceLocationEb',
        name, contextType.value, scope.value, self._addressOf(function),
        self._valueOf(declarationLocation), isInjected,
    )

  @overload(str, WAIT['QQmlJS.SourceLocation'])
  def resolveName(
      self,
      name: str,
      accessLocation: QQmlJS.SourceLocation,
  ) -> ResolvedName:
    """
    Calls Qt's 'ResolvedName QV4::Compiler::Context::resolveName(const
    QString &name, const QQmlJS::SourceLocation &accessLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compiler-context.html#resolveName

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    accessLocation : QQmlJS.SourceLocation
      Passed on as a value: Qt reads the C++ QQmlJS::SourceLocation, which
      stays Python's own.

    Returns
    -------

    ResolvedName
      A new cute QV4::Compiler::Context::ResolvedName around the copy Qt gave
      back. Python owns it.
    """
    #  ResolvedName QV4::Compiler::Context::resolveName(const QString &name,
    #      const QQmlJS::SourceLocation &accessLocation)
    address = self.uglySide.call(
        'ritual_ZN3QV48Compiler7Context11resolveNameERK7QStringRKN6QQmlJS14'
        'SourceLocationE',
        name, self._valueOf(accessLocation),
    )
    return QV4.Compiler.Context.ResolvedName._cuteOwning(address)

  @staticmethod
  def emitBlockFooter(*__, **_) -> Never:
    """
    Qt's 'void QV4::Compiler::Context::emitBlockFooter(Compiler::Codegen
    *codegen)': leans on
    'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Instr::
    Type, QV4::Moth::Instr const&, int)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Context.emitBlockFooter' has no cute function yet. "
        "Qt's 'void "
        "QV4::Compiler::Context::emitBlockFooter(Compiler::Codegen "
        "*codegen)': leans on "
        "'QV4::Moth::BytecodeGenerator::addInstructionHelper(QV4::Moth::Inst"
        "r::Type, QV4::Moth::Instr const&, int)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def emitBlockHeader(*__, **_) -> Never:
    """
    Qt's 'void QV4::Compiler::Context::emitBlockHeader(Compiler::Codegen
    *codegen)': leans on 'QV4::Moth::BytecodeGenerator::newRegister()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Context.emitBlockHeader' has no cute function yet. "
        "Qt's 'void "
        "QV4::Compiler::Context::emitBlockHeader(Compiler::Codegen "
        "*codegen)': leans on "
        "'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setupFunctionIndices(*__, **_) -> Never:
    """
    Qt's 'void
    QV4::Compiler::Context::setupFunctionIndices(Moth::BytecodeGenerator
    *bytecodeGenerator)': leans on
    'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QV4.Compiler.Context.setupFunctionIndices' has no cute function "
        "yet. Qt's 'void "
        "QV4::Compiler::Context::setupFunctionIndices(Moth::BytecodeGenerato"
        "r *bytecodeGenerator)': leans on "
        "'QV4::Moth::BytecodeGenerator::newRegister()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")


#  Qt's 'QList<QV4::Compiler::Context *>': the list of
#  QV4::Compiler::Context, which 'QList[Context]' gives. It is made here, so
#  that there is one as soon as there can be a QV4::Compiler::Context.
QList.createSpecialization(
    Context, 'address',
    make='ritual_list_make_QV4__Compiler__Context_ptr',
    add='ritual_list_add_QV4__Compiler__Context_ptr',
    size='ritual_list_size_QV4__Compiler__Context_ptr',
    at='ritual_list_at_QV4__Compiler__Context_ptr',
    drop='ritual_list_drop_QV4__Compiler__Context_ptr',
)
