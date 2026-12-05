"""
QQmlPrivate::RegisterSequentialContainer binding of the Qt C++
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


class RegisterSequentialContainer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterSequentialContainer: a plain
  Python object standing in front of one C++
  QQmlPrivate::RegisterSequentialContainer.

  C++ hands a QQmlPrivate::RegisterSequentialContainer around as a copy, so
  every C++ QQmlPrivate::RegisterSequentialContainer behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterSequentialContainer yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterSequentialContainer that Python can read are
  attributes, 7 in all: 'structVersion', 'uri', 'version', 'typeName',
  'typeId', 'metaSequence', 'revision'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPrivate::RegisterSequentialContainer::~RegisterSequentialContainer(
    )': the destructor: Python removes its C++
    QQmlPrivate::RegisterSequentialContainer by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterSequentialContainer is created at the first
    use, not by 'QQmlPrivate::RegisterSequentialContainer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterSequentialContainer back gives a
    copy the ritual made for Python, in a new cute
    QQmlPrivate::RegisterSequentialContainer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterSequentialContainer'

  #  Qt's '~QQmlPrivate::RegisterSequentialContainer()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QQmlPrivate::RegisterSequentialContainer behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN11QQmlPrivate27RegisterSequentialContainerD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterSequentialContainer, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  structVersion = Field()
  uri = Field()
  version = Field()
  typeName = Field()
  typeId = Field()
  metaSequence = Field()
  revision = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterSequentialContainer::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterSequentialContainer::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate27RegisterSequentialContainer13structVersi'
        'on',
    )

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterSequentialContainer::uri'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterSequentialContainer::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate27RegisterSequentialContainer3uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSequentialContainer::version' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlPrivate::RegisterSequentialContainer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterSequentialContainer::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate27RegisterSequentialContainer7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @typeName.GET
  def _getTypeName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterSequentialContainer::typeName'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterSequentialContainer::typeName
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate27RegisterSequentialContainer8typeName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType
    QQmlPrivate::RegisterSequentialContainer::typeId' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterSequentialContainer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMetaType
    #      QQmlPrivate::RegisterSequentialContainer::typeId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate27RegisterSequentialContainer6typeId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @metaSequence.GET
  def _getMetaSequence(self) -> QMetaSequence:
    """
    Reads Qt's data member 'QMetaSequence
    QQmlPrivate::RegisterSequentialContainer::metaSequence' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlPrivate::RegisterSequentialContainer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QMetaSequence
    #      QQmlPrivate::RegisterSequentialContainer::metaSequence
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate27RegisterSequentialContainer12metaSequenc'
        'e',
    )
    from ..QtCore import QMetaSequence
    return QMetaSequence._cuteInside(address, self)

  @revision.GET
  def _getRevision(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSequentialContainer::revision' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlPrivate::RegisterSequentialContainer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterSequentialContainer::revision
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate27RegisterSequentialContainer8revision',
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
    QQmlPrivate::RegisterSequentialContainer::structVersion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterSequentialContainer::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate27RegisterSequentialContainer13structVersi'
        'on',
        value,
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterSequentialContainer::uri'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterSequentialContainer::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate27RegisterSequentialContainer3uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSequentialContainer::version'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterSequentialContainer::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate27RegisterSequentialContainer7version',
        self._valueOf(value),
    )

  @typeName.SET
  def _setTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterSequentialContainer::typeName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeName', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterSequentialContainer::typeName
    self.uglySide.call(
        'ritual_set_11QQmlPrivate27RegisterSequentialContainer8typeName',
        self._bytesOf(value),
    )

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterSequentialContainer::typeId'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterSequentialContainer::typeId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate27RegisterSequentialContainer6typeId',
        self._valueOf(value),
    )

  @metaSequence.SET
  def _setMetaSequence(self, value: QMetaSequence) -> None:
    """
    Writes Qt's data member 'QMetaSequence
    QQmlPrivate::RegisterSequentialContainer::metaSequence'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaSequence
    if not isinstance(value, QMetaSequence):
      raise TypeException('metaSequence', value, QMetaSequence)
    #  writes the data member QMetaSequence
    #      QQmlPrivate::RegisterSequentialContainer::metaSequence
    self.uglySide.call(
        'ritual_set_11QQmlPrivate27RegisterSequentialContainer12metaSequenc'
        'e',
        self._valueOf(value),
    )

  @revision.SET
  def _setRevision(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterSequentialContainer::revision'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('revision', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterSequentialContainer::revision
    self.uglySide.call(
        'ritual_set_11QQmlPrivate27RegisterSequentialContainer8revision',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterSequentialContainer:
    """
    Gives a new QQmlPrivate::RegisterSequentialContainer made by Qt's copy
    constructor: a C++ QQmlPrivate::RegisterSequentialContainer of its own,
    which Python owns, holding what this one holds.
    """
    return RegisterSequentialContainer(self)

  def __deepcopy__(self, memo: dict) -> RegisterSequentialContainer:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterSequentialContainer whole."""
    return RegisterSequentialContainer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSequentialContainer::RegisterSequentialContainer(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersequentialcontainer.html
    """
    #  QQmlPrivate::RegisterSequentialContainer::
    #      RegisterSequentialContainer()
    self._noteCreation(RegisterSequentialContainer, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate27RegisterSequentialContainerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterSequentialContainer) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterSequentialContainer::RegisterSequentialContainer(
    const QQmlPrivate::RegisterSequentialContainer &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registersequentialcontainer.html

    Parameters
    ----------

    other : RegisterSequentialContainer
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterSequentialContainer, which stays Python's own.
    """
    #  QQmlPrivate::RegisterSequentialContainer::
    #      RegisterSequentialContainer(const
    #      QQmlPrivate::RegisterSequentialContainer &other)
    self._noteCreation(RegisterSequentialContainer, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate27RegisterSequentialContainerC1ERKS0_',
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
