"""
QQmlPrivate::RegisterSingletonTypeAndRevisions binding of the Qt C++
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


class RegisterSingletonTypeAndRevisions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterSingletonTypeAndRevisions: a
  plain Python object standing in front of one C++
  QQmlPrivate::RegisterSingletonTypeAndRevisions.

  C++ hands a QQmlPrivate::RegisterSingletonTypeAndRevisions around as a
  copy, so every C++ QQmlPrivate::RegisterSingletonTypeAndRevisions behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterSingletonTypeAndRevisions yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQmlPrivate::RegisterSingletonTypeAndRevisions that Python can read
  are attributes, 9 in all: 'structVersion', 'uri', 'version',
  'instanceMetaObject', 'classInfoMetaObject', 'typeId',
  'extensionObjectCreate', 'extensionMetaObject', 'qmlTypeIds'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterSingletonTypeAndRevisions::
    ~RegisterSingletonTypeAndRevisions()': the destructor: Python removes its
    C++ QQmlPrivate::RegisterSingletonTypeAndRevisions by it, and has no
    other use for it.
  - Qt's 'writes the data member QObject *(*)(QObject *)
    QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionObjectCreate': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QList<int> *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::qmlTypeIds': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterSingletonTypeAndRevisions is created at the
    first use, not by 'QQmlPrivate::RegisterSingletonTypeAndRevisions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterSingletonTypeAndRevisions back
    gives a copy the ritual made for Python, in a new cute
    QQmlPrivate::RegisterSingletonTypeAndRevisions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterSingletonTypeAndRevisions'

  #  Qt's '~QQmlPrivate::RegisterSingletonTypeAndRevisions()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QQmlPrivate::RegisterSingletonTypeAndRevisions behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN11QQmlPrivate33RegisterSingletonTypeAndRevisionsD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterSingletonTypeAndRevisions,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  structVersion = Field()
  uri = Field()
  version = Field()
  instanceMetaObject = Field()
  classInfoMetaObject = Field()
  typeId = Field()
  extensionObjectCreate = Field()
  extensionMetaObject = Field()
  qmlTypeIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterSingletonTypeAndRevisions::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions13struc'
        'tVersion',
    )

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::uri'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions3uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSingletonTypeAndRevisions::version' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlPrivate::RegisterSingletonTypeAndRevisions. It keeps
    this object alive while it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions7versio'
        'n',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @instanceMetaObject.GET
  def _getInstanceMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::instanceMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::instanceMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions18insta'
        'nceMetaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @classInfoMetaObject.GET
  def _getClassInfoMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::classInfoMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::
    #      classInfoMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions19class'
        'InfoMetaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QQmlPrivate::RegisterSingletonTypeAndRevisions::typeId' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlPrivate::RegisterSingletonTypeAndRevisions. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMetaType
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::typeId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions6typeId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @extensionObjectCreate.GET
  def _getExtensionObjectCreate(self) -> Optional[int]:
    """
    Reads Qt's data member 'QObject *(*)(QObject *)
    QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionObjectCreate'.
    """
    #  reads the data member QObject *(*)(QObject *)
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::
    #      extensionObjectCreate
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions21exten'
        'sionObjectCreate',
    )

  @extensionMetaObject.GET
  def _getExtensionMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::
    #      extensionMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions19exten'
        'sionMetaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @qmlTypeIds.GET
  def _getQmlTypeIds(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<int> *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::qmlTypeIds'.
    """
    #  reads the data member QList<int> *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::qmlTypeIds
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate33RegisterSingletonTypeAndRevisions10qmlTy'
        'peIds',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterSingletonTypeAndRevisions::structVersion'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions13struc'
        'tVersion',
        value,
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::uri'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions3uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSingletonTypeAndRevisions::version'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions7versio'
        'n',
        self._valueOf(value),
    )

  @instanceMetaObject.SET
  def _setInstanceMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::instanceMetaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('instanceMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::instanceMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions18insta'
        'nceMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @classInfoMetaObject.SET
  def _setClassInfoMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::classInfoMetaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'classInfoMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::
    #      classInfoMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions19class'
        'InfoMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterSingletonTypeAndRevisions::typeId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::typeId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions6typeId',
        self._valueOf(value),
    )

  @extensionMetaObject.SET
  def _setExtensionMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSingletonTypeAndRevisions::extensionMetaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'extensionMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions::
    #      extensionMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate33RegisterSingletonTypeAndRevisions19exten'
        'sionMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterSingletonTypeAndRevisions:
    """
    Gives a new QQmlPrivate::RegisterSingletonTypeAndRevisions made by Qt's
    copy constructor: a C++ QQmlPrivate::RegisterSingletonTypeAndRevisions of
    its own, which Python owns, holding what this one holds.
    """
    return RegisterSingletonTypeAndRevisions(self)

  def __deepcopy__(self, memo: dict) -> RegisterSingletonTypeAndRevisions:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterSingletonTypeAndRevisions whole."""
    return RegisterSingletonTypeAndRevisions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSingletonTypeAndRevisions::
    RegisterSingletonTypeAndRevisions()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersingletontypeandrevisions.html
    """
    #  QQmlPrivate::RegisterSingletonTypeAndRevisions::
    #      RegisterSingletonTypeAndRevisions()
    self._noteCreation(
        RegisterSingletonTypeAndRevisions, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN11QQmlPrivate33RegisterSingletonTypeAndRevisionsC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: RegisterSingletonTypeAndRevisions) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSingletonTypeAndRevisions::
    RegisterSingletonTypeAndRevisions(const
    QQmlPrivate::RegisterSingletonTypeAndRevisions &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersingletontypeandrevisions.html

    Parameters
    ----------

    other : RegisterSingletonTypeAndRevisions
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterSingletonTypeAndRevisions, which stays Python's
      own.
    """
    #  QQmlPrivate::RegisterSingletonTypeAndRevisions::
    #      RegisterSingletonTypeAndRevisions(const
    #      QQmlPrivate::RegisterSingletonTypeAndRevisions &other)
    self._noteCreation(
        RegisterSingletonTypeAndRevisions, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN11QQmlPrivate33RegisterSingletonTypeAndRevisionsC1ERK'
            'S0_',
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
