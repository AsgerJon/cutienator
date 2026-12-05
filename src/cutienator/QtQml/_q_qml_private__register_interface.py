"""
QQmlPrivate::RegisterInterface binding of the Qt C++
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


class RegisterInterface(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterInterface: a plain Python object
  standing in front of one C++ QQmlPrivate::RegisterInterface.

  C++ hands a QQmlPrivate::RegisterInterface around as a copy, so every C++
  QQmlPrivate::RegisterInterface behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterInterface yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterInterface that Python can read are attributes, 6 in
  all: 'structVersion', 'typeId', 'listId', 'iid', 'uri', 'version'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterInterface::~RegisterInterface()': the
    destructor: Python removes its C++ QQmlPrivate::RegisterInterface by it,
    and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterInterface is created at the first use, not
    by 'QQmlPrivate::RegisterInterface(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterInterface back gives a copy the
    ritual made for Python, in a new cute QQmlPrivate::RegisterInterface.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterInterface'

  #  Qt's '~QQmlPrivate::RegisterInterface()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPrivate::RegisterInterface behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate17RegisterInterfaceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterInterface, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  structVersion = Field()
  typeId = Field()
  listId = Field()
  iid = Field()
  uri = Field()
  version = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterInterface::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterInterface::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate17RegisterInterface13structVersion',
    )

  @typeId.GET
  def _getTypeId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlPrivate::RegisterInterface::typeId'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPrivate::RegisterInterface. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaType QQmlPrivate::RegisterInterface::typeId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate17RegisterInterface6typeId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @listId.GET
  def _getListId(self) -> QMetaType:
    """
    Reads Qt's data member 'QMetaType QQmlPrivate::RegisterInterface::listId'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPrivate::RegisterInterface. It keeps this
    object alive while it is held.
    """
    #  reads the data member QMetaType QQmlPrivate::RegisterInterface::listId
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate17RegisterInterface6listId',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteInside(address, self)

  @iid.GET
  def _getIid(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterInterface::iid'.
    """
    #  reads the data member const char * QQmlPrivate::RegisterInterface::iid
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate17RegisterInterface3iid',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterInterface::uri'.
    """
    #  reads the data member const char * QQmlPrivate::RegisterInterface::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate17RegisterInterface3uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterInterface::version' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterInterface. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterInterface::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate17RegisterInterface7version',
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
    QQmlPrivate::RegisterInterface::structVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterInterface::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate17RegisterInterface13structVersion', value,
    )

  @typeId.SET
  def _setTypeId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterInterface::typeId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('typeId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterInterface::typeId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate17RegisterInterface6typeId',
        self._valueOf(value),
    )

  @listId.SET
  def _setListId(self, value: QMetaType) -> None:
    """
    Writes Qt's data member 'QMetaType
    QQmlPrivate::RegisterInterface::listId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QMetaType
    if not isinstance(value, QMetaType):
      raise TypeException('listId', value, QMetaType)
    #  writes the data member QMetaType
    #      QQmlPrivate::RegisterInterface::listId
    self.uglySide.call(
        'ritual_set_11QQmlPrivate17RegisterInterface6listId',
        self._valueOf(value),
    )

  @iid.SET
  def _setIid(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterInterface::iid'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('iid', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterInterface::iid
    self.uglySide.call(
        'ritual_set_11QQmlPrivate17RegisterInterface3iid',
        self._bytesOf(value),
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterInterface::uri'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterInterface::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate17RegisterInterface3uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterInterface::version'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterInterface::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate17RegisterInterface7version',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterInterface:
    """
    Gives a new QQmlPrivate::RegisterInterface made by Qt's copy constructor:
    a C++ QQmlPrivate::RegisterInterface of its own, which Python owns,
    holding what this one holds.
    """
    return RegisterInterface(self)

  def __deepcopy__(self, memo: dict) -> RegisterInterface:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterInterface whole."""
    return RegisterInterface(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterInterface::RegisterInterface()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registerinterface.html
    """
    #  QQmlPrivate::RegisterInterface::RegisterInterface()
    self._noteCreation(RegisterInterface, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate17RegisterInterfaceC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterInterface) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterInterface::RegisterInterface(const
    QQmlPrivate::RegisterInterface &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registerinterface.html

    Parameters
    ----------

    other : RegisterInterface
      Passed on as a value: Qt reads the C++ QQmlPrivate::RegisterInterface,
      which stays Python's own.
    """
    #  QQmlPrivate::RegisterInterface::RegisterInterface(const
    #      QQmlPrivate::RegisterInterface &other)
    self._noteCreation(RegisterInterface, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate17RegisterInterfaceC1ERKS0_',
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
