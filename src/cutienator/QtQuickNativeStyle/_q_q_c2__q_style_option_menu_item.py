"""
QQC2::QStyleOptionMenuItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQC2::QStyleOptionMenuItem to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QQC2


class QStyleOptionMenuItem(QQC2.QStyleOption):
  """
  The cute side of Qt's QQC2::QStyleOptionMenuItem: a plain Python object
  standing in front of one C++ QQC2::QStyleOptionMenuItem.

  It is built on the cute 'QQC2::QStyleOption', as Qt's
  QQC2::QStyleOptionMenuItem is built on Qt's QQC2::QStyleOption, and has
  everything that class has.

  C++ hands a QQC2::QStyleOptionMenuItem around as a copy, so every C++
  QQC2::QStyleOptionMenuItem behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQC2::QStyleOptionMenuItem yet. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  QQC2::QStyleOptionMenuItem that Python can read are attributes, 10 in all:
  'menuItemType', 'checkType', 'checked', 'menuHasCheckableItems',
  'menuRect', 'text', 'icon', 'maxIconWidth', 'tabWidth', 'font'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionMenuItem &QQC2::QStyleOptionMenuItem::operator=(const
    QStyleOptionMenuItem &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QQC2::QStyleOptionMenuItem::~QStyleOptionMenuItem()': the
    destructor: Python removes its C++ QQC2::QStyleOptionMenuItem by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQC2::QStyleOptionMenuItem is created at the first use, not by
    'QQC2::QStyleOptionMenuItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQC2::QStyleOptionMenuItem back gives a copy the
    ritual made for Python, in a new cute QQC2::QStyleOptionMenuItem.
  """

  #  The enums Qt writes inside QQC2::QStyleOptionMenuItem, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class CheckType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionMenuItem::CheckType' of Qt, with the 3 names
    Qt gives in it.
    """

    NotCheckable = Kee[int](0)
    Exclusive = Kee[int](1)
    NonExclusive = Kee[int](2)

  class MenuItemType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionMenuItem::MenuItemType' of Qt, with the 8
    names Qt gives in it.
    """

    Normal = Kee[int](0)
    DefaultItem = Kee[int](1)
    Separator = Kee[int](2)
    SubMenu = Kee[int](3)
    Scroller = Kee[int](4)
    TearOff = Kee[int](5)
    Margin = Kee[int](6)
    EmptyArea = Kee[int](7)

  class StyleOptionType(CuteNum):
    """
    The enum 'QQC2::QStyleOptionMenuItem::StyleOptionType' of Qt, with the 1
    names Qt gives in it.
    """

    Type = Kee[int](4)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QQC2::QStyleOptionMenuItem::StyleOptionVersion' of Qt, with the
    1 names Qt gives in it.
    """

    Version = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQC2::QStyleOptionMenuItem'

  #  What C++ makes a QQC2::QStyleOptionMenuItem of, unasked, where a
  #  QQC2::QStyleOptionMenuItem is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQC2::QStyleOptionMenuItem is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QQC2::QStyleOptionMenuItem()'. Naming it makes this a value
  #  class: Python owns every C++ QQC2::QStyleOptionMenuItem behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QQC220QStyleOptionMenuItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQC2::QStyleOptionMenuItem, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  menuItemType = Field()
  checkType = Field()
  checked = Field()
  menuHasCheckableItems = Field()
  menuRect = Field()
  text = Field()
  icon = Field()
  maxIconWidth = Field()
  tabWidth = Field()
  font = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @menuItemType.GET
  def _getMenuItemType(self) -> MenuItemType:
    """
    Reads Qt's data member 'QQC2::QStyleOptionMenuItem::MenuItemType
    QQC2::QStyleOptionMenuItem::menuItemType'.
    """
    #  reads the data member MenuItemType
    #      QQC2::QStyleOptionMenuItem::menuItemType
    return QStyleOptionMenuItem.MenuItemType(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem12menuItemType',
    ))

  @checkType.GET
  def _getCheckType(self) -> CheckType:
    """
    Reads Qt's data member 'QQC2::QStyleOptionMenuItem::CheckType
    QQC2::QStyleOptionMenuItem::checkType'.
    """
    #  reads the data member CheckType QQC2::QStyleOptionMenuItem::checkType
    return QStyleOptionMenuItem.CheckType(self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem9checkType',
    ))

  @checked.GET
  def _getChecked(self) -> bool:
    """
    Reads Qt's data member 'bool QQC2::QStyleOptionMenuItem::checked'.
    """
    #  reads the data member bool QQC2::QStyleOptionMenuItem::checked
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem7checked',
    )

  @menuHasCheckableItems.GET
  def _getMenuHasCheckableItems(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQC2::QStyleOptionMenuItem::menuHasCheckableItems'.
    """
    #  reads the data member bool
    #      QQC2::QStyleOptionMenuItem::menuHasCheckableItems
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem21menuHasCheckableItems',
    )

  @menuRect.GET
  def _getMenuRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QQC2::QStyleOptionMenuItem::menuRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQC2::QStyleOptionMenuItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QQC2::QStyleOptionMenuItem::menuRect
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem8menuRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQC2::QStyleOptionMenuItem::text'.
    """
    #  reads the data member QString QQC2::QStyleOptionMenuItem::text
    return self.uglySide.call('ritual_get_4QQC220QStyleOptionMenuItem4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QQC2::QStyleOptionMenuItem::icon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionMenuItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QIcon QQC2::QStyleOptionMenuItem::icon
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem4icon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @maxIconWidth.GET
  def _getMaxIconWidth(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionMenuItem::maxIconWidth'.
    """
    #  reads the data member int QQC2::QStyleOptionMenuItem::maxIconWidth
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem12maxIconWidth',
    )

  @tabWidth.GET
  def _getTabWidth(self) -> int:
    """
    Reads Qt's data member 'int QQC2::QStyleOptionMenuItem::tabWidth'.
    """
    #  reads the data member int QQC2::QStyleOptionMenuItem::tabWidth
    return self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem8tabWidth',
    )

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQC2::QStyleOptionMenuItem::font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQC2::QStyleOptionMenuItem. It keeps this object alive while
    it is held.
    """
    #  reads the data member QFont QQC2::QStyleOptionMenuItem::font
    address = self.uglySide.call(
        'ritual_get_4QQC220QStyleOptionMenuItem4font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @menuItemType.SET
  def _setMenuItemType(self, value: MenuItemType) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionMenuItem::MenuItemType
    QQC2::QStyleOptionMenuItem::menuItemType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionMenuItem.MenuItemType):
      raise TypeException(
          'menuItemType', value, QStyleOptionMenuItem.MenuItemType)
    #  writes the data member MenuItemType
    #      QQC2::QStyleOptionMenuItem::menuItemType
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem12menuItemType', value.value,
    )

  @checkType.SET
  def _setCheckType(self, value: CheckType) -> None:
    """
    Writes Qt's data member 'QQC2::QStyleOptionMenuItem::CheckType
    QQC2::QStyleOptionMenuItem::checkType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionMenuItem.CheckType):
      raise TypeException('checkType', value, QStyleOptionMenuItem.CheckType)
    #  writes the data member CheckType QQC2::QStyleOptionMenuItem::checkType
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem9checkType', value.value,
    )

  @checked.SET
  def _setChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQC2::QStyleOptionMenuItem::checked'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('checked', value, bool)
    #  writes the data member bool QQC2::QStyleOptionMenuItem::checked
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem7checked', value,
    )

  @menuHasCheckableItems.SET
  def _setMenuHasCheckableItems(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQC2::QStyleOptionMenuItem::menuHasCheckableItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('menuHasCheckableItems', value, bool)
    #  writes the data member bool
    #      QQC2::QStyleOptionMenuItem::menuHasCheckableItems
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem21menuHasCheckableItems',
        value,
    )

  @menuRect.SET
  def _setMenuRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QQC2::QStyleOptionMenuItem::menuRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('menuRect', value, QRect)
    #  writes the data member QRect QQC2::QStyleOptionMenuItem::menuRect
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem8menuRect',
        self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQC2::QStyleOptionMenuItem::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQC2::QStyleOptionMenuItem::text
    self.uglySide.call('ritual_set_4QQC220QStyleOptionMenuItem4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QQC2::QStyleOptionMenuItem::icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QQC2::QStyleOptionMenuItem::icon
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem4icon', self._valueOf(value),
    )

  @maxIconWidth.SET
  def _setMaxIconWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionMenuItem::maxIconWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxIconWidth', value, int)
    #  writes the data member int QQC2::QStyleOptionMenuItem::maxIconWidth
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem12maxIconWidth', value,
    )

  @tabWidth.SET
  def _setTabWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQC2::QStyleOptionMenuItem::tabWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tabWidth', value, int)
    #  writes the data member int QQC2::QStyleOptionMenuItem::tabWidth
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem8tabWidth', value,
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQC2::QStyleOptionMenuItem::font'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QQC2::QStyleOptionMenuItem::font
    self.uglySide.call(
        'ritual_set_4QQC220QStyleOptionMenuItem4font', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionMenuItem:
    """
    Gives a new QQC2::QStyleOptionMenuItem made by Qt's copy constructor: a
    C++ QQC2::QStyleOptionMenuItem of its own, which Python owns, holding
    what this one holds.
    """
    return QStyleOptionMenuItem(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionMenuItem:
    """As '__copy__': C++ copies a QQC2::QStyleOptionMenuItem whole."""
    return QStyleOptionMenuItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionmenuitem.html
    """
    #  QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem()
    self._noteCreation(QStyleOptionMenuItem, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionMenuItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionMenuItem) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem(const
    QStyleOptionMenuItem &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionmenuitem.html

    Parameters
    ----------

    other : QStyleOptionMenuItem
      Passed on as a value: Qt reads the C++ QQC2::QStyleOptionMenuItem,
      which stays Python's own.
    """
    #  QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem(const
    #      QStyleOptionMenuItem &other)
    self._noteCreation(QStyleOptionMenuItem, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionMenuItemC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqc2-qstyleoptionmenuitem.html

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QQC2::QStyleOptionMenuItem::QStyleOptionMenuItem(int version)
    self._noteCreation(QStyleOptionMenuItem, lambda: Rituals.callFrom(
        'QtQuickNativeStyle', 'ritual_ZN4QQC220QStyleOptionMenuItemC1Ei',
        version,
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
