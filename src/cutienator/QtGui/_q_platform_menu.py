"""
QPlatformMenu binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformMenu in
#  'qpa/qplatformmenu.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import AbstractCute, CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from . import QPlatformMenuItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QRect
  from . import QFont, QIcon, QWindow
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QFont = WAIT['QFont']
  QRect = WAIT['QRect']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformMenu(QObject):
  """
  The cute side of Qt's QPlatformMenu: the menu Qt's platform has behind a
  QMenu, which shows what the QMenu holds in a way of the system's own, as
  macOS does in the bar at the top of its screen. 'QMenu.platformMenu()'
  gives it, or None: on most systems Qt draws a QMenu itself. A program may
  build one of its own, to show a QMenu by other means:

    class Menu(QPlatformMenu):

      def createMenuItem(self):
        return Item()

      def insertMenuItem(self, menuItem, before):
        menuItem.setParent(self)
        self.items.insert(self.placeOf(before), menuItem)

      ...

    menu.setPlatformMenu(Menu())

  QMenu tells it everything from then on: each QAction there is, and each one
  added, changed or removed later.

  It is built on the cute 'QObject', as Qt's QPlatformMenu is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function Qt's QPlatformMenu offers a program, 24 names in all:
  'metaObject', 'tr', 'insertMenuItem', 'removeMenuItem', 'syncMenuItem',
  'syncSeparatorsCollapsible', 'setTag', 'tag', 'setText', 'setIcon',
  'setEnabled', 'isEnabled', 'setVisible', 'setMinimumWidth', 'setFont',
  'setMenuType', 'showPopup', 'dismiss', 'menuItemAt', 'menuItemForTag',
  'createMenuItem', 'createSubMenu' and the signals 'aboutToShow' and
  'aboutToHide'. The enumerating class 'MenuType'. It can be made from
  Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - 10 of them are abstract methods: a class of a program built on this one
    writes 'insertMenuItem', 'removeMenuItem', 'syncMenuItem',
    'syncSeparatorsCollapsible', 'setText', 'setIcon', 'setEnabled',
    'setVisible', 'menuItemAt' and 'menuItemForTag'.
  - It writes 'createMenuItem' as well, where the platform has no menus of
    its own: Qt's gives None there, and QMenu needs an entry for each QAction
    it has. 'QMenu.setPlatformMenu' refuses a menu that has none to give.
  - QMenu finds an entry again by 'menuItemForTag', with the number it told
    the entry by 'setTag'. Where that gives None, 'removeMenuItem' is handed
    None, and a QAction that changed is told to nobody.
  - The menu handed to a QMenu is Qt's from then on: Qt removes it with the
    QMenu, or as the QMenu is handed another, unless it has a parent.
  - The system's own menus take nothing but entries they made; see
    'QPlatformMenuItem'.
  - Not tried, read in Qt's source: the menus Qt hands a panel of Linux over
    D-Bus read the entry a menu hangs on without looking, so 'showPopup' of
    one that hangs on none ends the program, as in C++.
  - A wrong argument is refused in Python and never reaches C++.
  - Qt tells when it has removed the C++ QPlatformMenu. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  class MenuType(CuteNum):
    """
    Qt's 'QPlatformMenu::MenuType', with the 2 names Qt gives in it:
    'EditMenu' for the one with cutting, copying and pasting.
    """

    DefaultMenu = Kee[int](0)
    EditMenu = Kee[int](1)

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
    Calls Qt's 'static QString QPlatformMenu::tr(const char *s, const char
    *c, int n)'.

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
    #  static QString QPlatformMenu::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_menu_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformMenu'
  #  The signals Qt declares in QPlatformMenu, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('aboutToShow', 'aboutToHide')

  #  A C++ QPlatformMenu Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformMenu'
  #  What C++ calls in the place of two functions of a program, whose result
  #  QMenu reads without looking; see 'CuteMixin._createTakenCall'.
  __virtual_turns__ = {
      'createMenuItem': '_handItemToQt',
      'createSubMenu': '_handMenuToQt',
  }
  #  The functions Qt calls itself; see 'CuteMixin'.
  __virtual_functions__ = {
      'insertMenuItem': (
          ('_ZN13QPlatformMenu14insertMenuItemEP17QPlatformMenuItemS1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformMenuItem'),
               ('address', 'address', 'QtGui:QPlatformMenuItem'),
           )),
      ),
      'removeMenuItem': (
          ('_ZN13QPlatformMenu14removeMenuItemEP17QPlatformMenuItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformMenuItem'),
           )),
      ),
      'syncMenuItem': (
          ('_ZN13QPlatformMenu12syncMenuItemEP17QPlatformMenuItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformMenuItem'),
           )),
      ),
      'syncSeparatorsCollapsible': (
          ('_ZN13QPlatformMenu25syncSeparatorsCollapsibleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setTag': (
          ('_ZN13QPlatformMenu6setTagEy',
           ('nothing', 'nothing', ''),
           (
               ('unsigned long long', 'number', ''),
           )),
      ),
      'tag': (
          ('_ZNK13QPlatformMenu3tagEv',
           ('unsigned long long', 'number', ''),
           ()),
      ),
      'setText': (
          ('_ZN13QPlatformMenu7setTextERK7QString',
           ('nothing', 'nothing', ''),
           (
               ('address', 'text', ''),
           )),
      ),
      'setIcon': (
          ('_ZN13QPlatformMenu7setIconERK5QIcon',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QIcon'),
           )),
      ),
      'setEnabled': (
          ('_ZN13QPlatformMenu10setEnabledEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'isEnabled': (
          ('_ZNK13QPlatformMenu9isEnabledEv',
           ('bool', 'number', ''),
           ()),
      ),
      'setVisible': (
          ('_ZN13QPlatformMenu10setVisibleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'setMinimumWidth': (
          ('_ZN13QPlatformMenu15setMinimumWidthEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'setFont': (
          ('_ZN13QPlatformMenu7setFontERK5QFont',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QFont'),
           )),
      ),
      'setMenuType': (
          ('_ZN13QPlatformMenu11setMenuTypeENS_8MenuTypeE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGui:QPlatformMenu.MenuType'),
           )),
      ),
      'showPopup': (
          ('_ZN13QPlatformMenu9showPopupEPK7QWindowRK5QRectPK17QPlatform'
           'MenuItem',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
               ('address', 'value', 'QtCore:QRect'),
               ('address', 'address', 'QtGui:QPlatformMenuItem'),
           )),
      ),
      'dismiss': (
          ('_ZN13QPlatformMenu7dismissEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'menuItemAt': (
          ('_ZNK13QPlatformMenu10menuItemAtEi',
           ('address', 'address', 'QtGui:QPlatformMenuItem'),
           (
               ('int', 'number', ''),
           )),
      ),
      'menuItemForTag': (
          ('_ZNK13QPlatformMenu14menuItemForTagEy',
           ('address', 'address', 'QtGui:QPlatformMenuItem'),
           (
               ('unsigned long long', 'number', ''),
           )),
      ),
      'createMenuItem': (
          ('_ZNK13QPlatformMenu14createMenuItemEv',
           ('address', 'address', 'QtGui:QPlatformMenuItem'),
           ()),
      ),
      'createSubMenu': (
          ('_ZNK13QPlatformMenu13createSubMenuEv',
           ('address', 'address', 'QtGui:QPlatformMenu'),
           ()),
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
    Calls Qt's 'const QMetaObject *QPlatformMenu::metaObject() const'.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformMenu::metaObject() const
    address = self.uglySide.call(
        'ritual_cute_platform_menu_meta_object')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def tag(self) -> int:
    """
    Calls Qt's 'quintptr QPlatformMenu::tag() const': the number 'setTag' was
    told last, at first the address of the C++ object.
    """
    #  quintptr QPlatformMenu::tag() const
    return self.uglySide.call('ritual_cute_platform_menu_tag')

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QPlatformMenu::isEnabled() const': whether the menu can
    be used. Qt's own says True whatever 'setEnabled' was told.
    """
    #  bool QPlatformMenu::isEnabled() const
    return self.uglySide.call('ritual_cute_platform_menu_is_enabled')

  @AbstractCute
  def menuItemAt(self, position: int) -> Optional[QPlatformMenuItem]:
    """
    Qt's 'QPlatformMenuItem *QPlatformMenu::menuItemAt(int position) const',
    an abstract method: the entry at a place. A class built on QPlatformMenu
    writes it, and Qt calls what it wrote; see 'AbstractCute'. Called on an
    eldritch object, one of the system's own, it calls Qt.

    Parameters
    ----------

    position : int
      Passed on as it is, counted from 0.

    Returns
    -------

    Optional[QPlatformMenuItem]
      The cute object standing for what Qt gave back, or None for none.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().menuItemAt(position)': Qt has none of its own to run.
    """
    #  QPlatformMenuItem *QPlatformMenu::menuItemAt(int position) const
    self._refuseOwn('menuItemAt')
    address = self.uglySide.call(
        'ritual_cute_platform_menu_menu_item_at', position)
    return QPlatformMenuItem._cuteAt(address)

  @AbstractCute
  def menuItemForTag(self, tag: int) -> Optional[QPlatformMenuItem]:
    """
    Qt's 'QPlatformMenuItem *QPlatformMenu::menuItemForTag(quintptr tag)
    const', an abstract method: the entry whose 'tag()' is a number. A class
    built on QPlatformMenu writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    tag : int
      Passed on as it is, from 0 to 2 ** 64 - 1.

    Returns
    -------

    Optional[QPlatformMenuItem]
      The cute object standing for what Qt gave back, or None for none.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().menuItemForTag(tag)': Qt has none of its own to run.
    """
    #  QPlatformMenuItem *QPlatformMenu::menuItemForTag(quintptr tag)
    #      const
    self._refuseOwn('menuItemForTag')
    address = self.uglySide.call(
        'ritual_cute_platform_menu_menu_item_for_tag', tag)
    return QPlatformMenuItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setTag(self, tag: int) -> None:
    """
    Calls Qt's 'void QPlatformMenu::setTag(quintptr tag)': notes a number the
    menu is found again by.

    Parameters
    ----------

    tag : int
      Passed on as it is, from 0 to 2 ** 64 - 1.
    """
    #  void QPlatformMenu::setTag(quintptr tag)
    self.uglySide.call('ritual_cute_platform_menu_set_tag', tag)

  @AbstractCute
  def setText(self, text: str) -> None:
    """
    Qt's 'void QPlatformMenu::setText(const QString &text)', an abstract
    method: the title of the menu. A class built on QPlatformMenu writes it,
    and Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch
    object, one of the system's own, it calls Qt.

    Parameters
    ----------

    text : str
      Passed on as a text of Qt.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setText(text)': Qt has none of its own to run.
    """
    #  void QPlatformMenu::setText(const QString &text)
    self._refuseOwn('setText')
    self.uglySide.call('ritual_cute_platform_menu_set_text', text)

  @AbstractCute
  def setIcon(self, icon: QIcon) -> None:
    """
    Qt's 'void QPlatformMenu::setIcon(const QIcon &icon)', an abstract
    method: the picture beside the title. A class built on QPlatformMenu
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
    #  void QPlatformMenu::setIcon(const QIcon &icon)
    self._refuseOwn('setIcon')
    self.uglySide.call(
        'ritual_cute_platform_menu_set_icon', self._valueOf(icon))

  @AbstractCute
  def setEnabled(self, enabled: bool) -> None:
    """
    Qt's 'void QPlatformMenu::setEnabled(bool enabled)', an abstract method:
    whether the menu can be used. A class built on QPlatformMenu writes it,
    and Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch
    object, one of the system's own, it calls Qt.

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
    #  void QPlatformMenu::setEnabled(bool enabled)
    self._refuseOwn('setEnabled')
    self.uglySide.call('ritual_cute_platform_menu_set_enabled', enabled)

  @AbstractCute
  def setVisible(self, visible: bool) -> None:
    """
    Qt's 'void QPlatformMenu::setVisible(bool visible)', an abstract method:
    whether the menu is shown. A class built on QPlatformMenu writes it, and
    Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch object,
    one of the system's own, it calls Qt.

    Parameters
    ----------

    visible : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().setVisible(visible)': Qt has none of its own to run.
    """
    #  void QPlatformMenu::setVisible(bool visible)
    self._refuseOwn('setVisible')
    self.uglySide.call('ritual_cute_platform_menu_set_visible', visible)

  @overload(int)
  def setMinimumWidth(self, width: int) -> None:
    """
    Calls Qt's 'void QPlatformMenu::setMinimumWidth(int width)': how wide the
    menu is at least. Qt's own does nothing.

    Parameters
    ----------

    width : int
      Passed on as it is. In pixels.
    """
    #  void QPlatformMenu::setMinimumWidth(int width)
    self.uglySide.call('ritual_cute_platform_menu_set_minimum_width', width)

  @overload(QFont)
  def setFont(self, font: QFont) -> None:
    """
    Calls Qt's 'void QPlatformMenu::setFont(const QFont &font)': the font of
    the entries. Qt's own does nothing.

    Parameters
    ----------

    font : QFont
      Passed on as a value.
    """
    #  void QPlatformMenu::setFont(const QFont &font)
    self.uglySide.call(
        'ritual_cute_platform_menu_set_font', self._valueOf(font))

  @overload(MenuType)
  def setMenuType(self, type: MenuType) -> None:
    """
    Calls Qt's 'void QPlatformMenu::setMenuType(MenuType type)': what the
    menu is for, as the one for cutting and pasting. Qt's own does nothing.

    Parameters
    ----------

    type : MenuType
      Passed on as its number.
    """
    #  void QPlatformMenu::setMenuType(MenuType type)
    self.uglySide.call('ritual_cute_platform_menu_set_menu_type', type.value)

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
    Calls Qt's 'QPlatformMenu::QPlatformMenu()' at once. Qt watches the
    object from then on. Only a class of a program that writes every abstract
    method is made.
    """
    #  QPlatformMenu::QPlatformMenu()
    self._noteCreation(QPlatformMenu, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_menu_new',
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
    infoSpec = """Qt's QPlatformMenu has no '%s' of its own: it is an
    abstract method, which '%s' writes itself."""
    info = infoSpec % (name, type(self).__name__)
    raise NotImplementedError(' '.join(info.split()))

  def _handItemToQt(self) -> QPlatformMenuItem:
    """
    What C++ calls for 'createMenuItem' of a class of a program; see
    '__virtual_turns__'.

    Raises
    ------

    TypeError
      'createMenuItem' gave None. QMenu fills in what it is given without
      looking.
    """
    item = self._askVirtual('createMenuItem')
    if item is None:
      infoSpec = """'%s.createMenuItem' gave None, and Qt needs an entry for
      each QAction of the QMenu."""
      raise TypeError(' '.join((infoSpec % type(self).__name__).split()))
    return item

  def _handMenuToQt(self) -> Optional[QPlatformMenu]:
    """
    What C++ calls for 'createSubMenu' of a class of a program; see
    '__virtual_turns__'. Qt sets what it gives as the menu behind another
    QMenu, so it is looked at as 'QMenu.setPlatformMenu' does.
    """
    menu = self._askVirtual('createSubMenu')
    if isinstance(menu, QPlatformMenu):
      menu._checkItems()
    return menu

  def _checkItems(self) -> None:
    """
    Refuses to stand behind a QMenu without an entry to give it: QMenu asks
    'createMenuItem' for one for each QAction, and reads it without looking.

    Raises
    ------

    TypeError
      The class of a program leaves 'createMenuItem' to Qt, and the platform
      has no menus of its own.
    """
    if not self.uglySide.isOurs():
      return
    if type(self).createMenuItem is not QPlatformMenu.createMenuItem:
      return
    item = self._askVirtual('createMenuItem')
    if item is not None:
      item.deleteLater()
      return
    infoSpec = """'%s' writes no 'createMenuItem', and Qt's own gives nothing
    here, as the platform has no menus of its own: the QMenu needs an entry
    for each QAction it has."""
    raise TypeError(' '.join((infoSpec % type(self).__name__).split()))

  @staticmethod
  def _checkPopup(parentWindow: Optional[QWindow]) -> None:
    """
    Refuses a window Windows has nothing behind, which Qt's platform there
    reads without looking.

    Raises
    ------

    ValueError
      On Windows: None, or a window that was neither shown nor 'create()'d.
    """
    from . import QGuiApplication
    if QGuiApplication.platformName() != 'windows':
      return
    if parentWindow is None or QWindow.handle(parentWindow) is None:
      infoSpec = """Windows shows a menu over a window that is there: one
      that was shown, or made by 'create()'."""
      raise ValueError(' '.join(infoSpec.split()))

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

  @AbstractCute
  def insertMenuItem(
      self,
      menuItem: QPlatformMenuItem,
      before: Optional[QPlatformMenuItem],
  ) -> None:
    """
    Qt's 'void QPlatformMenu::insertMenuItem(QPlatformMenuItem *menuItem,
    QPlatformMenuItem *before)', an abstract method: puts an entry before
    another. A class built on QPlatformMenu writes it, and Qt calls what it
    wrote; see 'AbstractCute'. Called on an eldritch object, one of the
    system's own, it calls Qt.

    Parameters
    ----------

    menuItem : QPlatformMenuItem
      Passed on as the address of its C++ object.

    before : Optional[QPlatformMenuItem]
      Passed on as the address of its C++ object. None is passed on as no
      object: the entry goes to the end.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().insertMenuItem(menuItem, before)': Qt has none of its own to
      run.

    TypeError
      On an eldritch object: what was handed over is not one the
      system made.
    """
    #  void QPlatformMenu::insertMenuItem(QPlatformMenuItem *menuItem,
    #      QPlatformMenuItem *before)
    self._refuseOwn('insertMenuItem')
    handedTo = QPlatformMenuItem._handedTo
    self.uglySide.call(
        'ritual_cute_platform_menu_insert_menu_item',
        handedTo('menuItem', menuItem, QPlatformMenuItem),
        handedTo('before', before, QPlatformMenuItem, True),
    )

  @AbstractCute
  def removeMenuItem(self, menuItem: Optional[QPlatformMenuItem]) -> None:
    """
    Qt's 'void QPlatformMenu::removeMenuItem(QPlatformMenuItem *menuItem)',
    an abstract method: takes an entry out. QMenu removes the entry itself
    after. A class built on QPlatformMenu writes it, and Qt calls what it
    wrote; see 'AbstractCute'. Called on an eldritch object, one of the
    system's own, it calls Qt.

    Parameters
    ----------

    menuItem : Optional[QPlatformMenuItem]
      Passed on as the address of its C++ object. QMenu hands None to a class
      of a program whose 'menuItemForTag' gave None; an eldritch object takes
      none.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().removeMenuItem(menuItem)': Qt has none of its own to run.

    TypeError
      On an eldritch object: what was handed over is not one the
      system made.
    """
    #  void QPlatformMenu::removeMenuItem(QPlatformMenuItem *menuItem)
    self._refuseOwn('removeMenuItem')
    self.uglySide.call(
        'ritual_cute_platform_menu_remove_menu_item',
        QPlatformMenuItem._handedTo('menuItem', menuItem, QPlatformMenuItem),
    )

  @AbstractCute
  def syncMenuItem(self, menuItem: QPlatformMenuItem) -> None:
    """
    Qt's 'void QPlatformMenu::syncMenuItem(QPlatformMenuItem *menuItem)', an
    abstract method: an entry was told something new, which is to be shown. A
    class built on QPlatformMenu writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    menuItem : QPlatformMenuItem
      Passed on as the address of its C++ object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().syncMenuItem(menuItem)': Qt has none of its own to run.

    TypeError
      On an eldritch object: what was handed over is not one the
      system made.
    """
    #  void QPlatformMenu::syncMenuItem(QPlatformMenuItem *menuItem)
    self._refuseOwn('syncMenuItem')
    self.uglySide.call(
        'ritual_cute_platform_menu_sync_menu_item',
        QPlatformMenuItem._handedTo('menuItem', menuItem, QPlatformMenuItem),
    )

  @AbstractCute
  def syncSeparatorsCollapsible(self, enable: bool) -> None:
    """
    Qt's 'void QPlatformMenu::syncSeparatorsCollapsible(bool enable)', an
    abstract method: whether separators side by side are shown as one, and
    those at either end not at all. A class built on QPlatformMenu writes it,
    and Qt calls what it wrote; see 'AbstractCute'. Called on an eldritch
    object, one of the system's own, it calls Qt.

    Parameters
    ----------

    enable : bool
      Passed on as it is.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().syncSeparatorsCollapsible(enable)': Qt has none of its own to
      run.
    """
    #  void QPlatformMenu::syncSeparatorsCollapsible(bool enable)
    self._refuseOwn('syncSeparatorsCollapsible')
    self.uglySide.call(
        'ritual_cute_platform_menu_sync_separators_collapsible', enable)

  @overload(QWindow, QRect, QPlatformMenuItem)
  @overload(QWindow, QRect, NoneType)
  @overload(NoneType, QRect, QPlatformMenuItem)
  @overload(NoneType, QRect, NoneType)
  def showPopup(
      self,
      parentWindow: Optional[QWindow],
      targetRect: QRect,
      item: Optional[QPlatformMenuItem],
  ) -> None:
    """
    Calls Qt's 'void QPlatformMenu::showPopup(const QWindow *parentWindow,
    const QRect &targetRect, const QPlatformMenuItem *item)': shows the menu
    over a window. Qt's own calls 'setVisible(True)' and nothing else.

    Parameters
    ----------

    parentWindow : Optional[QWindow]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone. None is passed on as no object, which Windows refuses.

    targetRect : QRect
      Passed on as a value: what the menu is for, in the window, beside which
      it is shown.

    item : Optional[QPlatformMenuItem]
      Passed on as the address of its C++ object: the entry to lie under the
      pointer. None is passed on as no object.

    Raises
    ------

    TypeError
      On an eldritch object: 'item' is not one the system made.

    ValueError
      On an eldritch object of Windows: there is nothing behind the window.
    """
    address = self._lentAddressOf(item)
    if not self.uglySide.isOurs():
      self._checkPopup(parentWindow)
      address = QPlatformMenuItem._handedTo(
          'item', item, QPlatformMenuItem, True)
    #  void QPlatformMenu::showPopup(const QWindow *parentWindow, const QRect
    #      &targetRect, const QPlatformMenuItem *item)
    self.uglySide.call(
        'ritual_cute_platform_menu_show_popup',
        self._lentAddressOf(parentWindow), self._valueOf(targetRect),
        address,
    )

  def dismiss(self) -> None:
    """
    Calls Qt's 'void QPlatformMenu::dismiss()': closes the menu and those
    opened from it. Qt's own does nothing.
    """
    #  void QPlatformMenu::dismiss()
    self.uglySide.call('ritual_cute_platform_menu_dismiss')

  def createMenuItem(self) -> Optional[QPlatformMenuItem]:
    """
    Calls Qt's 'QPlatformMenuItem *QPlatformMenu::createMenuItem() const':
    makes an entry that may be put into this menu. QMenu asks for one for
    each QAction it has. Qt's own asks the platform.

    Returns
    -------

    Optional[QPlatformMenuItem]
      The cute object standing for a new C++ object, which nothing removes
      until it is in a QMenu or the program calls 'deleteLater()'. None where
      the platform has no menus of its own, and before there is a
      QGuiApplication.
    """
    #  QPlatformMenuItem *QPlatformMenu::createMenuItem() const
    address = self.uglySide.call(
        'ritual_cute_platform_menu_create_menu_item')
    return QPlatformMenuItem._cuteAt(address)

  def createSubMenu(self) -> Optional[QPlatformMenu]:
    """
    Calls Qt's 'QPlatformMenu *QPlatformMenu::createSubMenu() const': makes a
    menu that may open at an entry of this one. QMenu asks for one for each
    QMenu in it that has none yet. Qt's own asks the platform.

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for a new C++ object, which nothing removes
      until it is behind a QMenu or the program calls 'deleteLater()'. None
      where the platform has no menus of its own, and before there is a
      QGuiApplication. QMenu takes None: the QMenu in it has none then.
    """
    #  QPlatformMenu *QPlatformMenu::createSubMenu() const
    address = self.uglySide.call('ritual_cute_platform_menu_create_sub_menu')
    return QPlatformMenu._cuteAt(address)

  def aboutToShow(self) -> None:
    """
    Calls Qt's 'void QPlatformMenu::aboutToShow()', a signal: the menu is
    about to be shown. QMenu emits its own 'aboutToShow' at it.
    """
    #  void QPlatformMenu::aboutToShow()
    self.uglySide.call('ritual_cute_platform_menu_about_to_show')

  def aboutToHide(self) -> None:
    """
    Calls Qt's 'void QPlatformMenu::aboutToHide()', a signal: the menu is
    about to be hidden. QMenu emits its own 'aboutToHide' at it.
    """
    #  void QPlatformMenu::aboutToHide()
    self.uglySide.call('ritual_cute_platform_menu_about_to_hide')
