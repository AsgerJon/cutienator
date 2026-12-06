"""
QQuickMenuBarPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickmenubar_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuickMenuBarPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QQuickContainerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from ..QtGui import QPalette, QPlatformMenuBar, QWindow
  from ..QtQuick import QQuickItem
  from . import QQuickMenu, QQuickMenuBar, QQuickMenuBarItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickItem = WAIT['QQuickItem']
  QQuickMenu = WAIT['QQuickMenu']
  QQuickMenuBar = WAIT['QQuickMenuBar']
  QQuickMenuBarItem = WAIT['QQuickMenuBarItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickMenuBarPrivate(QQuickContainerPrivate):
  """
  The cute side of Qt's QQuickMenuBarPrivate: a plain Python object standing
  in front of one C++ QQuickMenuBarPrivate.

  It is built on the cute 'QQuickContainerPrivate', as Qt's
  QQuickMenuBarPrivate is built on Qt's QQuickContainerPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickMenuBarPrivate that has a ritual and that
  Python can call so far, 36 names in all: 'q_func', 'get',
  'createItemFromDelegate', 'createMenuBarItem', 'openCurrentMenu',
  'closeCurrentMenu', 'activateMenuItem', 'activateItem', 'activateNextItem',
  'activatePreviousItem', 'onItemHovered', 'onItemTriggered',
  'onMenuAboutToHide', 'insertMenu', 'takeMenu', 'insertNativeMenu',
  'removeNativeMenu', 'syncMenuBarItemVisibilty', 'window', 'menuIndex',
  'nativeHandle', 'useNativeMenuBar', 'useNativeMenu',
  'syncNativeMenuBarVisible', 'createNativeMenuBar', 'removeNativeMenuBar',
  'getContentWidth', 'getContentHeight', 'itemImplicitWidthChanged',
  'itemImplicitHeightChanged', 'contentData_append', 'menus_append',
  'menus_count', 'menus_at', 'menus_clear', 'defaultPalette'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickMenuBarPrivate that Python can read are attributes, 6 in all:
  'closingCurrentMenu', 'altPressed', 'currentMenuOpen', 'delegate',
  'currentItem', 'windowContentItem'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickMenuBar *QQuickMenuBarPrivate::q_func() const': takes
    in Python what 'QQuickMenuBar *QQuickMenuBarPrivate::q_func()' takes.
  - Qt's 'QQmlListProperty<QQuickMenu> QQuickMenuBarPrivate::menus()': gives
    a type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QObject> QQuickMenuBarPrivate::contentData()':
    gives a type Python has no way to take yet.
  - Qt's 'writes the data member QPointer<QQuickMenuBarItem>
    QQuickMenuBarPrivate::currentItem': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickMenuBarPrivate::windowContentItem': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickMenuBarPrivate is created at the first use, not by
    'QQuickMenuBarPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickMenuBarPrivate.
  - Each name of Qt's QQuickMenuBarPrivate that has no cute function yet,
    'menus', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickMenuBar)
  @overload(NoneType)
  def get(
      menuBar: Optional[QQuickMenuBar],
  ) -> Optional[QQuickMenuBarPrivate]:
    """
    Calls Qt's 'QQuickMenuBarPrivate *QQuickMenuBarPrivate::get(QQuickMenuBar
    *menuBar)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmenubarprivate.html#get

    Parameters
    ----------

    menuBar : Optional[QQuickMenuBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickMenuBarPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMenuBarPrivate *QQuickMenuBarPrivate::get(QQuickMenuBar
    #      *menuBar)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickMenuBarPrivate3getEP13QQuickMenuBar',
        CuteMixin._addressOf(menuBar),
    )
    return QQuickMenuBarPrivate._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def contentData_append(
      prop: Optional[int],
      obj: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickMenuBarPrivate::contentData_append(QQmlListProperty<QObject> *prop,
    QObject *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#contentData_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    obj : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickMenuBarPrivate::contentData_append(QQmlListProperty<QObject>
    #      *prop, QObject *obj)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickMenuBarPrivate18contentData_appendEP16QQmlListPro'
        'pertyI7QObjectEPS1_',
        prop, CuteMixin._addressOf(obj, 'QObject'),
    )

  @staticmethod
  @overload(int, QQuickMenu)
  @overload(int, NoneType)
  @overload(NoneType, QQuickMenu)
  @overload(NoneType, NoneType)
  def menus_append(prop: Optional[int], obj: Optional[QQuickMenu]) -> None:
    """
    Calls Qt's 'void
    QQuickMenuBarPrivate::menus_append(QQmlListProperty<QQuickMenu> *prop,
    QQuickMenu *obj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#menus_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickMenu>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    obj : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::menus_append(QQmlListProperty<QQuickMenu>
    #      *prop, QQuickMenu *obj)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickMenuBarPrivate12menus_appendEP16QQmlListPropertyI'
        '10QQuickMenuEPS1_',
        prop, CuteMixin._addressOf(obj),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def menus_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickMenuBarPrivate::menus_count(QQmlListProperty<QQuickMenu> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#menus_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickMenu>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QQuickMenuBarPrivate::menus_count(QQmlListProperty<QQuickMenu>
    #      *prop)
    return Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickMenuBarPrivate11menus_countEP16QQmlListPropertyI1'
        '0QQuickMenuE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def menus_at(prop: Optional[int], index: int) -> Optional[QQuickMenu]:
    """
    Calls Qt's 'QQuickMenu
    *QQuickMenuBarPrivate::menus_at(QQmlListProperty<QQuickMenu> *prop,
    qsizetype index)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmenubarprivate.html#menus_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickMenu>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMenu
    #      *QQuickMenuBarPrivate::menus_at(QQmlListProperty<QQuickMenu>
    #      *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickMenuBarPrivate8menus_atEP16QQmlListPropertyI10QQu'
        'ickMenuEx',
        prop, index,
    )
    from . import QQuickMenu
    return QQuickMenu._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def menus_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickMenuBarPrivate::menus_clear(QQmlListProperty<QQuickMenu> *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#menus_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickMenu>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickMenuBarPrivate::menus_clear(QQmlListProperty<QQuickMenu>
    #      *prop)
    Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickMenuBarPrivate11menus_clearEP16QQmlListPropertyI1'
        '0QQuickMenuE',
        prop,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickMenuBarPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickMenuBarPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  closingCurrentMenu = Field()
  altPressed = Field()
  currentMenuOpen = Field()
  delegate = Field()
  currentItem = Field()
  windowContentItem = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @closingCurrentMenu.GET
  def _getClosingCurrentMenu(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMenuBarPrivate::closingCurrentMenu'.
    """
    #  reads the data member bool QQuickMenuBarPrivate::closingCurrentMenu
    return self.uglySide.call(
        'ritual_get_20QQuickMenuBarPrivate18closingCurrentMenu',
    )

  @altPressed.GET
  def _getAltPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMenuBarPrivate::altPressed'.
    """
    #  reads the data member bool QQuickMenuBarPrivate::altPressed
    return self.uglySide.call(
        'ritual_get_20QQuickMenuBarPrivate10altPressed',
    )

  @currentMenuOpen.GET
  def _getCurrentMenuOpen(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickMenuBarPrivate::currentMenuOpen'.
    """
    #  reads the data member bool QQuickMenuBarPrivate::currentMenuOpen
    return self.uglySide.call(
        'ritual_get_20QQuickMenuBarPrivate15currentMenuOpen',
    )

  @delegate.GET
  def _getDelegate(self) -> Optional[QQmlComponent]:
    """
    Reads Qt's data member 'QQmlComponent * QQuickMenuBarPrivate::delegate'.
    """
    #  reads the data member QQmlComponent * QQuickMenuBarPrivate::delegate
    address = self.uglySide.call(
        'ritual_get_20QQuickMenuBarPrivate8delegate',
    )
    from ..QtQml import QQmlComponent
    return QQmlComponent._cuteAt(address)

  @currentItem.GET
  def _getCurrentItem(self) -> Optional[QQuickMenuBarItem]:
    """
    Reads Qt's data member 'QPointer<QQuickMenuBarItem>
    QQuickMenuBarPrivate::currentItem'.
    """
    #  reads the data member QPointer<QQuickMenuBarItem>
    #      QQuickMenuBarPrivate::currentItem
    address = self.uglySide.call(
        'ritual_get_20QQuickMenuBarPrivate11currentItem',
    )
    from . import QQuickMenuBarItem
    return QQuickMenuBarItem._cuteAt(address)

  @windowContentItem.GET
  def _getWindowContentItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickMenuBarPrivate::windowContentItem'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickMenuBarPrivate::windowContentItem
    address = self.uglySide.call(
        'ritual_get_20QQuickMenuBarPrivate17windowContentItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  def window(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickMenuBarPrivate::window() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmenubarprivate.html#window

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickMenuBarPrivate::window() const
    address = self.uglySide.call('ritual_ZNK20QQuickMenuBarPrivate6windowEv')
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  @overload(QQuickMenu)
  @overload(NoneType)
  def menuIndex(self, menu: Optional[QQuickMenu]) -> int:
    """
    Calls Qt's 'int QQuickMenuBarPrivate::menuIndex(QQuickMenu *menu) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#menuIndex

    Parameters
    ----------

    menu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QQuickMenuBarPrivate::menuIndex(QQuickMenu *menu) const
    return self.uglySide.call(
        'ritual_ZNK20QQuickMenuBarPrivate9menuIndexEP10QQuickMenu',
        self._addressOf(menu),
    )

  def nativeHandle(self) -> Optional[QPlatformMenuBar]:
    """
    Calls Qt's 'QPlatformMenuBar *QQuickMenuBarPrivate::nativeHandle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#nativeHandle

    Returns
    -------

    Optional[QPlatformMenuBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenuBar *QQuickMenuBarPrivate::nativeHandle() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickMenuBarPrivate12nativeHandleEv',
    )
    from ..QtGui import QPlatformMenuBar
    return QPlatformMenuBar._cuteAt(address)

  def useNativeMenuBar(self) -> bool:
    """
    Calls Qt's 'bool QQuickMenuBarPrivate::useNativeMenuBar() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#useNativeMenuBar
    """
    #  bool QQuickMenuBarPrivate::useNativeMenuBar() const
    return self.uglySide.call(
        'ritual_ZNK20QQuickMenuBarPrivate16useNativeMenuBarEv',
    )

  @overload(QQuickMenu)
  @overload(NoneType)
  def useNativeMenu(self, menu: Optional[QQuickMenu]) -> bool:
    """
    Calls Qt's 'bool QQuickMenuBarPrivate::useNativeMenu(const QQuickMenu
    *menu) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#useNativeMenu

    Parameters
    ----------

    menu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickMenuBarPrivate::useNativeMenu(const QQuickMenu *menu) const
    return self.uglySide.call(
        'ritual_ZNK20QQuickMenuBarPrivate13useNativeMenuEPK10QQuickMenu',
        self._addressOf(menu),
    )

  def getContentWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickMenuBarPrivate::getContentWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#getContentWidth
    """
    #  qreal QQuickMenuBarPrivate::getContentWidth() const
    ritual = 'ritual_ZNK20QQuickMenuBarPrivate15getContentWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QQuickMenuBarPrivate15getContentWidthEv'
    return self.uglySide.call(ritual)

  def getContentHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickMenuBarPrivate::getContentHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#getContentHeight
    """
    #  qreal QQuickMenuBarPrivate::getContentHeight() const
    ritual = 'ritual_ZNK20QQuickMenuBarPrivate16getContentHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QQuickMenuBarPrivate16getContentHeightEv'
    return self.uglySide.call(ritual)

  def defaultPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QQuickMenuBarPrivate::defaultPalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#defaultPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QQuickMenuBarPrivate::defaultPalette() const
    ritual = 'ritual_ZNK20QQuickMenuBarPrivate14defaultPaletteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QQuickMenuBarPrivate14defaultPaletteEv'
    address = self.uglySide.call(ritual)
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @closingCurrentMenu.SET
  def _setClosingCurrentMenu(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMenuBarPrivate::closingCurrentMenu'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closingCurrentMenu', value, bool)
    #  writes the data member bool QQuickMenuBarPrivate::closingCurrentMenu
    self.uglySide.call(
        'ritual_set_20QQuickMenuBarPrivate18closingCurrentMenu', value,
    )

  @altPressed.SET
  def _setAltPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMenuBarPrivate::altPressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('altPressed', value, bool)
    #  writes the data member bool QQuickMenuBarPrivate::altPressed
    self.uglySide.call(
        'ritual_set_20QQuickMenuBarPrivate10altPressed', value,
    )

  @currentMenuOpen.SET
  def _setCurrentMenuOpen(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickMenuBarPrivate::currentMenuOpen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('currentMenuOpen', value, bool)
    #  writes the data member bool QQuickMenuBarPrivate::currentMenuOpen
    self.uglySide.call(
        'ritual_set_20QQuickMenuBarPrivate15currentMenuOpen', value,
    )

  @delegate.SET
  def _setDelegate(self, value: QQmlComponent) -> None:
    """
    Writes Qt's data member 'QQmlComponent * QQuickMenuBarPrivate::delegate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlComponent
    if not isinstance(value, (QQmlComponent, NoneType)):
      raise TypeException('delegate', value, QQmlComponent, NoneType)
    #  writes the data member QQmlComponent * QQuickMenuBarPrivate::delegate
    self.uglySide.call(
        'ritual_set_20QQuickMenuBarPrivate8delegate', self._addressOf(value),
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
    Notes what was given, for Qt's
    'QQuickMenuBarPrivate::QQuickMenuBarPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#QQuickMenuBarPrivate
    """
    #  QQuickMenuBarPrivate::QQuickMenuBarPrivate()
    self._noteCreation(QQuickMenuBarPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN20QQuickMenuBarPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickMenuBar]:
    """
    Calls Qt's 'QQuickMenuBar *QQuickMenuBarPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmenubarprivate.html#q_func

    Returns
    -------

    Optional[QQuickMenuBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMenuBar *QQuickMenuBarPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QQuickMenuBarPrivate6q_funcEv')
    from . import QQuickMenuBar
    return QQuickMenuBar._cuteAt(address)

  def createItemFromDelegate(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickMenuBarPrivate::createItemFromDelegate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#createItemFromDelegate

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickMenuBarPrivate::createItemFromDelegate()
    address = self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate22createItemFromDelegateEv',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @overload(QQuickMenu)
  @overload(NoneType)
  def createMenuBarItem(
      self,
      menu: Optional[QQuickMenu],
  ) -> Optional[QQuickMenuBarItem]:
    """
    Calls Qt's 'QQuickMenuBarItem
    *QQuickMenuBarPrivate::createMenuBarItem(QQuickMenu *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#createMenuBarItem

    Parameters
    ----------

    menu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickMenuBarItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMenuBarItem *QQuickMenuBarPrivate::createMenuBarItem(QQuickMenu
    #      *menu)
    address = self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate17createMenuBarItemEP10QQuickMenu',
        self._addressOf(menu),
    )
    from . import QQuickMenuBarItem
    return QQuickMenuBarItem._cuteAt(address)

  def openCurrentMenu(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::openCurrentMenu()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#openCurrentMenu
    """
    #  void QQuickMenuBarPrivate::openCurrentMenu()
    self.uglySide.call('ritual_ZN20QQuickMenuBarPrivate15openCurrentMenuEv')

  def closeCurrentMenu(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::closeCurrentMenu()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#closeCurrentMenu
    """
    #  void QQuickMenuBarPrivate::closeCurrentMenu()
    self.uglySide.call('ritual_ZN20QQuickMenuBarPrivate16closeCurrentMenuEv')

  @overload(int)
  def activateMenuItem(self, index: int) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::activateMenuItem(int index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#activateMenuItem

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  void QQuickMenuBarPrivate::activateMenuItem(int index)
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate16activateMenuItemEi', index,
    )

  @overload(QQuickMenuBarItem)
  @overload(NoneType)
  def activateItem(self, item: Optional[QQuickMenuBarItem]) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::activateItem(QQuickMenuBarItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#activateItem

    Parameters
    ----------

    item : Optional[QQuickMenuBarItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::activateItem(QQuickMenuBarItem *item)
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate12activateItemEP17QQuickMenuBarItem',
        self._addressOf(item),
    )

  def activateNextItem(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::activateNextItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#activateNextItem
    """
    #  void QQuickMenuBarPrivate::activateNextItem()
    self.uglySide.call('ritual_ZN20QQuickMenuBarPrivate16activateNextItemEv')

  def activatePreviousItem(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::activatePreviousItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#activatePreviousItem
    """
    #  void QQuickMenuBarPrivate::activatePreviousItem()
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate20activatePreviousItemEv',
    )

  def onItemHovered(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::onItemHovered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#onItemHovered
    """
    #  void QQuickMenuBarPrivate::onItemHovered()
    self.uglySide.call('ritual_ZN20QQuickMenuBarPrivate13onItemHoveredEv')

  def onItemTriggered(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::onItemTriggered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#onItemTriggered
    """
    #  void QQuickMenuBarPrivate::onItemTriggered()
    self.uglySide.call('ritual_ZN20QQuickMenuBarPrivate15onItemTriggeredEv')

  @overload(QQuickMenu)
  @overload(NoneType)
  def onMenuAboutToHide(self, menu: Optional[QQuickMenu]) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::onMenuAboutToHide(QQuickMenu
    *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#onMenuAboutToHide

    Parameters
    ----------

    menu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::onMenuAboutToHide(QQuickMenu *menu)
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate17onMenuAboutToHideEP10QQuickMenu',
        self._addressOf(menu),
    )

  @overload(int, QQuickMenu, QQuickMenuBarItem)
  @overload(int, QQuickMenu, NoneType)
  @overload(int, NoneType, QQuickMenuBarItem)
  @overload(int, NoneType, NoneType)
  def insertMenu(
      self,
      index: int,
      menu: Optional[QQuickMenu],
      delegateItem: Optional[QQuickMenuBarItem],
  ) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::insertMenu(int index, QQuickMenu
    *menu, QQuickMenuBarItem *delegateItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#insertMenu

    Parameters
    ----------

    index : int
      Passed on as it is.

    menu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    delegateItem : Optional[QQuickMenuBarItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::insertMenu(int index, QQuickMenu *menu,
    #      QQuickMenuBarItem *delegateItem)
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate10insertMenuEiP10QQuickMenuP17QQuic'
        'kMenuBarItem',
        index, self._addressOf(menu), self._addressOf(delegateItem),
    )

  @overload(int)
  def takeMenu(self, index: int) -> Optional[QQuickMenu]:
    """
    Calls Qt's 'QQuickMenu *QQuickMenuBarPrivate::takeMenu(int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickmenubarprivate.html#takeMenu

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMenu *QQuickMenuBarPrivate::takeMenu(int index)
    address = self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate8takeMenuEi', index,
    )
    from . import QQuickMenu
    return QQuickMenu._cuteAt(address)

  @overload(QQuickMenu)
  @overload(NoneType)
  def insertNativeMenu(self, menu: Optional[QQuickMenu]) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::insertNativeMenu(QQuickMenu
    *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#insertNativeMenu

    Parameters
    ----------

    menu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::insertNativeMenu(QQuickMenu *menu)
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate16insertNativeMenuEP10QQuickMenu',
        self._addressOf(menu),
    )

  @overload(QQuickMenu)
  @overload(NoneType)
  def removeNativeMenu(self, menu: Optional[QQuickMenu]) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::removeNativeMenu(QQuickMenu
    *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#removeNativeMenu

    Parameters
    ----------

    menu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::removeNativeMenu(QQuickMenu *menu)
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate16removeNativeMenuEP10QQuickMenu',
        self._addressOf(menu),
    )

  @overload(QQuickMenuBarItem)
  @overload(NoneType)
  def syncMenuBarItemVisibilty(
      self,
      menuBarItem: Optional[QQuickMenuBarItem],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickMenuBarPrivate::syncMenuBarItemVisibilty(QQuickMenuBarItem
    *menuBarItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#syncMenuBarItemVisibilty

    Parameters
    ----------

    menuBarItem : Optional[QQuickMenuBarItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::syncMenuBarItemVisibilty(QQuickMenuBarItem
    #      *menuBarItem)
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate24syncMenuBarItemVisibiltyEP17QQuic'
        'kMenuBarItem',
        self._addressOf(menuBarItem),
    )

  def syncNativeMenuBarVisible(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::syncNativeMenuBarVisible()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#syncNativeMenuBarVisible
    """
    #  void QQuickMenuBarPrivate::syncNativeMenuBarVisible()
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate24syncNativeMenuBarVisibleEv',
    )

  def createNativeMenuBar(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::createNativeMenuBar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#createNativeMenuBar
    """
    #  void QQuickMenuBarPrivate::createNativeMenuBar()
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate19createNativeMenuBarEv',
    )

  def removeNativeMenuBar(self) -> None:
    """
    Calls Qt's 'void QQuickMenuBarPrivate::removeNativeMenuBar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#removeNativeMenuBar
    """
    #  void QQuickMenuBarPrivate::removeNativeMenuBar()
    self.uglySide.call(
        'ritual_ZN20QQuickMenuBarPrivate19removeNativeMenuBarEv',
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickMenuBarPrivate::itemImplicitWidthChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html#itemImplicitWidthChanged

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::itemImplicitWidthChanged(QQuickItem *item)
    ritual = (
        'ritual_ZN20QQuickMenuBarPrivate24itemImplicitWidthChangedEP10QQuic'
        'kItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickMenuBarPrivate24itemImplicitWidthChangedEP1'
          '0QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickMenuBarPrivate::itemImplicitHeightChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickmenubarprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickMenuBarPrivate::itemImplicitHeightChanged(QQuickItem *item)
    ritual = (
        'ritual_ZN20QQuickMenuBarPrivate25itemImplicitHeightChangedEP10QQui'
        'ckItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QQuickMenuBarPrivate25itemImplicitHeightChangedEP'
          '10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @staticmethod
  def menus(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickMenu> QQuickMenuBarPrivate::menus()': gives
    a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickMenuBarPrivate.menus' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickMenu> QQuickMenuBarPrivate::menus()': "
        "gives a type Python has no way to take yet.")
