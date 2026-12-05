"""
QtFontFoundry binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfontdatabase_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QtFontFoundry to be private: it declares the class in a header it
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
from . import QtFontStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QtFontFoundry(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtFontFoundry: a plain Python object standing in
  front of one C++ QtFontFoundry.

  C++ hands a QtFontFoundry around as a copy, so every C++ QtFontFoundry
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtFontFoundry that has a ritual and that Python can
  call so far, 1 name in all: 'style'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QtFontFoundry that Python can read
  are attributes, 3 in all: 'name', 'count', 'styles'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtFontFoundry::~QtFontFoundry()': the destructor: Python removes
    its C++ QtFontFoundry by it, and has no other use for it.
  - Qt's 'writes the data member QtFontStyle ** QtFontFoundry::styles': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QtFontFoundry is created at the first use, not by
    'QtFontFoundry(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtFontFoundry back gives a copy the ritual made for
    Python, in a new cute QtFontFoundry.
  """

  #  The enums Qt writes inside QtFontFoundry, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class StyleRetrievalFlags(CuteNum):
    """
    The enum 'QtFontFoundry::StyleRetrievalFlags' of Qt, with the 4 names Qt
    gives in it.
    """

    NoRetrievalFlags = Kee[int](0)
    AddWhenMissing = Kee[int](1)
    MatchAllProperties = Kee[int](2)
    AllRetrievalFlags = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtFontFoundry'

  #  What C++ makes a QtFontFoundry of, unasked, where a QtFontFoundry is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QtFontFoundry is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~QtFontFoundry()'. Naming it makes this a value class: Python owns
  #  every C++ QtFontFoundry behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QtFontFoundryD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtFontFoundry, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  name = Field()
  count = Field()
  styles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QtFontFoundry::name'.
    """
    #  reads the data member QString QtFontFoundry::name
    return self.uglySide.call('ritual_get_13QtFontFoundry4name')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'int QtFontFoundry::count'.
    """
    #  reads the data member int QtFontFoundry::count
    return self.uglySide.call('ritual_get_13QtFontFoundry5count')

  @styles.GET
  def _getStyles(self) -> Optional[int]:
    """
    Reads Qt's data member 'QtFontStyle ** QtFontFoundry::styles'.
    """
    #  reads the data member QtFontStyle ** QtFontFoundry::styles
    return self.uglySide.call('ritual_get_13QtFontFoundry6styles')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QtFontFoundry::name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QtFontFoundry::name
    self.uglySide.call('ritual_set_13QtFontFoundry4name', value)

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QtFontFoundry::count'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member int QtFontFoundry::count
    self.uglySide.call('ritual_set_13QtFontFoundry5count', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QtFontFoundry:
    """
    Gives a new QtFontFoundry made by Qt's copy constructor: a C++
    QtFontFoundry of its own, which Python owns, holding what this one holds.
    """
    return QtFontFoundry(self)

  def __deepcopy__(self, memo: dict) -> QtFontFoundry:
    """As '__copy__': C++ copies a QtFontFoundry whole."""
    return QtFontFoundry(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, n: str) -> None:
    """
    Notes what was given, for Qt's 'QtFontFoundry::QtFontFoundry(const
    QString &n)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontfoundry.html#QtFontFoundry

    Parameters
    ----------

    n : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QtFontFoundry::QtFontFoundry(const QString &n)
    self._noteCreation(QtFontFoundry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QtFontFoundryC1ERK7QString', n,
    ))

  @overload(THIS)
  def __init__(self, other: QtFontFoundry) -> None:
    """
    Notes what was given, for Qt's 'QtFontFoundry::QtFontFoundry(const
    QtFontFoundry &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtfontfoundry.html#QtFontFoundry

    Parameters
    ----------

    other : QtFontFoundry
      Passed on as a value: Qt reads the C++ QtFontFoundry, which stays
      Python's own.
    """
    #  QtFontFoundry::QtFontFoundry(const QtFontFoundry &other)
    self._noteCreation(QtFontFoundry, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QtFontFoundryC1ERKS_', self._valueOf(other),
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

  @overload(QtFontStyle.Key)
  @overload(QtFontStyle.Key, str)
  @overload(QtFontStyle.Key, str, StyleRetrievalFlags)
  def style(
      self,
      key: QtFontStyle.Key,
      styleName: str = '',
      flags: StyleRetrievalFlags = StyleRetrievalFlags.NoRetrievalFlags,
  ) -> Optional[QtFontStyle]:
    """
    Calls Qt's 'QtFontStyle *QtFontFoundry::style(const QtFontStyle::Key &a0,
    const QString &a1, StyleRetrievalFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qtfontfoundry.html#style

    Parameters
    ----------

    key : QtFontStyle.Key
      Passed on as a value: Qt reads the C++ QtFontStyle::Key, which stays
      Python's own.

    styleName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    flags : StyleRetrievalFlags
      Passed on as its number. May be left out, as in Qt: it is then
      StyleRetrievalFlags.NoRetrievalFlags.

    Returns
    -------

    Optional[QtFontStyle]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtFontStyle *QtFontFoundry::style(const QtFontStyle::Key &a0, const
    #      QString &a1, StyleRetrievalFlags flags)
    address = self.uglySide.call(
        'ritual_ZN13QtFontFoundry5styleERKN11QtFontStyle3KeyERK7QStringNS_1'
        '9StyleRetrievalFlagsE',
        self._valueOf(key), styleName, flags.value,
    )
    return QtFontStyle._cuteAt(address)
