"""
QPlatformMenuBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformMenuBar in
#  'qpa/qplatformmenu.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from . import QPlatformMenu, QPlatformMenuItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QWindow

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformMenuBar(QObject):
  """
  The cute side of Qt's QPlatformMenuBar: the menu bar Qt's platform has
  behind a QMenuBar, as macOS has one at the top of its screen.
  'QMenuBar.platformMenuBar()' gives it, or None where Qt draws the bar
  itself, as Windows and most systems do.

  It is built on the cute 'QObject', as Qt's QPlatformMenuBar is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function Qt's QPlatformMenuBar offers a program, 9 names in all:
  'metaObject', 'tr', 'insertMenu', 'removeMenu', 'syncMenu',
  'handleReparent', 'parentWindow', 'menuForTag' and 'createMenu'. It can be
  made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - 5 of them are abstract methods: a class of a program built on this one
    writes 'insertMenu', 'removeMenu', 'syncMenu', 'handleReparent' and
    'menuForTag'. Nothing of Qt takes such a bar: a QMenuBar has the one of
    the platform alone.
  - QMenuBar tells its bar of each of its menus itself.
  - 'QMenuBar.setNativeMenuBar(False)' has Qt remove the bar.
  - The system's own bar takes nothing but menus the system made.
  - A wrong argument is refused in Python and never reaches C++.
  - Qt tells when it has removed the C++ QPlatformMenuBar. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'static QString QPlatformMenuBar::tr(const char *s, const char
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
    #  static QString QPlatformMenuBar::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_menu_bar_tr',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformMenuBar'

  #  A C++ QPlatformMenuBar Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformMenuBar'
  #  The functions Qt calls itself; see 'CuteMixin'.
  __virtual_functions__ = {
      'insertMenu': (
          ('_ZN16QPlatformMenuBar10insertMenuEP13QPlatformMenuS1_',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformMenu'),
               ('address', 'address', 'QtGui:QPlatformMenu'),
           )),
      ),
      'removeMenu': (
          ('_ZN16QPlatformMenuBar10removeMenuEP13QPlatformMenu',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformMenu'),
           )),
      ),
      'syncMenu': (
          ('_ZN16QPlatformMenuBar8syncMenuEP13QPlatformMenu',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformMenu'),
           )),
      ),
      'handleReparent': (
          ('_ZN16QPlatformMenuBar14handleReparentEP7QWindow',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QWindow'),
           )),
      ),
      'parentWindow': (
          ('_ZNK16QPlatformMenuBar12parentWindowEv',
           ('address', 'address', 'QtGui:QWindow'),
           ()),
      ),
      'menuForTag': (
          ('_ZNK16QPlatformMenuBar10menuForTagEy',
           ('address', 'address', 'QtGui:QPlatformMenu'),
           (
               ('unsigned long long', 'number', ''),
           )),
      ),
      'createMenu': (
          ('_ZNK16QPlatformMenuBar10createMenuEv',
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
    Calls Qt's 'const QMetaObject *QPlatformMenuBar::metaObject() const'.

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPlatformMenuBar::metaObject() const
    address = self.uglySide.call(
        'ritual_cute_platform_menu_bar_meta_object')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def parentWindow(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QPlatformMenuBar::parentWindow() const': the window
    the bar belongs to. Qt's own says none.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back, or None for none.
    """
    #  QWindow *QPlatformMenuBar::parentWindow() const
    address = self.uglySide.call(
        'ritual_cute_platform_menu_bar_parent_window')
    from . import QWindow
    return QWindow._cuteAt(address)

  @AbstractCute
  def menuForTag(self, tag: int) -> Optional[QPlatformMenu]:
    """
    Qt's 'QPlatformMenu *QPlatformMenuBar::menuForTag(quintptr tag) const',
    an abstract method: the menu whose 'tag()' is a number. A class built on
    QPlatformMenuBar writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    tag : int
      Passed on as it is, from 0 to 2 ** 64 - 1.

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for what Qt gave back, or None for none.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().menuForTag(tag)': Qt has none of its own to run.
    """
    #  QPlatformMenu *QPlatformMenuBar::menuForTag(quintptr tag) const
    self._refuseOwn('menuForTag')
    address = self.uglySide.call(
        'ritual_cute_platform_menu_bar_menu_for_tag', tag)
    return QPlatformMenu._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QPlatformMenuBar::QPlatformMenuBar()' at once. Qt watches the
    object from then on. Only a class of a program that writes every abstract
    method is made.
    """
    #  QPlatformMenuBar::QPlatformMenuBar()
    self._noteCreation(QPlatformMenuBar, lambda: Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_menu_bar_new',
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
    infoSpec = """Qt's QPlatformMenuBar has no '%s' of its own: it is an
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

  @AbstractCute
  def insertMenu(
      self,
      menu: QPlatformMenu,
      before: Optional[QPlatformMenu],
  ) -> None:
    """
    Qt's 'void QPlatformMenuBar::insertMenu(QPlatformMenu *menu,
    QPlatformMenu *before)', an abstract method: puts a menu before another.
    A class built on QPlatformMenuBar writes it, and Qt calls what it wrote;
    see 'AbstractCute'. Called on an eldritch object, one of the system's
    own, it calls Qt.

    Parameters
    ----------

    menu : QPlatformMenu
      Passed on as the address of its C++ object.

    before : Optional[QPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object: the menu goes to the end.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().insertMenu(menu, before)': Qt has none of its own to run.

    TypeError
      On an eldritch object: what was handed over is not one the
      system made.
    """
    #  void QPlatformMenuBar::insertMenu(QPlatformMenu *menu,
    #      QPlatformMenu *before)
    self._refuseOwn('insertMenu')
    handedTo = QPlatformMenuItem._handedTo
    self.uglySide.call(
        'ritual_cute_platform_menu_bar_insert_menu',
        handedTo('menu', menu, QPlatformMenu),
        handedTo('before', before, QPlatformMenu, True),
    )

  @AbstractCute
  def removeMenu(self, menu: QPlatformMenu) -> None:
    """
    Qt's 'void QPlatformMenuBar::removeMenu(QPlatformMenu *menu)', an
    abstract method: takes a menu out. A class built on QPlatformMenuBar
    writes it, and Qt calls what it wrote; see 'AbstractCute'. Called on an
    eldritch object, one of the system's own, it calls Qt.

    Parameters
    ----------

    menu : QPlatformMenu
      Passed on as the address of its C++ object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().removeMenu(menu)': Qt has none of its own to run.

    TypeError
      On an eldritch object: what was handed over is not one the
      system made.
    """
    #  void QPlatformMenuBar::removeMenu(QPlatformMenu *menu)
    self._refuseOwn('removeMenu')
    self.uglySide.call(
        'ritual_cute_platform_menu_bar_remove_menu',
        QPlatformMenuItem._handedTo('menu', menu, QPlatformMenu),
    )

  @AbstractCute
  def syncMenu(self, menuItem: QPlatformMenu) -> None:
    """
    Qt's 'void QPlatformMenuBar::syncMenu(QPlatformMenu *menuItem)', an
    abstract method: a menu was told something new, which is to be shown. A
    class built on QPlatformMenuBar writes it, and Qt calls what it wrote;
    see 'AbstractCute'. Called on an eldritch object, one of the system's
    own, it calls Qt.

    Parameters
    ----------

    menuItem : QPlatformMenu
      Passed on as the address of its C++ object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().syncMenu(menuItem)': Qt has none of its own to run.

    TypeError
      On an eldritch object: what was handed over is not one the
      system made.
    """
    #  void QPlatformMenuBar::syncMenu(QPlatformMenu *menuItem)
    self._refuseOwn('syncMenu')
    self.uglySide.call(
        'ritual_cute_platform_menu_bar_sync_menu',
        QPlatformMenuItem._handedTo('menuItem', menuItem, QPlatformMenu),
    )

  @AbstractCute
  def handleReparent(self, newParentWindow: Optional[QWindow]) -> None:
    """
    Qt's 'void QPlatformMenuBar::handleReparent(QWindow *newParentWindow)',
    an abstract method: the bar belongs to another window now. A class built
    on QPlatformMenuBar writes it, and Qt calls what it wrote; see
    'AbstractCute'. Called on an eldritch object, one of the system's own, it
    calls Qt.

    Parameters
    ----------

    newParentWindow : Optional[QWindow]
      Passed on as the address of its C++ object, which the bar does not keep
      alive. None is passed on as no object: the bar belongs to no window.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program, as
      'super().handleReparent(newParentWindow)': Qt has none of its own to
      run.
    """
    #  void QPlatformMenuBar::handleReparent(QWindow *newParentWindow)
    self._refuseOwn('handleReparent')
    self.uglySide.call(
        'ritual_cute_platform_menu_bar_handle_reparent',
        self._lentAddressOf(newParentWindow),
    )

  def createMenu(self) -> Optional[QPlatformMenu]:
    """
    Calls Qt's 'QPlatformMenu *QPlatformMenuBar::createMenu() const': makes a
    menu that may be put into this bar. Qt's own asks the platform.

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for a new C++ object, which nothing removes
      until it is behind a QMenu or the program calls 'deleteLater()'. None
      where the platform has no menus of its own, and before there is a
      QGuiApplication.
    """
    #  QPlatformMenu *QPlatformMenuBar::createMenu() const
    address = self.uglySide.call('ritual_cute_platform_menu_bar_create_menu')
    return QPlatformMenu._cuteAt(address)
