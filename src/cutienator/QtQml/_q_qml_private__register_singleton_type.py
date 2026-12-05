"""
QQmlPrivate::RegisterSingletonType binding of the Qt C++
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


class RegisterSingletonType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterSingletonType: a plain Python
  object standing in front of one C++ QQmlPrivate::RegisterSingletonType.

  C++ hands a QQmlPrivate::RegisterSingletonType around as a copy, so every
  C++ QQmlPrivate::RegisterSingletonType behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterSingletonType yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterSingletonType that Python can read are attributes, 9
  in all: 'structVersion', 'uri', 'version', 'typeName',
  'instanceMetaObject', 'typeId', 'extensionObjectCreate',
  'extensionMetaObject', 'revision'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterSingletonType::~RegisterSingletonType()': the
    destructor: Python removes its C++ QQmlPrivate::RegisterSingletonType by
    it, and has no other use for it.
  - Qt's 'writes the data member QObject *(*)(QObject *)
    QQmlPrivate::RegisterSingletonType::extensionObjectCreate': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterSingletonType is created at the first use,
    not by 'QQmlPrivate::RegisterSingletonType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterSingletonType back gives a copy
    the ritual made for Python, in a new cute
    QQmlPrivate::RegisterSingletonType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterSingletonType'

  #  Qt's '~QQmlPrivate::RegisterSingletonType()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlPrivate::RegisterSingletonType
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate21RegisterSingletonTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterSingletonType, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  structVersion = Field()
  uri = Field()
  version = Field()
  typeName = Field()
  instanceMetaObject = Field()
  typeId = Field()
  extensionObjectCreate = Field()
  extensionMetaObject = Field()
  revision = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterSingletonType::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterSingletonType::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType13structVersion',
    )

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterSingletonType::uri'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterSingletonType::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType3uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSingletonType::version' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterSingletonType. It keeps this object alive while it
    is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterSingletonType::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @typeName.GET
  def _getTypeName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterSingletonType::typeName'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterSingletonType::typeName
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType8typeName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @instanceMetaObject.GET
  def _getInstanceMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonType::instanceMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonType::instanceMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType18instanceMetaObjec'
        't',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QQmlPrivate::RegisterSingletonType::typeId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterSingletonType. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMetaType
    #      QQmlPrivate::RegisterSingletonType::typeId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType6typeId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @extensionObjectCreate.GET
  def _getExtensionObjectCreate(self) -> Optional[int]:
    """
    Reads Qt's data member 'QObject *(*)(QObject *)
    QQmlPrivate::RegisterSingletonType::extensionObjectCreate'.
    """
    #  reads the data member QObject *(*)(QObject *)
    #      QQmlPrivate::RegisterSingletonType::extensionObjectCreate
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType21extensionObjectCr'
        'eate',
    )

  @extensionMetaObject.GET
  def _getExtensionMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonType::extensionMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonType::extensionMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType19extensionMetaObje'
        'ct',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @revision.GET
  def _getRevision(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSingletonType::revision' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterSingletonType. It keeps this object alive while it
    is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterSingletonType::revision
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterSingletonType8revision',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterSingletonType::structVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterSingletonType::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType13structVersion',
        value,
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterSingletonType::uri'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterSingletonType::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType3uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSingletonType::version'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterSingletonType::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType7version',
        self._valueOf(value),
    )

  @typeName.SET
  def _setTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterSingletonType::typeName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeName', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterSingletonType::typeName
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType8typeName',
        self._bytesOf(value),
    )

  @instanceMetaObject.SET
  def _setInstanceMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonType::instanceMetaObject'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('instanceMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonType::instanceMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType18instanceMetaObjec'
        't',
        self._addressOf(value, 'QMetaObject'),
    )

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterSingletonType::typeId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterSingletonType::typeId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType6typeId',
        self._valueOf(value),
    )

  @extensionMetaObject.SET
  def _setExtensionMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonType::extensionMetaObject'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'extensionMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonType::extensionMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType19extensionMetaObje'
        'ct',
        self._addressOf(value, 'QMetaObject'),
    )

  @revision.SET
  def _setRevision(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSingletonType::revision'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('revision', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterSingletonType::revision
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterSingletonType8revision',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterSingletonType:
    """
    Gives a new QQmlPrivate::RegisterSingletonType made by Qt's copy
    constructor: a C++ QQmlPrivate::RegisterSingletonType of its own, which
    Python owns, holding what this one holds.
    """
    return RegisterSingletonType(self)

  def __deepcopy__(self, memo: dict) -> RegisterSingletonType:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterSingletonType whole."""
    return RegisterSingletonType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSingletonType::RegisterSingletonType()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersingletontype.html
    """
    #  QQmlPrivate::RegisterSingletonType::RegisterSingletonType()
    self._noteCreation(RegisterSingletonType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate21RegisterSingletonTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterSingletonType) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSingletonType::RegisterSingletonType(const
    QQmlPrivate::RegisterSingletonType &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersingletontype.html

    Parameters
    ----------

    other : RegisterSingletonType
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterSingletonType, which stays Python's own.
    """
    #  QQmlPrivate::RegisterSingletonType::RegisterSingletonType(const
    #      QQmlPrivate::RegisterSingletonType &other)
    self._noteCreation(RegisterSingletonType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate21RegisterSingletonTypeC1ERKS0_',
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
