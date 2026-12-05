"""
QQmlPrivate::RegisterSequentialContainerAndRevisions binding of the Qt C++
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


class RegisterSequentialContainerAndRevisions(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterSequentialContainerAndRevisions:
  a plain Python object standing in front of one C++
  QQmlPrivate::RegisterSequentialContainerAndRevisions.

  C++ hands a QQmlPrivate::RegisterSequentialContainerAndRevisions around as
  a copy, so every C++ QQmlPrivate::RegisterSequentialContainerAndRevisions
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterSequentialContainerAndRevisions
  yet. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QQmlPrivate::RegisterSequentialContainerAndRevisions that
  Python can read are attributes, 7 in all: 'structVersion', 'uri',
  'version', 'classInfoMetaObject', 'typeId', 'metaSequence', 'qmlTypeIds';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterSequentialContainerAndRevisions::
    ~RegisterSequentialContainerAndRevisions()': the destructor: Python
    removes its C++ QQmlPrivate::RegisterSequentialContainerAndRevisions by
    it, and has no other use for it.
  - Qt's 'writes the data member QList<int> *
    QQmlPrivate::RegisterSequentialContainerAndRevisions::qmlTypeIds': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterSequentialContainerAndRevisions is created
    at the first use, not by
    'QQmlPrivate::RegisterSequentialContainerAndRevisions(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterSequentialContainerAndRevisions
    back gives a copy the ritual made for Python, in a new cute
    QQmlPrivate::RegisterSequentialContainerAndRevisions.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterSequentialContainerAndRevisions'

  #  Qt's '~QQmlPrivate::RegisterSequentialContainerAndRevisions()'. Naming
  #  it makes this a value class: Python owns every C++
  #  QQmlPrivate::RegisterSequentialContainerAndRevisions behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN11QQmlPrivate39RegisterSequentialContainerAndRevisionsD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QQmlPrivate::RegisterSequentialContainerAndRevisions, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  structVersion = Field()
  uri = Field()
  version = Field()
  classInfoMetaObject = Field()
  typeId = Field()
  metaSequence = Field()
  qmlTypeIds = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterSequentialContainerAndRevisions::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::
    #      structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions1'
        '3structVersion',
    )

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterSequentialContainerAndRevisions::uri'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions3'
        'uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSequentialContainerAndRevisions::version' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlPrivate::RegisterSequentialContainerAndRevisions. It
    keeps this object alive while it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions7'
        'version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @classInfoMetaObject.GET
  def _getClassInfoMetaObject(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSequentialContainerAndRevisions::classInfoMetaObject'.
    """
    #  reads the data member const QMetaObject *
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::
    #      classInfoMetaObject
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions1'
        '9classInfoMetaObject',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QQmlPrivate::RegisterSequentialContainerAndRevisions::typeId' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQmlPrivate::RegisterSequentialContainerAndRevisions. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMetaType
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::typeId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions6'
        'typeId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @metaSequence.GET
  def _getMetaSequence(self) -> QMetaSequence:
    """
    Reads Qt's data member 'QMetaSequence
    QQmlPrivate::RegisterSequentialContainerAndRevisions::metaSequence' in
    place: what it gives stands for the member itself, and a change made
    through it changes this
    QQmlPrivate::RegisterSequentialContainerAndRevisions. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaSequence
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::metaSequence
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions1'
        '2metaSequence',
    )
    from ..QtCore import QMetaSequence
    return QMetaSequence._cuteInside(address, self)

  @qmlTypeIds.GET
  def _getQmlTypeIds(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<int> *
    QQmlPrivate::RegisterSequentialContainerAndRevisions::qmlTypeIds'.
    """
    #  reads the data member QList<int> *
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::qmlTypeIds
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate39RegisterSequentialContainerAndRevisions1'
        '0qmlTypeIds',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterSequentialContainerAndRevisions::structVersion'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::
    #      structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions1'
        '3structVersion',
        value,
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterSequentialContainerAndRevisions::uri'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions3'
        'uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSequentialContainerAndRevisions::version'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions7'
        'version',
        self._valueOf(value),
    )

  @classInfoMetaObject.SET
  def _setClassInfoMetaObject(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    QQmlPrivate::RegisterSequentialContainerAndRevisions::classInfoMetaObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException(
          'classInfoMetaObject', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::
    #      classInfoMetaObject
    self.uglySide.call(
        'ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions1'
        '9classInfoMetaObject',
        self._addressOf(value, 'QMetaObject'),
    )

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterSequentialContainerAndRevisions::typeId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::typeId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions6'
        'typeId',
        self._valueOf(value),
    )

  @metaSequence.SET
  def _setMetaSequence(self, value: QMetaSequence) -> None:
    """
    Writes Qt's data member 'QMetaSequence
    QQmlPrivate::RegisterSequentialContainerAndRevisions::metaSequence'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaSequence
    if not isinstance(value, QMetaSequence):
      raise TypeException('metaSequence', value, QMetaSequence)
    #  writes the data member QMetaSequence
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions::metaSequence
    self.uglySide.call(
        'ritual_set_11QQmlPrivate39RegisterSequentialContainerAndRevisions1'
        '2metaSequence',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterSequentialContainerAndRevisions:
    """
    Gives a new QQmlPrivate::RegisterSequentialContainerAndRevisions made by
    Qt's copy constructor: a C++
    QQmlPrivate::RegisterSequentialContainerAndRevisions of its own, which
    Python owns, holding what this one holds.
    """
    return RegisterSequentialContainerAndRevisions(self)

  def __deepcopy__(self, memo: dict) -> RegisterSequentialContainerAndRevisions:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterSequentialContainerAndRevisions whole."""
    return RegisterSequentialContainerAndRevisions(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSequentialContainerAndRevisions::
    RegisterSequentialContainerAndRevisions()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersequentialcontainerandrevisions.html
    """
    #  QQmlPrivate::RegisterSequentialContainerAndRevisions::
    #      RegisterSequentialContainerAndRevisions()
    self._noteCreation(
        RegisterSequentialContainerAndRevisions, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN11QQmlPrivate39RegisterSequentialContainerAndRevision'
            'sC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: RegisterSequentialContainerAndRevisions) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSequentialContainerAndRevisions::
    RegisterSequentialContainerAndRevisions(const
    QQmlPrivate::RegisterSequentialContainerAndRevisions &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersequentialcontainerandrevisions.html

    Parameters
    ----------

    other : RegisterSequentialContainerAndRevisions
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterSequentialContainerAndRevisions, which stays
      Python's own.
    """
    #  QQmlPrivate::RegisterSequentialContainerAndRevisions::
    #      RegisterSequentialContainerAndRevisions(const
    #      QQmlPrivate::RegisterSequentialContainerAndRevisions &other)
    self._noteCreation(
        RegisterSequentialContainerAndRevisions, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN11QQmlPrivate39RegisterSequentialContainerAndRevision'
            'sC1ERKS0_',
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
