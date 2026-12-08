"""
QQmlPrivate::RegisterCompositeSingletonType binding of the Qt C++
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


class RegisterCompositeSingletonType(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::RegisterCompositeSingletonType: a plain
  Python object standing in front of one C++
  QQmlPrivate::RegisterCompositeSingletonType.

  C++ hands a QQmlPrivate::RegisterCompositeSingletonType around as a copy,
  so every C++ QQmlPrivate::RegisterCompositeSingletonType behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::RegisterCompositeSingletonType yet. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::RegisterCompositeSingletonType that Python can read are
  attributes, 5 in all: 'structVersion', 'url', 'uri', 'version', 'typeName';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::RegisterCompositeSingletonType::
    ~RegisterCompositeSingletonType()': the destructor: Python removes its
    C++ QQmlPrivate::RegisterCompositeSingletonType by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQmlPrivate::RegisterCompositeSingletonType is created at the
    first use, not by 'QQmlPrivate::RegisterCompositeSingletonType(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::RegisterCompositeSingletonType back
    gives a copy the ritual made for Python, in a new cute
    QQmlPrivate::RegisterCompositeSingletonType.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::RegisterCompositeSingletonType'

  #  Qt's '~QQmlPrivate::RegisterCompositeSingletonType()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QQmlPrivate::RegisterCompositeSingletonType behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN11QQmlPrivate30RegisterCompositeSingletonTypeD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::RegisterCompositeSingletonType,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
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
    QQmlPrivate::RegisterCompositeSingletonType::structVersion'.
    """
    #  reads the data member int
    #      QQmlPrivate::RegisterCompositeSingletonType::structVersion
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate30RegisterCompositeSingletonType13structVe'
        'rsion',
    )

  @url.GET
  def _getUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl
    QQmlPrivate::RegisterCompositeSingletonType::url' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlPrivate::RegisterCompositeSingletonType. It keeps this object alive
    while it is held.
    """
    #  reads the data member QUrl
    #      QQmlPrivate::RegisterCompositeSingletonType::url
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate30RegisterCompositeSingletonType3url',
    )
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @uri.GET
  def _getUri(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeSingletonType::uri'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterCompositeSingletonType::uri
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate30RegisterCompositeSingletonType3uri',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterCompositeSingletonType::version' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlPrivate::RegisterCompositeSingletonType. It keeps this object
    alive while it is held.
    """
    #  reads the data member QTypeRevision
    #      QQmlPrivate::RegisterCompositeSingletonType::version
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate30RegisterCompositeSingletonType7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @typeName.GET
  def _getTypeName(self) -> Optional[str]:
    """
    Reads Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeSingletonType::typeName'.
    """
    #  reads the data member const char *
    #      QQmlPrivate::RegisterCompositeSingletonType::typeName
    chars = self.uglySide.call(
        'ritual_get_11QQmlPrivate30RegisterCompositeSingletonType8typeName',
    )
    return None if not chars else ctypes.string_at(chars).decode()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @structVersion.SET
  def _setStructVersion(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::RegisterCompositeSingletonType::structVersion'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('structVersion', value, int)
    #  writes the data member int
    #      QQmlPrivate::RegisterCompositeSingletonType::structVersion
    self.uglySide.call(
        'ritual_set_11QQmlPrivate30RegisterCompositeSingletonType13structVe'
        'rsion',
        value,
    )

  @url.SET
  def _setUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl
    QQmlPrivate::RegisterCompositeSingletonType::url'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('url', value, QUrl)
    #  writes the data member QUrl
    #      QQmlPrivate::RegisterCompositeSingletonType::url
    self.uglySide.call(
        'ritual_set_11QQmlPrivate30RegisterCompositeSingletonType3url',
        self._valueOf(value),
    )

  @uri.SET
  def _setUri(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeSingletonType::uri'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('uri', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterCompositeSingletonType::uri
    self.uglySide.call(
        'ritual_set_11QQmlPrivate30RegisterCompositeSingletonType3uri',
        self._bytesOf(value),
    )

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlPrivate::RegisterCompositeSingletonType::version'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlPrivate::RegisterCompositeSingletonType::version
    self.uglySide.call(
        'ritual_set_11QQmlPrivate30RegisterCompositeSingletonType7version',
        self._valueOf(value),
    )

  @typeName.SET
  def _setTypeName(self, value: str) -> None:
    """
    Writes Qt's data member 'const char *
    QQmlPrivate::RegisterCompositeSingletonType::typeName'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeName', value, str)
    #  writes the data member const char *
    #      QQmlPrivate::RegisterCompositeSingletonType::typeName
    self.uglySide.call(
        'ritual_set_11QQmlPrivate30RegisterCompositeSingletonType8typeName',
        self._bytesOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> RegisterCompositeSingletonType:
    """
    Gives a new QQmlPrivate::RegisterCompositeSingletonType made by Qt's copy
    constructor: a C++ QQmlPrivate::RegisterCompositeSingletonType of its
    own, which Python owns, holding what this one holds.
    """
    return RegisterCompositeSingletonType(self)

  def __deepcopy__(self, memo: dict) -> RegisterCompositeSingletonType:
    """As '__copy__': C++ copies a QQmlPrivate::RegisterCompositeSingletonType whole."""
    return RegisterCompositeSingletonType(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterCompositeSingletonType::
    RegisterCompositeSingletonType()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registercompositesingletontype.html
    """
    #  QQmlPrivate::RegisterCompositeSingletonType::
    #      RegisterCompositeSingletonType()
    self._noteCreation(
        RegisterCompositeSingletonType, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN11QQmlPrivate30RegisterCompositeSingletonTypeC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: RegisterCompositeSingletonType) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::RegisterCompositeSingletonType::
    RegisterCompositeSingletonType(const
    QQmlPrivate::RegisterCompositeSingletonType &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-registercompositesingletontype.html

    Parameters
    ----------

    other : RegisterCompositeSingletonType
      Passed on as a value: Qt reads the C++
      QQmlPrivate::RegisterCompositeSingletonType, which stays Python's own.
    """
    #  QQmlPrivate::RegisterCompositeSingletonType::
    #      RegisterCompositeSingletonType(const
    #      QQmlPrivate::RegisterCompositeSingletonType &other)
    self._noteCreation(
        RegisterCompositeSingletonType, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN11QQmlPrivate30RegisterCompositeSingletonTypeC1ERKS0_',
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
