"""
QQmlPrivate::RegisterTypeAndRevisions binding of the Qt C++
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
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class RegisterTypeAndRevisions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterTypeAndRevisions: a plain Python
  object standing in front of one C++ QQmlPrivate::RegisterTypeAndRevisions.

  C++ hands a QQmlPrivate::RegisterTypeAndRevisions around as a copy, so
  every C++ QQmlPrivate::RegisterTypeAndRevisions behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterTypeAndRevisions yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterTypeAndRevisions that Python can read are attributes,
  23 in all: 'structVersion', 'typeId', 'listId', 'objectSize', 'create',
  'userdata', 'createValueType', 'uri', 'version', 'metaObject',
  'classInfoMetaObject', 'attachedPropertiesFunction',
  'attachedPropertiesMetaObject', 'parserStatusCast', 'valueSourceCast',
  'valueInterceptorCast', 'extensionObjectCreate', 'extensionMetaObject',
  'customParserFactory', 'qmlTypeIds', 'finalizerCast', 'forceAnonymous',
  'listMetaSequence'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPrivate::RegisterTypeAndRevisions::~RegisterTypeAndRevisions()': the
    destructor: Python removes its C++ QQmlPrivate::RegisterTypeAndRevisions
    by it, and has no other use for it.
  - Qt's 'writes the data member void (*)(void *, void *)
    QQmlPrivate::RegisterTypeAndRevisions::create': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void *
    QQmlPrivate::RegisterTypeAndRevisions::userdata': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member QVariant (*)(const QJSValue &)
    QQmlPrivate::RegisterTypeAndRevisions::createValueType': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member QObject *(*)(QObject *)
    QQmlPrivate::RegisterTypeAndRevisions::extensionObjectCreate': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QQmlCustomParser *(*)()
    QQmlPrivate::RegisterTypeAndRevisions::customParserFactory': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QList<int> *
    QQmlPrivate::RegisterTypeAndRevisions::qmlTypeIds': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterTypeAndRevisions is created at the first
    use, not by 'QQmlPrivate::RegisterTypeAndRevisions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterTypeAndRevisions back gives a
    copy the ritual made for Python, in a new cute
    QQmlPrivate::RegisterTypeAndRevisions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterTypeAndRevisions'

  #  Qt's '~QQmlPrivate::RegisterTypeAndRevisions()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlPrivate::RegisterTypeAndRevisions
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate24RegisterTypeAndRevisionsD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterTypeAndRevisions, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  structVersion = Field()
  typeId = Field()
  listId = Field()
  objectSize = Field()
  create = Field()
  userdata = Field()
  createValueType = Field()
  uri = Field()
  version = Field()
  metaObject = Field()
  classInfoMetaObject = Field()
  attachedPropertiesFunction = Field()
  attachedPropertiesMetaObject = Field()
  parserStatusCast = Field()
  valueSourceCast = Field()
  valueInterceptorCast = Field()
  extensionObjectCreate = Field()
  extensionMetaObject = Field()
  customParserFactory = Field()
  qmlTypeIds = Field()
  finalizerCast = Field()
  forceAnonymous = Field()
  listMetaSequence = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions13structVersion',
    )

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QQmlPrivate::RegisterTypeAndRevisions::typeId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterTypeAndRevisions. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMetaType
    #      QQmlPrivate::RegisterTypeAndRevisions::typeId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions6typeId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @listId.GET
  def _getListId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QQmlPrivate::RegisterTypeAndRevisions::listId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterTypeAndRevisions. It keeps this object alive while
    it is held.
    """
    #  reads the data member QMetaType
    #      QQmlPrivate::RegisterTypeAndRevisions::listId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions6listId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @objectSize.GET
  def _getObjectSize(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::objectSize'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::objectSize
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions10objectSize',
    )

  @create.GET
  def _getCreate(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(void *, void *)
    QQmlPrivate::RegisterTypeAndRevisions::create'.
    """
    #  reads the data member void (*)(void *, void *)
    #      QQmlPrivate::RegisterTypeAndRevisions::create
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions6create',
    )

  @userdata.GET
  def _getUserdata(self) -> Optional[int]:
    """
    Reads Qt's data member 'void *
    QQmlPrivate::RegisterTypeAndRevisions::userdata'.
    """
    #  reads the data member void *
    #      QQmlPrivate::RegisterTypeAndRevisions::userdata
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions8userdata',
    )

  @createValueType.GET
  def _getCreateValueType(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVariant (*)(const QJSValue &)
    QQmlPrivate::RegisterTypeAndRevisions::createValueType'.
    """
    #  reads the data member QVariant (*)(const QJSValue &)
    #      QQmlPrivate::RegisterTypeAndRevisions::createValueType
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions15createValueTyp'
        'e',
    )

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterTypeAndRevisions::uri'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterTypeAndRevisions::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions3uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterTypeAndRevisions::version' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterTypeAndRevisions. It keeps this object alive while
    it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterTypeAndRevisions::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @metaObject.GET
  def _getMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::metaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::metaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions10metaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @classInfoMetaObject.GET
  def _getClassInfoMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::classInfoMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::classInfoMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions19classInfoMetaO'
        'bject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @attachedPropertiesFunction.GET
  def _getAttachedPropertiesFunction(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlAttachedPropertiesFunc<QObject>
    QQmlPrivate::RegisterTypeAndRevisions::attachedPropertiesFunction'.
    """
    #  reads the data member QQmlAttachedPropertiesFunc<QObject>
    #      QQmlPrivate::RegisterTypeAndRevisions::attachedPropertiesFunction
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions26attachedProper'
        'tiesFunction',
    )

  @attachedPropertiesMetaObject.GET
  def _getAttachedPropertiesMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::attachedPropertiesMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::
    #      attachedPropertiesMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions28attachedProper'
        'tiesMetaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @parserStatusCast.GET
  def _getParserStatusCast(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::parserStatusCast'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::parserStatusCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions16parserStatusCa'
        'st',
    )

  @valueSourceCast.GET
  def _getValueSourceCast(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::valueSourceCast'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::valueSourceCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions15valueSourceCas'
        't',
    )

  @valueInterceptorCast.GET
  def _getValueInterceptorCast(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::valueInterceptorCast'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::valueInterceptorCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions20valueIntercept'
        'orCast',
    )

  @extensionObjectCreate.GET
  def _getExtensionObjectCreate(self) -> Optional[int]:
    """
    Reads Qt's data member 'QObject *(*)(QObject *)
    QQmlPrivate::RegisterTypeAndRevisions::extensionObjectCreate'.
    """
    #  reads the data member QObject *(*)(QObject *)
    #      QQmlPrivate::RegisterTypeAndRevisions::extensionObjectCreate
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions21extensionObjec'
        'tCreate',
    )

  @extensionMetaObject.GET
  def _getExtensionMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::extensionMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::extensionMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions19extensionMetaO'
        'bject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @customParserFactory.GET
  def _getCustomParserFactory(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQmlCustomParser *(*)()
    QQmlPrivate::RegisterTypeAndRevisions::customParserFactory'.
    """
    #  reads the data member QQmlCustomParser *(*)()
    #      QQmlPrivate::RegisterTypeAndRevisions::customParserFactory
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions19customParserFa'
        'ctory',
    )

  @qmlTypeIds.GET
  def _getQmlTypeIds(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<int> *
    QQmlPrivate::RegisterTypeAndRevisions::qmlTypeIds'.
    """
    #  reads the data member QList<int> *
    #      QQmlPrivate::RegisterTypeAndRevisions::qmlTypeIds
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions10qmlTypeIds',
    )

  @finalizerCast.GET
  def _getFinalizerCast(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::finalizerCast'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::finalizerCast
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions13finalizerCast',
    )

  @forceAnonymous.GET
  def _getForceAnonymous(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQmlPrivate::RegisterTypeAndRevisions::forceAnonymous'.
    """
    #  reads the data member bool
    #      QQmlPrivate::RegisterTypeAndRevisions::forceAnonymous
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions14forceAnonymous',
    )

  @listMetaSequence.GET
  def _getListMetaSequence(self) -> QMetaSequence:
    """
    Reads Qt's data member 'QMetaSequence
    QQmlPrivate::RegisterTypeAndRevisions::listMetaSequence' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlPrivate::RegisterTypeAndRevisions. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaSequence
    #      QQmlPrivate::RegisterTypeAndRevisions::listMetaSequence
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate24RegisterTypeAndRevisions16listMetaSequen'
        'ce',
    )
    from ..QtCore import QMetaSequence
    return QMetaSequence._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::structVersion'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions13structVersion',
        value,
    )

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterTypeAndRevisions::typeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterTypeAndRevisions::typeId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions6typeId',
        self._valueOf(value),
    )

  @listId.SET
  def _setListId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterTypeAndRevisions::listId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('listId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterTypeAndRevisions::listId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions6listId',
        self._valueOf(value),
    )

  @objectSize.SET
  def _setObjectSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::objectSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('objectSize', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::objectSize
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions10objectSize',
        value,
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterTypeAndRevisions::uri'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterTypeAndRevisions::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions3uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterTypeAndRevisions::version'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterTypeAndRevisions::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions7version',
        self._valueOf(value),
    )

  @metaObject.SET
  def _setMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::metaObject'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('metaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::metaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions10metaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @classInfoMetaObject.SET
  def _setClassInfoMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::classInfoMetaObject'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'classInfoMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::classInfoMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions19classInfoMetaO'
        'bject',
        self._addressOf(value, 'QMetaObject'),
    )

  @attachedPropertiesMetaObject.SET
  def _setAttachedPropertiesMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::attachedPropertiesMetaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'attachedPropertiesMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::
    #      attachedPropertiesMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions28attachedProper'
        'tiesMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @parserStatusCast.SET
  def _setParserStatusCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::parserStatusCast'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('parserStatusCast', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::parserStatusCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions16parserStatusCa'
        'st',
        value,
    )

  @valueSourceCast.SET
  def _setValueSourceCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::valueSourceCast'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('valueSourceCast', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::valueSourceCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions15valueSourceCas'
        't',
        value,
    )

  @valueInterceptorCast.SET
  def _setValueInterceptorCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::valueInterceptorCast'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('valueInterceptorCast', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::valueInterceptorCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions20valueIntercept'
        'orCast',
        value,
    )

  @extensionMetaObject.SET
  def _setExtensionMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterTypeAndRevisions::extensionMetaObject'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'extensionMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterTypeAndRevisions::extensionMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions19extensionMetaO'
        'bject',
        self._addressOf(value, 'QMetaObject'),
    )

  @finalizerCast.SET
  def _setFinalizerCast(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterTypeAndRevisions::finalizerCast'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('finalizerCast', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterTypeAndRevisions::finalizerCast
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions13finalizerCast',
        value,
    )

  @forceAnonymous.SET
  def _setForceAnonymous(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlPrivate::RegisterTypeAndRevisions::forceAnonymous'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forceAnonymous', value, bool)
    #  writes the data member bool
    #      QQmlPrivate::RegisterTypeAndRevisions::forceAnonymous
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions14forceAnonymous',
        value,
    )

  @listMetaSequence.SET
  def _setListMetaSequence(self, value: QMetaSequence) -> None:
    """
    Writes Qt's data member 'QMetaSequence
    QQmlPrivate::RegisterTypeAndRevisions::listMetaSequence'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaSequence
    if not isinstance(value, QMetaSequence):
      raise TypeException('listMetaSequence', value, QMetaSequence)
    #  writes the data member QMetaSequence
    #      QQmlPrivate::RegisterTypeAndRevisions::listMetaSequence
    self.uglySide.call(
        'ritual_set_11QQmlPrivate24RegisterTypeAndRevisions16listMetaSequen'
        'ce',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterTypeAndRevisions:
    """
    Gives a new QQmlPrivate::RegisterTypeAndRevisions made by Qt's copy
    constructor: a C++ QQmlPrivate::RegisterTypeAndRevisions of its own,
    which Python owns, holding what this one holds.
    """
    return RegisterTypeAndRevisions(self)

  def __deepcopy__(self, memo: dict) -> RegisterTypeAndRevisions:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterTypeAndRevisions whole."""
    return RegisterTypeAndRevisions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterTypeAndRevisions::RegisterTypeAndRevisions()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registertypeandrevisions.html
    """
    #  QQmlPrivate::RegisterTypeAndRevisions::RegisterTypeAndRevisions()
    self._noteCreation(RegisterTypeAndRevisions, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate24RegisterTypeAndRevisionsC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterTypeAndRevisions) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterTypeAndRevisions::RegisterTypeAndRevisions(const
    QQmlPrivate::RegisterTypeAndRevisions &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registertypeandrevisions.html

    Parameters
    ----------

    other : RegisterTypeAndRevisions
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterTypeAndRevisions, which stays Python's own.
    """
    #  QQmlPrivate::RegisterTypeAndRevisions::RegisterTypeAndRevisions(const
    #      QQmlPrivate::RegisterTypeAndRevisions &other)
    self._noteCreation(RegisterTypeAndRevisions, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate24RegisterTypeAndRevisionsC1ERKS0_',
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
