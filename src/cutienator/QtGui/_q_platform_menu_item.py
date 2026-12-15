"""
QPlatformMenuItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformMenuItem in
#  'qpa/qplatformmenu.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, CuteNum
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QMetaObject
  from . import QFont, QIcon, QKeySequence, QPlatformMenu

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformMenuItem(QObject):
  """
  The cute side of Qt's QPlatformMenuItem: one entry of a QPlatformMenu, the
  menu behind a QMenu. QMenu asks its QPlatformMenu for one for each QAction
  it has, by 'createMenuItem', and tells it what the QAction shows.

  It is built on the cute 'QObject', as Qt's QPlatformMenuItem is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function Qt's QPlatformMenuItem offers a program, 20 names in all:
  'metaObject', 'tr', 'setTag', 'tag', 'setText', 'setIcon', 'setMenu',
  'setVisible', 'setIsSeparator', 'setFont', 'setRole', 'setCheckable',
  'setChecked', 'setShortcut', 'setEnabled', 'setIconSize',
  'setNativeContents', 'setHasExclusiveGroup' and the signals 'activated' and
  'hovered'. The enumerating class 'MenuRole'. It can be made from Python, in
  1 way; see '__init__'.

  What to expect
  --------------

  - 12 of them are abstract methods: a class of a program built on this one
    writes 'setText', 'setIcon', 'setMenu', 'setVisible', 'setIsSeparator',
    'setFont', 'setRole', 'setCheckable', 'setChecked', 'setShortcut',
    'setEnabled' and 'setIconSize', and may write the others. What Qt hands
    them may be kept: 'self.icon = icon'.
  - QMenu sets everything at once as it gets the entry, and everything once
    more as the QAction changes. 'self.activated.emit()' triggers the
    QAction.
  - An entry handed to a QMenu by 'createMenuItem' is Qt's from then on: Qt
    removes it as the QAction leaves the QMenu. What a QMenu still has when
    it goes itself Qt leaves: 'item.setParent(menu)' in the 'insertMenuItem'
    of the menu has it go with the menu.
  - The system's own menus take nothing but entries they made, and read
    others as if they were theirs. Any other is refused with 'TypeError'.
  - A wrong argument is refused in Python and never reaches C++.
  - Qt tells when it has removed the C++ QPlatformMenuItem. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  class MenuRole(CuteNum):
    """
    Qt's 'QPlatformMenuItem::MenuRole', with the 12 names Qt gives in it: the
    7 of 'QAction.MenuRole' first, with the same numbers. 'RoleCount' says
    how many there are.
    """

    NoRole = Kee[int](0)
    TextHeuristicRole = Kee[int](1)
    ApplicationSpecificRole = Kee[int](2)
    AboutQtRole = Kee[int](3)
    AboutRole = Kee[int](4)
    PreferencesRole = Kee[int](5)
    QuitRole = Kee[int](6)
    CutRole = Kee[int](7)
    CopyRole = Kee[int](8)
    PasteRole = Kee[int](9)
    SelectAllRole = Kee[int](10)
    RoleCount = Kee[int](11)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'static QString QPlatformMenuItem::tr(const char *s, const
    char *c, int n)'.

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  static QString QPlatformMenuItem::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_menu_item_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def _handedTo(
      name: str,
      given: Any,
      wanted: type,
      optional: bool = False,
  ) -> Optional[int]:
    """
    Gives what a ritual takes for an entry or a menu handed to one of the
    system's own: the address of its C++ object. The classes the system's own
    are of take what they are handed for an object of their own without
    looking, and read through nothing where they are handed none.

    Parameters
    ----------

    name : str
      What it is called, for the message.

    given : Any
      The cute object.

    wanted : type
      The cute class it has to be of.

    optional : bool
      Whether None is taken, and passed on as no object.

    Raises
    ------

    TypeException
      It is of another class, or None where none is taken.

    TypeError
      A class of a program made it.
    """
    if given is None and optional:
      return None
    if not isinstance(given, wanted):
      raise TypeException(name, given, wanted)
    if given.uglySide.isOurs():
      infoSpec = """A menu of the system takes only what it made itself, by
      'createMenuItem' or 'createSubMenu', and '%s' is a '%s' Python made."""
      info = infoSpec % (name, type(given).__name__)
      raise TypeError(' '.join(info.split()))
    return CuteMixin._lentAddressOf(given)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformMenuItem'
  #  The signals Qt declares in QPlatformMenuItem, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('activated', 'hovered')

  #  A C++ QPlatformMenuItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformMenuItem'
  #  The functions Qt calls itself; see 'CuteMixin'.
  __virtual_functions__ = {
      'setTag': (
          ('_ZN17QPlatformMenuItem6setTagEy',
           ('nothing', 'nothing', ''),
           (
               ('unsigned long long', 'number', ''),
           )),
      ),
      'tag': (
          ('_ZNK17QPlatformMenuItem3tagEv',
           ('unsigned long long', 'number', ''),
           ()),
      ),
      'setText': (
          ('_ZN17QPlatformMenuItem7setTextERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setIcon': (
          ('_ZN17QPlatformMenuItem7setIconERK5QIcon',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QIcon'),
           )),
      ),
      'setMenu': (
          ('_ZN17QPlatformMenuItem7setMenuEP13QPlatformMenu',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformMenu'),
           )),
      ),
      'setVisible': (
          ('_ZN17QPlatformMenuItem10setVisibleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setIsSeparator': (
          ('_ZN17QPlatformMenuItem14setIsSeparatorEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setFont': (
          ('_ZN17QPlatformMenuItem7setFontERK5QFont',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QFont'),
           )),
      ),
      'setRole': (
          ('_ZN17QPlatformMenuItem7setRoleENS_8MenuRoleE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGui:QPlatformMenuItem.MenuRole'),
           )),
      ),
      'setCheckable': (
          ('_ZN17QPlatformMenuItem12setCheckableEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setChecked': (
          ('_ZN17QPlatformMenuItem10setCheckedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setShortcut': (
          ('_ZN17QPlatformMenuItem11setShortcutERK12QKeySequence',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QKeySequence'),
           )),
      ),
      'setEnabled': (
          ('_ZN17QPlatformMenuItem10setEnabledEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setIconSize': (
          ('_ZN17QPlatformMenuItem11setIconSizeEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setNativeContents': (
          ('_ZN17QPlatformMenuItem17setNativeContentsEy',
           ('nothing', 'nothing', ''),
           (
               ('unsigned long long', 'number', ''),
           )),
      ),
      'setHasExclusiveGroup': (
          ('_ZN17QPlatformMenuItem20setHasExclusiveGroupEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPlatformMenuItem::metaObject() const'.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformMenuItem::metaObject() const
    address = self.uglySide.call(
        'ritual_cute_platform_menu_item_meta_object')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def tag(self) -> int:
    """
    Calls Qt's 'quintptr QPlatformMenuItem::tag() const': the number 'setTag'
    was told last, at first the address of the C++ object.
    """
    #  quintptr QPlatformMenuItem::tag() const
    return self.uglySide.call('ritual_cute_platform_menu_item_tag')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setTag(self, tag: int) -> None:
    """
    Calls Qt's 'void QPlatformMenuItem::setTag(quintptr tag)': notes a number
    Qt finds the entry again by. QMenu sets the address of the QAction the
    entry is for.

    Parameters
    ----------

    tag : int
      Passed on as it is, from 0 to 2 ** 64 - 1.
    """
    #  void QPlatformMenuItem::setTag(quintptr tag)
    self.uglySide.call('ritual_cute_platform_menu_item_set_tag', tag)

  @AbstractCute
  def setText(self, text: str) -> None:
    """
    Qt's 'void QPlatformMenuItem::setText(const QString &text)', an abstract
    method: what the entry says. A class built on QPlatformMenuItem writes
    it, and Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch
    object, one of the system's own, it calls Qt.

    Parameters
    ----------

    text : str
      Passed on as a text of Qt. An '&' stands before the letter that picks
      it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setText(text)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setText(const QString &text)
    self._refuseOwn('setText')
    self.uglySide.call('ritual_cute_platform_menu_item_set_text', text)

  @AbstractCute
  def setIcon(self, icon: QIcon) -> None:
    """
    Qt's 'void QPlatformMenuItem::setIcon(const QIcon &icon)', an abstract
    method: the picture beside the text. A class built on QPlatformMenuItem
    writes it, and Qt calls what it wrote; see 'AbstractCute'. Called on an
    eldritch object, one of the system's own, it calls Qt.

    Parameters
    ----------

    icon : QIcon
      Passed on as a value.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setIcon(icon)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setIcon(const QIcon &icon)
    self._refuseOwn('setIcon')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_icon', self._valueOf(icon))

  @AbstractCute
  def setMenu(self, menu: Optional[QPlatformMenu]) -> None:
    """
    Qt's 'void QPlatformMenuItem::setMenu(QPlatformMenu *menu)', an abstract
    method: the menu that opens at the entry. A class built on
    QPlatformMenuItem writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    menu : Optional[QPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object: no menu opens.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setMenu(menu)': Qt has none of its own to run.

    TypeError
      On an eldritch object: what was handed over is not one the
      system made.
    """
    #  void QPlatformMenuItem::setMenu(QPlatformMenu *menu)
    self._refuseOwn('setMenu')
    from . import QPlatformMenu
    address = self._handedTo('menu', menu, QPlatformMenu, True)
    self.uglySide.call('ritual_cute_platform_menu_item_set_menu', address)

  @AbstractCute
  def setVisible(self, isVisible: bool) -> None:
    """
    Qt's 'void QPlatformMenuItem::setVisible(bool isVisible)', an abstract
    method: whether the entry is shown. A class built on QPlatformMenuItem
    writes it, and Qt calls what it wrote; see 'AbstractCute'. Called on an
    eldritch object, one of the system's own, it calls Qt.

    Parameters
    ----------

    isVisible : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setVisible(isVisible)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setVisible(bool isVisible)
    self._refuseOwn('setVisible')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_visible', isVisible)

  @AbstractCute
  def setIsSeparator(self, isSeparator: bool) -> None:
    """
    Qt's 'void QPlatformMenuItem::setIsSeparator(bool isSeparator)', an
    abstract method: whether the entry is a line between others. A class
    built on QPlatformMenuItem writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    isSeparator : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setIsSeparator(isSeparator)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setIsSeparator(bool isSeparator)
    self._refuseOwn('setIsSeparator')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_is_separator', isSeparator)

  @AbstractCute
  def setFont(self, font: QFont) -> None:
    """
    Qt's 'void QPlatformMenuItem::setFont(const QFont &font)', an abstract
    method: the font of the text. A class built on QPlatformMenuItem writes
    it, and Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch
    object, one of the system's own, it calls Qt.

    Parameters
    ----------

    font : QFont
      Passed on as a value.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setFont(font)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setFont(const QFont &font)
    self._refuseOwn('setFont')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_font', self._valueOf(font))

  @AbstractCute
  def setRole(self, role: MenuRole) -> None:
    """
    Qt's 'void QPlatformMenuItem::setRole(MenuRole role)', an abstract
    method: which of the entries a system has a place of its own for this one
    is, as macOS has for 'Quit'. A class built on QPlatformMenuItem writes
    it, and Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch
    object, one of the system's own, it calls Qt.

    Parameters
    ----------

    role : MenuRole
      Passed on as its number.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setRole(role)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setRole(MenuRole role)
    self._refuseOwn('setRole')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_role', self.MenuRole(role).value)

  @AbstractCute
  def setCheckable(self, checkable: bool) -> None:
    """
    Qt's 'void QPlatformMenuItem::setCheckable(bool checkable)', an abstract
    method: whether the entry can be checked. A class built on
    QPlatformMenuItem writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    checkable : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setCheckable(checkable)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setCheckable(bool checkable)
    self._refuseOwn('setCheckable')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_checkable', checkable)

  @AbstractCute
  def setChecked(self, isChecked: bool) -> None:
    """
    Qt's 'void QPlatformMenuItem::setChecked(bool isChecked)', an abstract
    method: whether the entry is checked. A class built on QPlatformMenuItem
    writes it, and Qt calls what it wrote; see 'AbstractCute'. Called on an
    eldritch object, one of the system's own, it calls Qt.

    Parameters
    ----------

    isChecked : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setChecked(isChecked)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setChecked(bool isChecked)
    self._refuseOwn('setChecked')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_checked', isChecked)

  @AbstractCute
  def setShortcut(self, shortcut: QKeySequence) -> None:
    """
    Qt's 'void QPlatformMenuItem::setShortcut(const QKeySequence &shortcut)',
    an abstract method: the keys that pick the entry. A class built on
    QPlatformMenuItem writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    shortcut : QKeySequence
      Passed on as a value.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setShortcut(shortcut)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setShortcut(const QKeySequence &shortcut)
    self._refuseOwn('setShortcut')
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_shortcut',
        self._valueOf(shortcut),
    )

  @AbstractCute
  def setEnabled(self, enabled: bool) -> None:
    """
    Qt's 'void QPlatformMenuItem::setEnabled(bool enabled)', an abstract
    method: whether the entry can be picked. A class built on
    QPlatformMenuItem writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    enabled : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setEnabled(enabled)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setEnabled(bool enabled)
    self._refuseOwn('setEnabled')
    self.uglySide.call('ritual_cute_platform_menu_item_set_enabled', enabled)

  @AbstractCute
  def setIconSize(self, size: int) -> None:
    """
    Qt's 'void QPlatformMenuItem::setIconSize(int size)', an abstract method:
    how large the picture is. A class built on QPlatformMenuItem writes it,
    and Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch
    object, one of the system's own, it calls Qt.

    Parameters
    ----------

    size : int
      Passed on as it is. In pixels.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setIconSize(size)': Qt has none of its own to run.
    """
    #  void QPlatformMenuItem::setIconSize(int size)
    self._refuseOwn('setIconSize')
    self.uglySide.call('ritual_cute_platform_menu_item_set_icon_size', size)

  @overload(int)
  def setNativeContents(self, item: int) -> None:
    """
    Calls Qt's 'void QPlatformMenuItem::setNativeContents(WId item)': a
    window or view of the system shown in the place of the entry, on macOS.
    Qt's own does nothing.

    Parameters
    ----------

    item : int
      Passed on as it is. A handle of the system's.
    """
    #  void QPlatformMenuItem::setNativeContents(WId item)
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_native_contents', item)

  @overload(bool)
  def setHasExclusiveGroup(self, hasExclusiveGroup: bool) -> None:
    """
    Calls Qt's 'void QPlatformMenuItem::setHasExclusiveGroup(bool
    hasExclusiveGroup)': whether one entry alone of its group is checked at a
    time. Qt's own does nothing.

    Parameters
    ----------

    hasExclusiveGroup : bool
      Passed on as it is.
    """
    #  void QPlatformMenuItem::setHasExclusiveGroup(bool
    #      hasExclusiveGroup)
    self.uglySide.call(
        'ritual_cute_platform_menu_item_set_has_exclusive_group',
        hasExclusiveGroup,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls Qt's 'QPlatformMenuItem::QPlatformMenuItem()' at once. Qt watches
    the object from then on. Only a class of a program that writes every
    abstract method is made.
    """
    #  QPlatformMenuItem::QPlatformMenuItem()
    self._noteCreation(QPlatformMenuItem, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_menu_item_new',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _refuseOwn(self, name: str) -> None:
    """
    Refuses the call of an abstract method on an object of a class of a
    program, which a 'super()' in it asks for: Qt has none of its own.

    Raises
    ------

    NotImplementedError
      The object is of a class of a program.
    """
    if not self.uglySide.isOurs():
      return
    infoSpec = """Qt's QPlatformMenuItem has no '%s' of its own: it is an
    abstract method, which '%s' writes itself."""
    info = infoSpec % (name, type(self).__name__)
    raise NotImplementedError(' '.join(info.split()))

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

  def activated(self) -> None:
    """
    Calls Qt's 'void QPlatformMenuItem::activated()', a signal: the entry was
    picked. QMenu has the QAction triggered by it, at the next round of Qt's
    loop.
    """
    #  void QPlatformMenuItem::activated()
    self.uglySide.call('ritual_cute_platform_menu_item_activated')

  def hovered(self) -> None:
    """
    Calls Qt's 'void QPlatformMenuItem::hovered()', a signal: the entry is
    pointed at. QMenu has the QAction say so, at the next round of Qt's loop.
    """
    #  void QPlatformMenuItem::hovered()
    self.uglySide.call('ritual_cute_platform_menu_item_hovered')
