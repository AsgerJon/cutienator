"""
QV4::VTable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4vtable_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::VTable to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class VTable(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::VTable: a plain Python object standing in front
  of one C++ QV4::VTable.

  C++ hands a QV4::VTable around as a copy, so every C++ QV4::VTable behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::VTable yet. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QV4::VTable that Python can read
  are attributes, 34 in all: 'parent', 'inlinePropertyOffset',
  'nInlineProperties', 'isExecutionContext', 'isString', 'isObject',
  'isTailCallable', 'isErrorObject', 'isArrayData', 'isStringOrSymbol',
  'type', 'className', 'destroy', 'markObjects', 'isEqualTo', 'get', 'put',
  'deleteProperty', 'hasProperty', 'getOwnProperty', 'defineOwnProperty',
  'isExtensible', 'preventExtensions', 'getPrototypeOf', 'setPrototypeOf',
  'getLength', 'ownPropertyKeys', 'instanceOf', 'call', 'callAsConstructor',
  'callWithMetaTypes', 'resolveLookupGetter', 'resolveLookupSetter',
  'metacall'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::VTable::~VTable()': the destructor: Python removes its C++
    QV4::VTable by it, and has no other use for it.
  - Qt's 'writes the data member Destroy QV4::VTable::destroy': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member MarkObjects QV4::VTable::markObjects': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member IsEqualTo QV4::VTable::isEqualTo': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Get QV4::VTable::get': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member Put QV4::VTable::put': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member DeleteProperty QV4::VTable::deleteProperty':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member HasProperty QV4::VTable::hasProperty': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member GetOwnProperty QV4::VTable::getOwnProperty':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member DefineOwnProperty
    QV4::VTable::defineOwnProperty': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member IsExtensible QV4::VTable::isExtensible': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member PreventExtensions
    QV4::VTable::preventExtensions': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member GetPrototypeOf QV4::VTable::getPrototypeOf':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member SetPrototypeOf QV4::VTable::setPrototypeOf':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member GetLength QV4::VTable::getLength': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member OwnPropertyKeys
    QV4::VTable::ownPropertyKeys': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member InstanceOf QV4::VTable::instanceOf': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member Call QV4::VTable::call': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member CallAsConstructor
    QV4::VTable::callAsConstructor': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member CallWithMetaTypes
    QV4::VTable::callWithMetaTypes': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member ResolveLookupGetter
    QV4::VTable::resolveLookupGetter': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member ResolveLookupSetter
    QV4::VTable::resolveLookupSetter': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member Metacall QV4::VTable::metacall': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  1 of the 3 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QV4::VTable is created at the first use, not by
    'QV4::VTable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::VTable back gives a copy the ritual made for
    Python, in a new cute QV4::VTable.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::VTable'

  #  Qt's '~QV4::VTable()'. Naming it makes this a value class: Python owns
  #  every C++ QV4::VTable behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV46VTableD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::VTable, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  parent = Field()
  inlinePropertyOffset = Field()
  nInlineProperties = Field()
  isExecutionContext = Field()
  isString = Field()
  isObject = Field()
  isTailCallable = Field()
  isErrorObject = Field()
  isArrayData = Field()
  isStringOrSymbol = Field()
  type = Field()
  className = Field()
  destroy = Field()
  markObjects = Field()
  isEqualTo = Field()
  get = Field()
  put = Field()
  deleteProperty = Field()
  hasProperty = Field()
  getOwnProperty = Field()
  defineOwnProperty = Field()
  isExtensible = Field()
  preventExtensions = Field()
  getPrototypeOf = Field()
  setPrototypeOf = Field()
  getLength = Field()
  ownPropertyKeys = Field()
  instanceOf = Field()
  call = Field()
  callAsConstructor = Field()
  callWithMetaTypes = Field()
  resolveLookupGetter = Field()
  resolveLookupSetter = Field()
  metacall = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parent.GET
  def _getParent(self) -> Optional[VTable]:
    """
    Reads Qt's data member 'const QV4::VTable * QV4::VTable::parent'.
    """
    #  reads the data member const VTable *const QV4::VTable::parent
    address = self.uglySide.call('ritual_get_3QV46VTable6parent')
    return VTable._cuteAt(address)

  @inlinePropertyOffset.GET
  def _getInlinePropertyOffset(self) -> int:
    """
    Reads Qt's data member 'quint16 QV4::VTable::inlinePropertyOffset'.
    """
    #  reads the data member quint16 QV4::VTable::inlinePropertyOffset
    return self.uglySide.call('ritual_get_3QV46VTable20inlinePropertyOffset')

  @nInlineProperties.GET
  def _getNInlineProperties(self) -> int:
    """
    Reads Qt's data member 'quint16 QV4::VTable::nInlineProperties'.
    """
    #  reads the data member quint16 QV4::VTable::nInlineProperties
    return self.uglySide.call('ritual_get_3QV46VTable17nInlineProperties')

  @isExecutionContext.GET
  def _getIsExecutionContext(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::isExecutionContext'.
    """
    #  reads the data member quint8 QV4::VTable::isExecutionContext
    return self.uglySide.call('ritual_get_3QV46VTable18isExecutionContext')

  @isString.GET
  def _getIsString(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::isString'.
    """
    #  reads the data member quint8 QV4::VTable::isString
    return self.uglySide.call('ritual_get_3QV46VTable8isString')

  @isObject.GET
  def _getIsObject(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::isObject'.
    """
    #  reads the data member quint8 QV4::VTable::isObject
    return self.uglySide.call('ritual_get_3QV46VTable8isObject')

  @isTailCallable.GET
  def _getIsTailCallable(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::isTailCallable'.
    """
    #  reads the data member quint8 QV4::VTable::isTailCallable
    return self.uglySide.call('ritual_get_3QV46VTable14isTailCallable')

  @isErrorObject.GET
  def _getIsErrorObject(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::isErrorObject'.
    """
    #  reads the data member quint8 QV4::VTable::isErrorObject
    return self.uglySide.call('ritual_get_3QV46VTable13isErrorObject')

  @isArrayData.GET
  def _getIsArrayData(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::isArrayData'.
    """
    #  reads the data member quint8 QV4::VTable::isArrayData
    return self.uglySide.call('ritual_get_3QV46VTable11isArrayData')

  @isStringOrSymbol.GET
  def _getIsStringOrSymbol(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::isStringOrSymbol'.
    """
    #  reads the data member quint8 QV4::VTable::isStringOrSymbol
    return self.uglySide.call('ritual_get_3QV46VTable16isStringOrSymbol')

  @type.GET
  def _getType(self) -> int:
    """
    Reads Qt's data member 'quint8 QV4::VTable::type'.
    """
    #  reads the data member quint8 QV4::VTable::type
    return self.uglySide.call('ritual_get_3QV46VTable4type')

  @className.GET
  def _getClassName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QV4::VTable::className'.
    """
    #  reads the data member const char * QV4::VTable::className
    chars = self.uglySide.call('ritual_get_3QV46VTable9className')
    return None if not chars else ctypes.string_at(chars).decode()

  @destroy.GET
  def _getDestroy(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::Destroy QV4::VTable::destroy'.
    """
    #  reads the data member Destroy QV4::VTable::destroy
    return self.uglySide.call('ritual_get_3QV46VTable7destroy')

  @markObjects.GET
  def _getMarkObjects(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::MarkObjects
    QV4::VTable::markObjects'.
    """
    #  reads the data member MarkObjects QV4::VTable::markObjects
    return self.uglySide.call('ritual_get_3QV46VTable11markObjects')

  @isEqualTo.GET
  def _getIsEqualTo(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::IsEqualTo QV4::VTable::isEqualTo'.
    """
    #  reads the data member IsEqualTo QV4::VTable::isEqualTo
    return self.uglySide.call('ritual_get_3QV46VTable9isEqualTo')

  @get.GET
  def _getGet(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::Get QV4::VTable::get'.
    """
    #  reads the data member Get QV4::VTable::get
    return self.uglySide.call('ritual_get_3QV46VTable3get')

  @put.GET
  def _getPut(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::Put QV4::VTable::put'.
    """
    #  reads the data member Put QV4::VTable::put
    return self.uglySide.call('ritual_get_3QV46VTable3put')

  @deleteProperty.GET
  def _getDeleteProperty(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::DeleteProperty
    QV4::VTable::deleteProperty'.
    """
    #  reads the data member DeleteProperty QV4::VTable::deleteProperty
    return self.uglySide.call('ritual_get_3QV46VTable14deleteProperty')

  @hasProperty.GET
  def _getHasProperty(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::HasProperty
    QV4::VTable::hasProperty'.
    """
    #  reads the data member HasProperty QV4::VTable::hasProperty
    return self.uglySide.call('ritual_get_3QV46VTable11hasProperty')

  @getOwnProperty.GET
  def _getGetOwnProperty(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::GetOwnProperty
    QV4::VTable::getOwnProperty'.
    """
    #  reads the data member GetOwnProperty QV4::VTable::getOwnProperty
    return self.uglySide.call('ritual_get_3QV46VTable14getOwnProperty')

  @defineOwnProperty.GET
  def _getDefineOwnProperty(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::DefineOwnProperty
    QV4::VTable::defineOwnProperty'.
    """
    #  reads the data member DefineOwnProperty QV4::VTable::defineOwnProperty
    return self.uglySide.call('ritual_get_3QV46VTable17defineOwnProperty')

  @isExtensible.GET
  def _getIsExtensible(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::IsExtensible
    QV4::VTable::isExtensible'.
    """
    #  reads the data member IsExtensible QV4::VTable::isExtensible
    return self.uglySide.call('ritual_get_3QV46VTable12isExtensible')

  @preventExtensions.GET
  def _getPreventExtensions(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::PreventExtensions
    QV4::VTable::preventExtensions'.
    """
    #  reads the data member PreventExtensions QV4::VTable::preventExtensions
    return self.uglySide.call('ritual_get_3QV46VTable17preventExtensions')

  @getPrototypeOf.GET
  def _getGetPrototypeOf(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::GetPrototypeOf
    QV4::VTable::getPrototypeOf'.
    """
    #  reads the data member GetPrototypeOf QV4::VTable::getPrototypeOf
    return self.uglySide.call('ritual_get_3QV46VTable14getPrototypeOf')

  @setPrototypeOf.GET
  def _getSetPrototypeOf(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::SetPrototypeOf
    QV4::VTable::setPrototypeOf'.
    """
    #  reads the data member SetPrototypeOf QV4::VTable::setPrototypeOf
    return self.uglySide.call('ritual_get_3QV46VTable14setPrototypeOf')

  @getLength.GET
  def _getGetLength(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::GetLength QV4::VTable::getLength'.
    """
    #  reads the data member GetLength QV4::VTable::getLength
    return self.uglySide.call('ritual_get_3QV46VTable9getLength')

  @ownPropertyKeys.GET
  def _getOwnPropertyKeys(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::OwnPropertyKeys
    QV4::VTable::ownPropertyKeys'.
    """
    #  reads the data member OwnPropertyKeys QV4::VTable::ownPropertyKeys
    return self.uglySide.call('ritual_get_3QV46VTable15ownPropertyKeys')

  @instanceOf.GET
  def _getInstanceOf(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::InstanceOf QV4::VTable::instanceOf'.
    """
    #  reads the data member InstanceOf QV4::VTable::instanceOf
    return self.uglySide.call('ritual_get_3QV46VTable10instanceOf')

  @call.GET
  def _getCall(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::Call QV4::VTable::call'.
    """
    #  reads the data member Call QV4::VTable::call
    return self.uglySide.call('ritual_get_3QV46VTable4call')

  @callAsConstructor.GET
  def _getCallAsConstructor(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::CallAsConstructor
    QV4::VTable::callAsConstructor'.
    """
    #  reads the data member CallAsConstructor QV4::VTable::callAsConstructor
    return self.uglySide.call('ritual_get_3QV46VTable17callAsConstructor')

  @callWithMetaTypes.GET
  def _getCallWithMetaTypes(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::CallWithMetaTypes
    QV4::VTable::callWithMetaTypes'.
    """
    #  reads the data member CallWithMetaTypes QV4::VTable::callWithMetaTypes
    return self.uglySide.call('ritual_get_3QV46VTable17callWithMetaTypes')

  @resolveLookupGetter.GET
  def _getResolveLookupGetter(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::ResolveLookupGetter
    QV4::VTable::resolveLookupGetter'.
    """
    #  reads the data member ResolveLookupGetter
    #      QV4::VTable::resolveLookupGetter
    return self.uglySide.call('ritual_get_3QV46VTable19resolveLookupGetter')

  @resolveLookupSetter.GET
  def _getResolveLookupSetter(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::ResolveLookupSetter
    QV4::VTable::resolveLookupSetter'.
    """
    #  reads the data member ResolveLookupSetter
    #      QV4::VTable::resolveLookupSetter
    return self.uglySide.call('ritual_get_3QV46VTable19resolveLookupSetter')

  @metacall.GET
  def _getMetacall(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::VTable::Metacall QV4::VTable::metacall'.
    """
    #  reads the data member Metacall QV4::VTable::metacall
    return self.uglySide.call('ritual_get_3QV46VTable8metacall')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inlinePropertyOffset.SET
  def _setInlinePropertyOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QV4::VTable::inlinePropertyOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inlinePropertyOffset', value, int)
    #  writes the data member quint16 QV4::VTable::inlinePropertyOffset
    self.uglySide.call('ritual_set_3QV46VTable20inlinePropertyOffset', value)

  @nInlineProperties.SET
  def _setNInlineProperties(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QV4::VTable::nInlineProperties'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nInlineProperties', value, int)
    #  writes the data member quint16 QV4::VTable::nInlineProperties
    self.uglySide.call('ritual_set_3QV46VTable17nInlineProperties', value)

  @isExecutionContext.SET
  def _setIsExecutionContext(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::isExecutionContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isExecutionContext', value, int)
    #  writes the data member quint8 QV4::VTable::isExecutionContext
    self.uglySide.call('ritual_set_3QV46VTable18isExecutionContext', value)

  @isString.SET
  def _setIsString(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::isString'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isString', value, int)
    #  writes the data member quint8 QV4::VTable::isString
    self.uglySide.call('ritual_set_3QV46VTable8isString', value)

  @isObject.SET
  def _setIsObject(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::isObject'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isObject', value, int)
    #  writes the data member quint8 QV4::VTable::isObject
    self.uglySide.call('ritual_set_3QV46VTable8isObject', value)

  @isTailCallable.SET
  def _setIsTailCallable(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::isTailCallable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isTailCallable', value, int)
    #  writes the data member quint8 QV4::VTable::isTailCallable
    self.uglySide.call('ritual_set_3QV46VTable14isTailCallable', value)

  @isErrorObject.SET
  def _setIsErrorObject(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::isErrorObject'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isErrorObject', value, int)
    #  writes the data member quint8 QV4::VTable::isErrorObject
    self.uglySide.call('ritual_set_3QV46VTable13isErrorObject', value)

  @isArrayData.SET
  def _setIsArrayData(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::isArrayData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isArrayData', value, int)
    #  writes the data member quint8 QV4::VTable::isArrayData
    self.uglySide.call('ritual_set_3QV46VTable11isArrayData', value)

  @isStringOrSymbol.SET
  def _setIsStringOrSymbol(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::isStringOrSymbol'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isStringOrSymbol', value, int)
    #  writes the data member quint8 QV4::VTable::isStringOrSymbol
    self.uglySide.call('ritual_set_3QV46VTable16isStringOrSymbol', value)

  @type.SET
  def _setType(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QV4::VTable::type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('type', value, int)
    #  writes the data member quint8 QV4::VTable::type
    self.uglySide.call('ritual_set_3QV46VTable4type', value)

  @className.SET
  def _setClassName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QV4::VTable::className'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('className', value, str)
    #  writes the data member const char * QV4::VTable::className
    self.uglySide.call(
        'ritual_set_3QV46VTable9className', self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> VTable:
    """
    Gives a new QV4::VTable made by Qt's copy constructor: a C++ QV4::VTable
    of its own, which Python owns, holding what this one holds.
    """
    return VTable(self)

  def __deepcopy__(self, memo: dict) -> VTable:
    """As '__copy__': C++ copies a QV4::VTable whole."""
    return VTable(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: VTable) -> None:
    """
    Notes what was given, for Qt's 'QV4::VTable::VTable(const QV4::VTable
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qv4-vtable.html#VTable

    Parameters
    ----------

    other : VTable
      Passed on as a value: Qt reads the C++ QV4::VTable, which stays
      Python's own.
    """
    #  QV4::VTable::VTable(const QV4::VTable &other)
    self._noteCreation(VTable, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV46VTableC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QV4::VTable>': the list of QV4::VTable, which 'QList[VTable]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QV4::VTable.
QList.createSpecialization(
    VTable, 'value',
    make='ritual_list_make_QV4__VTable',
    add='ritual_list_add_QV4__VTable',
    size='ritual_list_size_QV4__VTable',
    at='ritual_list_at_QV4__VTable',
    drop='ritual_list_drop_QV4__VTable',
)
