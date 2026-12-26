"""
QMetaProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qmetaobject.h, Qt 6.12.0. Changes made here are lost, save
#  'readOnGadget', 'writeOnGadget', 'resetOnGadget', written by hand on
#  2026-12-19, and '_checkTarget', 'read', 'write', 'reset', 'bindable',
#  written by hand on 2026-12-23, and 'bindable', written by hand on
#  2026-12-24, and 'readOnGadget', 'writeOnGadget', 'resetOnGadget',
#  '_findGadget', written by hand on 2026-12-26 (the ledger's P365), and kept
#  by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CheckedProperties, CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QHash, QVariant

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from . import QMetaEnum, QMetaMethod, QMetaObject, QMetaType, QObject
  from . import QUntypedBindable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMetaProperty(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMetaProperty: a plain Python object standing in
  front of one C++ QMetaProperty.

  C++ hands a QMetaProperty around as a copy, so every C++ QMetaProperty
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMetaProperty that has a ritual and that Python can
  call so far, 39 names in all: 'name', 'typeName', 'type', 'userType',
  'typeId', 'metaType', 'propertyIndex', 'relativePropertyIndex',
  'isReadable', 'isWritable', 'isResettable', 'isDesignable', 'isScriptable',
  'isStored', 'isUser', 'isConstant', 'isFinal', 'isVirtual', 'isOverride',
  'isRequired', 'isBindable', 'isFlagType', 'isEnumType', 'enumerator',
  'hasNotifySignal', 'notifySignal', 'notifySignalIndex', 'revision', 'read',
  'write', 'reset', 'bindable', 'readOnGadget', 'writeOnGadget',
  'resetOnGadget', 'hasStdCppSet', 'isAlias', 'isValid',
  'enclosingMetaObject'. It can be made from Python, in 2 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'bool QMetaProperty::write(QObject *obj, QVariant &&value) const':
    takes a type Python has no way to hand over yet.
  - Qt's 'bool QMetaProperty::writeOnGadget(void *gadget, QVariant &&value)
    const': takes a type Python has no way to hand over yet.
  - Qt's 'QMetaProperty::~QMetaProperty()': the destructor: Python removes
    its C++ QMetaProperty by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 47 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QMetaProperty is created by 'QMetaProperty(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QMetaProperty back gives a copy the ritual made for
    Python, in a new cute QMetaProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMetaProperty'

  #  Qt's '~QMetaProperty()'. Naming it makes this a value class: Python owns
  #  every C++ QMetaProperty behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QMetaPropertyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def name(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaProperty::name() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#name

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaProperty::name() const
    chars = self.uglySide.call('ritual_ZNK13QMetaProperty4nameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def typeName(self) -> Optional[str]:
    """
    Calls Qt's 'const char *QMetaProperty::typeName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#typeName

    Returns
    -------

    Optional[str]
      The text Qt gave back. None when Qt gave back no text.
    """
    #  const char *QMetaProperty::typeName() const
    chars = self.uglySide.call('ritual_ZNK13QMetaProperty8typeNameEv')
    return None if not chars else ctypes.string_at(chars).decode()

  def type(self) -> QVariant.Type:
    """
    Calls Qt's 'QVariant::Type QMetaProperty::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#type

    Returns
    -------

    QVariant.Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QVariant.Type(number)'
      gives.
    """
    #  QVariant::Type QMetaProperty::type() const
    return QVariant.Type(self.uglySide.call(
        'ritual_ZNK13QMetaProperty4typeEv',
    ))

  def userType(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::userType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#userType
    """
    #  int QMetaProperty::userType() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty8userTypeEv')

  def typeId(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::typeId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#typeId
    """
    #  int QMetaProperty::typeId() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty6typeIdEv')

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QMetaProperty::metaType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QMetaProperty::metaType() const
    address = self.uglySide.call('ritual_ZNK13QMetaProperty8metaTypeEv')
    from . import QMetaType
    return QMetaType._cuteOwning(address)

  def propertyIndex(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::propertyIndex() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#propertyIndex
    """
    #  int QMetaProperty::propertyIndex() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty13propertyIndexEv')

  def relativePropertyIndex(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::relativePropertyIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#relativePropertyIndex
    """
    #  int QMetaProperty::relativePropertyIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty21relativePropertyIndexEv',
    )

  def isReadable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isReadable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isReadable
    """
    #  bool QMetaProperty::isReadable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isReadableEv')

  def isWritable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isWritable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isWritable
    """
    #  bool QMetaProperty::isWritable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isWritableEv')

  def isResettable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isResettable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isResettable
    """
    #  bool QMetaProperty::isResettable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12isResettableEv')

  def isDesignable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isDesignable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isDesignable
    """
    #  bool QMetaProperty::isDesignable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12isDesignableEv')

  def isScriptable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isScriptable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isScriptable
    """
    #  bool QMetaProperty::isScriptable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12isScriptableEv')

  def isStored(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isStored() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isStored
    """
    #  bool QMetaProperty::isStored() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty8isStoredEv')

  def isUser(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isUser() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isUser
    """
    #  bool QMetaProperty::isUser() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty6isUserEv')

  def isConstant(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isConstant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isConstant
    """
    #  bool QMetaProperty::isConstant() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isConstantEv')

  def isFinal(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isFinal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isFinal
    """
    #  bool QMetaProperty::isFinal() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty7isFinalEv')

  def isVirtual(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isVirtual() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isVirtual
    """
    #  bool QMetaProperty::isVirtual() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty9isVirtualEv')

  def isOverride(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isOverride() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isOverride
    """
    #  bool QMetaProperty::isOverride() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isOverrideEv')

  def isRequired(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isRequired() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isRequired
    """
    #  bool QMetaProperty::isRequired() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isRequiredEv')

  def isBindable(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isBindable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isBindable
    """
    #  bool QMetaProperty::isBindable() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isBindableEv')

  def isFlagType(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isFlagType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isFlagType
    """
    #  bool QMetaProperty::isFlagType() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isFlagTypeEv')

  def isEnumType(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isEnumType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isEnumType
    """
    #  bool QMetaProperty::isEnumType() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty10isEnumTypeEv')

  def enumerator(self) -> QMetaEnum:
    """
    Calls Qt's 'QMetaEnum QMetaProperty::enumerator() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#enumerator

    Returns
    -------

    QMetaEnum
      A new cute QMetaEnum around the copy Qt gave back. Python owns it.
    """
    #  QMetaEnum QMetaProperty::enumerator() const
    address = self.uglySide.call('ritual_ZNK13QMetaProperty10enumeratorEv')
    from . import QMetaEnum
    return QMetaEnum._cuteOwning(address)

  def hasNotifySignal(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::hasNotifySignal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#hasNotifySignal
    """
    #  bool QMetaProperty::hasNotifySignal() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty15hasNotifySignalEv')

  def notifySignal(self) -> QMetaMethod:
    """
    Calls Qt's 'QMetaMethod QMetaProperty::notifySignal() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#notifySignal

    Returns
    -------

    QMetaMethod
      A new cute QMetaMethod around the copy Qt gave back. Python owns it.
    """
    #  QMetaMethod QMetaProperty::notifySignal() const
    address = self.uglySide.call('ritual_ZNK13QMetaProperty12notifySignalEv')
    from . import QMetaMethod
    return QMetaMethod._cuteOwning(address)

  def notifySignalIndex(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::notifySignalIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#notifySignalIndex
    """
    #  int QMetaProperty::notifySignalIndex() const
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty17notifySignalIndexEv',
    )

  def revision(self) -> int:
    """
    Calls Qt's 'int QMetaProperty::revision() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#revision
    """
    #  int QMetaProperty::revision() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty8revisionEv')

  @overload(QObject)
  @overload(NoneType)
  def read(self, obj: Optional[QObject]) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaProperty::read(const QObject *obj) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#read

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QMetaProperty::read(const QObject *obj) const
    self._checkTarget(obj)
    if obj is not None:
      given = CheckedProperties.readFrom(obj, QMetaProperty.name(self))
      if given is not None:
        return given
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty4readEPK7QObject', self._addressOf(obj),
    )
    return QVariant._cuteOwning(address)

  @overload(QObject, QVariant)
  @overload(NoneType, QVariant)
  def write(self, obj: Optional[QObject], value: QVariant) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::write(QObject *obj, const QVariant
    &value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#write

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  bool QMetaProperty::write(QObject *obj, const QVariant &value) const
    self._checkTarget(obj)
    if obj is not None:
      written = CheckedProperties.writeTo(
          obj, QMetaProperty.name(self), value)
      if written is not None:
        return written
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty5writeEP7QObjectRK8QVariant',
        self._addressOf(obj), self._valueOf(value),
    )

  @overload(QObject)
  @overload(NoneType)
  def reset(self, obj: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::reset(QObject *obj) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#reset

    Parameters
    ----------

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMetaProperty::reset(QObject *obj) const
    self._checkTarget(obj)
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty5resetEP7QObject', self._addressOf(obj),
    )

  def _checkTarget(self, target: Optional[QObject]) -> None:
    """
    Refuses an object of a class the property does not belong to: Qt goes by
    the number of the property alone, and would put a value of one type
    where the other class has one of another.

    Raises
    ------

    TypeError
      It is one.
    """
    owner = QMetaProperty.enclosingMetaObject(self)
    if target is None or owner is None or owner.cast(target) is not None:
      return
    infoSpec = """'%s' is a property of '%s', and a %s has none of it."""
    names = (QMetaProperty.name(self), owner.className(),
             type(target).__name__)
    raise TypeError(infoSpec % names)

  @overload(QObject)
  def bindable(self, object: QObject) -> QUntypedBindable:
    """
    Calls Qt's 'QUntypedBindable QMetaProperty::bindable(QObject *object)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#bindable

    Parameters
    ----------

    object : QObject
      Passed on as the address of its C++ object.

    Returns
    -------

    QUntypedBindable
      A new cute QUntypedBindable around the copy Qt gave back. Python owns
      it.
    """
    #  QUntypedBindable QMetaProperty::bindable(QObject *object) const
    from . import QUntypedBindable
    self._checkTarget(object)
    if not QMetaProperty.isValid(self):
      #  Qt asks the class of the property, and this one has none.
      return QUntypedBindable()
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty8bindableEP7QObject',
        self._addressOf(object),
    )
    given = QUntypedBindable._cuteOwning(address)
    given.__bound_object__ = object
    return given

  @overload(object)
  def readOnGadget(self, gadget: object) -> QVariant:
    """
    Calls Qt's 'QVariant QMetaProperty::readOnGadget(const void *gadget)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#readOnGadget

    Parameters
    ----------

    gadget : object
      A value of the class of the property, as a QGeoCoordinate; or memory
      Qt reads as the gadget, an object of the class of the property
      (the type of 'enclosingMetaObject().metaType()'), without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  QVariant QMetaProperty::readOnGadget(const void *gadget) const
    gadget = self._findGadget(gadget, 'QMetaProperty::readOnGadget', False)
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty12readOnGadgetEPKv', gadget[0],
    )
    return QVariant._cuteOwning(address)

  @overload(object, QVariant)
  def writeOnGadget(self, gadget: object, value: QVariant) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::writeOnGadget(void *gadget, const
    QVariant &value) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#writeOnGadget

    Parameters
    ----------

    gadget : object
      A value of the class of the property, as a QGeoCoordinate; or memory
      Qt reads as the gadget, an object of the class of the property
      (the type of 'enclosingMetaObject().metaType()'), without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaProperty::writeOnGadget(void *gadget, const QVariant &value)
    #      const
    gadget = self._findGadget(gadget, 'QMetaProperty::writeOnGadget')
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty13writeOnGadgetEPvRK8QVariant',
        gadget[0], self._valueOf(value),
    )

  @overload(object)
  def resetOnGadget(self, gadget: object) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::resetOnGadget(void *gadget) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#resetOnGadget

    Parameters
    ----------

    gadget : object
      A value of the class of the property, as a QGeoCoordinate; or memory
      Qt reads as the gadget, an object of the class of the property
      (the type of 'enclosingMetaObject().metaType()'), without a look. For a
      type of plain values (numbers, QPoint, QSize, a pointer...): any object
      with the buffer protocol, as bytes, a bytearray, a memoryview or an
      array.array, of at least 'sizeOf()' bytes of the type; a smaller one is
      refused. For a type Qt copies, moves and removes by code of its own
      (QString, QList...), only the address of one Qt made is taken, as an
      int ('QMetaType.create()' gives one), and memory of Python is refused.
      An int is taken as an address and passed on as it is, as in C++. None
      is taken as no address: Qt looks for it.

    Raises
    ------

    TypeError
      Memory of Python where Qt takes an object of a type it copies, moves
      and removes by code of its own, or of a type Qt does not know: only an
      address Qt gave is taken there.

    ValueError
      The memory holds fewer bytes than the type, or None is given where Qt
      reads or writes it without a look.
    """
    #  bool QMetaProperty::resetOnGadget(void *gadget) const
    gadget = self._findGadget(gadget, 'QMetaProperty::resetOnGadget')
    return self.uglySide.call(
        'ritual_ZNK13QMetaProperty13resetOnGadgetEPv', gadget[0],
    )

  def hasStdCppSet(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::hasStdCppSet() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#hasStdCppSet
    """
    #  bool QMetaProperty::hasStdCppSet() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty12hasStdCppSetEv')

  def isAlias(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isAlias() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isAlias
    """
    #  bool QMetaProperty::isAlias() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty7isAliasEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMetaProperty::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#isValid
    """
    #  bool QMetaProperty::isValid() const
    return self.uglySide.call('ritual_ZNK13QMetaProperty7isValidEv')

  def enclosingMetaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QMetaProperty::enclosingMetaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmetaproperty.html#enclosingMetaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QMetaProperty::enclosingMetaObject() const
    address = self.uglySide.call(
        'ritual_ZNK13QMetaProperty19enclosingMetaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMetaProperty:
    """
    Gives a new QMetaProperty made by Qt's copy constructor: a C++
    QMetaProperty of its own, which Python owns, holding what this one holds.
    """
    return QMetaProperty(self)

  def __deepcopy__(self, memo: dict) -> QMetaProperty:
    """As '__copy__': C++ copies a QMetaProperty whole."""
    return QMetaProperty(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMetaProperty::QMetaProperty()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#QMetaProperty
    """
    #  QMetaProperty::QMetaProperty()
    self._noteCreation(QMetaProperty, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMetaPropertyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMetaProperty) -> None:
    """
    Calls Qt's 'QMetaProperty::QMetaProperty(const QMetaProperty &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmetaproperty.html#QMetaProperty

    Parameters
    ----------

    other : QMetaProperty
      Passed on as a value: Qt reads the C++ QMetaProperty, which stays
      Python's own.
    """
    #  QMetaProperty::QMetaProperty(const QMetaProperty &other)
    self._noteCreation(QMetaProperty, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QMetaPropertyC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findGadget(
      self, gadget: Any, name: str, isWritten: bool = True) -> tuple:
    """
    Gives the address of the value a property is read, written or reset on,
    and what holds it. Written by hand on 2026-12-26 (the ledger's P365);
    before it only memory and addresses were taken.

    Parameters
    ----------

    gadget : Any
      A value of the class of the property, memory, or an address.

    name : str
      The function of Qt, for the message.

    isWritten : bool
      Whether Qt writes there: 'bytes' of Python can only be read.

    Raises
    ------

    TypeError
      It is an object of a class the property does not belong to, or memory
      of Python where the class holds addresses (only an address Qt gave is
      taken there).

    ValueError
      The memory holds fewer bytes than the class.
    """
    from . import QMetaObject, QObject
    owner = self.enclosingMetaObject()
    if not isinstance(gadget, CuteMixin):
      held = self._memoryOf(gadget, None, isWritten)
      if owner is not None:
        owner.metaType()._cuteHeld(held, name, 'gadget')
      return held
    if owner is None:
      #  A QMetaProperty of nothing: Qt looks at nothing.
      return gadget.uglySide.getAddress(), gadget
    try:
      own = QMetaObject.staticMetaObject(type(gadget))
    except (TypeError, NotImplementedError):
      own = None
    if own is None or not own.inherits(owner):
      infoSpec = """'%s' is a property of '%s', and a %s has none such."""
      raise TypeError(infoSpec % (
          self.name(), owner.className(), type(gadget).__name__))
    if isinstance(gadget, QObject):
      return self._lentAddressOf(gadget, 'QObject'), gadget
    return gadget._addressAs(owner.className()), gadget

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


#  Qt's 'QHash<int, QMetaProperty>', which 'QHash[int, QMetaProperty]' gives.
#  It is completed here, in the file of the class whose rituals it has.
QHash.createSpecialization(
    int, QMetaProperty, 'value',
    make='ritual_map_make_QHash_int_QMetaProperty',
    put='ritual_map_put_QHash_int_QMetaProperty',
    size='ritual_map_size_QHash_int_QMetaProperty',
    key='ritual_map_key_QHash_int_QMetaProperty',
    value='ritual_map_value_QHash_int_QMetaProperty',
    has='ritual_map_has_QHash_int_QMetaProperty',
    get='ritual_map_get_QHash_int_QMetaProperty',
    drop='ritual_map_drop_QHash_int_QMetaProperty',
)
