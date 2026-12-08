"""
QtFontFamily binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtFontFamily to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from ..QtCore import QStringList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QtFontFoundry


class QtFontFamily(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtFontFamily: a plain Python object standing in front
  of one C++ QtFontFamily.

  C++ hands a QtFontFamily around as a copy, so every C++ QtFontFamily behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtFontFamily that has a ritual and that Python can
  call so far, 3 names in all: 'matchesFamilyName', 'foundry',
  'ensurePopulated'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QtFontFamily that Python can read are attributes,
  7 in all: 'populated', 'fixedPitch', 'colorFont', 'name', 'aliases',
  'count', 'foundries'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtFontFamily::~QtFontFamily()': the destructor: Python removes its
    C++ QtFontFamily by it, and has no other use for it.
  - Qt's 'writes the data member QtFontFoundry ** QtFontFamily::foundries': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtFontFamily is created at the first use, not by
    'QtFontFamily(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtFontFamily back gives a copy the ritual made for
    Python, in a new cute QtFontFamily.
  """

  #  The enums Qt writes inside QtFontFamily, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class WritingSystemStatus(CuteNum):
    """
    The enum 'QtFontFamily::WritingSystemStatus' of Qt, with the 4 names Qt
    gives in it.
    """

    Unknown = Kee[int](0)
    Supported = Kee[int](1)
    UnsupportedFT = Kee[int](2)
    Unsupported = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtFontFamily'

  #  What C++ makes a QtFontFamily of, unasked, where a QtFontFamily is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QtFontFamily is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QtFontFamily()'. Naming it makes this a value class: Python owns
  #  every C++ QtFontFamily behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QtFontFamilyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtFontFamily, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  populated = Field()
  fixedPitch = Field()
  colorFont = Field()
  name = Field()
  aliases = Field()
  count = Field()
  foundries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @populated.GET
  def _getPopulated(self) -> bool:
    """
    Reads Qt's data member 'bool QtFontFamily::populated'.
    """
    #  reads the data member bool QtFontFamily::populated
    return self.uglySide.call('ritual_get_12QtFontFamily9populated')

  @fixedPitch.GET
  def _getFixedPitch(self) -> bool:
    """
    Reads Qt's data member 'bool QtFontFamily::fixedPitch'.
    """
    #  reads the data member bool QtFontFamily::fixedPitch
    return self.uglySide.call('ritual_get_12QtFontFamily10fixedPitch')

  @colorFont.GET
  def _getColorFont(self) -> bool:
    """
    Reads Qt's data member 'bool QtFontFamily::colorFont'.
    """
    #  reads the data member bool QtFontFamily::colorFont
    return self.uglySide.call('ritual_get_12QtFontFamily9colorFont')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QtFontFamily::name'.
    """
    #  reads the data member QString QtFontFamily::name
    return self.uglySide.call('ritual_get_12QtFontFamily4name')

  @aliases.GET
  def _getAliases(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QtFontFamily::aliases' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QtFontFamily. It keeps this object alive while it is held.
    """
    #  reads the data member QStringList QtFontFamily::aliases
    address = self.uglySide.call('ritual_get_12QtFontFamily7aliases')
    return QStringList._cuteInside(address, self)

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QtFontFamily::count'.
    """
    #  reads the data member int QtFontFamily::count
    return self.uglySide.call('ritual_get_12QtFontFamily5count')

  @foundries.GET
  def _getFoundries(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtFontFoundry ** QtFontFamily::foundries'.
    """
    #  reads the data member QtFontFoundry ** QtFontFamily::foundries
    return self.uglySide.call('ritual_get_12QtFontFamily9foundries')

  @overload(str)
  def matchesFamilyName(self, familyName: str) -> bool:
    """
    Calls Qt's 'bool QtFontFamily::matchesFamilyName(const QString
    &familyName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtfontfamily.html#matchesFamilyName

    Parameters
    ----------

    familyName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QtFontFamily::matchesFamilyName(const QString &familyName) const
    return self.uglySide.call(
        'ritual_ZNK12QtFontFamily17matchesFamilyNameERK7QString', familyName,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @populated.SET
  def _setPopulated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtFontFamily::populated'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('populated', value, bool)
    #  writes the data member bool QtFontFamily::populated
    self.uglySide.call('ritual_set_12QtFontFamily9populated', value)

  @fixedPitch.SET
  def _setFixedPitch(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtFontFamily::fixedPitch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fixedPitch', value, bool)
    #  writes the data member bool QtFontFamily::fixedPitch
    self.uglySide.call('ritual_set_12QtFontFamily10fixedPitch', value)

  @colorFont.SET
  def _setColorFont(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtFontFamily::colorFont'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('colorFont', value, bool)
    #  writes the data member bool QtFontFamily::colorFont
    self.uglySide.call('ritual_set_12QtFontFamily9colorFont', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QtFontFamily::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QtFontFamily::name
    self.uglySide.call('ritual_set_12QtFontFamily4name', value)

  @aliases.SET
  def _setAliases(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QtFontFamily::aliases'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('aliases', value, QStringList)
    #  writes the data member QStringList QtFontFamily::aliases
    self.uglySide.call(
        'ritual_set_12QtFontFamily7aliases', self._valueOf(value),
    )

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtFontFamily::count'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QtFontFamily::count
    self.uglySide.call('ritual_set_12QtFontFamily5count', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtFontFamily:
    """
    Gives a new QtFontFamily made by Qt's copy constructor: a C++
    QtFontFamily of its own, which Python owns, holding what this one holds.
    """
    return QtFontFamily(self)

  def __deepcopy__(self, memo: dict) -> QtFontFamily:
    """As '__copy__': C++ copies a QtFontFamily whole."""
    return QtFontFamily(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, n: str) -> None:
    """
    Notes what was given, for Qt's 'QtFontFamily::QtFontFamily(const QString
    &n)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontfamily.html#QtFontFamily

    Parameters
    ----------

    n : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QtFontFamily::QtFontFamily(const QString &n)
    self._noteCreation(QtFontFamily, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QtFontFamilyC1ERK7QString', n,
    ))

  @overload(THIS)
  def __init__(self, other: QtFontFamily) -> None:
    """
    Notes what was given, for Qt's 'QtFontFamily::QtFontFamily(const
    QtFontFamily &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontfamily.html#QtFontFamily

    Parameters
    ----------

    other : QtFontFamily
      Passed on as a value: Qt reads the C++ QtFontFamily, which stays
      Python's own.
    """
    #  QtFontFamily::QtFontFamily(const QtFontFamily &other)
    self._noteCreation(QtFontFamily, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN12QtFontFamilyC1ERKS_', self._valueOf(other),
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

  @overload(str)
  @overload(str, bool)
  def foundry(self, f: str, create: bool = False) -> Optional[QtFontFoundry]:
    """
    Calls Qt's 'QtFontFoundry *QtFontFamily::foundry(const QString &f, bool
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qtfontfamily.html#foundry

    Parameters
    ----------

    f : str
      Passed on as it is: a QString is made of it for the call.

    create : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    Returns
    -------

    Optional[QtFontFoundry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtFontFoundry *QtFontFamily::foundry(const QString &f, bool a1)
    address = self.uglySide.call(
        'ritual_ZN12QtFontFamily7foundryERK7QStringb', f, create,
    )
    from . import QtFontFoundry
    return QtFontFoundry._cuteAt(address)

  def ensurePopulated(self) -> bool:
    """
    Calls Qt's 'bool QtFontFamily::ensurePopulated()'.

    Qt's own words: https://doc.qt.io/qt-6/qtfontfamily.html#ensurePopulated
    """
    #  bool QtFontFamily::ensurePopulated()
    return self.uglySide.call('ritual_ZN12QtFontFamily15ensurePopulatedEv')
