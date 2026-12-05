"""
QQmlPropertyData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpropertydata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlPropertyData to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaMethod, QMetaObject, QMetaProperty, QMetaType
  from ..QtCore import QObject, QTypeRevision, QUntypedBindable
  from . import QQmlPropertyCacheMethodArguments
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaMethod = WAIT['QMetaMethod']
  QMetaObject = WAIT['QMetaObject']
  QMetaProperty = WAIT['QMetaProperty']
  QMetaType = WAIT['QMetaType']
  QObject = WAIT['QObject']
  QQmlPropertyCacheMethodArguments = WAIT['QQmlPropertyCacheMethodArguments']
  QTypeRevision = WAIT['QTypeRevision']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPropertyData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPropertyData: a plain Python object standing in
  front of one C++ QQmlPropertyData.

  C++ hands a QQmlPropertyData around as a copy, so every C++
  QQmlPropertyData behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlPropertyData that has a ritual and that Python
  can call so far, 77 names in all: '__eq__', 'flags', 'setFlags', 'isValid',
  'isConstant', 'isWritable', 'setWritable', 'isResettable', 'isAlias',
  'isFinal', 'isVirtual', 'doesOverride', 'isOverridden', 'isRequired',
  'isFunction', 'isQObject', 'isEnum', 'isQList', 'isVarProperty',
  'isQVariant', 'isComponentWrapper', 'isVMEFunction', 'hasArguments',
  'isSignal', 'isVMESignal', 'isV4Function', 'isSignalHandler',
  'hasMetaObject', 'hasStaticMetaCallFunction', 'isOverridableSignal',
  'isCloned', 'isConstructor', 'notifiesViaBindable', 'acceptsQBinding',
  'hasOverride', 'hasRevision', 'propType', 'setPropType', 'notifyIndex',
  'setNotifyIndex', 'overrideIndexIsProperty', 'setOverrideIndexIsProperty',
  'overrideIndex', 'setOverrideIndex', 'coreIndex', 'setCoreIndex',
  'aliasTarget', 'setAliasTarget', 'aliasTargetObjectId',
  'setAliasTargetObjectId', 'wrappedObjectIndex', 'setWrappedObjectIndex',
  'revision', 'setRevision', 'typeVersion', 'setTypeVersion', 'arguments',
  'setArguments', 'metaObject', 'setMetaObject', 'metaMethod',
  'metaObjectOffset', 'setMetaObjectOffset', 'staticMetaCallFunction',
  'trySetStaticMetaCallFunction', 'relativePropertyIndex',
  'flagsForProperty', 'load', 'name', 'markAsOverrideOf', 'readProperty',
  'readPropertyWithArgs', 'writeProperty', 'resetProperty',
  'propertyBindable', 'defaultSignalFlags', 'defaultSlotFlags'. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPropertyData that Python can read are attributes, 8 in all: 'm_flags',
  'm_coreIndex', 'm_notifyIndex', 'm_overrideIndex',
  'm_metaObjectOffsetOrAliasTargetObjectId', 'm_revision', 'm_typeVersion',
  'm_propType'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPropertyData::~QQmlPropertyData()': the destructor: Python
    removes its C++ QQmlPropertyData by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 83 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQmlPropertyData is created at the first use, not by
    'QQmlPropertyData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPropertyData back gives a copy the ritual made
    for Python, in a new cute QQmlPropertyData.
  - Each name of Qt's QQmlPropertyData that has no cute function yet,
    'doMetacall', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QQmlPropertyData, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class WriteFlag(CuteFlags):
    """
    The flags enum 'QQmlPropertyData::WriteFlag' of Qt, with the 4 names Qt
    gives in it. Qt names the type of its combinations
    'QQmlPropertyData::WriteFlags'.
    """

    BypassInterceptor = 0x1
    DontRemoveBinding = 0x2
    RemoveBindingOnAliasWrite = 0x4
    HasInternalIndex = 0x8

  WriteFlags = WriteFlag

  #  The classes Qt writes inside QQmlPropertyData, each a class in here as
  #  in C++.

  class Flags(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlPropertyData::Flags: a plain Python object
    standing in front of one C++ QQmlPropertyData::Flags.

    C++ hands a QQmlPropertyData::Flags around as a copy, so every C++
    QQmlPropertyData::Flags behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QQmlPropertyData::Flags that has a ritual and that
    Python can call so far, 24 names in all: '__eq__',
    'copyPropertyTypeFlags', 'setIsConstant', 'setIsWritable',
    'setIsResettable', 'setIsAlias', 'setIsDeepAlias', 'setIsFinal',
    'setIsVirtual', 'setDoesOverride', 'setIsOverridden', 'setIsBindable',
    'setIsRequired', 'setIsVMEFunction', 'setHasArguments', 'setIsSignal',
    'setIsVMESignal', 'setIsV4Function', 'setIsSignalHandler',
    'setIsOverridableSignal', 'setIsCloned', 'setIsConstructor',
    'setHasMetaObject', 'setType'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QQmlPropertyData::Flags that Python
    can read are attributes, 17 in all: 'otherBits', 'isConst',
    'isDeepAliasORisVMEFunction', 'isWritableORhasArguments',
    'isResettableORisSignal', 'isAliasORisVMESignal',
    'isFinalORisV4Function', 'isSignalHandler', 'isOverridableSignal',
    'isRequiredORisCloned', 'isConstructorORisBindable', 'isVirtual',
    'doesOverride', 'isOverridden', 'hasMetaObject', 'type',
    'overrideIndexIsProperty'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlPropertyData::Flags::~Flags()': the destructor: Python
      removes its C++ QQmlPropertyData::Flags by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlPropertyData::Flags is created at the first use, not by
      'QQmlPropertyData::Flags(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlPropertyData::Flags back gives a copy the
      ritual made for Python, in a new cute QQmlPropertyData::Flags.
    """

    #  The enums Qt writes inside QQmlPropertyData::Flags, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Type(CuteNum):
      """
      The enum 'QQmlPropertyData::Flags::Type' of Qt, with the 8 names Qt
      gives in it.
      """

      OtherType = Kee[int](0)
      FunctionType = Kee[int](1)
      QObjectDerivedType = Kee[int](2)
      EnumType = Kee[int](3)
      QListType = Kee[int](4)
      VarPropertyType = Kee[int](5)
      QVariantType = Kee[int](6)
      ComponentWrapperType = Kee[int](7)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlPropertyData::Flags'

    #  Qt's '~QQmlPropertyData::Flags()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlPropertyData::Flags behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QQmlPropertyData5FlagsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlPropertyData::Flags, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    otherBits = Field()
    isConst = Field()
    isDeepAliasORisVMEFunction = Field()
    isWritableORhasArguments = Field()
    isResettableORisSignal = Field()
    isAliasORisVMESignal = Field()
    isFinalORisV4Function = Field()
    isSignalHandler = Field()
    isOverridableSignal = Field()
    isRequiredORisCloned = Field()
    isConstructorORisBindable = Field()
    isVirtual = Field()
    doesOverride = Field()
    isOverridden = Field()
    hasMetaObject = Field()
    type = Field()
    overrideIndexIsProperty = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @otherBits.GET
    def _getOtherBits(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::otherBits'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::otherBits
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags9otherBits',
      )

    @isConst.GET
    def _getIsConst(self) -> int:
      """
      Reads Qt's data member 'unsigned int QQmlPropertyData::Flags::isConst'.
      """
      #  reads the data member unsigned int QQmlPropertyData::Flags::isConst
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags7isConst',
      )

    @isDeepAliasORisVMEFunction.GET
    def _getIsDeepAliasORisVMEFunction(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isDeepAliasORisVMEFunction'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isDeepAliasORisVMEFunction
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags26isDeepAliasORisVMEFunction',
      )

    @isWritableORhasArguments.GET
    def _getIsWritableORhasArguments(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isWritableORhasArguments'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isWritableORhasArguments
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags24isWritableORhasArguments',
      )

    @isResettableORisSignal.GET
    def _getIsResettableORisSignal(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isResettableORisSignal'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isResettableORisSignal
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags22isResettableORisSignal',
      )

    @isAliasORisVMESignal.GET
    def _getIsAliasORisVMESignal(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isAliasORisVMESignal'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isAliasORisVMESignal
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags20isAliasORisVMESignal',
      )

    @isFinalORisV4Function.GET
    def _getIsFinalORisV4Function(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isFinalORisV4Function'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isFinalORisV4Function
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags21isFinalORisV4Function',
      )

    @isSignalHandler.GET
    def _getIsSignalHandler(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isSignalHandler'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isSignalHandler
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags15isSignalHandler',
      )

    @isOverridableSignal.GET
    def _getIsOverridableSignal(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isOverridableSignal'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isOverridableSignal
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags19isOverridableSignal',
      )

    @isRequiredORisCloned.GET
    def _getIsRequiredORisCloned(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isRequiredORisCloned'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isRequiredORisCloned
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags20isRequiredORisCloned',
      )

    @isConstructorORisBindable.GET
    def _getIsConstructorORisBindable(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isConstructorORisBindable'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isConstructorORisBindable
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags25isConstructorORisBindable',
      )

    @isVirtual.GET
    def _getIsVirtual(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isVirtual'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isVirtual
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags9isVirtual',
      )

    @doesOverride.GET
    def _getDoesOverride(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::doesOverride'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::doesOverride
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags12doesOverride',
      )

    @isOverridden.GET
    def _getIsOverridden(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isOverridden'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::isOverridden
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags12isOverridden',
      )

    @hasMetaObject.GET
    def _getHasMetaObject(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::hasMetaObject'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::hasMetaObject
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags13hasMetaObject',
      )

    @type.GET
    def _getType(self) -> int:
      """
      Reads Qt's data member 'unsigned int QQmlPropertyData::Flags::type'.
      """
      #  reads the data member unsigned int QQmlPropertyData::Flags::type
      return self.uglySide.call('ritual_get_16QQmlPropertyData5Flags4type')

    @overrideIndexIsProperty.GET
    def _getOverrideIndexIsProperty(self) -> int:
      """
      Reads Qt's data member 'unsigned int
      QQmlPropertyData::Flags::overrideIndexIsProperty'.
      """
      #  reads the data member unsigned int
      #      QQmlPropertyData::Flags::overrideIndexIsProperty
      return self.uglySide.call(
          'ritual_get_16QQmlPropertyData5Flags23overrideIndexIsProperty',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @otherBits.SET
    def _setOtherBits(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::otherBits'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('otherBits', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::otherBits
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags9otherBits', value,
      )

    @isConst.SET
    def _setIsConst(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isConst'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isConst', value, int)
      #  writes the data member unsigned int QQmlPropertyData::Flags::isConst
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags7isConst', value,
      )

    @isDeepAliasORisVMEFunction.SET
    def _setIsDeepAliasORisVMEFunction(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isDeepAliasORisVMEFunction'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isDeepAliasORisVMEFunction', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isDeepAliasORisVMEFunction
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags26isDeepAliasORisVMEFunction',
          value,
      )

    @isWritableORhasArguments.SET
    def _setIsWritableORhasArguments(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isWritableORhasArguments'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isWritableORhasArguments', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isWritableORhasArguments
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags24isWritableORhasArguments',
          value,
      )

    @isResettableORisSignal.SET
    def _setIsResettableORisSignal(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isResettableORisSignal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isResettableORisSignal', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isResettableORisSignal
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags22isResettableORisSignal',
          value,
      )

    @isAliasORisVMESignal.SET
    def _setIsAliasORisVMESignal(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isAliasORisVMESignal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isAliasORisVMESignal', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isAliasORisVMESignal
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags20isAliasORisVMESignal', value,
      )

    @isFinalORisV4Function.SET
    def _setIsFinalORisV4Function(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isFinalORisV4Function'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isFinalORisV4Function', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isFinalORisV4Function
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags21isFinalORisV4Function',
          value,
      )

    @isSignalHandler.SET
    def _setIsSignalHandler(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isSignalHandler'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isSignalHandler', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isSignalHandler
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags15isSignalHandler', value,
      )

    @isOverridableSignal.SET
    def _setIsOverridableSignal(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isOverridableSignal'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isOverridableSignal', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isOverridableSignal
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags19isOverridableSignal', value,
      )

    @isRequiredORisCloned.SET
    def _setIsRequiredORisCloned(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isRequiredORisCloned'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isRequiredORisCloned', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isRequiredORisCloned
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags20isRequiredORisCloned', value,
      )

    @isConstructorORisBindable.SET
    def _setIsConstructorORisBindable(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isConstructorORisBindable'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isConstructorORisBindable', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isConstructorORisBindable
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags25isConstructorORisBindable',
          value,
      )

    @isVirtual.SET
    def _setIsVirtual(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isVirtual'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isVirtual', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isVirtual
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags9isVirtual', value,
      )

    @doesOverride.SET
    def _setDoesOverride(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::doesOverride'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('doesOverride', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::doesOverride
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags12doesOverride', value,
      )

    @isOverridden.SET
    def _setIsOverridden(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::isOverridden'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('isOverridden', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::isOverridden
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags12isOverridden', value,
      )

    @hasMetaObject.SET
    def _setHasMetaObject(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::hasMetaObject'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hasMetaObject', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::hasMetaObject
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags13hasMetaObject', value,
      )

    @type.SET
    def _setType(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int QQmlPropertyData::Flags::type'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('type', value, int)
      #  writes the data member unsigned int QQmlPropertyData::Flags::type
      self.uglySide.call('ritual_set_16QQmlPropertyData5Flags4type', value)

    @overrideIndexIsProperty.SET
    def _setOverrideIndexIsProperty(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned int
      QQmlPropertyData::Flags::overrideIndexIsProperty'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('overrideIndexIsProperty', value, int)
      #  writes the data member unsigned int
      #      QQmlPropertyData::Flags::overrideIndexIsProperty
      self.uglySide.call(
          'ritual_set_16QQmlPropertyData5Flags23overrideIndexIsProperty',
          value,
      )

    @overload(bool)
    def setIsConstant(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsConstant(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsConstant

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsConstant(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags13setIsConstantEb', b,
      )

    @overload(bool)
    def setIsWritable(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsWritable(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsWritable

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsWritable(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags13setIsWritableEb', b,
      )

    @overload(bool)
    def setIsResettable(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsResettable(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsResettable

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsResettable(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags15setIsResettableEb', b,
      )

    @overload(bool)
    def setIsAlias(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsAlias(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsAlias

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsAlias(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags10setIsAliasEb', b,
      )

    @overload(bool)
    def setIsDeepAlias(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsDeepAlias(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsDeepAlias

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsDeepAlias(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags14setIsDeepAliasEb', b,
      )

    @overload(bool)
    def setIsFinal(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsFinal(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsFinal

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsFinal(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags10setIsFinalEb', b,
      )

    @overload(bool)
    def setIsVirtual(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsVirtual(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsVirtual

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsVirtual(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags12setIsVirtualEb', b,
      )

    @overload(bool)
    def setDoesOverride(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setDoesOverride(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setDoesOverride

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setDoesOverride(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags15setDoesOverrideEb', b,
      )

    @overload(bool)
    def setIsOverridden(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsOverridden(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsOverridden

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsOverridden(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags15setIsOverriddenEb', b,
      )

    @overload(bool)
    def setIsBindable(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsBindable(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsBindable

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsBindable(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags13setIsBindableEb', b,
      )

    @overload(bool)
    def setIsRequired(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsRequired(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsRequired

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsRequired(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags13setIsRequiredEb', b,
      )

    @overload(bool)
    def setIsVMEFunction(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsVMEFunction(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsVMEFunction

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsVMEFunction(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags16setIsVMEFunctionEb', b,
      )

    @overload(bool)
    def setHasArguments(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setHasArguments(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setHasArguments

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setHasArguments(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags15setHasArgumentsEb', b,
      )

    @overload(bool)
    def setIsSignal(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsSignal(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsSignal

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsSignal(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags11setIsSignalEb', b,
      )

    @overload(bool)
    def setIsVMESignal(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsVMESignal(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsVMESignal

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsVMESignal(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags14setIsVMESignalEb', b,
      )

    @overload(bool)
    def setIsV4Function(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsV4Function(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsV4Function

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsV4Function(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags15setIsV4FunctionEb', b,
      )

    @overload(bool)
    def setIsSignalHandler(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsSignalHandler(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsSignalHandler

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsSignalHandler(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags18setIsSignalHandlerEb', b,
      )

    @overload(bool)
    def setIsOverridableSignal(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsOverridableSignal(bool
      b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsOverridableSignal(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags22setIsOverridableSignalEb', b,
      )

    @overload(bool)
    def setIsCloned(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsCloned(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsCloned

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsCloned(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags11setIsClonedEb', b,
      )

    @overload(bool)
    def setIsConstructor(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setIsConstructor(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setIsConstructor

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setIsConstructor(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags16setIsConstructorEb', b,
      )

    @overload(bool)
    def setHasMetaObject(self, b: bool) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setHasMetaObject(bool b)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setHasMetaObject

      Parameters
      ----------

      b : bool
        Passed on as it is.
      """
      #  void QQmlPropertyData::Flags::setHasMetaObject(bool b)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags16setHasMetaObjectEb', b,
      )

    @overload(Type)
    def setType(self, newType: Type) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::setType(Type newType)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#setType

      Parameters
      ----------

      newType : Type
        Passed on as its number.
      """
      #  void QQmlPropertyData::Flags::setType(Type newType)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags7setTypeENS0_4TypeE',
          newType.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Flags:
      """
      Gives a new QQmlPropertyData::Flags made by Qt's copy constructor: a
      C++ QQmlPropertyData::Flags of its own, which Python owns, holding what
      this one holds.
      """
      return QQmlPropertyData.Flags(self)

    def __deepcopy__(self, memo: dict) -> Flags:
      """As '__copy__': C++ copies a QQmlPropertyData::Flags whole."""
      return QQmlPropertyData.Flags(self)

    @overload(THIS)
    def __eq__(self, other: QQmlPropertyData.Flags) -> bool:
      """
      Calls Qt's 'bool QQmlPropertyData::Flags::operator==(const Flags
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#operator==

      Parameters
      ----------

      other : QQmlPropertyData.Flags
        Passed on as a value: Qt reads the C++ QQmlPropertyData::Flags, which
        stays Python's own.
      """
      #  bool QQmlPropertyData::Flags::operator==(const Flags &other) const
      return self.uglySide.call(
          'ritual_ZNK16QQmlPropertyData5FlagseqERKS0_', self._valueOf(other),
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
      Notes what was given, for Qt's 'QQmlPropertyData::Flags::Flags()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#Flags
      """
      #  QQmlPropertyData::Flags::Flags()
      self._noteCreation(QQmlPropertyData.Flags, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN16QQmlPropertyData5FlagsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlPropertyData.Flags) -> None:
      """
      Notes what was given, for Qt's 'QQmlPropertyData::Flags::Flags(const
      QQmlPropertyData::Flags &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html#Flags

      Parameters
      ----------

      other : QQmlPropertyData.Flags
        Passed on as a value: Qt reads the C++ QQmlPropertyData::Flags, which
        stays Python's own.
      """
      #  QQmlPropertyData::Flags::Flags(const QQmlPropertyData::Flags &other)
      self._noteCreation(QQmlPropertyData.Flags, lambda: Rituals.callFrom(
          'QtQml', 'ritual_ZN16QQmlPropertyData5FlagsC1ERKS0_',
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

    @overload(THIS)
    def copyPropertyTypeFlags(self, from_: QQmlPropertyData.Flags) -> None:
      """
      Calls Qt's 'void QQmlPropertyData::Flags::copyPropertyTypeFlags(Flags
      from)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlpropertydata-flags.html

      Parameters
      ----------

      from_ : QQmlPropertyData.Flags
        Passed on as a value: Qt reads the C++ QQmlPropertyData::Flags, which
        stays Python's own.
      """
      #  void QQmlPropertyData::Flags::copyPropertyTypeFlags(Flags from)
      self.uglySide.call(
          'ritual_ZN16QQmlPropertyData5Flags21copyPropertyTypeFlagsES0_',
          self._valueOf(from_),
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMetaProperty)
  def flagsForProperty(p: QMetaProperty) -> Flags:
    """
    Calls Qt's 'Flags QQmlPropertyData::flagsForProperty(const QMetaProperty
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#flagsForProperty

    Parameters
    ----------

    p : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.

    Returns
    -------

    Flags
      A new cute QQmlPropertyData::Flags around the copy Qt gave back. Python
      owns it.
    """
    #  Flags QQmlPropertyData::flagsForProperty(const QMetaProperty &a0)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN16QQmlPropertyData16flagsForPropertyERK13QMetaProperty',
        CuteMixin._valueOf(p),
    )
    return QQmlPropertyData.Flags._cuteOwning(address)

  @staticmethod
  def defaultSignalFlags() -> Flags:
    """
    Calls Qt's 'Flags QQmlPropertyData::defaultSignalFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#defaultSignalFlags

    Returns
    -------

    Flags
      A new cute QQmlPropertyData::Flags around the copy Qt gave back. Python
      owns it.
    """
    #  Flags QQmlPropertyData::defaultSignalFlags()
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN16QQmlPropertyData18defaultSignalFlagsEv',
    )
    return QQmlPropertyData.Flags._cuteOwning(address)

  @staticmethod
  def defaultSlotFlags() -> Flags:
    """
    Calls Qt's 'Flags QQmlPropertyData::defaultSlotFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#defaultSlotFlags

    Returns
    -------

    Flags
      A new cute QQmlPropertyData::Flags around the copy Qt gave back. Python
      owns it.
    """
    #  Flags QQmlPropertyData::defaultSlotFlags()
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN16QQmlPropertyData16defaultSlotFlagsEv',
    )
    return QQmlPropertyData.Flags._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPropertyData'

  #  Qt's '~QQmlPropertyData()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlPropertyData behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QQmlPropertyDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPropertyData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_flags = Field()
  m_coreIndex = Field()
  m_notifyIndex = Field()
  m_overrideIndex = Field()
  m_metaObjectOffsetOrAliasTargetObjectId = Field()
  m_revision = Field()
  m_typeVersion = Field()
  m_propType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_flags.GET
  def _getM_flags(self) -> Flags:
    """
    Reads Qt's data member 'QQmlPropertyData::Flags
    QQmlPropertyData::m_flags' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlPropertyData. It
    keeps this object alive while it is held.
    """
    #  reads the data member Flags QQmlPropertyData::m_flags
    address = self.uglySide.call('ritual_get_16QQmlPropertyData7m_flags')
    return QQmlPropertyData.Flags._cuteInside(address, self)

  @m_coreIndex.GET
  def _getM_coreIndex(self) -> int:
    """
    Reads Qt's data member 'qint16 QQmlPropertyData::m_coreIndex'.
    """
    #  reads the data member qint16 QQmlPropertyData::m_coreIndex
    return self.uglySide.call('ritual_get_16QQmlPropertyData11m_coreIndex')

  @m_notifyIndex.GET
  def _getM_notifyIndex(self) -> int:
    """
    Reads Qt's data member 'qint16 QQmlPropertyData::m_notifyIndex'.
    """
    #  reads the data member qint16 QQmlPropertyData::m_notifyIndex
    return self.uglySide.call('ritual_get_16QQmlPropertyData13m_notifyIndex')

  @m_overrideIndex.GET
  def _getM_overrideIndex(self) -> int:
    """
    Reads Qt's data member 'qint16 QQmlPropertyData::m_overrideIndex'.
    """
    #  reads the data member qint16 QQmlPropertyData::m_overrideIndex
    return self.uglySide.call(
        'ritual_get_16QQmlPropertyData15m_overrideIndex',
    )

  @m_metaObjectOffsetOrAliasTargetObjectId.GET
  def _getM_metaObjectOffsetOrAliasTargetObjectId(self) -> int:
    """
    Reads Qt's data member 'qint16
    QQmlPropertyData::m_metaObjectOffsetOrAliasTargetObjectId'.
    """
    #  reads the data member qint16
    #      QQmlPropertyData::m_metaObjectOffsetOrAliasTargetObjectId
    return self.uglySide.call(
        'ritual_get_16QQmlPropertyData39m_metaObjectOffsetOrAliasTargetObje'
        'ctId',
    )

  @m_revision.GET
  def _getM_revision(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlPropertyData::m_revision' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPropertyData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTypeRevision QQmlPropertyData::m_revision
    address = self.uglySide.call('ritual_get_16QQmlPropertyData10m_revision')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @m_typeVersion.GET
  def _getM_typeVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlPropertyData::m_typeVersion' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPropertyData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTypeRevision QQmlPropertyData::m_typeVersion
    address = self.uglySide.call(
        'ritual_get_16QQmlPropertyData13m_typeVersion',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @m_propType.GET
  def _getM_propType(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlPropertyData::m_propType' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlPropertyData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMetaType QQmlPropertyData::m_propType
    address = self.uglySide.call('ritual_get_16QQmlPropertyData10m_propType')
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  def flags(self) -> Flags:
    """
    Calls Qt's 'Flags QQmlPropertyData::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#flags

    Returns
    -------

    Flags
      A new cute QQmlPropertyData::Flags around the copy Qt gave back. Python
      owns it.
    """
    #  Flags QQmlPropertyData::flags() const
    address = self.uglySide.call('ritual_ZNK16QQmlPropertyData5flagsEv')
    return QQmlPropertyData.Flags._cuteOwning(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isValid
    """
    #  bool QQmlPropertyData::isValid() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData7isValidEv')

  def isConstant(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isConstant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isConstant
    """
    #  bool QQmlPropertyData::isConstant() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData10isConstantEv')

  def isWritable(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isWritable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isWritable
    """
    #  bool QQmlPropertyData::isWritable() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData10isWritableEv')

  def isResettable(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isResettable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isResettable
    """
    #  bool QQmlPropertyData::isResettable() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData12isResettableEv')

  def isAlias(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isAlias() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isAlias
    """
    #  bool QQmlPropertyData::isAlias() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData7isAliasEv')

  def isFinal(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isFinal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isFinal
    """
    #  bool QQmlPropertyData::isFinal() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData7isFinalEv')

  def isVirtual(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isVirtual() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isVirtual
    """
    #  bool QQmlPropertyData::isVirtual() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData9isVirtualEv')

  def doesOverride(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::doesOverride() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#doesOverride
    """
    #  bool QQmlPropertyData::doesOverride() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData12doesOverrideEv')

  def isOverridden(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isOverridden() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isOverridden
    """
    #  bool QQmlPropertyData::isOverridden() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData12isOverriddenEv')

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isRequired() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isRequired
    """
    #  bool QQmlPropertyData::isRequired() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData10isRequiredEv')

  def isFunction(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isFunction() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isFunction
    """
    #  bool QQmlPropertyData::isFunction() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData10isFunctionEv')

  def isQObject(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isQObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isQObject
    """
    #  bool QQmlPropertyData::isQObject() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData9isQObjectEv')

  def isEnum(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isEnum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isEnum
    """
    #  bool QQmlPropertyData::isEnum() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData6isEnumEv')

  def isQList(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isQList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isQList
    """
    #  bool QQmlPropertyData::isQList() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData7isQListEv')

  def isVarProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isVarProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#isVarProperty
    """
    #  bool QQmlPropertyData::isVarProperty() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData13isVarPropertyEv',
    )

  def isQVariant(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isQVariant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isQVariant
    """
    #  bool QQmlPropertyData::isQVariant() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData10isQVariantEv')

  def isComponentWrapper(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isComponentWrapper() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#isComponentWrapper
    """
    #  bool QQmlPropertyData::isComponentWrapper() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData18isComponentWrapperEv',
    )

  def isVMEFunction(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isVMEFunction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#isVMEFunction
    """
    #  bool QQmlPropertyData::isVMEFunction() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData13isVMEFunctionEv',
    )

  def hasArguments(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::hasArguments() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#hasArguments
    """
    #  bool QQmlPropertyData::hasArguments() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData12hasArgumentsEv')

  def isSignal(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isSignal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isSignal
    """
    #  bool QQmlPropertyData::isSignal() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData8isSignalEv')

  def isVMESignal(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isVMESignal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isVMESignal
    """
    #  bool QQmlPropertyData::isVMESignal() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData11isVMESignalEv')

  def isV4Function(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isV4Function() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isV4Function
    """
    #  bool QQmlPropertyData::isV4Function() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData12isV4FunctionEv')

  def isSignalHandler(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isSignalHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#isSignalHandler
    """
    #  bool QQmlPropertyData::isSignalHandler() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData15isSignalHandlerEv',
    )

  def hasMetaObject(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::hasMetaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#hasMetaObject
    """
    #  bool QQmlPropertyData::hasMetaObject() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData13hasMetaObjectEv',
    )

  def hasStaticMetaCallFunction(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::hasStaticMetaCallFunction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#hasStaticMetaCallFunction
    """
    #  bool QQmlPropertyData::hasStaticMetaCallFunction() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData25hasStaticMetaCallFunctionEv',
    )

  def isOverridableSignal(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isOverridableSignal() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#isOverridableSignal
    """
    #  bool QQmlPropertyData::isOverridableSignal() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData19isOverridableSignalEv',
    )

  def isCloned(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isCloned() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#isCloned
    """
    #  bool QQmlPropertyData::isCloned() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData8isClonedEv')

  def isConstructor(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::isConstructor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#isConstructor
    """
    #  bool QQmlPropertyData::isConstructor() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData13isConstructorEv',
    )

  def notifiesViaBindable(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::notifiesViaBindable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#notifiesViaBindable
    """
    #  bool QQmlPropertyData::notifiesViaBindable() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData19notifiesViaBindableEv',
    )

  def acceptsQBinding(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::acceptsQBinding() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#acceptsQBinding
    """
    #  bool QQmlPropertyData::acceptsQBinding() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData15acceptsQBindingEv',
    )

  def hasOverride(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::hasOverride() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#hasOverride
    """
    #  bool QQmlPropertyData::hasOverride() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData11hasOverrideEv')

  def hasRevision(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::hasRevision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#hasRevision
    """
    #  bool QQmlPropertyData::hasRevision() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData11hasRevisionEv')

  def propType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QQmlPropertyData::propType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#propType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QQmlPropertyData::propType() const
    address = self.uglySide.call('ritual_ZNK16QQmlPropertyData8propTypeEv')
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  def notifyIndex(self) -> int:
    """
    Calls Qt's 'int QQmlPropertyData::notifyIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#notifyIndex
    """
    #  int QQmlPropertyData::notifyIndex() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData11notifyIndexEv')

  def overrideIndexIsProperty(self) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::overrideIndexIsProperty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#overrideIndexIsProperty
    """
    #  bool QQmlPropertyData::overrideIndexIsProperty() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData23overrideIndexIsPropertyEv',
    )

  def overrideIndex(self) -> int:
    """
    Calls Qt's 'int QQmlPropertyData::overrideIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#overrideIndex
    """
    #  int QQmlPropertyData::overrideIndex() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData13overrideIndexEv',
    )

  def coreIndex(self) -> int:
    """
    Calls Qt's 'int QQmlPropertyData::coreIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#coreIndex
    """
    #  int QQmlPropertyData::coreIndex() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData9coreIndexEv')

  def aliasTarget(self) -> int:
    """
    Calls Qt's 'int QQmlPropertyData::aliasTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#aliasTarget
    """
    #  int QQmlPropertyData::aliasTarget() const
    return self.uglySide.call('ritual_ZNK16QQmlPropertyData11aliasTargetEv')

  def aliasTargetObjectId(self) -> int:
    """
    Calls Qt's 'int QQmlPropertyData::aliasTargetObjectId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#aliasTargetObjectId
    """
    #  int QQmlPropertyData::aliasTargetObjectId() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData19aliasTargetObjectIdEv',
    )

  def wrappedObjectIndex(self) -> int:
    """
    Calls Qt's 'int QQmlPropertyData::wrappedObjectIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#wrappedObjectIndex
    """
    #  int QQmlPropertyData::wrappedObjectIndex() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData18wrappedObjectIndexEv',
    )

  def revision(self) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlPropertyData::revision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#revision

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlPropertyData::revision() const
    address = self.uglySide.call('ritual_ZNK16QQmlPropertyData8revisionEv')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  def typeVersion(self) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlPropertyData::typeVersion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#typeVersion

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlPropertyData::typeVersion() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData11typeVersionEv',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  def arguments(self) -> Optional[QQmlPropertyCacheMethodArguments]:
    """
    Calls Qt's 'QQmlPropertyCacheMethodArguments
    *QQmlPropertyData::arguments() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#arguments

    Returns
    -------

    Optional[QQmlPropertyCacheMethodArguments]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlPropertyCacheMethodArguments *QQmlPropertyData::arguments() const
    address = self.uglySide.call('ritual_ZNK16QQmlPropertyData9argumentsEv')
    from . import QQmlPropertyCacheMethodArguments
    return QQmlPropertyCacheMethodArguments._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlPropertyData::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlPropertyData::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def metaMethod(self) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QQmlPropertyData::metaMethod() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#metaMethod

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QQmlPropertyData::metaMethod() const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData10metaMethodEv',
    )
    from ..QtCore import QMetaMethod
    return QMetaMethod._cuteOwning(address)

  def metaObjectOffset(self) -> int:
    """
    Calls Qt's 'int QQmlPropertyData::metaObjectOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#metaObjectOffset
    """
    #  int QQmlPropertyData::metaObjectOffset() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData16metaObjectOffsetEv',
    )

  def staticMetaCallFunction(self) -> Optional[int]:
    """
    Calls Qt's 'StaticMetaCallFunction
    QQmlPropertyData::staticMetaCallFunction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#staticMetaCallFunction

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)(QObject *, QMetaObject::Call,
      int, void **)', as a number; None when Qt gave back no address.
    """
    #  StaticMetaCallFunction QQmlPropertyData::staticMetaCallFunction()
    #      const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData22staticMetaCallFunctionEv',
    )

  def relativePropertyIndex(self) -> int:
    """
    Calls Qt's 'quint16 QQmlPropertyData::relativePropertyIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#relativePropertyIndex
    """
    #  quint16 QQmlPropertyData::relativePropertyIndex() const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData21relativePropertyIndexEv',
    )

  @overload(QObject)
  @overload(NoneType)
  def name(self, object: Optional[QObject]) -> str:
    """
    Calls Qt's 'QString QQmlPropertyData::name(QObject *object) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#name

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlPropertyData::name(QObject *object) const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData4nameEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(QMetaObject)
  def name(self, metaObject: Optional[QMetaObject]) -> str:
    """
    Calls Qt's 'QString QQmlPropertyData::name(const QMetaObject *metaObject)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#name

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlPropertyData::name(const QMetaObject *metaObject) const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData4nameEPK11QMetaObject',
        self._addressOf(metaObject, 'QMetaObject'),
    )

  @overload(QObject, object, WriteFlags)
  @overload(NoneType, object, WriteFlags)
  def writeProperty(
      self,
      target: Optional[QObject],
      value: object,
      flags: WriteFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::writeProperty(QObject *target, void
    *value, WriteFlags flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#writeProperty

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    flags : WriteFlags
      Passed on as its number.
    """
    #  bool QQmlPropertyData::writeProperty(QObject *target, void *value,
    #      WriteFlags flags) const
    value = self._memoryOf(value, None, True)
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData13writePropertyEP7QObjectPv6QFlagsINS_'
        '9WriteFlagEE',
        self._addressOf(target, 'QObject'), value[0], flags.value,
    )

  @overload(QObject, WriteFlags)
  @overload(NoneType, WriteFlags)
  def resetProperty(
      self,
      target: Optional[QObject],
      flags: WriteFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::resetProperty(QObject *target,
    WriteFlags flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#resetProperty

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : WriteFlags
      Passed on as its number.
    """
    #  bool QQmlPropertyData::resetProperty(QObject *target, WriteFlags
    #      flags) const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData13resetPropertyEP7QObject6QFlagsINS_9W'
        'riteFlagEE',
        self._addressOf(target, 'QObject'), flags.value,
    )

  @overload(QObject)
  @overload(NoneType)
  def propertyBindable(self, target: Optional[QObject]) -> QUntypedBindable:
    """
    Calls Qt's 'QUntypedBindable QQmlPropertyData::propertyBindable(QObject
    *target) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#propertyBindable

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QUntypedBindable
      A new cute QUntypedBindable around the copy Qt gave back. Python owns
      it.
    """
    #  QUntypedBindable QQmlPropertyData::propertyBindable(QObject *target)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData16propertyBindableEP7QObject',
        self._addressOf(target, 'QObject'),
    )
    from ..QtCore import QUntypedBindable
    return QUntypedBindable._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_flags.SET
  def _setM_flags(self, value: Flags) -> None:
    """
    Writes Qt's data member 'QQmlPropertyData::Flags
    QQmlPropertyData::m_flags'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QQmlPropertyData.Flags):
      raise TypeException('m_flags', value, QQmlPropertyData.Flags)
    #  writes the data member Flags QQmlPropertyData::m_flags
    self.uglySide.call(
        'ritual_set_16QQmlPropertyData7m_flags', self._valueOf(value),
    )

  @m_coreIndex.SET
  def _setM_coreIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 QQmlPropertyData::m_coreIndex'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_coreIndex', value, int)
    #  writes the data member qint16 QQmlPropertyData::m_coreIndex
    self.uglySide.call('ritual_set_16QQmlPropertyData11m_coreIndex', value)

  @m_notifyIndex.SET
  def _setM_notifyIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 QQmlPropertyData::m_notifyIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_notifyIndex', value, int)
    #  writes the data member qint16 QQmlPropertyData::m_notifyIndex
    self.uglySide.call('ritual_set_16QQmlPropertyData13m_notifyIndex', value)

  @m_overrideIndex.SET
  def _setM_overrideIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16 QQmlPropertyData::m_overrideIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_overrideIndex', value, int)
    #  writes the data member qint16 QQmlPropertyData::m_overrideIndex
    self.uglySide.call(
        'ritual_set_16QQmlPropertyData15m_overrideIndex', value,
    )

  @m_metaObjectOffsetOrAliasTargetObjectId.SET
  def _setM_metaObjectOffsetOrAliasTargetObjectId(self, value: int) -> None:
    """
    Writes Qt's data member 'qint16
    QQmlPropertyData::m_metaObjectOffsetOrAliasTargetObjectId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException(
          'm_metaObjectOffsetOrAliasTargetObjectId', value, int)
    #  writes the data member qint16
    #      QQmlPropertyData::m_metaObjectOffsetOrAliasTargetObjectId
    self.uglySide.call(
        'ritual_set_16QQmlPropertyData39m_metaObjectOffsetOrAliasTargetObje'
        'ctId',
        value,
    )

  @m_revision.SET
  def _setM_revision(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision QQmlPropertyData::m_revision'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('m_revision', value, QTypeRevision)
    #  writes the data member QTypeRevision QQmlPropertyData::m_revision
    self.uglySide.call(
        'ritual_set_16QQmlPropertyData10m_revision', self._valueOf(value),
    )

  @m_typeVersion.SET
  def _setM_typeVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision QQmlPropertyData::m_typeVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('m_typeVersion', value, QTypeRevision)
    #  writes the data member QTypeRevision QQmlPropertyData::m_typeVersion
    self.uglySide.call(
        'ritual_set_16QQmlPropertyData13m_typeVersion', self._valueOf(value),
    )

  @m_propType.SET
  def _setM_propType(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QQmlPropertyData::m_propType'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('m_propType', value, QMetaType)
    #  writes the data member QMetaType QQmlPropertyData::m_propType
    self.uglySide.call(
        'ritual_set_16QQmlPropertyData10m_propType', self._valueOf(value),
    )

  @overload(Flags)
  def setFlags(self, f: Flags) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setFlags(Flags f)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#setFlags

    Parameters
    ----------

    f : Flags
      Passed on as a value: Qt reads the C++ QQmlPropertyData::Flags, which
      stays Python's own.
    """
    #  void QQmlPropertyData::setFlags(Flags f)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData8setFlagsENS_5FlagsE', self._valueOf(f),
    )

  @overload(bool)
  def setWritable(self, onoff: bool) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setWritable(bool onoff)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#setWritable

    Parameters
    ----------

    onoff : bool
      Passed on as it is.
    """
    #  void QQmlPropertyData::setWritable(bool onoff)
    self.uglySide.call('ritual_ZN16QQmlPropertyData11setWritableEb', onoff)

  @overload(QMetaType)
  def setPropType(self, pt: QMetaType) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setPropType(QMetaType pt)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#setPropType

    Parameters
    ----------

    pt : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.
    """
    #  void QQmlPropertyData::setPropType(QMetaType pt)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData11setPropTypeE9QMetaType',
        self._valueOf(pt),
    )

  @overload(int)
  def setNotifyIndex(self, idx: int) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setNotifyIndex(int idx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setNotifyIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::setNotifyIndex(int idx)
    self.uglySide.call('ritual_ZN16QQmlPropertyData14setNotifyIndexEi', idx)

  @overload(bool)
  def setOverrideIndexIsProperty(self, onoff: bool) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setOverrideIndexIsProperty(bool
    onoff)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setOverrideIndexIsProperty

    Parameters
    ----------

    onoff : bool
      Passed on as it is.
    """
    #  void QQmlPropertyData::setOverrideIndexIsProperty(bool onoff)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData26setOverrideIndexIsPropertyEb', onoff,
    )

  @overload(int)
  def setOverrideIndex(self, idx: int) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setOverrideIndex(int idx)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setOverrideIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::setOverrideIndex(int idx)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData16setOverrideIndexEi', idx,
    )

  @overload(int)
  def setCoreIndex(self, idx: int) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setCoreIndex(int idx)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#setCoreIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::setCoreIndex(int idx)
    self.uglySide.call('ritual_ZN16QQmlPropertyData12setCoreIndexEi', idx)

  @overload(int)
  def setAliasTarget(self, target: int) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setAliasTarget(int target)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setAliasTarget

    Parameters
    ----------

    target : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::setAliasTarget(int target)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData14setAliasTargetEi', target,
    )

  @overload(int)
  def setAliasTargetObjectId(self, id: int) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setAliasTargetObjectId(int id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setAliasTargetObjectId

    Parameters
    ----------

    id : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::setAliasTargetObjectId(int id)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData22setAliasTargetObjectIdEi', id,
    )

  @overload(int)
  def setWrappedObjectIndex(self, wrappedObjectIndex: int) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setWrappedObjectIndex(int
    wrappedObjectIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setWrappedObjectIndex

    Parameters
    ----------

    wrappedObjectIndex : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::setWrappedObjectIndex(int wrappedObjectIndex)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData21setWrappedObjectIndexEi',
        wrappedObjectIndex,
    )

  @overload(QTypeRevision)
  def setRevision(self, revision: QTypeRevision) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setRevision(QTypeRevision revision)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#setRevision

    Parameters
    ----------

    revision : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  void QQmlPropertyData::setRevision(QTypeRevision revision)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData11setRevisionE13QTypeRevision',
        self._valueOf(revision),
    )

  @overload(QTypeRevision)
  def setTypeVersion(self, typeVersion: QTypeRevision) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setTypeVersion(QTypeRevision
    typeVersion)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setTypeVersion

    Parameters
    ----------

    typeVersion : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  void QQmlPropertyData::setTypeVersion(QTypeRevision typeVersion)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData14setTypeVersionE13QTypeRevision',
        self._valueOf(typeVersion),
    )

  @overload(QQmlPropertyCacheMethodArguments)
  @overload(NoneType)
  def setArguments(
      self,
      args: Optional[QQmlPropertyCacheMethodArguments],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPropertyData::setArguments(QQmlPropertyCacheMethodArguments *args)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#setArguments

    Parameters
    ----------

    args : Optional[QQmlPropertyCacheMethodArguments]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPropertyData::setArguments(QQmlPropertyCacheMethodArguments
    #      *args)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData12setArgumentsEP32QQmlPropertyCacheMeth'
        'odArguments',
        self._addressOf(args),
    )

  @overload(QMetaObject)
  @overload(NoneType)
  def setMetaObject(self, metaObject: Optional[QMetaObject]) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setMetaObject(const QMetaObject
    *metaObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setMetaObject

    Parameters
    ----------

    metaObject : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPropertyData::setMetaObject(const QMetaObject *metaObject)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData13setMetaObjectEPK11QMetaObject',
        self._addressOf(metaObject, 'QMetaObject'),
    )

  @overload(int)
  def setMetaObjectOffset(self, off: int) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::setMetaObjectOffset(int off)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#setMetaObjectOffset

    Parameters
    ----------

    off : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::setMetaObjectOffset(int off)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData19setMetaObjectOffsetEi', off,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlPropertyData:
    """
    Gives a new QQmlPropertyData made by Qt's copy constructor: a C++
    QQmlPropertyData of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlPropertyData(self)

  def __deepcopy__(self, memo: dict) -> QQmlPropertyData:
    """As '__copy__': C++ copies a QQmlPropertyData whole."""
    return QQmlPropertyData(self)

  @overload(THIS)
  def __eq__(self, other: QQmlPropertyData) -> bool:
    """
    Calls Qt's 'bool QQmlPropertyData::operator==(const QQmlPropertyData &a0)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#operator==

    Parameters
    ----------

    other : QQmlPropertyData
      Passed on as a value: Qt reads the C++ QQmlPropertyData, which stays
      Python's own.
    """
    #  bool QQmlPropertyData::operator==(const QQmlPropertyData &a0) const
    return self.uglySide.call(
        'ritual_ZNK16QQmlPropertyDataeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QQmlPropertyData::QQmlPropertyData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#QQmlPropertyData
    """
    #  QQmlPropertyData::QQmlPropertyData()
    self._noteCreation(QQmlPropertyData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QQmlPropertyDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlPropertyData) -> None:
    """
    Notes what was given, for Qt's 'QQmlPropertyData::QQmlPropertyData(const
    QQmlPropertyData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#QQmlPropertyData

    Parameters
    ----------

    other : QQmlPropertyData
      Passed on as a value: Qt reads the C++ QQmlPropertyData, which stays
      Python's own.
    """
    #  QQmlPropertyData::QQmlPropertyData(const QQmlPropertyData &other)
    self._noteCreation(QQmlPropertyData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN16QQmlPropertyDataC1ERKS_', self._valueOf(other),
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

  @overload(int, int)
  @overload(NoneType, int)
  def trySetStaticMetaCallFunction(
      self,
      f: Optional[int],
      relativePropertyIndex: int,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlPropertyData::trySetStaticMetaCallFunction(StaticMetaCallFunction f,
    unsigned int relativePropertyIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#trySetStaticMetaCallFunction

    Parameters
    ----------

    f : Optional[int]
      The address of a 'void (*)(QObject *, QMetaObject::Call, int, void
      **)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.

    relativePropertyIndex : int
      Passed on as it is.
    """
    #  void QQmlPropertyData::trySetStaticMetaCallFunction(
    #      StaticMetaCallFunction f, unsigned int relativePropertyIndex)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData28trySetStaticMetaCallFunctionEPFvP7QOb'
        'jectN11QMetaObject4CallEiPPvEj',
        f, relativePropertyIndex,
    )

  @overload(QMetaProperty)
  def load(self, a0: QMetaProperty) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::load(const QMetaProperty &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#load

    Parameters
    ----------

    a0 : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.
    """
    #  void QQmlPropertyData::load(const QMetaProperty &a0)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData4loadERK13QMetaProperty',
        self._valueOf(a0),
    )

  @overload(QMetaMethod)
  def load(self, a0: QMetaMethod) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::load(const QMetaMethod &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#load

    Parameters
    ----------

    a0 : QMetaMethod
      Passed on as a value: Qt reads the C++ QMetaMethod, which stays
      Python's own.
    """
    #  void QQmlPropertyData::load(const QMetaMethod &a0)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData4loadERK11QMetaMethod',
        self._valueOf(a0),
    )

  @overload(THIS)
  @overload(NoneType)
  def markAsOverrideOf(
      self,
      predecessor: Optional[QQmlPropertyData],
  ) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::markAsOverrideOf(QQmlPropertyData
    *predecessor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#markAsOverrideOf

    Parameters
    ----------

    predecessor : Optional[QQmlPropertyData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlPropertyData::markAsOverrideOf(QQmlPropertyData *predecessor)
    self.uglySide.call(
        'ritual_ZN16QQmlPropertyData16markAsOverrideOfEPS_',
        self._addressOf(predecessor),
    )

  @overload(QObject, object)
  @overload(NoneType, object)
  def readProperty(
      self,
      target: Optional[QObject],
      property: object,
  ) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::readProperty(QObject *target, void
    *property) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlpropertydata.html#readProperty

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    property : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlPropertyData::readProperty(QObject *target, void *property)
    #      const
    property = self._memoryOf(property, None, True)
    self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData12readPropertyEP7QObjectPv',
        self._addressOf(target, 'QObject'), property[0],
    )

  @overload(QObject, object)
  @overload(NoneType, object)
  def readPropertyWithArgs(
      self,
      target: Optional[QObject],
      args: object,
  ) -> None:
    """
    Calls Qt's 'void QQmlPropertyData::readPropertyWithArgs(QObject *target,
    void **args) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpropertydata.html#readPropertyWithArgs

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    args : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQmlPropertyData::readPropertyWithArgs(QObject *target, void
    #      **args) const
    args = self._memoryOf(args, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZNK16QQmlPropertyData20readPropertyWithArgsEP7QObjectPPv',
        self._addressOf(target, 'QObject'), args[0],
    )

  @staticmethod
  def doMetacall(*__, **_) -> Never:
    """
    Qt's 'QQmlPropertyData::doMetacall': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlPropertyData.doMetacall' has no cute function yet. Qt's "
        "'QQmlPropertyData::doMetacall': a template: a pattern and no "
        "single function.")


#  Qt's 'QList<QQmlPropertyData>': the list of QQmlPropertyData, which
#  'QList[QQmlPropertyData]' gives. It is made here, so that there is one as
#  soon as there can be a QQmlPropertyData.
QList.createSpecialization(
    QQmlPropertyData, 'value',
    make='ritual_list_make_QQmlPropertyData',
    add='ritual_list_add_QQmlPropertyData',
    size='ritual_list_size_QQmlPropertyData',
    at='ritual_list_at_QQmlPropertyData',
    drop='ritual_list_drop_QQmlPropertyData',
)
