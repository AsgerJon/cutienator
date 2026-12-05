"""
QQmlJSCompilePass binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljscompilepass_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlJSCompilePass to be private: it declares the class in a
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
from ..QtCore import QList
from ..QtQml import QQmlJS, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQmlJSRegisterContent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSRegisterContent = WAIT['QQmlJSRegisterContent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSCompilePass(QV4.Moth.ByteCodeHandler):
  """
  The cute side of Qt's QQmlJSCompilePass: a plain Python object standing in
  front of one C++ QQmlJSCompilePass.

  It is built on the cute 'QV4::Moth::ByteCodeHandler', as Qt's
  QQmlJSCompilePass is built on Qt's QV4::Moth::ByteCodeHandler, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJSCompilePass that has a ritual and that Python
  can call so far, 146 names in all: 'firstRegisterIndex', 'isArgument',
  'argumentType', 'isQmlScopeObject', 'initialState', 'sourceLocation',
  'nonEmptySourceLocation', 'currentSourceLocation',
  'currentNonEmptySourceLocation', 'currentFunctionSourceLocation',
  'addError', 'addSkip', 'instructionManipulatesContext', 'generate_Add',
  'generate_As', 'generate_BitAnd', 'generate_BitAndConst', 'generate_BitOr',
  'generate_BitOrConst', 'generate_BitXor', 'generate_BitXorConst',
  'generate_CallGlobalLookup', 'generate_CallName',
  'generate_CallPossiblyDirectEval', 'generate_CallProperty',
  'generate_CallPropertyLookup', 'generate_CallQmlContextPropertyLookup',
  'generate_CallValue', 'generate_CallWithReceiver',
  'generate_CallWithSpread', 'generate_CheckException',
  'generate_CloneBlockContext', 'generate_CmpEq', 'generate_CmpEqInt',
  'generate_CmpEqNull', 'generate_CmpGe', 'generate_CmpGt', 'generate_CmpIn',
  'generate_CmpInstanceOf', 'generate_CmpLe', 'generate_CmpLt',
  'generate_CmpNe', 'generate_CmpNeInt', 'generate_CmpNeNull',
  'generate_CmpStrictEqual', 'generate_CmpStrictNotEqual',
  'generate_Construct', 'generate_ConstructWithSpread',
  'generate_ConvertThisToObject', 'generate_CreateCallContext',
  'generate_CreateClass', 'generate_CreateMappedArgumentsObject',
  'generate_CreateRestParameter', 'generate_CreateUnmappedArgumentsObject',
  'generate_DeadTemporalZoneCheck', 'generate_Debug', 'generate_DeclareVar',
  'generate_Decrement', 'generate_DefineArray',
  'generate_DefineObjectLiteral', 'generate_DeleteName',
  'generate_DeleteProperty', 'generate_DestructureRestElement',
  'generate_Div', 'generate_Exp', 'generate_GetException',
  'generate_GetIterator', 'generate_GetLookup', 'generate_GetOptionalLookup',
  'generate_GetTemplateObject', 'generate_Increment',
  'generate_InitializeBlockDeadTemporalZone', 'generate_IteratorClose',
  'generate_IteratorNext', 'generate_IteratorNextForYieldStar',
  'generate_Jump', 'generate_JumpFalse', 'generate_JumpNoException',
  'generate_JumpNotUndefined', 'generate_JumpTrue', 'generate_LoadClosure',
  'generate_LoadConst', 'generate_LoadElement', 'generate_LoadFalse',
  'generate_LoadGlobalLookup', 'generate_LoadImport', 'generate_LoadInt',
  'generate_LoadLocal', 'generate_LoadName', 'generate_LoadNull',
  'generate_LoadOptionalProperty', 'generate_LoadProperty',
  'generate_LoadQmlContextPropertyLookup', 'generate_LoadReg',
  'generate_LoadRuntimeString', 'generate_LoadScopedLocal',
  'generate_LoadSuperConstructor', 'generate_LoadSuperProperty',
  'generate_LoadTrue', 'generate_LoadUndefined', 'generate_LoadZero',
  'generate_Mod', 'generate_MoveConst', 'generate_MoveReg',
  'generate_MoveRegExp', 'generate_Mul', 'generate_PopContext',
  'generate_PopScriptContext', 'generate_PushBlockContext',
  'generate_PushCatchContext', 'generate_PushScriptContext',
  'generate_PushWithContext', 'generate_Resume', 'generate_Ret',
  'generate_SetException', 'generate_SetLookup', 'generate_SetUnwindHandler',
  'generate_Shl', 'generate_ShlConst', 'generate_Shr', 'generate_ShrConst',
  'generate_StoreElement', 'generate_StoreLocal', 'generate_StoreNameSloppy',
  'generate_StoreNameStrict', 'generate_StoreProperty', 'generate_StoreReg',
  'generate_StoreScopedLocal', 'generate_StoreSuperProperty', 'generate_Sub',
  'generate_TailCall', 'generate_ThrowException',
  'generate_ThrowOnNullOrUndefined', 'generate_ToObject',
  'generate_TypeofName', 'generate_TypeofValue', 'generate_UCompl',
  'generate_UMinus', 'generate_UNot', 'generate_UPlus', 'generate_UShr',
  'generate_UShrConst', 'generate_UnwindDispatch', 'generate_UnwindToLabel',
  'generate_Yield', 'generate_YieldStar'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QQmlJSCompilePass that Python can read are attributes, 5 in
  all: 'm_jsUnitGenerator', 'm_typeResolver', 'm_pool', 'm_logger',
  'm_function'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSCompilePass::QQmlJSCompilePass(const
    QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::BasicBlocks', which has no cute class yet.
  - Qt's 'State QQmlJSCompilePass::nextStateFromAnnotations(const State
    &oldState, const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::InstructionAnnotations', which has no cute class yet.

  What has no ritual
  ------------------

  5 of the 155 functions Qt declares: 4 forbidden; 1 the compiler refuses its
  ritual as it would be written here.

  What to expect
  --------------

  - The C++ QQmlJSCompilePass is created at the first use, not by
    'QQmlJSCompilePass(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJSCompilePass.
  - Each name of Qt's QQmlJSCompilePass that has no cute function yet,
    '__init__', 'nextStateFromAnnotations', 'sourceLocationEntry', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlJSCompilePass, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class RegisterShortcuts(CuteNum):
    """
    The enum 'QQmlJSCompilePass::RegisterShortcuts' of Qt, with the 8 names
    Qt gives in it.
    """

    InvalidRegister = Kee[int](-1)
    CurrentFunction = Kee[int](0)
    Context = Kee[int](1)
    Accumulator = Kee[int](2)
    This = Kee[int](3)
    NewTarget = Kee[int](4)
    Argc = Kee[int](5)
    FirstArgument = Kee[int](6)

  #  The classes Qt writes inside QQmlJSCompilePass, each a class in here as
  #  in C++.

  class BasicBlock(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSCompilePass::BasicBlock: a plain Python
    object standing in front of one C++ QQmlJSCompilePass::BasicBlock.

    C++ hands a QQmlJSCompilePass::BasicBlock around as a copy, so every C++
    QQmlJSCompilePass::BasicBlock behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlJSCompilePass::BasicBlock yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSCompilePass::BasicBlock that Python can read are attributes, 6 in
    all: 'jumpOrigins', 'readRegisters', 'jumpTarget', 'jumpIsUnconditional',
    'isReturnBlock', 'isThrowBlock'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSCompilePass::BasicBlock::~BasicBlock()': the destructor:
      Python removes its C++ QQmlJSCompilePass::BasicBlock by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlJSCompilePass::BasicBlock is created at the first use, not
      by 'QQmlJSCompilePass::BasicBlock(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSCompilePass::BasicBlock back gives a copy the
      ritual made for Python, in a new cute QQmlJSCompilePass::BasicBlock.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSCompilePass::BasicBlock'

    #  Qt's '~QQmlJSCompilePass::BasicBlock()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlJSCompilePass::BasicBlock behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQmlJSCompilePass10BasicBlockD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSCompilePass::BasicBlock, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    jumpOrigins = Field()
    readRegisters = Field()
    jumpTarget = Field()
    jumpIsUnconditional = Field()
    isReturnBlock = Field()
    isThrowBlock = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @jumpOrigins.GET
    def _getJumpOrigins(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QQmlJSCompilePass::BasicBlock::jumpOrigins' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSCompilePass::BasicBlock. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<int>
      #      QQmlJSCompilePass::BasicBlock::jumpOrigins
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass10BasicBlock11jumpOrigins',
      )
      return QList[int]._cuteInside(address, self)

    @readRegisters.GET
    def _getReadRegisters(self) -> QList[int]:
      """
      Reads Qt's data member 'QList<int>
      QQmlJSCompilePass::BasicBlock::readRegisters' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSCompilePass::BasicBlock. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<int>
      #      QQmlJSCompilePass::BasicBlock::readRegisters
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass10BasicBlock13readRegisters',
      )
      return QList[int]._cuteInside(address, self)

    @jumpTarget.GET
    def _getJumpTarget(self) -> int:
      """
      Reads Qt's data member 'int QQmlJSCompilePass::BasicBlock::jumpTarget'.
      """
      #  reads the data member int QQmlJSCompilePass::BasicBlock::jumpTarget
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass10BasicBlock10jumpTarget',
      )

    @jumpIsUnconditional.GET
    def _getJumpIsUnconditional(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::BasicBlock::jumpIsUnconditional'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::BasicBlock::jumpIsUnconditional
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass10BasicBlock19jumpIsUnconditional',
      )

    @isReturnBlock.GET
    def _getIsReturnBlock(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::BasicBlock::isReturnBlock'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::BasicBlock::isReturnBlock
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass10BasicBlock13isReturnBlock',
      )

    @isThrowBlock.GET
    def _getIsThrowBlock(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::BasicBlock::isThrowBlock'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::BasicBlock::isThrowBlock
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass10BasicBlock12isThrowBlock',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @jumpOrigins.SET
    def _setJumpOrigins(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QQmlJSCompilePass::BasicBlock::jumpOrigins'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('jumpOrigins', value, QList[int])
      #  writes the data member QList<int>
      #      QQmlJSCompilePass::BasicBlock::jumpOrigins
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass10BasicBlock11jumpOrigins',
          self._valueOf(value),
      )

    @readRegisters.SET
    def _setReadRegisters(self, value: QList[int]) -> None:
      """
      Writes Qt's data member 'QList<int>
      QQmlJSCompilePass::BasicBlock::readRegisters'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[int](value)
      if not isinstance(value, QList[int]):
        raise TypeException('readRegisters', value, QList[int])
      #  writes the data member QList<int>
      #      QQmlJSCompilePass::BasicBlock::readRegisters
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass10BasicBlock13readRegisters',
          self._valueOf(value),
      )

    @jumpTarget.SET
    def _setJumpTarget(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSCompilePass::BasicBlock::jumpTarget'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('jumpTarget', value, int)
      #  writes the data member int QQmlJSCompilePass::BasicBlock::jumpTarget
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass10BasicBlock10jumpTarget', value,
      )

    @jumpIsUnconditional.SET
    def _setJumpIsUnconditional(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::BasicBlock::jumpIsUnconditional'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('jumpIsUnconditional', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::BasicBlock::jumpIsUnconditional
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass10BasicBlock19jumpIsUnconditional',
          value,
      )

    @isReturnBlock.SET
    def _setIsReturnBlock(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::BasicBlock::isReturnBlock'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isReturnBlock', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::BasicBlock::isReturnBlock
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass10BasicBlock13isReturnBlock', value,
      )

    @isThrowBlock.SET
    def _setIsThrowBlock(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::BasicBlock::isThrowBlock'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isThrowBlock', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::BasicBlock::isThrowBlock
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass10BasicBlock12isThrowBlock', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BasicBlock:
      """
      Gives a new QQmlJSCompilePass::BasicBlock made by Qt's copy
      constructor: a C++ QQmlJSCompilePass::BasicBlock of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSCompilePass.BasicBlock(self)

    def __deepcopy__(self, memo: dict) -> BasicBlock:
      """As '__copy__': C++ copies a QQmlJSCompilePass::BasicBlock whole."""
      return QQmlJSCompilePass.BasicBlock(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::BasicBlock::BasicBlock()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-basicblock.html#BasicBlock
      """
      #  QQmlJSCompilePass::BasicBlock::BasicBlock()
      self._noteCreation(
          QQmlJSCompilePass.BasicBlock, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass10BasicBlockC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSCompilePass.BasicBlock) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::BasicBlock::BasicBlock(const
      QQmlJSCompilePass::BasicBlock &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-basicblock.html#BasicBlock

      Parameters
      ----------

      other : QQmlJSCompilePass.BasicBlock
        Passed on as a value: Qt reads the C++ QQmlJSCompilePass::BasicBlock,
        which stays Python's own.
      """
      #  QQmlJSCompilePass::BasicBlock::BasicBlock(const
      #      QQmlJSCompilePass::BasicBlock &other)
      self._noteCreation(
          QQmlJSCompilePass.BasicBlock, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass10BasicBlockC1ERKS0_',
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

  class BlocksAndAnnotations(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSCompilePass::BlocksAndAnnotations: a plain
    Python object standing in front of one C++
    QQmlJSCompilePass::BlocksAndAnnotations.

    C++ hands a QQmlJSCompilePass::BlocksAndAnnotations around as a copy, so
    every C++ QQmlJSCompilePass::BlocksAndAnnotations behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSCompilePass::BlocksAndAnnotations yet. It can
    be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlJSCompilePass::BlocksAndAnnotations::~BlocksAndAnnotations()': the
      destructor: Python removes its C++
      QQmlJSCompilePass::BlocksAndAnnotations by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlJSCompilePass::BlocksAndAnnotations is created at the first
      use, not by 'QQmlJSCompilePass::BlocksAndAnnotations(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSCompilePass::BlocksAndAnnotations back gives
      a copy the ritual made for Python, in a new cute
      QQmlJSCompilePass::BlocksAndAnnotations.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSCompilePass::BlocksAndAnnotations'

    #  Qt's '~QQmlJSCompilePass::BlocksAndAnnotations()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlJSCompilePass::BlocksAndAnnotations behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QQmlJSCompilePass20BlocksAndAnnotationsD1Ev')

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

    def __copy__(self) -> BlocksAndAnnotations:
      """
      Gives a new QQmlJSCompilePass::BlocksAndAnnotations made by Qt's copy
      constructor: a C++ QQmlJSCompilePass::BlocksAndAnnotations of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJSCompilePass.BlocksAndAnnotations(self)

    def __deepcopy__(self, memo: dict) -> BlocksAndAnnotations:
      """As '__copy__': C++ copies a QQmlJSCompilePass::BlocksAndAnnotations whole."""
      return QQmlJSCompilePass.BlocksAndAnnotations(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::BlocksAndAnnotations::BlocksAndAnnotations()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-blocksandannotations.html
      """
      #  QQmlJSCompilePass::BlocksAndAnnotations::BlocksAndAnnotations()
      self._noteCreation(
          QQmlJSCompilePass.BlocksAndAnnotations, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass20BlocksAndAnnotationsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSCompilePass.BlocksAndAnnotations,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::BlocksAndAnnotations::BlocksAndAnnotations(const
      QQmlJSCompilePass::BlocksAndAnnotations &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-blocksandannotations.html

      Parameters
      ----------

      other : QQmlJSCompilePass.BlocksAndAnnotations
        Passed on as a value: Qt reads the C++
        QQmlJSCompilePass::BlocksAndAnnotations, which stays Python's own.
      """
      #  QQmlJSCompilePass::BlocksAndAnnotations::BlocksAndAnnotations(const
      #      QQmlJSCompilePass::BlocksAndAnnotations &other)
      self._noteCreation(
          QQmlJSCompilePass.BlocksAndAnnotations, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass20BlocksAndAnnotationsC1ERKS0_',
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

  class Function(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSCompilePass::Function: a plain Python object
    standing in front of one C++ QQmlJSCompilePass::Function.

    C++ hands a QQmlJSCompilePass::Function around as a copy, so every C++
    QQmlJSCompilePass::Function behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlJSCompilePass::Function yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSCompilePass::Function that Python can read are attributes, 11 in
    all: 'addressableScopes', 'argumentTypes', 'registerTypes', 'returnType',
    'qmlScope', 'code', 'sourceLocations', 'isSignalHandler',
    'isQPropertyBinding', 'isProperty', 'isFullyTyped'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSCompilePass::Function::~Function()': the destructor: Python
      removes its C++ QQmlJSCompilePass::Function by it, and has no other use
      for it.
    - Qt's 'writes the data member const SourceLocationTable *
      QQmlJSCompilePass::Function::sourceLocations': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQmlJSCompilePass::Function is created at the first use, not by
      'QQmlJSCompilePass::Function(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSCompilePass::Function back gives a copy the
      ritual made for Python, in a new cute QQmlJSCompilePass::Function.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSCompilePass::Function'

    #  Qt's '~QQmlJSCompilePass::Function()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlJSCompilePass::Function behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQmlJSCompilePass8FunctionD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSCompilePass::Function, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    addressableScopes = Field()
    argumentTypes = Field()
    registerTypes = Field()
    returnType = Field()
    qmlScope = Field()
    code = Field()
    sourceLocations = Field()
    isSignalHandler = Field()
    isQPropertyBinding = Field()
    isProperty = Field()
    isFullyTyped = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @addressableScopes.GET
    def _getAddressableScopes(self) -> QQmlJSScopesById:
      """
      Reads Qt's data member 'QQmlJSScopesById
      QQmlJSCompilePass::Function::addressableScopes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSCompilePass::Function. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlJSScopesById
      #      QQmlJSCompilePass::Function::addressableScopes
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function17addressableScopes',
      )
      from . import QQmlJSScopesById
      return QQmlJSScopesById._cuteInside(address, self)

    @argumentTypes.GET
    def _getArgumentTypes(self) -> QList[QQmlJSRegisterContent]:
      """
      Reads Qt's data member 'QList<QQmlJSRegisterContent>
      QQmlJSCompilePass::Function::argumentTypes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSCompilePass::Function. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQmlJSRegisterContent>
      #      QQmlJSCompilePass::Function::argumentTypes
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function13argumentTypes',
      )
      from . import QQmlJSRegisterContent
      return QList[QQmlJSRegisterContent]._cuteInside(address, self)

    @registerTypes.GET
    def _getRegisterTypes(self) -> QList[QQmlJSRegisterContent]:
      """
      Reads Qt's data member 'QList<QQmlJSRegisterContent>
      QQmlJSCompilePass::Function::registerTypes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSCompilePass::Function. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQmlJSRegisterContent>
      #      QQmlJSCompilePass::Function::registerTypes
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function13registerTypes',
      )
      from . import QQmlJSRegisterContent
      return QList[QQmlJSRegisterContent]._cuteInside(address, self)

    @returnType.GET
    def _getReturnType(self) -> QQmlJSRegisterContent:
      """
      Reads Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::Function::returnType' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlJSCompilePass::Function. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::Function::returnType
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function10returnType',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteInside(address, self)

    @qmlScope.GET
    def _getQmlScope(self) -> QQmlJSRegisterContent:
      """
      Reads Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::Function::qmlScope' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlJSCompilePass::Function. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::Function::qmlScope
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function8qmlScope',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteInside(address, self)

    @code.GET
    def _getCode(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QQmlJSCompilePass::Function::code'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQmlJSCompilePass::Function. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QQmlJSCompilePass::Function::code
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function4code',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    @sourceLocations.GET
    def _getSourceLocations(
        self,
    ) -> Optional[QV4.Compiler.Context.SourceLocationTable]:
      """
      Reads Qt's data member 'const QQmlJSCompilePass::SourceLocationTable *
      QQmlJSCompilePass::Function::sourceLocations'.
      """
      #  reads the data member const SourceLocationTable *
      #      QQmlJSCompilePass::Function::sourceLocations
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function15sourceLocations',
      )
      return QV4.Compiler.Context.SourceLocationTable._cuteAt(address)

    @isSignalHandler.GET
    def _getIsSignalHandler(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::Function::isSignalHandler'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::Function::isSignalHandler
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function15isSignalHandler',
      )

    @isQPropertyBinding.GET
    def _getIsQPropertyBinding(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::Function::isQPropertyBinding'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::Function::isQPropertyBinding
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function18isQPropertyBinding',
      )

    @isProperty.GET
    def _getIsProperty(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlJSCompilePass::Function::isProperty'.
      """
      #  reads the data member bool QQmlJSCompilePass::Function::isProperty
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function10isProperty',
      )

    @isFullyTyped.GET
    def _getIsFullyTyped(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::Function::isFullyTyped'.
      """
      #  reads the data member bool QQmlJSCompilePass::Function::isFullyTyped
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass8Function12isFullyTyped',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @addressableScopes.SET
    def _setAddressableScopes(self, value: QQmlJSScopesById) -> None:
      """
      Writes Qt's data member 'QQmlJSScopesById
      QQmlJSCompilePass::Function::addressableScopes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQmlJSScopesById
      if not isinstance(value, QQmlJSScopesById):
        raise TypeException('addressableScopes', value, QQmlJSScopesById)
      #  writes the data member QQmlJSScopesById
      #      QQmlJSCompilePass::Function::addressableScopes
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function17addressableScopes',
          self._valueOf(value),
      )

    @argumentTypes.SET
    def _setArgumentTypes(self, value: QList[QQmlJSRegisterContent]) -> None:
      """
      Writes Qt's data member 'QList<QQmlJSRegisterContent>
      QQmlJSCompilePass::Function::argumentTypes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if isinstance(value, (list, tuple)):
        value = QList[QQmlJSRegisterContent](value)
      if not isinstance(value, QList[QQmlJSRegisterContent]):
        raise TypeException(
            'argumentTypes', value, QList[QQmlJSRegisterContent])
      #  writes the data member QList<QQmlJSRegisterContent>
      #      QQmlJSCompilePass::Function::argumentTypes
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function13argumentTypes',
          self._valueOf(value),
      )

    @registerTypes.SET
    def _setRegisterTypes(self, value: QList[QQmlJSRegisterContent]) -> None:
      """
      Writes Qt's data member 'QList<QQmlJSRegisterContent>
      QQmlJSCompilePass::Function::registerTypes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if isinstance(value, (list, tuple)):
        value = QList[QQmlJSRegisterContent](value)
      if not isinstance(value, QList[QQmlJSRegisterContent]):
        raise TypeException(
            'registerTypes', value, QList[QQmlJSRegisterContent])
      #  writes the data member QList<QQmlJSRegisterContent>
      #      QQmlJSCompilePass::Function::registerTypes
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function13registerTypes',
          self._valueOf(value),
      )

    @returnType.SET
    def _setReturnType(self, value: QQmlJSRegisterContent) -> None:
      """
      Writes Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::Function::returnType'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if not isinstance(value, QQmlJSRegisterContent):
        raise TypeException('returnType', value, QQmlJSRegisterContent)
      #  writes the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::Function::returnType
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function10returnType',
          self._valueOf(value),
      )

    @qmlScope.SET
    def _setQmlScope(self, value: QQmlJSRegisterContent) -> None:
      """
      Writes Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::Function::qmlScope'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if not isinstance(value, QQmlJSRegisterContent):
        raise TypeException('qmlScope', value, QQmlJSRegisterContent)
      #  writes the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::Function::qmlScope
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function8qmlScope',
          self._valueOf(value),
      )

    @code.SET
    def _setCode(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QQmlJSCompilePass::Function::code'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('code', value, QByteArray)
      #  writes the data member QByteArray QQmlJSCompilePass::Function::code
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function4code',
          self._valueOf(value),
      )

    @isSignalHandler.SET
    def _setIsSignalHandler(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::Function::isSignalHandler'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isSignalHandler', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::Function::isSignalHandler
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function15isSignalHandler', value,
      )

    @isQPropertyBinding.SET
    def _setIsQPropertyBinding(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::Function::isQPropertyBinding'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isQPropertyBinding', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::Function::isQPropertyBinding
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function18isQPropertyBinding',
          value,
      )

    @isProperty.SET
    def _setIsProperty(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlJSCompilePass::Function::isProperty'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isProperty', value, bool)
      #  writes the data member bool QQmlJSCompilePass::Function::isProperty
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function10isProperty', value,
      )

    @isFullyTyped.SET
    def _setIsFullyTyped(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::Function::isFullyTyped'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isFullyTyped', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::Function::isFullyTyped
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass8Function12isFullyTyped', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Function:
      """
      Gives a new QQmlJSCompilePass::Function made by Qt's copy constructor:
      a C++ QQmlJSCompilePass::Function of its own, which Python owns,
      holding what this one holds.
      """
      return QQmlJSCompilePass.Function(self)

    def __deepcopy__(self, memo: dict) -> Function:
      """As '__copy__': C++ copies a QQmlJSCompilePass::Function whole."""
      return QQmlJSCompilePass.Function(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::Function::Function()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-function.html#Function
      """
      #  QQmlJSCompilePass::Function::Function()
      self._noteCreation(
          QQmlJSCompilePass.Function, lambda: Rituals.callFrom(
              'QtQmlCompiler', 'ritual_ZN17QQmlJSCompilePass8FunctionC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSCompilePass.Function) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::Function::Function(const
      QQmlJSCompilePass::Function &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-function.html#Function

      Parameters
      ----------

      other : QQmlJSCompilePass.Function
        Passed on as a value: Qt reads the C++ QQmlJSCompilePass::Function,
        which stays Python's own.
      """
      #  QQmlJSCompilePass::Function::Function(const
      #      QQmlJSCompilePass::Function &other)
      self._noteCreation(
          QQmlJSCompilePass.Function, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass8FunctionC1ERKS0_',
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

  class InstructionAnnotation(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSCompilePass::InstructionAnnotation: a plain
    Python object standing in front of one C++
    QQmlJSCompilePass::InstructionAnnotation.

    C++ hands a QQmlJSCompilePass::InstructionAnnotation around as a copy, so
    every C++ QQmlJSCompilePass::InstructionAnnotation behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSCompilePass::InstructionAnnotation yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSCompilePass::InstructionAnnotation that Python can read are
    attributes, 6 in all: 'changedRegister', 'changedRegisterIndex',
    'hasInternalSideEffects', 'hasExternalSideEffects', 'isRename',
    'isShadowable'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlJSCompilePass::InstructionAnnotation::~InstructionAnnotation()':
      the destructor: Python removes its C++
      QQmlJSCompilePass::InstructionAnnotation by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlJSCompilePass::InstructionAnnotation is created at the
      first use, not by 'QQmlJSCompilePass::InstructionAnnotation(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSCompilePass::InstructionAnnotation back gives
      a copy the ritual made for Python, in a new cute
      QQmlJSCompilePass::InstructionAnnotation.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSCompilePass::InstructionAnnotation'

    #  Qt's '~QQmlJSCompilePass::InstructionAnnotation()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlJSCompilePass::InstructionAnnotation behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QQmlJSCompilePass21InstructionAnnotationD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSCompilePass::InstructionAnnotation,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    changedRegister = Field()
    changedRegisterIndex = Field()
    hasInternalSideEffects = Field()
    hasExternalSideEffects = Field()
    isRename = Field()
    isShadowable = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @changedRegister.GET
    def _getChangedRegister(self) -> QQmlJSRegisterContent:
      """
      Reads Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::InstructionAnnotation::changedRegister' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQmlJSCompilePass::InstructionAnnotation. It keeps this
      object alive while it is held.
      """
      #  reads the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::InstructionAnnotation::changedRegister
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass21InstructionAnnotation15changedRe'
          'gister',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteInside(address, self)

    @changedRegisterIndex.GET
    def _getChangedRegisterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSCompilePass::InstructionAnnotation::changedRegisterIndex'.
      """
      #  reads the data member int
      #      QQmlJSCompilePass::InstructionAnnotation::changedRegisterIndex
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass21InstructionAnnotation20changedRe'
          'gisterIndex',
      )

    @hasInternalSideEffects.GET
    def _getHasInternalSideEffects(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::hasInternalSideEffects'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::hasInternalSideEffects
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass21InstructionAnnotation22hasIntern'
          'alSideEffects',
      )

    @hasExternalSideEffects.GET
    def _getHasExternalSideEffects(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::hasExternalSideEffects'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::hasExternalSideEffects
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass21InstructionAnnotation22hasExtern'
          'alSideEffects',
      )

    @isRename.GET
    def _getIsRename(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::isRename'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::isRename
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass21InstructionAnnotation8isRename',
      )

    @isShadowable.GET
    def _getIsShadowable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::isShadowable'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::isShadowable
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass21InstructionAnnotation12isShadowa'
          'ble',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @changedRegister.SET
    def _setChangedRegister(self, value: QQmlJSRegisterContent) -> None:
      """
      Writes Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::InstructionAnnotation::changedRegister'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if not isinstance(value, QQmlJSRegisterContent):
        raise TypeException('changedRegister', value, QQmlJSRegisterContent)
      #  writes the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::InstructionAnnotation::changedRegister
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass21InstructionAnnotation15changedRe'
          'gister',
          self._valueOf(value),
      )

    @changedRegisterIndex.SET
    def _setChangedRegisterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSCompilePass::InstructionAnnotation::changedRegisterIndex'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('changedRegisterIndex', value, int)
      #  writes the data member int
      #      QQmlJSCompilePass::InstructionAnnotation::changedRegisterIndex
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass21InstructionAnnotation20changedRe'
          'gisterIndex',
          value,
      )

    @hasInternalSideEffects.SET
    def _setHasInternalSideEffects(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::hasInternalSideEffects'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasInternalSideEffects', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::hasInternalSideEffects
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass21InstructionAnnotation22hasIntern'
          'alSideEffects',
          value,
      )

    @hasExternalSideEffects.SET
    def _setHasExternalSideEffects(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::hasExternalSideEffects'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasExternalSideEffects', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::hasExternalSideEffects
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass21InstructionAnnotation22hasExtern'
          'alSideEffects',
          value,
      )

    @isRename.SET
    def _setIsRename(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::isRename'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isRename', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::isRename
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass21InstructionAnnotation8isRename',
          value,
      )

    @isShadowable.SET
    def _setIsShadowable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::InstructionAnnotation::isShadowable'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isShadowable', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::InstructionAnnotation::isShadowable
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass21InstructionAnnotation12isShadowa'
          'ble',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InstructionAnnotation:
      """
      Gives a new QQmlJSCompilePass::InstructionAnnotation made by Qt's copy
      constructor: a C++ QQmlJSCompilePass::InstructionAnnotation of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlJSCompilePass.InstructionAnnotation(self)

    def __deepcopy__(self, memo: dict) -> InstructionAnnotation:
      """As '__copy__': C++ copies a QQmlJSCompilePass::InstructionAnnotation whole."""
      return QQmlJSCompilePass.InstructionAnnotation(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::InstructionAnnotation::InstructionAnnotation()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-instructionannotation.html
      """
      #  QQmlJSCompilePass::InstructionAnnotation::InstructionAnnotation()
      self._noteCreation(
          QQmlJSCompilePass.InstructionAnnotation, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass21InstructionAnnotationC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSCompilePass.InstructionAnnotation,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::InstructionAnnotation::InstructionAnnotation(const
      QQmlJSCompilePass::InstructionAnnotation &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-instructionannotation.html

      Parameters
      ----------

      other : QQmlJSCompilePass.InstructionAnnotation
        Passed on as a value: Qt reads the C++
        QQmlJSCompilePass::InstructionAnnotation, which stays Python's own.
      """
      #  QQmlJSCompilePass::InstructionAnnotation::InstructionAnnotation(
      #      const QQmlJSCompilePass::InstructionAnnotation &other)
      self._noteCreation(
          QQmlJSCompilePass.InstructionAnnotation, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass21InstructionAnnotationC1ERKS0_',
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

  class ObjectOrArrayDefinition(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSCompilePass::ObjectOrArrayDefinition: a plain
    Python object standing in front of one C++
    QQmlJSCompilePass::ObjectOrArrayDefinition.

    C++ hands a QQmlJSCompilePass::ObjectOrArrayDefinition around as a copy,
    so every C++ QQmlJSCompilePass::ObjectOrArrayDefinition behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSCompilePass::ObjectOrArrayDefinition yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQmlJSCompilePass::ObjectOrArrayDefinition that Python can read are
    attributes, 4 in all: 'instructionOffset', 'internalClassId', 'argc',
    'argv'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlJSCompilePass::ObjectOrArrayDefinition::~ObjectOrArrayDefinition(
      )': the destructor: Python removes its C++
      QQmlJSCompilePass::ObjectOrArrayDefinition by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlJSCompilePass::ObjectOrArrayDefinition is created at the
      first use, not by 'QQmlJSCompilePass::ObjectOrArrayDefinition(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSCompilePass::ObjectOrArrayDefinition back
      gives a copy the ritual made for Python, in a new cute
      QQmlJSCompilePass::ObjectOrArrayDefinition.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSCompilePass::ObjectOrArrayDefinition'

    #  Qt's '~QQmlJSCompilePass::ObjectOrArrayDefinition()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlJSCompilePass::ObjectOrArrayDefinition behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN17QQmlJSCompilePass23ObjectOrArrayDefinitionD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSCompilePass::ObjectOrArrayDefinition,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    instructionOffset = Field()
    internalClassId = Field()
    argc = Field()
    argv = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @instructionOffset.GET
    def _getInstructionOffset(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::instructionOffset'.
      """
      #  reads the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::instructionOffset
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition17instruc'
          'tionOffset',
      )

    @internalClassId.GET
    def _getInternalClassId(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::internalClassId'.
      """
      #  reads the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::internalClassId
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition15interna'
          'lClassId',
      )

    @argc.GET
    def _getArgc(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::argc'.
      """
      #  reads the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::argc
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition4argc',
      )

    @argv.GET
    def _getArgv(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::argv'.
      """
      #  reads the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::argv
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass23ObjectOrArrayDefinition4argv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @instructionOffset.SET
    def _setInstructionOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::instructionOffset'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('instructionOffset', value, int)
      #  writes the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::instructionOffset
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition17instruc'
          'tionOffset',
          value,
      )

    @internalClassId.SET
    def _setInternalClassId(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::internalClassId'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('internalClassId', value, int)
      #  writes the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::internalClassId
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition15interna'
          'lClassId',
          value,
      )

    @argc.SET
    def _setArgc(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::argc'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('argc', value, int)
      #  writes the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::argc
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition4argc',
          value,
      )

    @argv.SET
    def _setArgv(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSCompilePass::ObjectOrArrayDefinition::argv'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('argv', value, int)
      #  writes the data member int
      #      QQmlJSCompilePass::ObjectOrArrayDefinition::argv
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass23ObjectOrArrayDefinition4argv',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ObjectOrArrayDefinition:
      """
      Gives a new QQmlJSCompilePass::ObjectOrArrayDefinition made by Qt's
      copy constructor: a C++ QQmlJSCompilePass::ObjectOrArrayDefinition of
      its own, which Python owns, holding what this one holds.
      """
      return QQmlJSCompilePass.ObjectOrArrayDefinition(self)

    def __deepcopy__(self, memo: dict) -> ObjectOrArrayDefinition:
      """As '__copy__': C++ copies a QQmlJSCompilePass::ObjectOrArrayDefinition whole."""
      return QQmlJSCompilePass.ObjectOrArrayDefinition(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::ObjectOrArrayDefinition::ObjectOrArrayDefinition(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-objectorarraydefinition.html
      """
      #  QQmlJSCompilePass::ObjectOrArrayDefinition::
      #      ObjectOrArrayDefinition()
      self._noteCreation(
          QQmlJSCompilePass.ObjectOrArrayDefinition,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass23ObjectOrArrayDefinitionC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSCompilePass.ObjectOrArrayDefinition,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::ObjectOrArrayDefinition::ObjectOrArrayDefinition(
      const QQmlJSCompilePass::ObjectOrArrayDefinition &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-objectorarraydefinition.html

      Parameters
      ----------

      other : QQmlJSCompilePass.ObjectOrArrayDefinition
        Passed on as a value: Qt reads the C++
        QQmlJSCompilePass::ObjectOrArrayDefinition, which stays Python's own.
      """
      #  QQmlJSCompilePass::ObjectOrArrayDefinition::
      #      ObjectOrArrayDefinition(const
      #      QQmlJSCompilePass::ObjectOrArrayDefinition &other)
      self._noteCreation(
          QQmlJSCompilePass.ObjectOrArrayDefinition,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass23ObjectOrArrayDefinitionC1ERKS0'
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

  #  Qt's 'QList<QQmlJSCompilePass::ObjectOrArrayDefinition>': the list of
  #  QQmlJSCompilePass::ObjectOrArrayDefinition, which
  #  'QList[ObjectOrArrayDefinition]' gives. It is made here, so that there
  #  is one as soon as there can be a
  #  QQmlJSCompilePass::ObjectOrArrayDefinition.
  QList.createSpecialization(
      ObjectOrArrayDefinition, 'value',
      make='ritual_list_make_QQmlJSCompilePass__ObjectOrArrayDefinition',
      add='ritual_list_add_QQmlJSCompilePass__ObjectOrArrayDefinition',
      size='ritual_list_size_QQmlJSCompilePass__ObjectOrArrayDefinition',
      at='ritual_list_at_QQmlJSCompilePass__ObjectOrArrayDefinition',
      drop='ritual_list_drop_QQmlJSCompilePass__ObjectOrArrayDefinition',
  )

  class State(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSCompilePass::State: a plain Python object
    standing in front of one C++ QQmlJSCompilePass::State.

    C++ hands a QQmlJSCompilePass::State around as a copy, so every C++
    QQmlJSCompilePass::State behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQmlJSCompilePass::State that has a ritual and
    that Python can call so far, 24 names in all: 'accumulatorIn',
    'accumulatorOut', 'setRegister', 'clearChangedRegister',
    'changedRegisterIndex', 'changedRegister', 'addReadRegister',
    'addReadAccumulator', 'readRegister', 'canMoveReadRegister',
    'isRegisterAffectedBySideEffects', 'readAccumulator', 'readsRegister',
    'hasInternalSideEffects', 'hasExternalSideEffects', 'resetSideEffects',
    'applyExternalSideEffects', 'setHasInternalSideEffects',
    'setHasExternalSideEffects', 'isRename', 'setIsRename', 'isShadowable',
    'setIsShadowable', 'renameSourceRegisterIndex'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSCompilePass::State that Python can read are attributes, 6 in all:
    'm_changedRegister', 'm_changedRegisterIndex',
    'm_hasInternalSideEffects', 'm_hasExternalSideEffects', 'm_isRename',
    'm_isShadowable'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'VirtualRegisters QQmlJSCompilePass::State::takeReadRegisters()
      const': gives a type Python has no way to take yet.
    - Qt's 'void QQmlJSCompilePass::State::setReadRegisters(VirtualRegisters
      readReagisters)': takes a type Python has no way to hand over yet.
    - Qt's 'void QQmlJSCompilePass::State::applyAnnotation(const
      InstructionAnnotation &annotation)': names
      'QQmlJSCompilePass::InstructionAnnotation', which stands beside this
      class inside 'QQmlJSCompilePass' and cannot be named from here.
    - Qt's 'QQmlJSCompilePass::State::~State()': the destructor: Python
      removes its C++ QQmlJSCompilePass::State by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlJSCompilePass::State is created at the first use, not by
      'QQmlJSCompilePass::State(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSCompilePass::State back gives a copy the
      ritual made for Python, in a new cute QQmlJSCompilePass::State.
    - Each name of Qt's QQmlJSCompilePass::State that has no cute function
      yet, 'applyAnnotation', 'setReadRegisters', 'takeReadRegisters', holds
      a function that raises 'NotImplementedError', and its docstring says
      why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlJSRegisterContent = WAIT['QQmlJSRegisterContent']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSCompilePass::State'

    #  Qt's '~QQmlJSCompilePass::State()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlJSCompilePass::State behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQmlJSCompilePass5StateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSCompilePass::State, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_changedRegister = Field()
    m_changedRegisterIndex = Field()
    m_hasInternalSideEffects = Field()
    m_hasExternalSideEffects = Field()
    m_isRename = Field()
    m_isShadowable = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_changedRegister.GET
    def _getM_changedRegister(self) -> QQmlJSRegisterContent:
      """
      Reads Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::State::m_changedRegister' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSCompilePass::State. It keeps this object alive while it is held.
      """
      #  reads the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::State::m_changedRegister
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass5State17m_changedRegister',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteInside(address, self)

    @m_changedRegisterIndex.GET
    def _getM_changedRegisterIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQmlJSCompilePass::State::m_changedRegisterIndex'.
      """
      #  reads the data member int
      #      QQmlJSCompilePass::State::m_changedRegisterIndex
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass5State22m_changedRegisterIndex',
      )

    @m_hasInternalSideEffects.GET
    def _getM_hasInternalSideEffects(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::State::m_hasInternalSideEffects'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::State::m_hasInternalSideEffects
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass5State24m_hasInternalSideEffects',
      )

    @m_hasExternalSideEffects.GET
    def _getM_hasExternalSideEffects(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::State::m_hasExternalSideEffects'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::State::m_hasExternalSideEffects
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass5State24m_hasExternalSideEffects',
      )

    @m_isRename.GET
    def _getM_isRename(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlJSCompilePass::State::m_isRename'.
      """
      #  reads the data member bool QQmlJSCompilePass::State::m_isRename
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass5State10m_isRename',
      )

    @m_isShadowable.GET
    def _getM_isShadowable(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlJSCompilePass::State::m_isShadowable'.
      """
      #  reads the data member bool QQmlJSCompilePass::State::m_isShadowable
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass5State14m_isShadowable',
      )

    def accumulatorIn(self) -> QQmlJSRegisterContent:
      """
      Calls Qt's 'QQmlJSRegisterContent
      QQmlJSCompilePass::State::accumulatorIn() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#accumulatorIn

      Returns
      -------

      QQmlJSRegisterContent
        A new cute QQmlJSRegisterContent around the copy Qt gave back. Python
        owns it.
      """
      #  QQmlJSRegisterContent QQmlJSCompilePass::State::accumulatorIn()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State13accumulatorInEv',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteOwning(address)

    def accumulatorOut(self) -> QQmlJSRegisterContent:
      """
      Calls Qt's 'QQmlJSRegisterContent
      QQmlJSCompilePass::State::accumulatorOut() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#accumulatorOut

      Returns
      -------

      QQmlJSRegisterContent
        A new cute QQmlJSRegisterContent around the copy Qt gave back. Python
        owns it.
      """
      #  QQmlJSRegisterContent QQmlJSCompilePass::State::accumulatorOut()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State14accumulatorOutEv',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteOwning(address)

    def changedRegisterIndex(self) -> int:
      """
      Calls Qt's 'int QQmlJSCompilePass::State::changedRegisterIndex()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html
      """
      #  int QQmlJSCompilePass::State::changedRegisterIndex() const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State20changedRegisterIndexEv',
      )

    def changedRegister(self) -> QQmlJSRegisterContent:
      """
      Calls Qt's 'QQmlJSRegisterContent
      QQmlJSCompilePass::State::changedRegister() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#changedRegister

      Returns
      -------

      QQmlJSRegisterContent
        A new cute QQmlJSRegisterContent around the copy Qt gave back. Python
        owns it.
      """
      #  QQmlJSRegisterContent QQmlJSCompilePass::State::changedRegister()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State15changedRegisterEv',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteOwning(address)

    @overload(int)
    def readRegister(self, registerIndex: int) -> QQmlJSRegisterContent:
      """
      Calls Qt's 'QQmlJSRegisterContent
      QQmlJSCompilePass::State::readRegister(int registerIndex) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#readRegister

      Parameters
      ----------

      registerIndex : int
        Passed on as it is.

      Returns
      -------

      QQmlJSRegisterContent
        A new cute QQmlJSRegisterContent around the copy Qt gave back. Python
        owns it.
      """
      #  QQmlJSRegisterContent QQmlJSCompilePass::State::readRegister(int
      #      registerIndex) const
      address = self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State12readRegisterEi',
          registerIndex,
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteOwning(address)

    @overload(int)
    def canMoveReadRegister(self, registerIndex: int) -> bool:
      """
      Calls Qt's 'bool QQmlJSCompilePass::State::canMoveReadRegister(int
      registerIndex) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#canMoveReadRegister

      Parameters
      ----------

      registerIndex : int
        Passed on as it is.
      """
      #  bool QQmlJSCompilePass::State::canMoveReadRegister(int
      #      registerIndex) const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State19canMoveReadRegisterEi',
          registerIndex,
      )

    @overload(int)
    def isRegisterAffectedBySideEffects(self, registerIndex: int) -> bool:
      """
      Calls Qt's 'bool
      QQmlJSCompilePass::State::isRegisterAffectedBySideEffects(int
      registerIndex) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html

      Parameters
      ----------

      registerIndex : int
        Passed on as it is.
      """
      #  bool QQmlJSCompilePass::State::isRegisterAffectedBySideEffects(int
      #      registerIndex) const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State31isRegisterAffectedBySideEff'
          'ectsEi',
          registerIndex,
      )

    def readAccumulator(self) -> QQmlJSRegisterContent:
      """
      Calls Qt's 'QQmlJSRegisterContent
      QQmlJSCompilePass::State::readAccumulator() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#readAccumulator

      Returns
      -------

      QQmlJSRegisterContent
        A new cute QQmlJSRegisterContent around the copy Qt gave back. Python
        owns it.
      """
      #  QQmlJSRegisterContent QQmlJSCompilePass::State::readAccumulator()
      #      const
      address = self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State15readAccumulatorEv',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteOwning(address)

    @overload(int)
    def readsRegister(self, registerIndex: int) -> bool:
      """
      Calls Qt's 'bool QQmlJSCompilePass::State::readsRegister(int
      registerIndex) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#readsRegister

      Parameters
      ----------

      registerIndex : int
        Passed on as it is.
      """
      #  bool QQmlJSCompilePass::State::readsRegister(int registerIndex)
      #      const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State13readsRegisterEi',
          registerIndex,
      )

    def hasInternalSideEffects(self) -> bool:
      """
      Calls Qt's 'bool QQmlJSCompilePass::State::hasInternalSideEffects()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html
      """
      #  bool QQmlJSCompilePass::State::hasInternalSideEffects() const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State22hasInternalSideEffectsEv',
      )

    def hasExternalSideEffects(self) -> bool:
      """
      Calls Qt's 'bool QQmlJSCompilePass::State::hasExternalSideEffects()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html
      """
      #  bool QQmlJSCompilePass::State::hasExternalSideEffects() const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State22hasExternalSideEffectsEv',
      )

    def isRename(self) -> bool:
      """
      Calls Qt's 'bool QQmlJSCompilePass::State::isRename() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#isRename
      """
      #  bool QQmlJSCompilePass::State::isRename() const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State8isRenameEv',
      )

    def isShadowable(self) -> bool:
      """
      Calls Qt's 'bool QQmlJSCompilePass::State::isShadowable() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#isShadowable
      """
      #  bool QQmlJSCompilePass::State::isShadowable() const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State12isShadowableEv',
      )

    def renameSourceRegisterIndex(self) -> int:
      """
      Calls Qt's 'int QQmlJSCompilePass::State::renameSourceRegisterIndex()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html
      """
      #  int QQmlJSCompilePass::State::renameSourceRegisterIndex() const
      return self.uglySide.call(
          'ritual_ZNK17QQmlJSCompilePass5State25renameSourceRegisterIndexEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_changedRegister.SET
    def _setM_changedRegister(self, value: QQmlJSRegisterContent) -> None:
      """
      Writes Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::State::m_changedRegister'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if not isinstance(value, QQmlJSRegisterContent):
        raise TypeException(
            'm_changedRegister', value, QQmlJSRegisterContent)
      #  writes the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::State::m_changedRegister
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass5State17m_changedRegister',
          self._valueOf(value),
      )

    @m_changedRegisterIndex.SET
    def _setM_changedRegisterIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQmlJSCompilePass::State::m_changedRegisterIndex'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('m_changedRegisterIndex', value, int)
      #  writes the data member int
      #      QQmlJSCompilePass::State::m_changedRegisterIndex
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass5State22m_changedRegisterIndex',
          value,
      )

    @m_hasInternalSideEffects.SET
    def _setM_hasInternalSideEffects(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::State::m_hasInternalSideEffects'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_hasInternalSideEffects', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::State::m_hasInternalSideEffects
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass5State24m_hasInternalSideEffects',
          value,
      )

    @m_hasExternalSideEffects.SET
    def _setM_hasExternalSideEffects(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::State::m_hasExternalSideEffects'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_hasExternalSideEffects', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::State::m_hasExternalSideEffects
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass5State24m_hasExternalSideEffects',
          value,
      )

    @m_isRename.SET
    def _setM_isRename(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlJSCompilePass::State::m_isRename'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_isRename', value, bool)
      #  writes the data member bool QQmlJSCompilePass::State::m_isRename
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass5State10m_isRename', value,
      )

    @m_isShadowable.SET
    def _setM_isShadowable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::State::m_isShadowable'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('m_isShadowable', value, bool)
      #  writes the data member bool QQmlJSCompilePass::State::m_isShadowable
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass5State14m_isShadowable', value,
      )

    @overload(int, QQmlJSRegisterContent)
    def setRegister(
        self,
        registerIndex: int,
        content: QQmlJSRegisterContent,
    ) -> None:
      """
      Calls Qt's 'void QQmlJSCompilePass::State::setRegister(int
      registerIndex, QQmlJSRegisterContent content)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#setRegister

      Parameters
      ----------

      registerIndex : int
        Passed on as it is.

      content : QQmlJSRegisterContent
        Passed on as a value: Qt reads the C++ QQmlJSRegisterContent, which
        stays Python's own.
      """
      #  void QQmlJSCompilePass::State::setRegister(int registerIndex,
      #      QQmlJSRegisterContent content)
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State11setRegisterEi21QQmlJSRegiste'
          'rContent',
          registerIndex, self._valueOf(content),
      )

    def setHasInternalSideEffects(self) -> None:
      """
      Calls Qt's 'void
      QQmlJSCompilePass::State::setHasInternalSideEffects()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html
      """
      #  void QQmlJSCompilePass::State::setHasInternalSideEffects()
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State25setHasInternalSideEffectsEv',
      )

    def setHasExternalSideEffects(self) -> None:
      """
      Calls Qt's 'void
      QQmlJSCompilePass::State::setHasExternalSideEffects()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html
      """
      #  void QQmlJSCompilePass::State::setHasExternalSideEffects()
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State25setHasExternalSideEffectsEv',
      )

    @overload(bool)
    def setIsRename(self, isRename: bool) -> None:
      """
      Calls Qt's 'void QQmlJSCompilePass::State::setIsRename(bool isRename)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#setIsRename

      Parameters
      ----------

      isRename : bool
        Passed on as it is.
      """
      #  void QQmlJSCompilePass::State::setIsRename(bool isRename)
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State11setIsRenameEb', isRename,
      )

    @overload(bool)
    def setIsShadowable(self, isShadowable: bool) -> None:
      """
      Calls Qt's 'void QQmlJSCompilePass::State::setIsShadowable(bool
      isShadowable)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#setIsShadowable

      Parameters
      ----------

      isShadowable : bool
        Passed on as it is.
      """
      #  void QQmlJSCompilePass::State::setIsShadowable(bool isShadowable)
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State15setIsShadowableEb',
          isShadowable,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> State:
      """
      Gives a new QQmlJSCompilePass::State made by Qt's copy constructor: a
      C++ QQmlJSCompilePass::State of its own, which Python owns, holding
      what this one holds.
      """
      return QQmlJSCompilePass.State(self)

    def __deepcopy__(self, memo: dict) -> State:
      """As '__copy__': C++ copies a QQmlJSCompilePass::State whole."""
      return QQmlJSCompilePass.State(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlJSCompilePass::State::State()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#State
      """
      #  QQmlJSCompilePass::State::State()
      self._noteCreation(QQmlJSCompilePass.State, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN17QQmlJSCompilePass5StateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlJSCompilePass.State) -> None:
      """
      Notes what was given, for Qt's 'QQmlJSCompilePass::State::State(const
      QQmlJSCompilePass::State &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#State

      Parameters
      ----------

      other : QQmlJSCompilePass.State
        Passed on as a value: Qt reads the C++ QQmlJSCompilePass::State,
        which stays Python's own.
      """
      #  QQmlJSCompilePass::State::State(const QQmlJSCompilePass::State
      #      &other)
      self._noteCreation(QQmlJSCompilePass.State, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN17QQmlJSCompilePass5StateC1ERKS0_',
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

    def clearChangedRegister(self) -> None:
      """
      Calls Qt's 'void QQmlJSCompilePass::State::clearChangedRegister()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html
      """
      #  void QQmlJSCompilePass::State::clearChangedRegister()
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State20clearChangedRegisterEv',
      )

    @overload(int, QQmlJSRegisterContent)
    def addReadRegister(
        self,
        registerIndex: int,
        reg: QQmlJSRegisterContent,
    ) -> None:
      """
      Calls Qt's 'void QQmlJSCompilePass::State::addReadRegister(int
      registerIndex, QQmlJSRegisterContent reg)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#addReadRegister

      Parameters
      ----------

      registerIndex : int
        Passed on as it is.

      reg : QQmlJSRegisterContent
        Passed on as a value: Qt reads the C++ QQmlJSRegisterContent, which
        stays Python's own.
      """
      #  void QQmlJSCompilePass::State::addReadRegister(int registerIndex,
      #      QQmlJSRegisterContent reg)
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State15addReadRegisterEi21QQmlJSReg'
          'isterContent',
          registerIndex, self._valueOf(reg),
      )

    @overload(QQmlJSRegisterContent)
    def addReadAccumulator(self, reg: QQmlJSRegisterContent) -> None:
      """
      Calls Qt's 'void
      QQmlJSCompilePass::State::addReadAccumulator(QQmlJSRegisterContent
      reg)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#addReadAccumulator

      Parameters
      ----------

      reg : QQmlJSRegisterContent
        Passed on as a value: Qt reads the C++ QQmlJSRegisterContent, which
        stays Python's own.
      """
      #  void QQmlJSCompilePass::State::addReadAccumulator(
      #      QQmlJSRegisterContent reg)
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State18addReadAccumulatorE21QQmlJSR'
          'egisterContent',
          self._valueOf(reg),
      )

    def resetSideEffects(self) -> None:
      """
      Calls Qt's 'void QQmlJSCompilePass::State::resetSideEffects()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html#resetSideEffects
      """
      #  void QQmlJSCompilePass::State::resetSideEffects()
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State16resetSideEffectsEv',
      )

    @overload(bool)
    def applyExternalSideEffects(self, hasExternalSideEffects: bool) -> None:
      """
      Calls Qt's 'void
      QQmlJSCompilePass::State::applyExternalSideEffects(bool
      hasExternalSideEffects)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-state.html

      Parameters
      ----------

      hasExternalSideEffects : bool
        Passed on as it is.
      """
      #  void QQmlJSCompilePass::State::applyExternalSideEffects(bool
      #      hasExternalSideEffects)
      self.uglySide.call(
          'ritual_ZN17QQmlJSCompilePass5State24applyExternalSideEffectsEb',
          hasExternalSideEffects,
      )

    @staticmethod
    def applyAnnotation(*__, **_) -> Never:
      """
      Qt's 'void QQmlJSCompilePass::State::applyAnnotation(const
      InstructionAnnotation &annotation)': names
      'QQmlJSCompilePass::InstructionAnnotation', which stands beside this
      class inside 'QQmlJSCompilePass' and cannot be named from here.
      """
      raise NotImplementedError(
          "'QQmlJSCompilePass.State.applyAnnotation' has no cute function "
          "yet. Qt's 'void QQmlJSCompilePass::State::applyAnnotation(const "
          "InstructionAnnotation &annotation)': names "
          "'QQmlJSCompilePass::InstructionAnnotation', which stands beside "
          "this class inside 'QQmlJSCompilePass' and cannot be named from "
          "here.")

    @staticmethod
    def setReadRegisters(*__, **_) -> Never:
      """
      Qt's 'void QQmlJSCompilePass::State::setReadRegisters(VirtualRegisters
      readReagisters)': takes a type Python has no way to hand over yet.
      """
      raise NotImplementedError(
          "'QQmlJSCompilePass.State.setReadRegisters' has no cute function "
          "yet. Qt's 'void "
          "QQmlJSCompilePass::State::setReadRegisters(VirtualRegisters "
          "readReagisters)': takes a type Python has no way to hand over "
          "yet.")

    @staticmethod
    def takeReadRegisters(*__, **_) -> Never:
      """
      Qt's 'VirtualRegisters QQmlJSCompilePass::State::takeReadRegisters()
      const': gives a type Python has no way to take yet.
      """
      raise NotImplementedError(
          "'QQmlJSCompilePass.State.takeReadRegisters' has no cute function "
          "yet. Qt's 'VirtualRegisters "
          "QQmlJSCompilePass::State::takeReadRegisters() const': gives a "
          "type Python has no way to take yet.")

  class VirtualRegister(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSCompilePass::VirtualRegister: a plain Python
    object standing in front of one C++ QQmlJSCompilePass::VirtualRegister.

    C++ hands a QQmlJSCompilePass::VirtualRegister around as a copy, so every
    C++ QQmlJSCompilePass::VirtualRegister behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQmlJSCompilePass::VirtualRegister that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSCompilePass::VirtualRegister that Python can read are attributes, 4
    in all: 'content', 'canMove', 'affectedBySideEffects', 'isShadowable';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSCompilePass::VirtualRegister::~VirtualRegister()': the
      destructor: Python removes its C++ QQmlJSCompilePass::VirtualRegister
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSCompilePass::VirtualRegister is created at the first use,
      not by 'QQmlJSCompilePass::VirtualRegister(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSCompilePass::VirtualRegister back gives a
      copy the ritual made for Python, in a new cute
      QQmlJSCompilePass::VirtualRegister.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSCompilePass::VirtualRegister'

    #  Qt's '~QQmlJSCompilePass::VirtualRegister()'. Naming it makes this a
    #  value class: Python owns every C++ QQmlJSCompilePass::VirtualRegister
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQmlJSCompilePass15VirtualRegisterD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSCompilePass::VirtualRegister, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    content = Field()
    canMove = Field()
    affectedBySideEffects = Field()
    isShadowable = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @content.GET
    def _getContent(self) -> QQmlJSRegisterContent:
      """
      Reads Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::VirtualRegister::content' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSCompilePass::VirtualRegister. It keeps this object alive while it
      is held.
      """
      #  reads the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::VirtualRegister::content
      address = self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass15VirtualRegister7content',
      )
      from . import QQmlJSRegisterContent
      return QQmlJSRegisterContent._cuteInside(address, self)

    @canMove.GET
    def _getCanMove(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::VirtualRegister::canMove'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::VirtualRegister::canMove
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass15VirtualRegister7canMove',
      )

    @affectedBySideEffects.GET
    def _getAffectedBySideEffects(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::VirtualRegister::affectedBySideEffects'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::VirtualRegister::affectedBySideEffects
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass15VirtualRegister21affectedBySideE'
          'ffects',
      )

    @isShadowable.GET
    def _getIsShadowable(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSCompilePass::VirtualRegister::isShadowable'.
      """
      #  reads the data member bool
      #      QQmlJSCompilePass::VirtualRegister::isShadowable
      return self.uglySide.call(
          'ritual_get_17QQmlJSCompilePass15VirtualRegister12isShadowable',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @content.SET
    def _setContent(self, value: QQmlJSRegisterContent) -> None:
      """
      Writes Qt's data member 'QQmlJSRegisterContent
      QQmlJSCompilePass::VirtualRegister::content'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQmlJSRegisterContent
      if not isinstance(value, QQmlJSRegisterContent):
        raise TypeException('content', value, QQmlJSRegisterContent)
      #  writes the data member QQmlJSRegisterContent
      #      QQmlJSCompilePass::VirtualRegister::content
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass15VirtualRegister7content',
          self._valueOf(value),
      )

    @canMove.SET
    def _setCanMove(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::VirtualRegister::canMove'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('canMove', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::VirtualRegister::canMove
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass15VirtualRegister7canMove', value,
      )

    @affectedBySideEffects.SET
    def _setAffectedBySideEffects(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::VirtualRegister::affectedBySideEffects'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('affectedBySideEffects', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::VirtualRegister::affectedBySideEffects
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass15VirtualRegister21affectedBySideE'
          'ffects',
          value,
      )

    @isShadowable.SET
    def _setIsShadowable(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSCompilePass::VirtualRegister::isShadowable'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isShadowable', value, bool)
      #  writes the data member bool
      #      QQmlJSCompilePass::VirtualRegister::isShadowable
      self.uglySide.call(
          'ritual_set_17QQmlJSCompilePass15VirtualRegister12isShadowable',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VirtualRegister:
      """
      Gives a new QQmlJSCompilePass::VirtualRegister made by Qt's copy
      constructor: a C++ QQmlJSCompilePass::VirtualRegister of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSCompilePass.VirtualRegister(self)

    def __deepcopy__(self, memo: dict) -> VirtualRegister:
      """As '__copy__': C++ copies a QQmlJSCompilePass::VirtualRegister whole."""
      return QQmlJSCompilePass.VirtualRegister(self)

    @overload(THIS)
    def __eq__(self, b: QQmlJSCompilePass.VirtualRegister) -> bool:
      """
      Calls Qt's 'bool operator==(const VirtualRegister &a, const
      VirtualRegister &b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-virtualregister.html

      Parameters
      ----------

      b : QQmlJSCompilePass.VirtualRegister
        Passed on as a value: Qt reads the C++
        QQmlJSCompilePass::VirtualRegister, which stays Python's own.
      """
      #  bool operator==(const VirtualRegister &a, const VirtualRegister &b)
      return Rituals.callFrom(
          'QtQmlCompiler',
          'ritual_ZeqRKN17QQmlJSCompilePass15VirtualRegisterES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(b),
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
      'QQmlJSCompilePass::VirtualRegister::VirtualRegister()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-virtualregister.html
      """
      #  QQmlJSCompilePass::VirtualRegister::VirtualRegister()
      self._noteCreation(
          QQmlJSCompilePass.VirtualRegister, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass15VirtualRegisterC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSCompilePass.VirtualRegister) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSCompilePass::VirtualRegister::VirtualRegister(const
      QQmlJSCompilePass::VirtualRegister &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljscompilepass-virtualregister.html

      Parameters
      ----------

      other : QQmlJSCompilePass.VirtualRegister
        Passed on as a value: Qt reads the C++
        QQmlJSCompilePass::VirtualRegister, which stays Python's own.
      """
      #  QQmlJSCompilePass::VirtualRegister::VirtualRegister(const
      #      QQmlJSCompilePass::VirtualRegister &other)
      self._noteCreation(
          QQmlJSCompilePass.VirtualRegister, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN17QQmlJSCompilePass15VirtualRegisterC1ERKS0_',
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
  @overload(QV4.Moth.Instr.Type)
  def instructionManipulatesContext(type: QV4.Moth.Instr.Type) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSCompilePass::instructionManipulatesContext(QV4::Moth::Instr::Type
    type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    type : QV4.Moth.Instr.Type
      Passed on as its number.
    """
    #  bool QQmlJSCompilePass::instructionManipulatesContext(QV4::Moth::
    #      Instr::Type type)
    return Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN17QQmlJSCompilePass29instructionManipulatesContextEN3QV44'
        'Moth5Instr4TypeE',
        type.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSCompilePass'

  #  A C++ QQmlJSCompilePass Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJSCompilePass'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSCompilePass, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_jsUnitGenerator = Field()
  m_typeResolver = Field()
  m_pool = Field()
  m_logger = Field()
  m_function = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_jsUnitGenerator.GET
  def _getM_jsUnitGenerator(self) -> Optional[QV4.Compiler.JSUnitGenerator]:
    """
    Reads Qt's data member 'const QV4::Compiler::JSUnitGenerator *
    QQmlJSCompilePass::m_jsUnitGenerator'.
    """
    #  reads the data member const QV4::Compiler::JSUnitGenerator *
    #      QQmlJSCompilePass::m_jsUnitGenerator
    address = self.uglySide.call(
        'ritual_get_17QQmlJSCompilePass17m_jsUnitGenerator',
    )
    return QV4.Compiler.JSUnitGenerator._cuteAt(address)

  @m_typeResolver.GET
  def _getM_typeResolver(self) -> Optional[QQmlJSTypeResolver]:
    """
    Reads Qt's data member 'const QQmlJSTypeResolver *
    QQmlJSCompilePass::m_typeResolver'.
    """
    #  reads the data member const QQmlJSTypeResolver *
    #      QQmlJSCompilePass::m_typeResolver
    address = self.uglySide.call(
        'ritual_get_17QQmlJSCompilePass14m_typeResolver',
    )
    from . import QQmlJSTypeResolver
    return QQmlJSTypeResolver._cuteAt(address)

  @m_pool.GET
  def _getM_pool(self) -> Optional[QQmlJSRegisterContentPool]:
    """
    Reads Qt's data member 'QQmlJSRegisterContentPool *
    QQmlJSCompilePass::m_pool'.
    """
    #  reads the data member QQmlJSRegisterContentPool *
    #      QQmlJSCompilePass::m_pool
    address = self.uglySide.call('ritual_get_17QQmlJSCompilePass6m_pool')
    from . import QQmlJSRegisterContentPool
    return QQmlJSRegisterContentPool._cuteAt(address)

  @m_logger.GET
  def _getM_logger(self) -> Optional[QQmlJSLogger]:
    """
    Reads Qt's data member 'QQmlJSLogger * QQmlJSCompilePass::m_logger'.
    """
    #  reads the data member QQmlJSLogger * QQmlJSCompilePass::m_logger
    address = self.uglySide.call('ritual_get_17QQmlJSCompilePass8m_logger')
    from . import QQmlJSLogger
    return QQmlJSLogger._cuteAt(address)

  @m_function.GET
  def _getM_function(self) -> Optional[Function]:
    """
    Reads Qt's data member 'const QQmlJSCompilePass::Function *
    QQmlJSCompilePass::m_function'.
    """
    #  reads the data member const Function * QQmlJSCompilePass::m_function
    address = self.uglySide.call(
        'ritual_get_17QQmlJSCompilePass10m_function',
    )
    return QQmlJSCompilePass.Function._cuteAt(address)

  def firstRegisterIndex(self) -> int:
    """
    Calls Qt's 'int QQmlJSCompilePass::firstRegisterIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#firstRegisterIndex
    """
    #  int QQmlJSCompilePass::firstRegisterIndex() const
    return self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass18firstRegisterIndexEv',
    )

  @overload(int)
  def isArgument(self, registerIndex: int) -> bool:
    """
    Calls Qt's 'bool QQmlJSCompilePass::isArgument(int registerIndex) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompilepass.html#isArgument

    Parameters
    ----------

    registerIndex : int
      Passed on as it is.
    """
    #  bool QQmlJSCompilePass::isArgument(int registerIndex) const
    return self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass10isArgumentEi', registerIndex,
    )

  @overload(int)
  def argumentType(self, registerIndex: int) -> QQmlJSRegisterContent:
    """
    Calls Qt's 'QQmlJSRegisterContent QQmlJSCompilePass::argumentType(int
    registerIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#argumentType

    Parameters
    ----------

    registerIndex : int
      Passed on as it is.

    Returns
    -------

    QQmlJSRegisterContent
      A new cute QQmlJSRegisterContent around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJSRegisterContent QQmlJSCompilePass::argumentType(int
    #      registerIndex) const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass12argumentTypeEi', registerIndex,
    )
    from . import QQmlJSRegisterContent
    return QQmlJSRegisterContent._cuteOwning(address)

  @overload(int)
  def sourceLocation(self, instructionOffset: int) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation QQmlJSCompilePass::sourceLocation(int
    instructionOffset) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#sourceLocation

    Parameters
    ----------

    instructionOffset : int
      Passed on as it is.

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation QQmlJSCompilePass::sourceLocation(int
    #      instructionOffset) const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass14sourceLocationEi', instructionOffset,
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  @overload(int)
  def nonEmptySourceLocation(
      self,
      instructionOffset: int,
  ) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation
    QQmlJSCompilePass::nonEmptySourceLocation(int instructionOffset) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#nonEmptySourceLocation

    Parameters
    ----------

    instructionOffset : int
      Passed on as it is.

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation QQmlJSCompilePass::nonEmptySourceLocation(int
    #      instructionOffset) const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass22nonEmptySourceLocationEi',
        instructionOffset,
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def currentSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation
    QQmlJSCompilePass::currentSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#currentSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation QQmlJSCompilePass::currentSourceLocation()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass21currentSourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def currentNonEmptySourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation
    QQmlJSCompilePass::currentNonEmptySourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation
    #      QQmlJSCompilePass::currentNonEmptySourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass29currentNonEmptySourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  def currentFunctionSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'QQmlJS::SourceLocation
    QQmlJSCompilePass::currentFunctionSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  QQmlJS::SourceLocation
    #      QQmlJSCompilePass::currentFunctionSourceLocation() const
    address = self.uglySide.call(
        'ritual_ZNK17QQmlJSCompilePass29currentFunctionSourceLocationEv',
    )
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_jsUnitGenerator.SET
  def _setM_jsUnitGenerator(
      self,
      value: QV4.Compiler.JSUnitGenerator,
  ) -> None:
    """
    Writes Qt's data member 'const QV4::Compiler::JSUnitGenerator *
    QQmlJSCompilePass::m_jsUnitGenerator'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Compiler.JSUnitGenerator, NoneType)):
      raise TypeException(
          'm_jsUnitGenerator', value, QV4.Compiler.JSUnitGenerator, NoneType)
    #  writes the data member const QV4::Compiler::JSUnitGenerator *
    #      QQmlJSCompilePass::m_jsUnitGenerator
    self.uglySide.call(
        'ritual_set_17QQmlJSCompilePass17m_jsUnitGenerator',
        self._addressOf(value),
    )

  @m_typeResolver.SET
  def _setM_typeResolver(self, value: QQmlJSTypeResolver) -> None:
    """
    Writes Qt's data member 'const QQmlJSTypeResolver *
    QQmlJSCompilePass::m_typeResolver'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSTypeResolver
    if not isinstance(value, (QQmlJSTypeResolver, NoneType)):
      raise TypeException(
          'm_typeResolver', value, QQmlJSTypeResolver, NoneType)
    #  writes the data member const QQmlJSTypeResolver *
    #      QQmlJSCompilePass::m_typeResolver
    self.uglySide.call(
        'ritual_set_17QQmlJSCompilePass14m_typeResolver',
        self._addressOf(value),
    )

  @m_pool.SET
  def _setM_pool(self, value: QQmlJSRegisterContentPool) -> None:
    """
    Writes Qt's data member 'QQmlJSRegisterContentPool *
    QQmlJSCompilePass::m_pool'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQmlJSRegisterContentPool
    if not isinstance(value, (QQmlJSRegisterContentPool, NoneType)):
      raise TypeException(
          'm_pool', value, QQmlJSRegisterContentPool, NoneType)
    #  writes the data member QQmlJSRegisterContentPool *
    #      QQmlJSCompilePass::m_pool
    self.uglySide.call(
        'ritual_set_17QQmlJSCompilePass6m_pool', self._addressOf(value),
    )

  @m_logger.SET
  def _setM_logger(self, value: QQmlJSLogger) -> None:
    """
    Writes Qt's data member 'QQmlJSLogger * QQmlJSCompilePass::m_logger'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQmlJSLogger
    if not isinstance(value, (QQmlJSLogger, NoneType)):
      raise TypeException('m_logger', value, QQmlJSLogger, NoneType)
    #  writes the data member QQmlJSLogger * QQmlJSCompilePass::m_logger
    self.uglySide.call(
        'ritual_set_17QQmlJSCompilePass8m_logger', self._addressOf(value),
    )

  @m_function.SET
  def _setM_function(self, value: Function) -> None:
    """
    Writes Qt's data member 'const QQmlJSCompilePass::Function *
    QQmlJSCompilePass::m_function'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJSCompilePass.Function, NoneType)):
      raise TypeException(
          'm_function', value, QQmlJSCompilePass.Function, NoneType)
    #  writes the data member const Function * QQmlJSCompilePass::m_function
    self.uglySide.call(
        'ritual_set_17QQmlJSCompilePass10m_function', self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQmlJSCompilePass::QQmlJSCompilePass(const
    QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const QQmlJSTypeResolver
    *typeResolver, QQmlJSLogger *logger, const BasicBlocks &basicBlocks,
    const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::BasicBlocks', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSCompilePass.__init__' has no cute function yet. Qt's "
        "'QQmlJSCompilePass::QQmlJSCompilePass(const "
        "QV4::Compiler::JSUnitGenerator *jsUnitGenerator, const "
        "QQmlJSTypeResolver *typeResolver, QQmlJSLogger *logger, const "
        "BasicBlocks &basicBlocks, const InstructionAnnotations "
        "&annotations)': names 'QQmlJSCompilePass::BasicBlocks', which has "
        "no cute class yet.")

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

  @overload(QQmlJSRegisterContent)
  def isQmlScopeObject(self, content: QQmlJSRegisterContent) -> bool:
    """
    Calls Qt's 'bool
    QQmlJSCompilePass::isQmlScopeObject(QQmlJSRegisterContent content)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#isQmlScopeObject

    Parameters
    ----------

    content : QQmlJSRegisterContent
      Passed on as a value: Qt reads the C++ QQmlJSRegisterContent, which
      stays Python's own.
    """
    #  bool QQmlJSCompilePass::isQmlScopeObject(QQmlJSRegisterContent
    #      content)
    return self.uglySide.call(
        'ritual_ZN17QQmlJSCompilePass16isQmlScopeObjectE21QQmlJSRegisterCon'
        'tent',
        self._valueOf(content),
    )

  @overload(Function)
  @overload(NoneType)
  def initialState(self, function: Optional[Function]) -> State:
    """
    Calls Qt's 'State QQmlJSCompilePass::initialState(const Function
    *function)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#initialState

    Parameters
    ----------

    function : Optional[Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    State
      A new cute QQmlJSCompilePass::State around the copy Qt gave back.
      Python owns it.
    """
    #  State QQmlJSCompilePass::initialState(const Function *function)
    address = self.uglySide.call(
        'ritual_ZN17QQmlJSCompilePass12initialStateEPKNS_8FunctionE',
        self._addressOf(function),
    )
    return QQmlJSCompilePass.State._cuteOwning(address)

  @overload(str, int)
  def addError(self, message: str, instructionOffset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::addError(const QString &message, int
    instructionOffset)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompilepass.html#addError

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.

    instructionOffset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::addError(const QString &message, int
    #      instructionOffset)
    self.uglySide.call(
        'ritual_ZN17QQmlJSCompilePass8addErrorERK7QStringi',
        message, instructionOffset,
    )

  @overload(str)
  def addError(self, message: str) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::addError(const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompilepass.html#addError

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSCompilePass::addError(const QString &message)
    self.uglySide.call(
        'ritual_ZN17QQmlJSCompilePass8addErrorERK7QString', message,
    )

  @overload(str, int)
  def addSkip(self, message: str, instructionOffset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::addSkip(const QString &message, int
    instructionOffset)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompilepass.html#addSkip

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.

    instructionOffset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::addSkip(const QString &message, int
    #      instructionOffset)
    self.uglySide.call(
        'ritual_ZN17QQmlJSCompilePass7addSkipERK7QStringi',
        message, instructionOffset,
    )

  @overload(str)
  def addSkip(self, message: str) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::addSkip(const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompilepass.html#addSkip

    Parameters
    ----------

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlJSCompilePass::addSkip(const QString &message)
    self.uglySide.call(
        'ritual_ZN17QQmlJSCompilePass7addSkipERK7QString', message,
    )

  @overload(int)
  def generate_Add(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Add(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Add

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Add(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_AddEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_AddEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_As(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_As(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_As

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_As(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass11generate_AsEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass11generate_AsEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_BitAnd(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_BitAnd(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_BitAnd

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_BitAnd(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass15generate_BitAndEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass15generate_BitAndEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_BitAndConst(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_BitAndConst(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_BitAndConst

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_BitAndConst(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_BitAndConstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_BitAndConstEi'
    self.uglySide.call(ritual, a0)

  @overload(int)
  def generate_BitOr(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_BitOr(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_BitOr

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_BitOr(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_BitOrEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_BitOrEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_BitOrConst(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_BitOrConst(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_BitOrConst

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_BitOrConst(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_BitOrConstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_BitOrConstEi'
    self.uglySide.call(ritual, a0)

  @overload(int)
  def generate_BitXor(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_BitXor(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_BitXor

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_BitXor(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass15generate_BitXorEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass15generate_BitXorEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_BitXorConst(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_BitXorConst(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_BitXorConst

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_BitXorConst(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_BitXorConstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_BitXorConstEi'
    self.uglySide.call(ritual, a0)

  @overload(int, int, int)
  def generate_CallGlobalLookup(
      self,
      index: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallGlobalLookup(int a0, int
    a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CallGlobalLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallGlobalLookup(int a0, int a1, int
    #      a2)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_CallGlobalLookupEiii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_CallGlobalLookupEiii')
    self.uglySide.call(ritual, index, argc, argv)

  @overload(int, int, int)
  def generate_CallName(self, name: int, argc: int, argv: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallName(int a0, int a1, int
    a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CallName

    Parameters
    ----------

    name : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallName(int a0, int a1, int a2)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_CallNameEiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_CallNameEiii'
    self.uglySide.call(ritual, name, argc, argv)

  @overload(int, int)
  def generate_CallPossiblyDirectEval(self, argc: int, argv: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallPossiblyDirectEval(int
    a0, int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallPossiblyDirectEval(int a0, int
    #      a1)
    ritual = (
        'ritual_ZN17QQmlJSCompilePass31generate_CallPossiblyDirectEvalEii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass31generate_CallPossiblyDirectEva'
          'lEii')
    self.uglySide.call(ritual, argc, argv)

  @overload(int, int, int, int)
  def generate_CallProperty(
      self,
      nameIndex: int,
      a1: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallProperty(int a0, int a1,
    int a2, int a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CallProperty

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    a1 : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallProperty(int a0, int a1, int a2,
    #      int a3)
    ritual = 'ritual_ZN17QQmlJSCompilePass21generate_CallPropertyEiiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass21generate_CallPropertyEiiii'
    self.uglySide.call(ritual, nameIndex, a1, argc, argv)

  @overload(int, int, int, int)
  def generate_CallPropertyLookup(
      self,
      a0: int,
      base: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallPropertyLookup(int a0,
    int a1, int a2, int a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CallPropertyLookup

    Parameters
    ----------

    a0 : int
      Passed on as it is.

    base : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallPropertyLookup(int a0, int a1,
    #      int a2, int a3)
    ritual = 'ritual_ZN17QQmlJSCompilePass27generate_CallPropertyLookupEiiii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass27generate_CallPropertyLookupEii'
          'ii')
    self.uglySide.call(ritual, a0, base, argc, argv)

  @overload(int, int, int)
  def generate_CallQmlContextPropertyLookup(
      self,
      index: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSCompilePass::generate_CallQmlContextPropertyLookup(int a0, int a1,
    int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallQmlContextPropertyLookup(int a0,
    #      int a1, int a2)
    ritual = (
        'ritual_ZN17QQmlJSCompilePass37generate_CallQmlContextPropertyLooku'
        'pEiii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass37generate_CallQmlContextPropert'
          'yLookupEiii')
    self.uglySide.call(ritual, index, argc, argv)

  @overload(int, int, int)
  def generate_CallValue(self, name: int, argc: int, argv: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallValue(int a0, int a1,
    int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CallValue

    Parameters
    ----------

    name : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallValue(int a0, int a1, int a2)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_CallValueEiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_CallValueEiii'
    self.uglySide.call(ritual, name, argc, argv)

  @overload(int, int, int, int)
  def generate_CallWithReceiver(
      self,
      name: int,
      thisObject: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallWithReceiver(int a0, int
    a1, int a2, int a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CallWithReceiver

    Parameters
    ----------

    name : int
      Passed on as it is.

    thisObject : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallWithReceiver(int a0, int a1, int
    #      a2, int a3)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_CallWithReceiverEiiii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_CallWithReceiverEiiii')
    self.uglySide.call(ritual, name, thisObject, argc, argv)

  @overload(int, int, int, int)
  def generate_CallWithSpread(
      self,
      func: int,
      thisObject: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CallWithSpread(int a0, int
    a1, int a2, int a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CallWithSpread

    Parameters
    ----------

    func : int
      Passed on as it is.

    thisObject : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CallWithSpread(int a0, int a1, int
    #      a2, int a3)
    ritual = 'ritual_ZN17QQmlJSCompilePass23generate_CallWithSpreadEiiii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass23generate_CallWithSpreadEiiii')
    self.uglySide.call(ritual, func, thisObject, argc, argv)

  def generate_CheckException(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CheckException()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CheckException
    """
    #  void QQmlJSCompilePass::generate_CheckException()
    ritual = 'ritual_ZN17QQmlJSCompilePass23generate_CheckExceptionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass23generate_CheckExceptionEv'
    self.uglySide.call(ritual)

  def generate_CloneBlockContext(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CloneBlockContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CloneBlockContext
    """
    #  void QQmlJSCompilePass::generate_CloneBlockContext()
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_CloneBlockContextEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_CloneBlockContextEv')
    self.uglySide.call(ritual)

  @overload(int)
  def generate_CmpEq(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpEq(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpEq

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpEq(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_CmpEqEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_CmpEqEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpEqInt(self, lhsConst: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpEqInt(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpEqInt

    Parameters
    ----------

    lhsConst : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpEqInt(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_CmpEqIntEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_CmpEqIntEi'
    self.uglySide.call(ritual, lhsConst)

  def generate_CmpEqNull(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpEqNull()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpEqNull
    """
    #  void QQmlJSCompilePass::generate_CmpEqNull()
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_CmpEqNullEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_CmpEqNullEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_CmpGe(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpGe(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpGe

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpGe(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_CmpGeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_CmpGeEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpGt(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpGt(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpGt

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpGt(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_CmpGtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_CmpGtEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpIn(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpIn(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpIn

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpIn(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_CmpInEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_CmpInEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpInstanceOf(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpInstanceOf(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpInstanceOf

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpInstanceOf(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass22generate_CmpInstanceOfEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass22generate_CmpInstanceOfEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpLe(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpLe(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpLe

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpLe(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_CmpLeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_CmpLeEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpLt(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpLt(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpLt

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpLt(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_CmpLtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_CmpLtEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpNe(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpNe(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpNe

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpNe(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_CmpNeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_CmpNeEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpNeInt(self, lhsConst: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpNeInt(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpNeInt

    Parameters
    ----------

    lhsConst : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpNeInt(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_CmpNeIntEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_CmpNeIntEi'
    self.uglySide.call(ritual, lhsConst)

  def generate_CmpNeNull(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpNeNull()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpNeNull
    """
    #  void QQmlJSCompilePass::generate_CmpNeNull()
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_CmpNeNullEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_CmpNeNullEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_CmpStrictEqual(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpStrictEqual(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpStrictEqual

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpStrictEqual(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass23generate_CmpStrictEqualEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass23generate_CmpStrictEqualEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_CmpStrictNotEqual(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CmpStrictNotEqual(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CmpStrictNotEqual

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CmpStrictNotEqual(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_CmpStrictNotEqualEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_CmpStrictNotEqualEi')
    self.uglySide.call(ritual, lhs)

  @overload(int, int, int)
  def generate_Construct(self, func: int, argc: int, argv: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Construct(int a0, int a1,
    int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Construct

    Parameters
    ----------

    func : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Construct(int a0, int a1, int a2)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_ConstructEiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_ConstructEiii'
    self.uglySide.call(ritual, func, argc, argv)

  @overload(int, int, int)
  def generate_ConstructWithSpread(
      self,
      func: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_ConstructWithSpread(int a0,
    int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    func : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_ConstructWithSpread(int a0, int a1,
    #      int a2)
    ritual = 'ritual_ZN17QQmlJSCompilePass28generate_ConstructWithSpreadEiii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass28generate_ConstructWithSpreadEi'
          'ii')
    self.uglySide.call(ritual, func, argc, argv)

  def generate_ConvertThisToObject(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_ConvertThisToObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html
    """
    #  void QQmlJSCompilePass::generate_ConvertThisToObject()
    ritual = 'ritual_ZN17QQmlJSCompilePass28generate_ConvertThisToObjectEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass28generate_ConvertThisToObjectEv')
    self.uglySide.call(ritual)

  def generate_CreateCallContext(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CreateCallContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CreateCallContext
    """
    #  void QQmlJSCompilePass::generate_CreateCallContext()
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_CreateCallContextEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_CreateCallContextEv')
    self.uglySide.call(ritual)

  @overload(int, int, int)
  def generate_CreateClass(
      self,
      classIndex: int,
      heritage: int,
      computedNames: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CreateClass(int a0, int a1,
    int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_CreateClass

    Parameters
    ----------

    classIndex : int
      Passed on as it is.

    heritage : int
      Passed on as it is.

    computedNames : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CreateClass(int a0, int a1, int a2)
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_CreateClassEiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_CreateClassEiii'
    self.uglySide.call(ritual, classIndex, heritage, computedNames)

  def generate_CreateMappedArgumentsObject(self) -> None:
    """
    Calls Qt's 'void
    QQmlJSCompilePass::generate_CreateMappedArgumentsObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html
    """
    #  void QQmlJSCompilePass::generate_CreateMappedArgumentsObject()
    ritual = (
        'ritual_ZN17QQmlJSCompilePass36generate_CreateMappedArgumentsObject'
        'Ev')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass36generate_CreateMappedArguments'
          'ObjectEv')
    self.uglySide.call(ritual)

  @overload(int)
  def generate_CreateRestParameter(self, argIndex: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_CreateRestParameter(int
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    argIndex : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_CreateRestParameter(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass28generate_CreateRestParameterEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass28generate_CreateRestParameterEi')
    self.uglySide.call(ritual, argIndex)

  def generate_CreateUnmappedArgumentsObject(self) -> None:
    """
    Calls Qt's 'void
    QQmlJSCompilePass::generate_CreateUnmappedArgumentsObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html
    """
    #  void QQmlJSCompilePass::generate_CreateUnmappedArgumentsObject()
    ritual = (
        'ritual_ZN17QQmlJSCompilePass38generate_CreateUnmappedArgumentsObje'
        'ctEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass38generate_CreateUnmappedArgumen'
          'tsObjectEv')
    self.uglySide.call(ritual)

  @overload(int)
  def generate_DeadTemporalZoneCheck(self, name: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_DeadTemporalZoneCheck(int
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_DeadTemporalZoneCheck(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass30generate_DeadTemporalZoneCheckEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass30generate_DeadTemporalZoneCheck'
          'Ei')
    self.uglySide.call(ritual, name)

  def generate_Debug(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Debug()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Debug
    """
    #  void QQmlJSCompilePass::generate_Debug()
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_DebugEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_DebugEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def generate_DeclareVar(self, varName: int, isDeletable: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_DeclareVar(int a0, int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_DeclareVar

    Parameters
    ----------

    varName : int
      Passed on as it is.

    isDeletable : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_DeclareVar(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_DeclareVarEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_DeclareVarEii'
    self.uglySide.call(ritual, varName, isDeletable)

  def generate_Decrement(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Decrement()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Decrement
    """
    #  void QQmlJSCompilePass::generate_Decrement()
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_DecrementEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_DecrementEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def generate_DefineArray(self, argc: int, a1: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_DefineArray(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_DefineArray

    Parameters
    ----------

    argc : int
      Passed on as it is.

    a1 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_DefineArray(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_DefineArrayEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_DefineArrayEii'
    self.uglySide.call(ritual, argc, a1)

  @overload(int, int, int)
  def generate_DefineObjectLiteral(
      self,
      internalClassId: int,
      argc: int,
      a2: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_DefineObjectLiteral(int a0,
    int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    internalClassId : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    a2 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_DefineObjectLiteral(int a0, int a1,
    #      int a2)
    ritual = 'ritual_ZN17QQmlJSCompilePass28generate_DefineObjectLiteralEiii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass28generate_DefineObjectLiteralEi'
          'ii')
    self.uglySide.call(ritual, internalClassId, argc, a2)

  @overload(int)
  def generate_DeleteName(self, name: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_DeleteName(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_DeleteName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_DeleteName(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_DeleteNameEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_DeleteNameEi'
    self.uglySide.call(ritual, name)

  @overload(int, int)
  def generate_DeleteProperty(self, base: int, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_DeleteProperty(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_DeleteProperty

    Parameters
    ----------

    base : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_DeleteProperty(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass23generate_DeletePropertyEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass23generate_DeletePropertyEii'
    self.uglySide.call(ritual, base, index)

  def generate_DestructureRestElement(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_DestructureRestElement()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html
    """
    #  void QQmlJSCompilePass::generate_DestructureRestElement()
    ritual = (
        'ritual_ZN17QQmlJSCompilePass31generate_DestructureRestElementEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass31generate_DestructureRestElemen'
          'tEv')
    self.uglySide.call(ritual)

  @overload(int)
  def generate_Div(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Div(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Div

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Div(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_DivEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_DivEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_Exp(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Exp(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Exp

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Exp(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_ExpEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_ExpEi'
    self.uglySide.call(ritual, lhs)

  def generate_GetException(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_GetException()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_GetException
    """
    #  void QQmlJSCompilePass::generate_GetException()
    ritual = 'ritual_ZN17QQmlJSCompilePass21generate_GetExceptionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass21generate_GetExceptionEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_GetIterator(self, iterator: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_GetIterator(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_GetIterator

    Parameters
    ----------

    iterator : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_GetIterator(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_GetIteratorEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_GetIteratorEi'
    self.uglySide.call(ritual, iterator)

  @overload(int)
  def generate_GetLookup(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_GetLookup(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_GetLookup

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_GetLookup(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_GetLookupEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_GetLookupEi'
    self.uglySide.call(ritual, index)

  @overload(int, int)
  def generate_GetOptionalLookup(self, index: int, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_GetOptionalLookup(int a0,
    int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_GetOptionalLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_GetOptionalLookup(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_GetOptionalLookupEii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_GetOptionalLookupEii')
    self.uglySide.call(ritual, index, offset)

  @overload(int)
  def generate_GetTemplateObject(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_GetTemplateObject(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_GetTemplateObject

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_GetTemplateObject(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_GetTemplateObjectEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_GetTemplateObjectEi')
    self.uglySide.call(ritual, index)

  def generate_Increment(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Increment()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Increment
    """
    #  void QQmlJSCompilePass::generate_Increment()
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_IncrementEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_IncrementEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def generate_InitializeBlockDeadTemporalZone(
      self,
      firstReg: int,
      count: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSCompilePass::generate_InitializeBlockDeadTemporalZone(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    firstReg : int
      Passed on as it is.

    count : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_InitializeBlockDeadTemporalZone(int
    #      a0, int a1)
    ritual = (
        'ritual_ZN17QQmlJSCompilePass40generate_InitializeBlockDeadTemporal'
        'ZoneEii')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass40generate_InitializeBlockDeadTe'
          'mporalZoneEii')
    self.uglySide.call(ritual, firstReg, count)

  def generate_IteratorClose(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_IteratorClose()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_IteratorClose
    """
    #  void QQmlJSCompilePass::generate_IteratorClose()
    ritual = 'ritual_ZN17QQmlJSCompilePass22generate_IteratorCloseEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass22generate_IteratorCloseEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def generate_IteratorNext(self, value: int, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_IteratorNext(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_IteratorNext

    Parameters
    ----------

    value : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_IteratorNext(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass21generate_IteratorNextEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass21generate_IteratorNextEii'
    self.uglySide.call(ritual, value, offset)

  @overload(int, int, int)
  def generate_IteratorNextForYieldStar(
      self,
      iterator: int,
      object: int,
      offset: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_IteratorNextForYieldStar(int
    a0, int a1, int a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    iterator : int
      Passed on as it is.

    object : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_IteratorNextForYieldStar(int a0, int
    #      a1, int a2)
    ritual = (
        'ritual_ZN17QQmlJSCompilePass33generate_IteratorNextForYieldStarEii'
        'i')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass33generate_IteratorNextForYieldS'
          'tarEiii')
    self.uglySide.call(ritual, iterator, object, offset)

  @overload(int)
  def generate_Jump(self, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Jump(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Jump

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Jump(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass13generate_JumpEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass13generate_JumpEi'
    self.uglySide.call(ritual, offset)

  @overload(int)
  def generate_JumpFalse(self, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_JumpFalse(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_JumpFalse

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_JumpFalse(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_JumpFalseEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_JumpFalseEi'
    self.uglySide.call(ritual, offset)

  @overload(int)
  def generate_JumpNoException(self, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_JumpNoException(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_JumpNoException

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_JumpNoException(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass24generate_JumpNoExceptionEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass24generate_JumpNoExceptionEi'
    self.uglySide.call(ritual, offset)

  @overload(int)
  def generate_JumpNotUndefined(self, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_JumpNotUndefined(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_JumpNotUndefined

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_JumpNotUndefined(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_JumpNotUndefinedEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_JumpNotUndefinedEi')
    self.uglySide.call(ritual, offset)

  @overload(int)
  def generate_JumpTrue(self, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_JumpTrue(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_JumpTrue

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_JumpTrue(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_JumpTrueEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_JumpTrueEi'
    self.uglySide.call(ritual, offset)

  @overload(int)
  def generate_LoadClosure(self, value: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadClosure(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadClosure

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadClosure(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_LoadClosureEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_LoadClosureEi'
    self.uglySide.call(ritual, value)

  @overload(int)
  def generate_LoadConst(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadConst(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadConst

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadConst(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_LoadConstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_LoadConstEi'
    self.uglySide.call(ritual, index)

  @overload(int)
  def generate_LoadElement(self, base: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadElement(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadElement

    Parameters
    ----------

    base : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadElement(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_LoadElementEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_LoadElementEi'
    self.uglySide.call(ritual, base)

  def generate_LoadFalse(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadFalse()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadFalse
    """
    #  void QQmlJSCompilePass::generate_LoadFalse()
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_LoadFalseEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_LoadFalseEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_LoadGlobalLookup(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadGlobalLookup(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadGlobalLookup

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadGlobalLookup(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_LoadGlobalLookupEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_LoadGlobalLookupEi')
    self.uglySide.call(ritual, index)

  @overload(int)
  def generate_LoadImport(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadImport(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadImport

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadImport(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_LoadImportEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_LoadImportEi'
    self.uglySide.call(ritual, index)

  @overload(int)
  def generate_LoadInt(self, value: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadInt(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadInt

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadInt(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass16generate_LoadIntEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass16generate_LoadIntEi'
    self.uglySide.call(ritual, value)

  @overload(int)
  def generate_LoadLocal(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadLocal(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadLocal

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadLocal(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_LoadLocalEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_LoadLocalEi'
    self.uglySide.call(ritual, index)

  @overload(int)
  def generate_LoadName(self, nameIndex: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadName(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadName

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadName(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_LoadNameEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_LoadNameEi'
    self.uglySide.call(ritual, nameIndex)

  def generate_LoadNull(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadNull()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadNull
    """
    #  void QQmlJSCompilePass::generate_LoadNull()
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_LoadNullEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_LoadNullEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def generate_LoadOptionalProperty(self, name: int, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadOptionalProperty(int a0,
    int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    name : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadOptionalProperty(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass29generate_LoadOptionalPropertyEii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass29generate_LoadOptionalPropertyE'
          'ii')
    self.uglySide.call(ritual, name, offset)

  @overload(int)
  def generate_LoadProperty(self, nameIndex: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadProperty(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadProperty

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadProperty(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass21generate_LoadPropertyEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass21generate_LoadPropertyEi'
    self.uglySide.call(ritual, nameIndex)

  @overload(int)
  def generate_LoadQmlContextPropertyLookup(self, index: int) -> None:
    """
    Calls Qt's 'void
    QQmlJSCompilePass::generate_LoadQmlContextPropertyLookup(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadQmlContextPropertyLookup(int a0)
    ritual = (
        'ritual_ZN17QQmlJSCompilePass37generate_LoadQmlContextPropertyLooku'
        'pEi')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass37generate_LoadQmlContextPropert'
          'yLookupEi')
    self.uglySide.call(ritual, index)

  @overload(int)
  def generate_LoadReg(self, reg: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadReg(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadReg

    Parameters
    ----------

    reg : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadReg(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass16generate_LoadRegEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass16generate_LoadRegEi'
    self.uglySide.call(ritual, reg)

  @overload(int)
  def generate_LoadRuntimeString(self, stringId: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadRuntimeString(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadRuntimeString

    Parameters
    ----------

    stringId : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadRuntimeString(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_LoadRuntimeStringEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_LoadRuntimeStringEi')
    self.uglySide.call(ritual, stringId)

  @overload(int, int)
  def generate_LoadScopedLocal(self, scope: int, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadScopedLocal(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadScopedLocal

    Parameters
    ----------

    scope : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadScopedLocal(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass24generate_LoadScopedLocalEii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass24generate_LoadScopedLocalEii')
    self.uglySide.call(ritual, scope, index)

  def generate_LoadSuperConstructor(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadSuperConstructor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html
    """
    #  void QQmlJSCompilePass::generate_LoadSuperConstructor()
    ritual = 'ritual_ZN17QQmlJSCompilePass29generate_LoadSuperConstructorEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass29generate_LoadSuperConstructorE'
          'v')
    self.uglySide.call(ritual)

  @overload(int)
  def generate_LoadSuperProperty(self, property: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadSuperProperty(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadSuperProperty

    Parameters
    ----------

    property : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_LoadSuperProperty(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_LoadSuperPropertyEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_LoadSuperPropertyEi')
    self.uglySide.call(ritual, property)

  def generate_LoadTrue(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadTrue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadTrue
    """
    #  void QQmlJSCompilePass::generate_LoadTrue()
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_LoadTrueEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_LoadTrueEv'
    self.uglySide.call(ritual)

  def generate_LoadUndefined(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadUndefined()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadUndefined
    """
    #  void QQmlJSCompilePass::generate_LoadUndefined()
    ritual = 'ritual_ZN17QQmlJSCompilePass22generate_LoadUndefinedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass22generate_LoadUndefinedEv'
    self.uglySide.call(ritual)

  def generate_LoadZero(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_LoadZero()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_LoadZero
    """
    #  void QQmlJSCompilePass::generate_LoadZero()
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_LoadZeroEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_LoadZeroEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_Mod(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Mod(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Mod

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Mod(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_ModEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_ModEi'
    self.uglySide.call(ritual, lhs)

  @overload(int, int)
  def generate_MoveConst(self, constIndex: int, destTemp: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_MoveConst(int a0, int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_MoveConst

    Parameters
    ----------

    constIndex : int
      Passed on as it is.

    destTemp : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_MoveConst(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_MoveConstEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_MoveConstEii'
    self.uglySide.call(ritual, constIndex, destTemp)

  @overload(int, int)
  def generate_MoveReg(self, srcReg: int, destReg: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_MoveReg(int a0, int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_MoveReg

    Parameters
    ----------

    srcReg : int
      Passed on as it is.

    destReg : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_MoveReg(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass16generate_MoveRegEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass16generate_MoveRegEii'
    self.uglySide.call(ritual, srcReg, destReg)

  @overload(int, int)
  def generate_MoveRegExp(self, regExpId: int, destReg: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_MoveRegExp(int a0, int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_MoveRegExp

    Parameters
    ----------

    regExpId : int
      Passed on as it is.

    destReg : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_MoveRegExp(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_MoveRegExpEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_MoveRegExpEii'
    self.uglySide.call(ritual, regExpId, destReg)

  @overload(int)
  def generate_Mul(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Mul(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Mul

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Mul(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_MulEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_MulEi'
    self.uglySide.call(ritual, lhs)

  def generate_PopContext(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_PopContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_PopContext
    """
    #  void QQmlJSCompilePass::generate_PopContext()
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_PopContextEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_PopContextEv'
    self.uglySide.call(ritual)

  def generate_PopScriptContext(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_PopScriptContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_PopScriptContext
    """
    #  void QQmlJSCompilePass::generate_PopScriptContext()
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_PopScriptContextEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_PopScriptContextEv')
    self.uglySide.call(ritual)

  @overload(int)
  def generate_PushBlockContext(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_PushBlockContext(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_PushBlockContext

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_PushBlockContext(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_PushBlockContextEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_PushBlockContextEi')
    self.uglySide.call(ritual, index)

  @overload(int, int)
  def generate_PushCatchContext(self, index: int, a1: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_PushCatchContext(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_PushCatchContext

    Parameters
    ----------

    index : int
      Passed on as it is.

    a1 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_PushCatchContext(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_PushCatchContextEii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_PushCatchContextEii')
    self.uglySide.call(ritual, index, a1)

  @overload(int)
  def generate_PushScriptContext(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_PushScriptContext(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_PushScriptContext

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_PushScriptContext(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass26generate_PushScriptContextEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass26generate_PushScriptContextEi')
    self.uglySide.call(ritual, index)

  def generate_PushWithContext(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_PushWithContext()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_PushWithContext
    """
    #  void QQmlJSCompilePass::generate_PushWithContext()
    ritual = 'ritual_ZN17QQmlJSCompilePass24generate_PushWithContextEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass24generate_PushWithContextEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_Resume(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Resume(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Resume

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Resume(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass15generate_ResumeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass15generate_ResumeEi'
    self.uglySide.call(ritual, a0)

  def generate_Ret(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Ret()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Ret
    """
    #  void QQmlJSCompilePass::generate_Ret()
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_RetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_RetEv'
    self.uglySide.call(ritual)

  def generate_SetException(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_SetException()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_SetException
    """
    #  void QQmlJSCompilePass::generate_SetException()
    ritual = 'ritual_ZN17QQmlJSCompilePass21generate_SetExceptionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass21generate_SetExceptionEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def generate_SetLookup(self, index: int, a1: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_SetLookup(int a0, int a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_SetLookup

    Parameters
    ----------

    index : int
      Passed on as it is.

    a1 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_SetLookup(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_SetLookupEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_SetLookupEii'
    self.uglySide.call(ritual, index, a1)

  @overload(int)
  def generate_SetUnwindHandler(self, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_SetUnwindHandler(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_SetUnwindHandler

    Parameters
    ----------

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_SetUnwindHandler(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_SetUnwindHandlerEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_SetUnwindHandlerEi')
    self.uglySide.call(ritual, offset)

  @overload(int)
  def generate_Shl(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Shl(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Shl

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Shl(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_ShlEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_ShlEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_ShlConst(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_ShlConst(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_ShlConst

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_ShlConst(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_ShlConstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_ShlConstEi'
    self.uglySide.call(ritual, a0)

  @overload(int)
  def generate_Shr(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Shr(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Shr

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Shr(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_ShrEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_ShrEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_ShrConst(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_ShrConst(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_ShrConst

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_ShrConst(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_ShrConstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_ShrConstEi'
    self.uglySide.call(ritual, a0)

  @overload(int, int)
  def generate_StoreElement(self, base: int, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreElement(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreElement

    Parameters
    ----------

    base : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreElement(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass21generate_StoreElementEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass21generate_StoreElementEii'
    self.uglySide.call(ritual, base, index)

  @overload(int)
  def generate_StoreLocal(self, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreLocal(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreLocal

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreLocal(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_StoreLocalEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_StoreLocalEi'
    self.uglySide.call(ritual, index)

  @overload(int)
  def generate_StoreNameSloppy(self, nameIndex: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreNameSloppy(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreNameSloppy

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreNameSloppy(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass24generate_StoreNameSloppyEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass24generate_StoreNameSloppyEi'
    self.uglySide.call(ritual, nameIndex)

  @overload(int)
  def generate_StoreNameStrict(self, name: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreNameStrict(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreNameStrict

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreNameStrict(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass24generate_StoreNameStrictEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass24generate_StoreNameStrictEi'
    self.uglySide.call(ritual, name)

  @overload(int, int)
  def generate_StoreProperty(self, nameIndex: int, a1: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreProperty(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreProperty

    Parameters
    ----------

    nameIndex : int
      Passed on as it is.

    a1 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreProperty(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass22generate_StorePropertyEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass22generate_StorePropertyEii'
    self.uglySide.call(ritual, nameIndex, a1)

  @overload(int)
  def generate_StoreReg(self, reg: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreReg(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreReg

    Parameters
    ----------

    reg : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreReg(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_StoreRegEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_StoreRegEi'
    self.uglySide.call(ritual, reg)

  @overload(int, int)
  def generate_StoreScopedLocal(self, scope: int, index: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreScopedLocal(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreScopedLocal

    Parameters
    ----------

    scope : int
      Passed on as it is.

    index : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreScopedLocal(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass25generate_StoreScopedLocalEii'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass25generate_StoreScopedLocalEii')
    self.uglySide.call(ritual, scope, index)

  @overload(int)
  def generate_StoreSuperProperty(self, property: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_StoreSuperProperty(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_StoreSuperProperty

    Parameters
    ----------

    property : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_StoreSuperProperty(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass27generate_StoreSuperPropertyEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass27generate_StoreSuperPropertyEi')
    self.uglySide.call(ritual, property)

  @overload(int)
  def generate_Sub(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Sub(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Sub

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_Sub(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass12generate_SubEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass12generate_SubEi'
    self.uglySide.call(ritual, lhs)

  @overload(int, int, int, int)
  def generate_TailCall(
      self,
      func: int,
      thisObject: int,
      argc: int,
      argv: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_TailCall(int a0, int a1, int
    a2, int a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_TailCall

    Parameters
    ----------

    func : int
      Passed on as it is.

    thisObject : int
      Passed on as it is.

    argc : int
      Passed on as it is.

    argv : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_TailCall(int a0, int a1, int a2, int
    #      a3)
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_TailCallEiiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_TailCallEiiii'
    self.uglySide.call(ritual, func, thisObject, argc, argv)

  def generate_ThrowException(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_ThrowException()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_ThrowException
    """
    #  void QQmlJSCompilePass::generate_ThrowException()
    ritual = 'ritual_ZN17QQmlJSCompilePass23generate_ThrowExceptionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass23generate_ThrowExceptionEv'
    self.uglySide.call(ritual)

  def generate_ThrowOnNullOrUndefined(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_ThrowOnNullOrUndefined()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html
    """
    #  void QQmlJSCompilePass::generate_ThrowOnNullOrUndefined()
    ritual = (
        'ritual_ZN17QQmlJSCompilePass31generate_ThrowOnNullOrUndefinedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQmlJSCompilePass31generate_ThrowOnNullOrUndefine'
          'dEv')
    self.uglySide.call(ritual)

  def generate_ToObject(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_ToObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_ToObject
    """
    #  void QQmlJSCompilePass::generate_ToObject()
    ritual = 'ritual_ZN17QQmlJSCompilePass17generate_ToObjectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass17generate_ToObjectEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_TypeofName(self, name: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_TypeofName(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_TypeofName

    Parameters
    ----------

    name : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_TypeofName(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass19generate_TypeofNameEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass19generate_TypeofNameEi'
    self.uglySide.call(ritual, name)

  def generate_TypeofValue(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_TypeofValue()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_TypeofValue
    """
    #  void QQmlJSCompilePass::generate_TypeofValue()
    ritual = 'ritual_ZN17QQmlJSCompilePass20generate_TypeofValueEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass20generate_TypeofValueEv'
    self.uglySide.call(ritual)

  def generate_UCompl(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UCompl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UCompl
    """
    #  void QQmlJSCompilePass::generate_UCompl()
    ritual = 'ritual_ZN17QQmlJSCompilePass15generate_UComplEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass15generate_UComplEv'
    self.uglySide.call(ritual)

  def generate_UMinus(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UMinus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UMinus
    """
    #  void QQmlJSCompilePass::generate_UMinus()
    ritual = 'ritual_ZN17QQmlJSCompilePass15generate_UMinusEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass15generate_UMinusEv'
    self.uglySide.call(ritual)

  def generate_UNot(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UNot()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UNot
    """
    #  void QQmlJSCompilePass::generate_UNot()
    ritual = 'ritual_ZN17QQmlJSCompilePass13generate_UNotEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass13generate_UNotEv'
    self.uglySide.call(ritual)

  def generate_UPlus(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UPlus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UPlus
    """
    #  void QQmlJSCompilePass::generate_UPlus()
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_UPlusEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_UPlusEv'
    self.uglySide.call(ritual)

  @overload(int)
  def generate_UShr(self, lhs: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UShr(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UShr

    Parameters
    ----------

    lhs : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_UShr(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass13generate_UShrEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass13generate_UShrEi'
    self.uglySide.call(ritual, lhs)

  @overload(int)
  def generate_UShrConst(self, a0: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UShrConst(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UShrConst

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_UShrConst(int a0)
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_UShrConstEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_UShrConstEi'
    self.uglySide.call(ritual, a0)

  def generate_UnwindDispatch(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UnwindDispatch()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UnwindDispatch
    """
    #  void QQmlJSCompilePass::generate_UnwindDispatch()
    ritual = 'ritual_ZN17QQmlJSCompilePass23generate_UnwindDispatchEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass23generate_UnwindDispatchEv'
    self.uglySide.call(ritual)

  @overload(int, int)
  def generate_UnwindToLabel(self, level: int, offset: int) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_UnwindToLabel(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_UnwindToLabel

    Parameters
    ----------

    level : int
      Passed on as it is.

    offset : int
      Passed on as it is.
    """
    #  void QQmlJSCompilePass::generate_UnwindToLabel(int a0, int a1)
    ritual = 'ritual_ZN17QQmlJSCompilePass22generate_UnwindToLabelEii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass22generate_UnwindToLabelEii'
    self.uglySide.call(ritual, level, offset)

  def generate_Yield(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_Yield()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_Yield
    """
    #  void QQmlJSCompilePass::generate_Yield()
    ritual = 'ritual_ZN17QQmlJSCompilePass14generate_YieldEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass14generate_YieldEv'
    self.uglySide.call(ritual)

  def generate_YieldStar(self) -> None:
    """
    Calls Qt's 'void QQmlJSCompilePass::generate_YieldStar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljscompilepass.html#generate_YieldStar
    """
    #  void QQmlJSCompilePass::generate_YieldStar()
    ritual = 'ritual_ZN17QQmlJSCompilePass18generate_YieldStarEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQmlJSCompilePass18generate_YieldStarEv'
    self.uglySide.call(ritual)

  @staticmethod
  def nextStateFromAnnotations(*__, **_) -> Never:
    """
    Qt's 'State QQmlJSCompilePass::nextStateFromAnnotations(const State
    &oldState, const InstructionAnnotations &annotations)': names
    'QQmlJSCompilePass::InstructionAnnotations', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSCompilePass.nextStateFromAnnotations' has no cute function "
        "yet. Qt's 'State QQmlJSCompilePass::nextStateFromAnnotations(const "
        "State &oldState, const InstructionAnnotations &annotations)': "
        "names 'QQmlJSCompilePass::InstructionAnnotations', which has no "
        "cute class yet.")

  @staticmethod
  def sourceLocationEntry(*__, **_) -> Never:
    """
    Qt's 'QList<SourceLocationTable::Entry>::const_iterator
    QQmlJSCompilePass::sourceLocationEntry(int instructionOffset) const': the
    compiler refuses its ritual as it would be written here: use of
    undeclared identifier 'SourceLocationTable'; did you mean
    'CuteQQmlJSCompilePass::SourceLocationTable'?.
    """
    raise NotImplementedError(
        "'QQmlJSCompilePass.sourceLocationEntry' has no cute function yet. "
        "Qt's 'QList<SourceLocationTable::Entry>::const_iterator "
        "QQmlJSCompilePass::sourceLocationEntry(int instructionOffset) "
        "const': the compiler refuses its ritual as it would be written "
        "here: use of undeclared identifier 'SourceLocationTable'; did you "
        "mean 'CuteQQmlJSCompilePass::SourceLocationTable'?.")
