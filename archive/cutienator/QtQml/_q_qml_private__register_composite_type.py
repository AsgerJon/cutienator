"""
QQmlPrivate::RegisterCompositeType binding of the Qt C++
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


class RegisterCompositeType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterCompositeType: a plain Python
  object standing in front of one C++ QQmlPrivate::RegisterCompositeType.

  C++ hands a QQmlPrivate::RegisterCompositeType around as a copy, so every
  C++ QQmlPrivate::RegisterCompositeType behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterCompositeType yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterCompositeType that Python can read are attributes, 5
  in all: 'structVersion', 'url', 'uri', 'version', 'typeName'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterCompositeType::~RegisterCompositeType()': the
    destructor: Python removes its C++ QQmlPrivate::RegisterCompositeType by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterCompositeType is created at the first use,
    not by 'QQmlPrivate::RegisterCompositeType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterCompositeType back gives a copy
    the ritual made for Python, in a new cute
    QQmlPrivate::RegisterCompositeType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterCompositeType'

  #  Qt's '~QQmlPrivate::RegisterCompositeType()'. Naming it makes this a
  #  value class: Python owns every C++ QQmlPrivate::RegisterCompositeType
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate21RegisterCompositeTypeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterCompositeType, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  structVersion = Field()
  url = Field()
  uri = Field()
  version = Field()
  typeName = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.GET
  def _getStructVersion(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::RegisterCompositeType::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterCompositeType::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterCompositeType13structVersion',
    )

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlPrivate::RegisterCompositeType::url' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlPrivate::RegisterCompositeType. It keeps this
    object alive while it is held.
    """
    #  reads the data member QUrl QQmlPrivate::RegisterCompositeType::url
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterCompositeType3url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeType::uri'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterCompositeType::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterCompositeType3uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterCompositeType::version' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterCompositeType. It keeps this object alive while it
    is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterCompositeType::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterCompositeType7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @typeName.GET
  def _getTypeName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeType::typeName'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterCompositeType::typeName
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate21RegisterCompositeType8typeName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterCompositeType::structVersion'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterCompositeType::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterCompositeType13structVersion',
        value,
    )

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlPrivate::RegisterCompositeType::url'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl QQmlPrivate::RegisterCompositeType::url
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterCompositeType3url',
        self._valueOf(value),
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeType::uri'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterCompositeType::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterCompositeType3uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterCompositeType::version'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterCompositeType::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterCompositeType7version',
        self._valueOf(value),
    )

  @typeName.SET
  def _setTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeType::typeName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeName', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterCompositeType::typeName
    self.uglySide.call(
        'ritual_set_11QQmlPrivate21RegisterCompositeType8typeName',
        self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterCompositeType:
    """
    Gives a new QQmlPrivate::RegisterCompositeType made by Qt's copy
    constructor: a C++ QQmlPrivate::RegisterCompositeType of its own, which
    Python owns, holding what this one holds.
    """
    return RegisterCompositeType(self)

  def __deepcopy__(self, memo: dict) -> RegisterCompositeType:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterCompositeType whole."""
    return RegisterCompositeType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterCompositeType::RegisterCompositeType()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registercompositetype.html
    """
    #  QQmlPrivate::RegisterCompositeType::RegisterCompositeType()
    self._noteCreation(RegisterCompositeType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate21RegisterCompositeTypeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: RegisterCompositeType) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterCompositeType::RegisterCompositeType(const
    QQmlPrivate::RegisterCompositeType &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registercompositetype.html

    Parameters
    ----------

    other : RegisterCompositeType
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterCompositeType, which stays Python's own.
    """
    #  QQmlPrivate::RegisterCompositeType::RegisterCompositeType(const
    #      QQmlPrivate::RegisterCompositeType &other)
    self._noteCreation(RegisterCompositeType, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate21RegisterCompositeTypeC1ERKS0_',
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
