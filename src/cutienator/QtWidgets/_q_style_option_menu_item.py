"""
QStyleOptionMenuItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum
from ..occult import Rituals
from . import QStyleOption


class QStyleOptionMenuItem(QStyleOption):
  """
  The cute side of Qt's QStyleOptionMenuItem: a plain Python object standing
  in front of one C++ QStyleOptionMenuItem.

  It is built on the cute 'QStyleOption', as Qt's QStyleOptionMenuItem is
  built on Qt's QStyleOption, and has everything that class has.

  C++ hands a QStyleOptionMenuItem around as a copy, so every C++
  QStyleOptionMenuItem behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStyleOptionMenuItem yet. It can be made from Python,
  in 3 ways; see '__init__'. The data members of Qt's QStyleOptionMenuItem
  that Python can read are attributes, 10 in all: 'menuItemType',
  'checkType', 'checked', 'menuHasCheckableItems', 'menuRect', 'text',
  'icon', 'maxIconWidth', 'reservedShortcutWidth', 'font'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStyleOptionMenuItem &QStyleOptionMenuItem::operator=(const
    QStyleOptionMenuItem &a0)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QStyleOptionMenuItem::~QStyleOptionMenuItem()': the destructor:
    Python removes its C++ QStyleOptionMenuItem by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QStyleOptionMenuItem is created by 'QStyleOptionMenuItem(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStyleOptionMenuItem back gives a copy the ritual
    made for Python, in a new cute QStyleOptionMenuItem.
  """

  #  The enums Qt writes inside QStyleOptionMenuItem, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class CheckType(CuteNum):
    """
    The enum 'QStyleOptionMenuItem::CheckType' of Qt, with the 3 names Qt
    gives in it.
    """

    NotCheckable = Kee[int](0)
    Exclusive = Kee[int](1)
    NonExclusive = Kee[int](2)

  class MenuItemType(CuteNum):
    """
    The enum 'QStyleOptionMenuItem::MenuItemType' of Qt, with the 8 names Qt
    gives in it.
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
    The enum 'QStyleOptionMenuItem::StyleOptionType' of Qt, with the 1 names
    Qt gives in it.
    """

    Type = Kee[int](4)

  class StyleOptionVersion(CuteNum):
    """
    The enum 'QStyleOptionMenuItem::StyleOptionVersion' of Qt, with the 1
    names Qt gives in it.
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
  __qt_class__ = 'QStyleOptionMenuItem'

  #  What C++ makes a QStyleOptionMenuItem of, unasked, where a
  #  QStyleOptionMenuItem is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QStyleOptionMenuItem is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Qt's '~QStyleOptionMenuItem()'. Naming it makes this a value class:
  #  Python owns every C++ QStyleOptionMenuItem behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QStyleOptionMenuItemD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QStyleOptionMenuItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  menuItemType = Field()
  checkType = Field()
  checked = Field()
  menuHasCheckableItems = Field()
  menuRect = Field()
  text = Field()
  icon = Field()
  maxIconWidth = Field()
  reservedShortcutWidth = Field()
  font = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @menuItemType.GET
  def _getMenuItemType(self) -> MenuItemType:
    """
    Reads Qt's data member 'QStyleOptionMenuItem::MenuItemType
    QStyleOptionMenuItem::menuItemType'.
    """
    #  reads the data member MenuItemType QStyleOptionMenuItem::menuItemType
    return QStyleOptionMenuItem.MenuItemType(self.uglySide.call(
        'ritual_get_20QStyleOptionMenuItem12menuItemType',
    ))

  @checkType.GET
  def _getCheckType(self) -> CheckType:
    """
    Reads Qt's data member 'QStyleOptionMenuItem::CheckType
    QStyleOptionMenuItem::checkType'.
    """
    #  reads the data member CheckType QStyleOptionMenuItem::checkType
    return QStyleOptionMenuItem.CheckType(self.uglySide.call(
        'ritual_get_20QStyleOptionMenuItem9checkType',
    ))

  @checked.GET
  def _getChecked(self) -> bool:
    """
    Reads Qt's data member 'bool QStyleOptionMenuItem::checked'.
    """
    #  reads the data member bool QStyleOptionMenuItem::checked
    return self.uglySide.call('ritual_get_20QStyleOptionMenuItem7checked')

  @menuHasCheckableItems.GET
  def _getMenuHasCheckableItems(self) -> bool:
    """
    Reads Qt's data member 'bool
    QStyleOptionMenuItem::menuHasCheckableItems'.
    """
    #  reads the data member bool QStyleOptionMenuItem::menuHasCheckableItems
    return self.uglySide.call(
        'ritual_get_20QStyleOptionMenuItem21menuHasCheckableItems',
    )

  @menuRect.GET
  def _getMenuRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QStyleOptionMenuItem::menuRect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QStyleOptionMenuItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect QStyleOptionMenuItem::menuRect
    address = self.uglySide.call(
        'ritual_get_20QStyleOptionMenuItem8menuRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QStyleOptionMenuItem::text'.
    """
    #  reads the data member QString QStyleOptionMenuItem::text
    return self.uglySide.call('ritual_get_20QStyleOptionMenuItem4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QStyleOptionMenuItem::icon' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStyleOptionMenuItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QIcon QStyleOptionMenuItem::icon
    address = self.uglySide.call('ritual_get_20QStyleOptionMenuItem4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @maxIconWidth.GET
  def _getMaxIconWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionMenuItem::maxIconWidth'.
    """
    #  reads the data member int QStyleOptionMenuItem::maxIconWidth
    return self.uglySide.call(
        'ritual_get_20QStyleOptionMenuItem12maxIconWidth',
    )

  @reservedShortcutWidth.GET
  def _getReservedShortcutWidth(self) -> int:
    """
    Reads Qt's data member 'int QStyleOptionMenuItem::reservedShortcutWidth'.
    """
    #  reads the data member int QStyleOptionMenuItem::reservedShortcutWidth
    return self.uglySide.call(
        'ritual_get_20QStyleOptionMenuItem21reservedShortcutWidth',
    )

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QStyleOptionMenuItem::font' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QStyleOptionMenuItem. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont QStyleOptionMenuItem::font
    address = self.uglySide.call('ritual_get_20QStyleOptionMenuItem4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @menuItemType.SET
  def _setMenuItemType(self, value: MenuItemType) -> None:
    """
    Writes Qt's data member 'QStyleOptionMenuItem::MenuItemType
    QStyleOptionMenuItem::menuItemType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionMenuItem.MenuItemType):
      raise TypeException(
          'menuItemType', value, QStyleOptionMenuItem.MenuItemType)
    #  writes the data member MenuItemType QStyleOptionMenuItem::menuItemType
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem12menuItemType', value.value,
    )

  @checkType.SET
  def _setCheckType(self, value: CheckType) -> None:
    """
    Writes Qt's data member 'QStyleOptionMenuItem::CheckType
    QStyleOptionMenuItem::checkType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QStyleOptionMenuItem.CheckType):
      raise TypeException('checkType', value, QStyleOptionMenuItem.CheckType)
    #  writes the data member CheckType QStyleOptionMenuItem::checkType
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem9checkType', value.value,
    )

  @checked.SET
  def _setChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QStyleOptionMenuItem::checked'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('checked', value, bool)
    #  writes the data member bool QStyleOptionMenuItem::checked
    self.uglySide.call('ritual_set_20QStyleOptionMenuItem7checked', value)

  @menuHasCheckableItems.SET
  def _setMenuHasCheckableItems(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QStyleOptionMenuItem::menuHasCheckableItems'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('menuHasCheckableItems', value, bool)
    #  writes the data member bool
    #      QStyleOptionMenuItem::menuHasCheckableItems
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem21menuHasCheckableItems', value,
    )

  @menuRect.SET
  def _setMenuRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QStyleOptionMenuItem::menuRect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('menuRect', value, QRect)
    #  writes the data member QRect QStyleOptionMenuItem::menuRect
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem8menuRect', self._valueOf(value),
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QStyleOptionMenuItem::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QStyleOptionMenuItem::text
    self.uglySide.call('ritual_set_20QStyleOptionMenuItem4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QStyleOptionMenuItem::icon'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QStyleOptionMenuItem::icon
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem4icon', self._valueOf(value),
    )

  @maxIconWidth.SET
  def _setMaxIconWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QStyleOptionMenuItem::maxIconWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxIconWidth', value, int)
    #  writes the data member int QStyleOptionMenuItem::maxIconWidth
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem12maxIconWidth', value,
    )

  @reservedShortcutWidth.SET
  def _setReservedShortcutWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QStyleOptionMenuItem::reservedShortcutWidth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('reservedShortcutWidth', value, int)
    #  writes the data member int QStyleOptionMenuItem::reservedShortcutWidth
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem21reservedShortcutWidth', value,
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QStyleOptionMenuItem::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QStyleOptionMenuItem::font
    self.uglySide.call(
        'ritual_set_20QStyleOptionMenuItem4font', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QStyleOptionMenuItem:
    """
    Gives a new QStyleOptionMenuItem made by Qt's copy constructor: a C++
    QStyleOptionMenuItem of its own, which Python owns, holding what this one
    holds.
    """
    return QStyleOptionMenuItem(self)

  def __deepcopy__(self, memo: dict) -> QStyleOptionMenuItem:
    """As '__copy__': C++ copies a QStyleOptionMenuItem whole."""
    return QStyleOptionMenuItem(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionMenuItem::QStyleOptionMenuItem()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionmenuitem.html#QStyleOptionMenuItem
    """
    #  QStyleOptionMenuItem::QStyleOptionMenuItem()
    self._noteCreation(QStyleOptionMenuItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionMenuItemC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStyleOptionMenuItem) -> None:
    """
    Calls Qt's 'QStyleOptionMenuItem::QStyleOptionMenuItem(const
    QStyleOptionMenuItem &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionmenuitem.html#QStyleOptionMenuItem

    Parameters
    ----------

    other : QStyleOptionMenuItem
      Passed on as a value: Qt reads the C++ QStyleOptionMenuItem, which
      stays Python's own.
    """
    #  QStyleOptionMenuItem::QStyleOptionMenuItem(const QStyleOptionMenuItem
    #      &other)
    self._noteCreation(QStyleOptionMenuItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionMenuItemC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, version: int) -> None:
    """
    Notes what was given, for Qt's
    'QStyleOptionMenuItem::QStyleOptionMenuItem(int version)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstyleoptionmenuitem.html#QStyleOptionMenuItem

    Parameters
    ----------

    version : int
      Passed on as it is.
    """
    #  QStyleOptionMenuItem::QStyleOptionMenuItem(int version)
    self._noteCreation(QStyleOptionMenuItem, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QStyleOptionMenuItemC1Ei', version,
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
