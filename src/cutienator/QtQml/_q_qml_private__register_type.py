"""
QQmlPrivate::RegisterType binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QQmlPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RegisterType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterType: a plain Python object
  standing in front of one C++ QQmlPrivate::RegisterType.

  C++ hands a QQmlPrivate::RegisterType around as a copy, so every C++
  QQmlPrivate::RegisterType behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlPrivate::RegisterType that has a ritual and that
  Python can call so far, 1 name in all: 'has'. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterType that Python can read are attributes, 23 in all:
  'structVersion', 'typeId', 'listId', 'objectSize', 'create', 'userdata',
  'noCreationReason', 'createValueType', 'uri', 'version', 'elementName',
  'metaObject', 'attachedPropertiesFunction', 'attachedPropertiesMetaObject',
  'parserStatusCast', 'valueSourceCast', 'valueInterceptorCast',
  'extensionObjectCreate', 'extensionMetaObject', 'customParser', 'revision',
  'finalizerCast', 'creationMethod'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterType::~RegisterType()': the destructor: Python
    removes its C++ QQmlPrivate::RegisterType by it, and has no other use for
    it.
  - Qt's 'writes the data member void (*)(void *, void *)
    QQmlPrivate::RegisterType::create': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void * QQmlPrivate::RegisterType::userdata':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QVariant (*)(const QJSValue &)
    QQmlPrivate::RegisterType::createValueType': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QObject *(*)(QObject *)
    QQmlPrivate::RegisterType::extensionObjectCreate': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterType is created at the first use, not by
    'QQmlPrivate::RegisterType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterType back gives a copy the
    ritual made for Python, in a new cute QQmlPrivate::RegisterType.
  """

  #  The enums Qt writes inside QQmlPrivate::RegisterType, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class StructVersion(CuteNum):
    """
    The enum 'QQmlPrivate::RegisterType::StructVersion' of Qt, with the 4
    names Qt gives in it.
    """

    Base = Kee[int](0)
    FinalizerCast = Kee[int](1)
    CreationMethod = Kee[int](2)
    CurrentVersion = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterType'

  #  Qt's '~QQmlPrivate::RegisterType()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlPrivate::RegisterType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate12RegisterTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterType, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  structVersion = Field()
  typeId = Field()
  listId = Field()
  objectSize = Field()
  create = Field()
  userdata = Field()
  noCreationReason = Field()
  createValueType = Field()
  uri = Field()
  version = Field()
  elementName = Field()
  metaObject = Field()
  attachedPropertiesFunction = Field()
  attachedPropertiesMetaObject = Field()
  parserStatusCast = Field()
  valueSourceCast = Field()
  valueInterceptorCast = Field()
  extensionObjectCreate = Field()
  extensionMetaObject = Field()
  customParser = Field()
  revision = Field()
  finalizerCast = Field()
  creationMethod = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int QQmlPrivate::RegisterType::structVersion'.
    """
    #  reads the data member int QQmlPrivate::RegisterType::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType13structVersion',
    )

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlPrivate::RegisterType::typeId' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPrivate::RegisterType. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaType QQmlPrivate::RegisterType::typeId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType6typeId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @listId.GET
  def _getListId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlPrivate::RegisterType::listId' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPrivate::RegisterType. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaType QQmlPrivate::RegisterType::listId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType6listId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @objectSize.GET
  def _getObjectSize(self) -> int:
    """
    Reads Qt's data member 'int QQmlPrivate::RegisterType::objectSize'.
    """
    #  reads the data member int QQmlPrivate::RegisterType::objectSize
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType10objectSize',
    )

  @create.GET
  def _getCreate(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(void *, void *)
    QQmlPrivate::RegisterType::create'.
    """
    #  reads the data member void (*)(void *, void *)
    #      QQmlPrivate::RegisterType::create
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType6create',
    )

  @userdata.GET
  def _getUserdata(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QQmlPrivate::RegisterType::userdata'.
    """
    #  reads the data member void * QQmlPrivate::RegisterType::userdata
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType8userdata',
    )

  @noCreationReason.GET
  def _getNoCreationReason(self) -> str:
    """
    Reads Qt's data member 'QString
    QQmlPrivate::RegisterType::noCreationReason'.
    """
    #  reads the data member QString
    #      QQmlPrivate::RegisterType::noCreationReason
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType16noCreationReason',
    )

  @createValueType.GET
  def _getCreateValueType(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVariant (*)(const QJSValue &)
    QQmlPrivate::RegisterType::createValueType'.
    """
    #  reads the data member QVariant (*)(const QJSValue &)
    #      QQmlPrivate::RegisterType::createValueType
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType15createValueType',
    )

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char * QQmlPrivate::RegisterType::uri'.
    """
    #  reads the data member const char * QQmlPrivate::RegisterType::uri
    chars = self.uglySide.call('ritual_get_11QQmlPrivate12RegisterType3uri')
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlPrivate::RegisterType::version'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPrivate::RegisterType. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTypeRevision QQmlPrivate::RegisterType::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @elementName.GET
  def _getElementName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterType::elementName'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterType::elementName
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType11elementName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterType::metaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterType::metaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType10metaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @attachedPropertiesFunction.GET
  def _getAttachedPropertiesFunction(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlAttachedPropertiesFunc<QObject>
    QQmlPrivate::RegisterType::attachedPropertiesFunction'.
    """
    #  reads the data member QQmlAttachedPropertiesFunc<QObject>
    #      QQmlPrivate::RegisterType::attachedPropertiesFunction
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType26attachedPropertiesFunction',
    )

  @attachedPropertiesMetaObject.GET
  def _getAttachedPropertiesMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterType::attachedPropertiesMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterType::attachedPropertiesMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType28attachedPropertiesMetaObje'
        'ct',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @parserStatusCast.GET
  def _getParserStatusCast(self) -> int:
    """
    Reads Qt's data member 'int QQmlPrivate::RegisterType::parserStatusCast'.
    """
    #  reads the data member int QQmlPrivate::RegisterType::parserStatusCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType16parserStatusCast',
    )

  @valueSourceCast.GET
  def _getValueSourceCast(self) -> int:
    """
    Reads Qt's data member 'int QQmlPrivate::RegisterType::valueSourceCast'.
    """
    #  reads the data member int QQmlPrivate::RegisterType::valueSourceCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType15valueSourceCast',
    )

  @valueInterceptorCast.GET
  def _getValueInterceptorCast(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterType::valueInterceptorCast'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterType::valueInterceptorCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType20valueInterceptorCast',
    )

  @extensionObjectCreate.GET
  def _getExtensionObjectCreate(self) -> Optional[int]:
    """
    Reads Qt's data member 'QObject *(*)(QObject *)
    QQmlPrivate::RegisterType::extensionObjectCreate'.
    """
    #  reads the data member QObject *(*)(QObject *)
    #      QQmlPrivate::RegisterType::extensionObjectCreate
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType21extensionObjectCreate',
    )

  @extensionMetaObject.GET
  def _getExtensionMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterType::extensionMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterType::extensionMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType19extensionMetaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @customParser.GET
  def _getCustomParser(self) -> Optional[QQmlCustomParser]:
    """
    Reads Qt's data member 'QQmlCustomParser *
    QQmlPrivate::RegisterType::customParser'.
    """
    #  reads the data member QQmlCustomParser *
    #      QQmlPrivate::RegisterType::customParser
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType12customParser',
    )
    from . import QQmlCustomParser
    return QQmlCustomParser._cuteAt(address)

  @revision.GET
  def _getRevision(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterType::revision' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlPrivate::RegisterType. It keeps this object alive while it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterType::revision
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType8revision',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @finalizerCast.GET
  def _getFinalizerCast(self) -> int:
    """
    Reads Qt's data member 'int QQmlPrivate::RegisterType::finalizerCast'.
    """
    #  reads the data member int QQmlPrivate::RegisterType::finalizerCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType13finalizerCast',
    )

  @creationMethod.GET
  def _getCreationMethod(self) -> QQmlPrivate.ValueTypeCreationMethod:
    """
    Reads Qt's data member 'QQmlPrivate::ValueTypeCreationMethod
    QQmlPrivate::RegisterType::creationMethod'.
    """
    #  reads the data member ValueTypeCreationMethod
    #      QQmlPrivate::RegisterType::creationMethod
    return QQmlPrivate.ValueTypeCreationMethod(self.uglySide.call(
        'ritual_get_11QQmlPrivate12RegisterType14creationMethod',
    ))

  @overload(StructVersion)
  def has(self, v: StructVersion) -> bool:
    """
    Calls Qt's 'bool QQmlPrivate::RegisterType::has(StructVersion v) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlprivate-registertype.html#has

    Parameters
    ----------

    v : StructVersion
      Passed on as its number.
    """
    #  bool QQmlPrivate::RegisterType::has(StructVersion v) const
    return self.uglySide.call(
        'ritual_ZNK11QQmlPrivate12RegisterType3hasENS0_13StructVersionE',
        v.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlPrivate::RegisterType::structVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int QQmlPrivate::RegisterType::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType13structVersion', value,
    )

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QQmlPrivate::RegisterType::typeId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType QQmlPrivate::RegisterType::typeId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType6typeId',
        self._valueOf(value),
    )

  @listId.SET
  def _setListId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType QQmlPrivate::RegisterType::listId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('listId', value, QMetaType)
    #  writes the data member QMetaType QQmlPrivate::RegisterType::listId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType6listId',
        self._valueOf(value),
    )

  @objectSize.SET
  def _setObjectSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlPrivate::RegisterType::objectSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('objectSize', value, int)
    #  writes the data member int QQmlPrivate::RegisterType::objectSize
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType10objectSize', value,
    )

  @noCreationReason.SET
  def _setNoCreationReason(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QQmlPrivate::RegisterType::noCreationReason'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('noCreationReason', value, str)
    #  writes the data member QString
    #      QQmlPrivate::RegisterType::noCreationReason
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType16noCreationReason', value,
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char * QQmlPrivate::RegisterType::uri'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char * QQmlPrivate::RegisterType::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType3uri', self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterType::version'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterType::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType7version',
        self._valueOf(value),
    )

  @elementName.SET
  def _setElementName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterType::elementName'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('elementName', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterType::elementName
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType11elementName',
        self._bytesOf(value),
    )

  @metaObject.SET
  def _setMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterType::metaObject'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('metaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterType::metaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType10metaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @attachedPropertiesMetaObject.SET
  def _setAttachedPropertiesMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterType::attachedPropertiesMetaObject'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'attachedPropertiesMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterType::attachedPropertiesMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType28attachedPropertiesMetaObje'
        'ct',
        self._addressOf(value, 'QMetaObject'),
    )

  @parserStatusCast.SET
  def _setParserStatusCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterType::parserStatusCast'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parserStatusCast', value, int)
    #  writes the data member int QQmlPrivate::RegisterType::parserStatusCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType16parserStatusCast', value,
    )

  @valueSourceCast.SET
  def _setValueSourceCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlPrivate::RegisterType::valueSourceCast'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('valueSourceCast', value, int)
    #  writes the data member int QQmlPrivate::RegisterType::valueSourceCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType15valueSourceCast', value,
    )

  @valueInterceptorCast.SET
  def _setValueInterceptorCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterType::valueInterceptorCast'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('valueInterceptorCast', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterType::valueInterceptorCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType20valueInterceptorCast',
        value,
    )

  @extensionMetaObject.SET
  def _setExtensionMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterType::extensionMetaObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'extensionMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterType::extensionMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType19extensionMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @customParser.SET
  def _setCustomParser(self, value: QQmlCustomParser) -> None:
    """
    Writes Qt's data member 'QQmlCustomParser *
    QQmlPrivate::RegisterType::customParser'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQmlCustomParser
    if not isinstance(value, (QQmlCustomParser, NoneType)):
      raise TypeException('customParser', value, QQmlCustomParser, NoneType)
    #  writes the data member QQmlCustomParser *
    #      QQmlPrivate::RegisterType::customParser
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType12customParser',
        self._addressOf(value),
    )

  @revision.SET
  def _setRevision(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterType::revision'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('revision', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterType::revision
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType8revision',
        self._valueOf(value),
    )

  @finalizerCast.SET
  def _setFinalizerCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlPrivate::RegisterType::finalizerCast'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('finalizerCast', value, int)
    #  writes the data member int QQmlPrivate::RegisterType::finalizerCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType13finalizerCast', value,
    )

  @creationMethod.SET
  def _setCreationMethod(
      self,
      value: QQmlPrivate.ValueTypeCreationMethod,
  ) -> None:
    """
    Writes Qt's data member 'QQmlPrivate::ValueTypeCreationMethod
    QQmlPrivate::RegisterType::creationMethod'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPrivate.ValueTypeCreationMethod):
      raise TypeException(
          'creationMethod', value, QQmlPrivate.ValueTypeCreationMethod)
    #  writes the data member ValueTypeCreationMethod
    #      QQmlPrivate::RegisterType::creationMethod
    self.uglySide.call(
        'ritual_set_11QQmlPrivate12RegisterType14creationMethod',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterType:
    """
    Gives a new QQmlPrivate::RegisterType made by Qt's copy constructor: a
    C++ QQmlPrivate::RegisterType of its own, which Python owns, holding what
    this one holds.
    """
    return RegisterType(self)

  def __deepcopy__(self, memo: dict) -> RegisterType:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterType whole."""
    return RegisterType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterType::RegisterType()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registertype.html#RegisterType
    """
    #  QQmlPrivate::RegisterType::RegisterType()
    self._noteCreation(RegisterType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate12RegisterTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterType) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterType::RegisterType(const QQmlPrivate::RegisterType
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registertype.html#RegisterType

    Parameters
    ----------

    other : RegisterType
      Passed on as a value: Qt reads the C++ QQmlPrivate::RegisterType, which
      stays Python's own.
    """
    #  QQmlPrivate::RegisterType::RegisterType(const
    #      QQmlPrivate::RegisterType &other)
    self._noteCreation(RegisterType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate12RegisterTypeC1ERKS0_',
        self._valueOf(other),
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
