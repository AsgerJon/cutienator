"""
QV4::EngineBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4enginebase_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QV4::EngineBase to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class EngineBase(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::EngineBase: a plain Python object standing in
  front of one C++ QV4::EngineBase.

  C++ hands a QV4::EngineBase around as a copy, so every C++ QV4::EngineBase
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QV4::EngineBase that has a ritual and that Python
  can call so far, 1 name in all: 'internalClasses'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QV4::EngineBase
  that Python can read are attributes, 15 in all: 'currentStackFrame',
  'jsStackTop', 'hasException', 'unused', 'isExecutingInRegExpJIT',
  'isInitialized', 'inShutdown', 'isGCOngoing', 'memoryManager',
  'cppStackLimit', 'globalObject', 'jsStackLimit', 'jsStackBase',
  'identifierTable', 'exceptionValue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::EngineBase::~EngineBase()': the destructor: Python removes its
    C++ QV4::EngineBase by it, and has no other use for it.
  - Qt's 'writes the data member const void *
    QV4::EngineBase::cppStackLimit': a data member of a type Python has no
    way to hand over yet.

  What to expect
  --------------

  - The C++ QV4::EngineBase is created at the first use, not by
    'QV4::EngineBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::EngineBase back gives a copy the ritual made for
    Python, in a new cute QV4::EngineBase.
  """

  #  The enums Qt writes inside QV4::EngineBase, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class InternalClassType(CuteNum):
    """
    The enum 'QV4::EngineBase::InternalClassType' of Qt, with the 34 names Qt
    gives in it.
    """

    Class_Empty = Kee[int](0)
    Class_String = Kee[int](1)
    Class_MemberData = Kee[int](2)
    Class_SimpleArrayData = Kee[int](3)
    Class_SparseArrayData = Kee[int](4)
    Class_ExecutionContext = Kee[int](5)
    Class_CallContext = Kee[int](6)
    Class_QmlContext = Kee[int](7)
    Class_Object = Kee[int](8)
    Class_ArrayObject = Kee[int](9)
    Class_FunctionObject = Kee[int](10)
    Class_ArrowFunction = Kee[int](11)
    Class_GeneratorFunction = Kee[int](12)
    Class_GeneratorObject = Kee[int](13)
    Class_StringObject = Kee[int](14)
    Class_SymbolObject = Kee[int](15)
    Class_ScriptFunction = Kee[int](16)
    Class_ConstructorFunction = Kee[int](17)
    Class_MemberFunction = Kee[int](18)
    Class_MemberGeneratorFunction = Kee[int](19)
    Class_ObjectProto = Kee[int](20)
    Class_RegExp = Kee[int](21)
    Class_RegExpObject = Kee[int](22)
    Class_RegExpExecArray = Kee[int](23)
    Class_ArgumentsObject = Kee[int](24)
    Class_StrictArgumentsObject = Kee[int](25)
    Class_ErrorObject = Kee[int](26)
    Class_ErrorObjectWithMessage = Kee[int](27)
    Class_ErrorProto = Kee[int](28)
    Class_QmlContextWrapper = Kee[int](29)
    Class_ProxyObject = Kee[int](30)
    Class_ProxyFunctionObject = Kee[int](31)
    Class_Symbol = Kee[int](32)
    NClasses = Kee[int](33)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::EngineBase'

  #  Qt's '~QV4::EngineBase()'. Naming it makes this a value class: Python
  #  owns every C++ QV4::EngineBase behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN3QV410EngineBaseD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::EngineBase, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  currentStackFrame = Field()
  jsStackTop = Field()
  hasException = Field()
  unused = Field()
  isExecutingInRegExpJIT = Field()
  isInitialized = Field()
  inShutdown = Field()
  isGCOngoing = Field()
  memoryManager = Field()
  cppStackLimit = Field()
  globalObject = Field()
  jsStackLimit = Field()
  jsStackBase = Field()
  identifierTable = Field()
  exceptionValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentStackFrame.GET
  def _getCurrentStackFrame(self) -> Optional[QV4.CppStackFrame]:
    """
    Reads Qt's data member 'QV4::CppStackFrame *
    QV4::EngineBase::currentStackFrame'.
    """
    #  reads the data member CppStackFrame *
    #      QV4::EngineBase::currentStackFrame
    address = self.uglySide.call(
        'ritual_get_3QV410EngineBase17currentStackFrame',
    )
    return QV4.CppStackFrame._cuteAt(address)

  @jsStackTop.GET
  def _getJsStackTop(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::EngineBase::jsStackTop'.
    """
    #  reads the data member Value * QV4::EngineBase::jsStackTop
    address = self.uglySide.call('ritual_get_3QV410EngineBase10jsStackTop')
    return QV4.Value._cuteAt(address)

  @hasException.GET
  def _getHasException(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::EngineBase::hasException'.
    """
    #  reads the data member quint8 QV4::EngineBase::hasException
    return self.uglySide.call('ritual_get_3QV410EngineBase12hasException')

  @unused.GET
  def _getUnused(self) -> int:
    """
    Reads Qt's data member 'quint16 QV4::EngineBase::unused'.
    """
    #  reads the data member quint16 QV4::EngineBase::unused
    return self.uglySide.call('ritual_get_3QV410EngineBase6unused')

  @isExecutingInRegExpJIT.GET
  def _getIsExecutingInRegExpJIT(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::EngineBase::isExecutingInRegExpJIT'.
    """
    #  reads the data member quint8 QV4::EngineBase::isExecutingInRegExpJIT
    return self.uglySide.call(
        'ritual_get_3QV410EngineBase22isExecutingInRegExpJIT',
    )

  @isInitialized.GET
  def _getIsInitialized(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::EngineBase::isInitialized'.
    """
    #  reads the data member quint8 QV4::EngineBase::isInitialized
    return self.uglySide.call('ritual_get_3QV410EngineBase13isInitialized')

  @inShutdown.GET
  def _getInShutdown(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::EngineBase::inShutdown'.
    """
    #  reads the data member quint8 QV4::EngineBase::inShutdown
    return self.uglySide.call('ritual_get_3QV410EngineBase10inShutdown')

  @isGCOngoing.GET
  def _getIsGCOngoing(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::EngineBase::isGCOngoing'.
    """
    #  reads the data member quint8 QV4::EngineBase::isGCOngoing
    return self.uglySide.call('ritual_get_3QV410EngineBase11isGCOngoing')

  @memoryManager.GET
  def _getMemoryManager(self) -> Optional[QV4.MemoryManager]:
    """
    Reads Qt's data member 'QV4::MemoryManager *
    QV4::EngineBase::memoryManager'.
    """
    #  reads the data member MemoryManager * QV4::EngineBase::memoryManager
    address = self.uglySide.call(
        'ritual_get_3QV410EngineBase13memoryManager',
    )
    return QV4.MemoryManager._cuteAt(address)

  @cppStackLimit.GET
  def _getCppStackLimit(self) -> Optional[int]:
    """
    Reads Qt's data member 'const void * QV4::EngineBase::cppStackLimit'.
    """
    #  reads the data member const void * QV4::EngineBase::cppStackLimit
    return self.uglySide.call('ritual_get_3QV410EngineBase13cppStackLimit')

  @globalObject.GET
  def _getGlobalObject(self) -> Optional[QV4.Object]:
    """
    Reads Qt's data member 'QV4::Object * QV4::EngineBase::globalObject'.
    """
    #  reads the data member Object * QV4::EngineBase::globalObject
    address = self.uglySide.call('ritual_get_3QV410EngineBase12globalObject')
    return QV4.Object._cuteAt(address)

  @jsStackLimit.GET
  def _getJsStackLimit(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::EngineBase::jsStackLimit'.
    """
    #  reads the data member Value * QV4::EngineBase::jsStackLimit
    address = self.uglySide.call('ritual_get_3QV410EngineBase12jsStackLimit')
    return QV4.Value._cuteAt(address)

  @jsStackBase.GET
  def _getJsStackBase(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::EngineBase::jsStackBase'.
    """
    #  reads the data member Value * QV4::EngineBase::jsStackBase
    address = self.uglySide.call('ritual_get_3QV410EngineBase11jsStackBase')
    return QV4.Value._cuteAt(address)

  @identifierTable.GET
  def _getIdentifierTable(self) -> Optional[QV4.IdentifierTable]:
    """
    Reads Qt's data member 'QV4::IdentifierTable *
    QV4::EngineBase::identifierTable'.
    """
    #  reads the data member IdentifierTable *
    #      QV4::EngineBase::identifierTable
    address = self.uglySide.call(
        'ritual_get_3QV410EngineBase15identifierTable',
    )
    return QV4.IdentifierTable._cuteAt(address)

  @exceptionValue.GET
  def _getExceptionValue(self) -> Optional[QV4.Value]:
    """
    Reads Qt's data member 'QV4::Value * QV4::EngineBase::exceptionValue'.
    """
    #  reads the data member Value * QV4::EngineBase::exceptionValue
    address = self.uglySide.call(
        'ritual_get_3QV410EngineBase14exceptionValue',
    )
    return QV4.Value._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @currentStackFrame.SET
  def _setCurrentStackFrame(self, value: QV4.CppStackFrame) -> None:
    """
    Writes Qt's data member 'QV4::CppStackFrame *
    QV4::EngineBase::currentStackFrame'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CppStackFrame, NoneType)):
      raise TypeException(
          'currentStackFrame', value, QV4.CppStackFrame, NoneType)
    #  writes the data member CppStackFrame *
    #      QV4::EngineBase::currentStackFrame
    self.uglySide.call(
        'ritual_set_3QV410EngineBase17currentStackFrame',
        self._addressOf(value),
    )

  @jsStackTop.SET
  def _setJsStackTop(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::EngineBase::jsStackTop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('jsStackTop', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::EngineBase::jsStackTop
    self.uglySide.call(
        'ritual_set_3QV410EngineBase10jsStackTop', self._addressOf(value),
    )

  @hasException.SET
  def _setHasException(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::EngineBase::hasException'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasException', value, int)
    #  writes the data member quint8 QV4::EngineBase::hasException
    self.uglySide.call('ritual_set_3QV410EngineBase12hasException', value)

  @unused.SET
  def _setUnused(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QV4::EngineBase::unused'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('unused', value, int)
    #  writes the data member quint16 QV4::EngineBase::unused
    self.uglySide.call('ritual_set_3QV410EngineBase6unused', value)

  @isExecutingInRegExpJIT.SET
  def _setIsExecutingInRegExpJIT(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::EngineBase::isExecutingInRegExpJIT'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isExecutingInRegExpJIT', value, int)
    #  writes the data member quint8 QV4::EngineBase::isExecutingInRegExpJIT
    self.uglySide.call(
        'ritual_set_3QV410EngineBase22isExecutingInRegExpJIT', value,
    )

  @isInitialized.SET
  def _setIsInitialized(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::EngineBase::isInitialized'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isInitialized', value, int)
    #  writes the data member quint8 QV4::EngineBase::isInitialized
    self.uglySide.call('ritual_set_3QV410EngineBase13isInitialized', value)

  @inShutdown.SET
  def _setInShutdown(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::EngineBase::inShutdown'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inShutdown', value, int)
    #  writes the data member quint8 QV4::EngineBase::inShutdown
    self.uglySide.call('ritual_set_3QV410EngineBase10inShutdown', value)

  @isGCOngoing.SET
  def _setIsGCOngoing(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::EngineBase::isGCOngoing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isGCOngoing', value, int)
    #  writes the data member quint8 QV4::EngineBase::isGCOngoing
    self.uglySide.call('ritual_set_3QV410EngineBase11isGCOngoing', value)

  @memoryManager.SET
  def _setMemoryManager(self, value: QV4.MemoryManager) -> None:
    """
    Writes Qt's data member 'QV4::MemoryManager *
    QV4::EngineBase::memoryManager'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.MemoryManager, NoneType)):
      raise TypeException(
          'memoryManager', value, QV4.MemoryManager, NoneType)
    #  writes the data member MemoryManager * QV4::EngineBase::memoryManager
    self.uglySide.call(
        'ritual_set_3QV410EngineBase13memoryManager', self._addressOf(value),
    )

  @globalObject.SET
  def _setGlobalObject(self, value: QV4.Object) -> None:
    """
    Writes Qt's data member 'QV4::Object * QV4::EngineBase::globalObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Object, NoneType)):
      raise TypeException('globalObject', value, QV4.Object, NoneType)
    #  writes the data member Object * QV4::EngineBase::globalObject
    self.uglySide.call(
        'ritual_set_3QV410EngineBase12globalObject', self._addressOf(value),
    )

  @jsStackLimit.SET
  def _setJsStackLimit(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::EngineBase::jsStackLimit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('jsStackLimit', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::EngineBase::jsStackLimit
    self.uglySide.call(
        'ritual_set_3QV410EngineBase12jsStackLimit', self._addressOf(value),
    )

  @jsStackBase.SET
  def _setJsStackBase(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::EngineBase::jsStackBase'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('jsStackBase', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::EngineBase::jsStackBase
    self.uglySide.call(
        'ritual_set_3QV410EngineBase11jsStackBase', self._addressOf(value),
    )

  @identifierTable.SET
  def _setIdentifierTable(self, value: QV4.IdentifierTable) -> None:
    """
    Writes Qt's data member 'QV4::IdentifierTable *
    QV4::EngineBase::identifierTable'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.IdentifierTable, NoneType)):
      raise TypeException(
          'identifierTable', value, QV4.IdentifierTable, NoneType)
    #  writes the data member IdentifierTable *
    #      QV4::EngineBase::identifierTable
    self.uglySide.call(
        'ritual_set_3QV410EngineBase15identifierTable',
        self._addressOf(value),
    )

  @exceptionValue.SET
  def _setExceptionValue(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value * QV4::EngineBase::exceptionValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Value, NoneType)):
      raise TypeException('exceptionValue', value, QV4.Value, NoneType)
    #  writes the data member Value * QV4::EngineBase::exceptionValue
    self.uglySide.call(
        'ritual_set_3QV410EngineBase14exceptionValue',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> EngineBase:
    """
    Gives a new QV4::EngineBase made by Qt's copy constructor: a C++
    QV4::EngineBase of its own, which Python owns, holding what this one
    holds.
    """
    return EngineBase(self)

  def __deepcopy__(self, memo: dict) -> EngineBase:
    """As '__copy__': C++ copies a QV4::EngineBase whole."""
    return EngineBase(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::EngineBase::EngineBase()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-enginebase.html#EngineBase
    """
    #  QV4::EngineBase::EngineBase()
    self._noteCreation(EngineBase, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV410EngineBaseC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EngineBase) -> None:
    """
    Notes what was given, for Qt's 'QV4::EngineBase::EngineBase(const
    QV4::EngineBase &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-enginebase.html#EngineBase

    Parameters
    ----------

    other : EngineBase
      Passed on as a value: Qt reads the C++ QV4::EngineBase, which stays
      Python's own.
    """
    #  QV4::EngineBase::EngineBase(const QV4::EngineBase &other)
    self._noteCreation(EngineBase, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV410EngineBaseC1ERKS0_', self._valueOf(other),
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

  @overload(InternalClassType)
  def internalClasses(
      self,
      icType: InternalClassType,
  ) -> Optional[QV4.Heap.InternalClass]:
    """
    Calls Qt's 'Heap::InternalClass
    *QV4::EngineBase::internalClasses(InternalClassType icType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-enginebase.html#internalClasses

    Parameters
    ----------

    icType : InternalClassType
      Passed on as its number.

    Returns
    -------

    Optional[QV4.Heap.InternalClass]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::InternalClass
    #      *QV4::EngineBase::internalClasses(InternalClassType icType)
    address = self.uglySide.call(
        'ritual_ZN3QV410EngineBase15internalClassesENS0_17InternalClassType'
        'E',
        icType.value,
    )
    return QV4.Heap.InternalClass._cuteAt(address)
