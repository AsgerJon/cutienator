"""
QQuickLabsPlatformMenu binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformmenu_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickLabsPlatformMenu to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QPlatformMenu

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickLabsPlatformMenuBar, QQuickLabsPlatformMenuItem
  from . import QQuickLabsPlatformSystemTrayIcon
  from ..QtCore import QMetaObject, QObject, QPoint
  from ..QtGui import QFont, QWindow
  from ..QtQml import QQmlV4Function
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QQmlV4Function = WAIT['QQmlV4Function']
  QQuickItem = WAIT['QQuickItem']
  QQuickLabsPlatformMenuItem = WAIT['QQuickLabsPlatformMenuItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLabsPlatformMenu(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLabsPlatformMenu: a plain Python object
  standing in front of one C++ QQuickLabsPlatformMenu.

  What exists
  -----------

  Every function of Qt's QQuickLabsPlatformMenu that has a ritual and that
  Python can call so far, 41 names in all: 'metaObject',
  'qmlExtendedNamespace', 'handle', 'menuBar', 'parentMenu',
  'systemTrayIcon', 'isEnabled', 'isVisible', 'minimumWidth', 'type',
  'title', 'font', 'addItem', 'removeItem', 'addMenu', 'removeMenu', 'clear',
  'open', 'close', 'aboutToShow', 'aboutToHide', 'itemsChanged',
  'menuBarChanged', 'parentMenuChanged', 'systemTrayIconChanged',
  'titleChanged', 'enabledChanged', 'visibleChanged', 'minimumWidthChanged',
  'fontChanged', 'typeChanged', 'iconChanged', 'classBegin',
  'componentComplete', 'findWindow', 'data_count', 'data_at', 'data_clear',
  'items_count', 'items_at', 'updateIcon'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QQuickLabsPlatformMenu that Python can read are attributes,
  15 in all: 'm_complete', 'm_enabled', 'm_visible', 'm_minimumWidth',
  'm_type', 'm_title', 'm_font', 'm_data', 'm_items', 'm_menuBar',
  'm_parentMenu', 'm_systemTrayIcon', 'm_menuItem', 'm_iconLoader',
  'm_handle'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickLabsPlatformMenu::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickLabsPlatformMenu::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickLabsPlatformMenu::qt_qmlMarker_extendedNamespace()': one
    of Qt's own inner workings.
  - Qt's 'QQuickLabsPlatformMenu::~QQuickLabsPlatformMenu()': the destructor:
    Python never removes a C++ QQuickLabsPlatformMenu.

  What has no ritual
  ------------------

  28 of the 73 functions Qt declares: 23 leans on 'QQuickLabsPlatformMenu; 2
  not a gap; 2 the compiler refuses its ritual as it would be written here; 1
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickLabsPlatformMenu is created at the first use, not by
    'QQuickLabsPlatformMenu(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLabsPlatformMenu.
  - Qt tells when it has removed the C++ QQuickLabsPlatformMenu. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickLabsPlatformMenu that has no cute function yet,
    '__init__', 'create', 'data', 'data_append', 'destroy', 'icon',
    'iconLoader', 'insertItem', 'insertMenu', 'items', 'items_append',
    'items_clear', 'menuItem', 'setEnabled', 'setFont', 'setIcon',
    'setMenuBar', 'setMinimumWidth', 'setParentMenu', 'setSystemTrayIcon',
    'setTitle', 'setType', 'setVisible', 'sync', 'unparentSubmenus', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def qmlExtendedNamespace() -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuickLabsPlatformMenu::qmlExtendedNamespace()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#qmlExtendedNamespace

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickLabsPlatformMenu::qmlExtendedNamespace()
    address = Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN22QQuickLabsPlatformMenu20qmlExtendedNamespaceEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickLabsPlatformMenu::data_count(QQmlListProperty<QObject> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#data_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickLabsPlatformMenu::data_count(QQmlListProperty<QObject>
    #      *property)
    return Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN22QQuickLabsPlatformMenu10data_countEP16QQmlListPropertyI'
        '7QObjectE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def data_at(property: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuickLabsPlatformMenu::data_at(QQmlListProperty<QObject> *property,
    qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#data_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickLabsPlatformMenu::data_at(QQmlListProperty<QObject>
    #      *property, qsizetype index)
    address = Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN22QQuickLabsPlatformMenu7data_atEP16QQmlListPropertyI7QOb'
        'jectEx',
        property, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_clear(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformMenu::data_clear(QQmlListProperty<QObject> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#data_clear

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickLabsPlatformMenu::data_clear(QQmlListProperty<QObject>
    #      *property)
    Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN22QQuickLabsPlatformMenu10data_clearEP16QQmlListPropertyI'
        '7QObjectE',
        property,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def items_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuickLabsPlatformMenu::items_count(
    QQmlListProperty<QQuickLabsPlatformMenuItem> *property)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#items_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickLabsPlatformMenuItem>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.
    """
    #  qsizetype QQuickLabsPlatformMenu::items_count(
    #      QQmlListProperty<QQuickLabsPlatformMenuItem> *property)
    return Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN22QQuickLabsPlatformMenu11items_countEP16QQmlListProperty'
        'I26QQuickLabsPlatformMenuItemE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def items_at(
      property: Optional[int],
      index: int,
  ) -> Optional[QQuickLabsPlatformMenuItem]:
    """
    Calls Qt's 'QQuickLabsPlatformMenuItem *QQuickLabsPlatformMenu::items_at(
    QQmlListProperty<QQuickLabsPlatformMenuItem> *property, qsizetype
    index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#items_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QQuickLabsPlatformMenuItem>', which
      no cute class stands for, as a number: an int, passed on as it is. None
      is passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickLabsPlatformMenuItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformMenuItem *QQuickLabsPlatformMenu::items_at(
    #      QQmlListProperty<QQuickLabsPlatformMenuItem> *property, qsizetype
    #      index)
    address = Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN22QQuickLabsPlatformMenu8items_atEP16QQmlListPropertyI26Q'
        'QuickLabsPlatformMenuItemEx',
        property, index,
    )
    from . import QQuickLabsPlatformMenuItem
    return QQuickLabsPlatformMenuItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLabsPlatformMenu'
  #  The signals Qt declares in QQuickLabsPlatformMenu, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'aboutToShow', 'aboutToHide', 'itemsChanged', 'menuBarChanged',
      'parentMenuChanged', 'systemTrayIconChanged', 'titleChanged',
      'enabledChanged', 'visibleChanged', 'minimumWidthChanged',
      'fontChanged', 'typeChanged', 'iconChanged',
  )

  #  A C++ QQuickLabsPlatformMenu Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickLabsPlatformMenu'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLabsPlatformMenu, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_complete = Field()
  m_enabled = Field()
  m_visible = Field()
  m_minimumWidth = Field()
  m_type = Field()
  m_title = Field()
  m_font = Field()
  m_data = Field()
  m_items = Field()
  m_menuBar = Field()
  m_parentMenu = Field()
  m_systemTrayIcon = Field()
  m_menuItem = Field()
  m_iconLoader = Field()
  m_handle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_complete.GET
  def _getM_complete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenu::m_complete'.
    """
    #  reads the data member bool QQuickLabsPlatformMenu::m_complete
    return self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu10m_complete',
    )

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenu::m_enabled'.
    """
    #  reads the data member bool QQuickLabsPlatformMenu::m_enabled
    return self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu9m_enabled',
    )

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenu::m_visible'.
    """
    #  reads the data member bool QQuickLabsPlatformMenu::m_visible
    return self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu9m_visible',
    )

  @m_minimumWidth.GET
  def _getM_minimumWidth(self) -> int:
    """
    Reads Qt's data member 'int QQuickLabsPlatformMenu::m_minimumWidth'.
    """
    #  reads the data member int QQuickLabsPlatformMenu::m_minimumWidth
    return self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu14m_minimumWidth',
    )

  @m_type.GET
  def _getM_type(self) -> QPlatformMenu.MenuType:
    """
    Reads Qt's data member 'QPlatformMenu::MenuType
    QQuickLabsPlatformMenu::m_type'.
    """
    #  reads the data member QPlatformMenu::MenuType
    #      QQuickLabsPlatformMenu::m_type
    return QPlatformMenu.MenuType(self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu6m_type',
    ))

  @m_title.GET
  def _getM_title(self) -> str:
    """
    Reads Qt's data member 'QString QQuickLabsPlatformMenu::m_title'.
    """
    #  reads the data member QString QQuickLabsPlatformMenu::m_title
    return self.uglySide.call('ritual_get_22QQuickLabsPlatformMenu7m_title')

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickLabsPlatformMenu::m_font' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QQuickLabsPlatformMenu. It keeps this object alive while it
    is held.
    """
    #  reads the data member QFont QQuickLabsPlatformMenu::m_font
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu6m_font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_data.GET
  def _getM_data(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QList<QObject *> QQuickLabsPlatformMenu::m_data'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickLabsPlatformMenu. It keeps this object
    alive while it is held.
    """
    #  reads the data member QList<QObject *> QQuickLabsPlatformMenu::m_data
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu6m_data',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @m_items.GET
  def _getM_items(self) -> QList[QQuickLabsPlatformMenuItem]:
    """
    Reads Qt's data member 'QList<QQuickLabsPlatformMenuItem *>
    QQuickLabsPlatformMenu::m_items' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickLabsPlatformMenu. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickLabsPlatformMenuItem *>
    #      QQuickLabsPlatformMenu::m_items
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu7m_items',
    )
    from . import QQuickLabsPlatformMenuItem
    return QList[QQuickLabsPlatformMenuItem]._cuteInside(address, self)

  @m_menuBar.GET
  def _getM_menuBar(self) -> Optional[QQuickLabsPlatformMenuBar]:
    """
    Reads Qt's data member 'QQuickLabsPlatformMenuBar *
    QQuickLabsPlatformMenu::m_menuBar'.
    """
    #  reads the data member QQuickLabsPlatformMenuBar *
    #      QQuickLabsPlatformMenu::m_menuBar
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu9m_menuBar',
    )
    from . import QQuickLabsPlatformMenuBar
    return QQuickLabsPlatformMenuBar._cuteAt(address)

  @m_parentMenu.GET
  def _getM_parentMenu(self) -> Optional[QQuickLabsPlatformMenu]:
    """
    Reads Qt's data member 'QQuickLabsPlatformMenu *
    QQuickLabsPlatformMenu::m_parentMenu'.
    """
    #  reads the data member QQuickLabsPlatformMenu *
    #      QQuickLabsPlatformMenu::m_parentMenu
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu12m_parentMenu',
    )
    return QQuickLabsPlatformMenu._cuteAt(address)

  @m_systemTrayIcon.GET
  def _getM_systemTrayIcon(
      self,
  ) -> Optional[QQuickLabsPlatformSystemTrayIcon]:
    """
    Reads Qt's data member 'QQuickLabsPlatformSystemTrayIcon *
    QQuickLabsPlatformMenu::m_systemTrayIcon'.
    """
    #  reads the data member QQuickLabsPlatformSystemTrayIcon *
    #      QQuickLabsPlatformMenu::m_systemTrayIcon
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu16m_systemTrayIcon',
    )
    from . import QQuickLabsPlatformSystemTrayIcon
    return QQuickLabsPlatformSystemTrayIcon._cuteAt(address)

  @m_menuItem.GET
  def _getM_menuItem(self) -> Optional[QQuickLabsPlatformMenuItem]:
    """
    Reads Qt's data member 'QQuickLabsPlatformMenuItem *
    QQuickLabsPlatformMenu::m_menuItem'.
    """
    #  reads the data member QQuickLabsPlatformMenuItem *
    #      QQuickLabsPlatformMenu::m_menuItem
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu10m_menuItem',
    )
    from . import QQuickLabsPlatformMenuItem
    return QQuickLabsPlatformMenuItem._cuteAt(address)

  @m_iconLoader.GET
  def _getM_iconLoader(self) -> Optional[QQuickLabsPlatformIconLoader]:
    """
    Reads Qt's data member 'QQuickLabsPlatformIconLoader *
    QQuickLabsPlatformMenu::m_iconLoader'.
    """
    #  reads the data member QQuickLabsPlatformIconLoader *
    #      QQuickLabsPlatformMenu::m_iconLoader
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu12m_iconLoader',
    )
    from . import QQuickLabsPlatformIconLoader
    return QQuickLabsPlatformIconLoader._cuteAt(address)

  @m_handle.GET
  def _getM_handle(self) -> Optional[QPlatformMenu]:
    """
    Reads Qt's data member 'QPlatformMenu *
    QQuickLabsPlatformMenu::m_handle'.
    """
    #  reads the data member QPlatformMenu * QQuickLabsPlatformMenu::m_handle
    address = self.uglySide.call(
        'ritual_get_22QQuickLabsPlatformMenu8m_handle',
    )
    return QPlatformMenu._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickLabsPlatformMenu::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickLabsPlatformMenu::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def handle(self) -> Optional[QPlatformMenu]:
    """
    Calls Qt's 'QPlatformMenu *QQuickLabsPlatformMenu::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#handle

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenu *QQuickLabsPlatformMenu::handle() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu6handleEv',
    )
    return QPlatformMenu._cuteAt(address)

  def menuBar(self) -> Optional[QQuickLabsPlatformMenuBar]:
    """
    Calls Qt's 'QQuickLabsPlatformMenuBar *QQuickLabsPlatformMenu::menuBar()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#menuBar

    Returns
    -------

    Optional[QQuickLabsPlatformMenuBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformMenuBar *QQuickLabsPlatformMenu::menuBar() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu7menuBarEv',
    )
    from . import QQuickLabsPlatformMenuBar
    return QQuickLabsPlatformMenuBar._cuteAt(address)

  def parentMenu(self) -> Optional[QQuickLabsPlatformMenu]:
    """
    Calls Qt's 'QQuickLabsPlatformMenu *QQuickLabsPlatformMenu::parentMenu()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#parentMenu

    Returns
    -------

    Optional[QQuickLabsPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformMenu *QQuickLabsPlatformMenu::parentMenu() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu10parentMenuEv',
    )
    return QQuickLabsPlatformMenu._cuteAt(address)

  def systemTrayIcon(self) -> Optional[QQuickLabsPlatformSystemTrayIcon]:
    """
    Calls Qt's 'QQuickLabsPlatformSystemTrayIcon
    *QQuickLabsPlatformMenu::systemTrayIcon() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#systemTrayIcon

    Returns
    -------

    Optional[QQuickLabsPlatformSystemTrayIcon]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformSystemTrayIcon
    #      *QQuickLabsPlatformMenu::systemTrayIcon() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu14systemTrayIconEv',
    )
    from . import QQuickLabsPlatformSystemTrayIcon
    return QQuickLabsPlatformSystemTrayIcon._cuteAt(address)

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenu::isEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#isEnabled
    """
    #  bool QQuickLabsPlatformMenu::isEnabled() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu9isEnabledEv',
    )

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenu::isVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#isVisible
    """
    #  bool QQuickLabsPlatformMenu::isVisible() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu9isVisibleEv',
    )

  def minimumWidth(self) -> int:
    """
    Calls Qt's 'int QQuickLabsPlatformMenu::minimumWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#minimumWidth
    """
    #  int QQuickLabsPlatformMenu::minimumWidth() const
    return self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu12minimumWidthEv',
    )

  def type(self) -> QPlatformMenu.MenuType:
    """
    Calls Qt's 'QPlatformMenu::MenuType QQuickLabsPlatformMenu::type()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#type

    Returns
    -------

    QPlatformMenu.MenuType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPlatformMenu.MenuType(number)' gives.
    """
    #  QPlatformMenu::MenuType QQuickLabsPlatformMenu::type() const
    return QPlatformMenu.MenuType(self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu4typeEv',
    ))

  def title(self) -> str:
    """
    Calls Qt's 'QString QQuickLabsPlatformMenu::title() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#title

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickLabsPlatformMenu::title() const
    return self.uglySide.call('ritual_ZNK22QQuickLabsPlatformMenu5titleEv')

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QQuickLabsPlatformMenu::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QQuickLabsPlatformMenu::font() const
    address = self.uglySide.call('ritual_ZNK22QQuickLabsPlatformMenu4fontEv')
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  @overload(QQuickItem, QPoint)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QPoint)
  @overload(NoneType, NoneType)
  def findWindow(
      self,
      target: Optional[QQuickItem],
      offset: Optional[QPoint],
  ) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickLabsPlatformMenu::findWindow(QQuickItem
    *target, QPoint *offset) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#findWindow

    Parameters
    ----------

    target : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickLabsPlatformMenu::findWindow(QQuickItem *target, QPoint
    #      *offset) const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickLabsPlatformMenu10findWindowEP10QQuickItemP6QPoi'
        'nt',
        self._addressOf(target), self._addressOf(offset),
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_complete.SET
  def _setM_complete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenu::m_complete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complete', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenu::m_complete
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu10m_complete', value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenu::m_enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenu::m_enabled
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu9m_enabled', value,
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenu::m_visible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenu::m_visible
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu9m_visible', value,
    )

  @m_minimumWidth.SET
  def _setM_minimumWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickLabsPlatformMenu::m_minimumWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_minimumWidth', value, int)
    #  writes the data member int QQuickLabsPlatformMenu::m_minimumWidth
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu14m_minimumWidth', value,
    )

  @m_type.SET
  def _setM_type(self, value: QPlatformMenu.MenuType) -> None:
    """
    Writes Qt's data member 'QPlatformMenu::MenuType
    QQuickLabsPlatformMenu::m_type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPlatformMenu.MenuType):
      raise TypeException('m_type', value, QPlatformMenu.MenuType)
    #  writes the data member QPlatformMenu::MenuType
    #      QQuickLabsPlatformMenu::m_type
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu6m_type', value.value,
    )

  @m_title.SET
  def _setM_title(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickLabsPlatformMenu::m_title'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_title', value, str)
    #  writes the data member QString QQuickLabsPlatformMenu::m_title
    self.uglySide.call('ritual_set_22QQuickLabsPlatformMenu7m_title', value)

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickLabsPlatformMenu::m_font'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont QQuickLabsPlatformMenu::m_font
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu6m_font', self._valueOf(value),
    )

  @m_data.SET
  def _setM_data(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QList<QObject *>
    QQuickLabsPlatformMenu::m_data'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('m_data', value, QList[QObject])
    #  writes the data member QList<QObject *> QQuickLabsPlatformMenu::m_data
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu6m_data', self._valueOf(value),
    )

  @m_items.SET
  def _setM_items(self, value: QList[QQuickLabsPlatformMenuItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickLabsPlatformMenuItem *>
    QQuickLabsPlatformMenu::m_items'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformMenuItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickLabsPlatformMenuItem](value)
    if not isinstance(value, QList[QQuickLabsPlatformMenuItem]):
      raise TypeException(
          'm_items', value, QList[QQuickLabsPlatformMenuItem])
    #  writes the data member QList<QQuickLabsPlatformMenuItem *>
    #      QQuickLabsPlatformMenu::m_items
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu7m_items', self._valueOf(value),
    )

  @m_menuBar.SET
  def _setM_menuBar(self, value: QQuickLabsPlatformMenuBar) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformMenuBar *
    QQuickLabsPlatformMenu::m_menuBar'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformMenuBar
    if not isinstance(value, (QQuickLabsPlatformMenuBar, NoneType)):
      raise TypeException(
          'm_menuBar', value, QQuickLabsPlatformMenuBar, NoneType)
    #  writes the data member QQuickLabsPlatformMenuBar *
    #      QQuickLabsPlatformMenu::m_menuBar
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu9m_menuBar',
        self._addressOf(value),
    )

  @m_parentMenu.SET
  def _setM_parentMenu(self, value: QQuickLabsPlatformMenu) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformMenu *
    QQuickLabsPlatformMenu::m_parentMenu'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickLabsPlatformMenu, NoneType)):
      raise TypeException(
          'm_parentMenu', value, QQuickLabsPlatformMenu, NoneType)
    #  writes the data member QQuickLabsPlatformMenu *
    #      QQuickLabsPlatformMenu::m_parentMenu
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu12m_parentMenu',
        self._addressOf(value),
    )

  @m_systemTrayIcon.SET
  def _setM_systemTrayIcon(
      self,
      value: QQuickLabsPlatformSystemTrayIcon,
  ) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformSystemTrayIcon *
    QQuickLabsPlatformMenu::m_systemTrayIcon'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformSystemTrayIcon
    if not isinstance(value, (QQuickLabsPlatformSystemTrayIcon, NoneType)):
      raise TypeException(
          'm_systemTrayIcon', value, QQuickLabsPlatformSystemTrayIcon, NoneType)
    #  writes the data member QQuickLabsPlatformSystemTrayIcon *
    #      QQuickLabsPlatformMenu::m_systemTrayIcon
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu16m_systemTrayIcon',
        self._addressOf(value),
    )

  @m_menuItem.SET
  def _setM_menuItem(self, value: QQuickLabsPlatformMenuItem) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformMenuItem *
    QQuickLabsPlatformMenu::m_menuItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformMenuItem
    if not isinstance(value, (QQuickLabsPlatformMenuItem, NoneType)):
      raise TypeException(
          'm_menuItem', value, QQuickLabsPlatformMenuItem, NoneType)
    #  writes the data member QQuickLabsPlatformMenuItem *
    #      QQuickLabsPlatformMenu::m_menuItem
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu10m_menuItem',
        self._addressOf(value),
    )

  @m_iconLoader.SET
  def _setM_iconLoader(self, value: QQuickLabsPlatformIconLoader) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformIconLoader *
    QQuickLabsPlatformMenu::m_iconLoader'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformIconLoader
    if not isinstance(value, (QQuickLabsPlatformIconLoader, NoneType)):
      raise TypeException(
          'm_iconLoader', value, QQuickLabsPlatformIconLoader, NoneType)
    #  writes the data member QQuickLabsPlatformIconLoader *
    #      QQuickLabsPlatformMenu::m_iconLoader
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu12m_iconLoader',
        self._addressOf(value),
    )

  @m_handle.SET
  def _setM_handle(self, value: QPlatformMenu) -> None:
    """
    Writes Qt's data member 'QPlatformMenu *
    QQuickLabsPlatformMenu::m_handle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QPlatformMenu, NoneType)):
      raise TypeException('m_handle', value, QPlatformMenu, NoneType)
    #  writes the data member QPlatformMenu *
    #      QQuickLabsPlatformMenu::m_handle
    self.uglySide.call(
        'ritual_set_22QQuickLabsPlatformMenu8m_handle',
        self._addressOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickLabsPlatformMenu::QQuickLabsPlatformMenu(QObject *parent)':
    leans on 'QQuickLabsPlatformMenu::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.__init__' has no cute function yet. Qt's "
        "'QQuickLabsPlatformMenu::QQuickLabsPlatformMenu(QObject *parent)': "
        "leans on 'QQuickLabsPlatformMenu::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  @overload(QQuickLabsPlatformMenuItem)
  @overload(NoneType)
  def addItem(self, item: Optional[QQuickLabsPlatformMenuItem]) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformMenu::addItem(QQuickLabsPlatformMenuItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#addItem

    Parameters
    ----------

    item : Optional[QQuickLabsPlatformMenuItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLabsPlatformMenu::addItem(QQuickLabsPlatformMenuItem *item)
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu7addItemEP26QQuickLabsPlatformMen'
        'uItem',
        self._addressOf(item),
    )

  @overload(QQuickLabsPlatformMenuItem)
  @overload(NoneType)
  def removeItem(self, item: Optional[QQuickLabsPlatformMenuItem]) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformMenu::removeItem(QQuickLabsPlatformMenuItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#removeItem

    Parameters
    ----------

    item : Optional[QQuickLabsPlatformMenuItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLabsPlatformMenu::removeItem(QQuickLabsPlatformMenuItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu10removeItemEP26QQuickLabsPlatfor'
        'mMenuItem',
        self._addressOf(item),
    )

  @overload(THIS)
  @overload(NoneType)
  def addMenu(self, menu: Optional[QQuickLabsPlatformMenu]) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::addMenu(QQuickLabsPlatformMenu
    *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#addMenu

    Parameters
    ----------

    menu : Optional[QQuickLabsPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLabsPlatformMenu::addMenu(QQuickLabsPlatformMenu *menu)
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu7addMenuEPS_',
        self._addressOf(menu),
    )

  @overload(THIS)
  @overload(NoneType)
  def removeMenu(self, menu: Optional[QQuickLabsPlatformMenu]) -> None:
    """
    Calls Qt's 'void
    QQuickLabsPlatformMenu::removeMenu(QQuickLabsPlatformMenu *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#removeMenu

    Parameters
    ----------

    menu : Optional[QQuickLabsPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLabsPlatformMenu::removeMenu(QQuickLabsPlatformMenu *menu)
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu10removeMenuEPS_',
        self._addressOf(menu),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#clear
    """
    #  void QQuickLabsPlatformMenu::clear()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu5clearEv')

  @overload(QQmlV4Function)
  @overload(NoneType)
  def open(self, args: Optional[QQmlV4Function]) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::open(QQmlV4FunctionPtr args)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#open

    Parameters
    ----------

    args : Optional[QQmlV4Function]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickLabsPlatformMenu::open(QQmlV4FunctionPtr args)
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu4openEP14QQmlV4Function',
        self._addressOf(args),
    )

  def close(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#close
    """
    #  void QQuickLabsPlatformMenu::close()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu5closeEv')

  def aboutToShow(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::aboutToShow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#aboutToShow
    """
    #  void QQuickLabsPlatformMenu::aboutToShow()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu11aboutToShowEv')

  def aboutToHide(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::aboutToHide()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#aboutToHide
    """
    #  void QQuickLabsPlatformMenu::aboutToHide()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu11aboutToHideEv')

  def itemsChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::itemsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#itemsChanged
    """
    #  void QQuickLabsPlatformMenu::itemsChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu12itemsChangedEv')

  def menuBarChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::menuBarChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#menuBarChanged
    """
    #  void QQuickLabsPlatformMenu::menuBarChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu14menuBarChangedEv')

  def parentMenuChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::parentMenuChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#parentMenuChanged
    """
    #  void QQuickLabsPlatformMenu::parentMenuChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu17parentMenuChangedEv',
    )

  def systemTrayIconChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::systemTrayIconChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#systemTrayIconChanged
    """
    #  void QQuickLabsPlatformMenu::systemTrayIconChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu21systemTrayIconChangedEv',
    )

  def titleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::titleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#titleChanged
    """
    #  void QQuickLabsPlatformMenu::titleChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu12titleChangedEv')

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#enabledChanged
    """
    #  void QQuickLabsPlatformMenu::enabledChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu14enabledChangedEv')

  def visibleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::visibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#visibleChanged
    """
    #  void QQuickLabsPlatformMenu::visibleChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu14visibleChangedEv')

  def minimumWidthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::minimumWidthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#minimumWidthChanged
    """
    #  void QQuickLabsPlatformMenu::minimumWidthChanged()
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu19minimumWidthChangedEv',
    )

  def fontChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::fontChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#fontChanged
    """
    #  void QQuickLabsPlatformMenu::fontChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu11fontChangedEv')

  def typeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::typeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#typeChanged
    """
    #  void QQuickLabsPlatformMenu::typeChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu11typeChangedEv')

  def iconChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::iconChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#iconChanged
    """
    #  void QQuickLabsPlatformMenu::iconChanged()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu11iconChangedEv')

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#classBegin
    """
    #  void QQuickLabsPlatformMenu::classBegin()
    ritual = 'ritual_ZN22QQuickLabsPlatformMenu10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickLabsPlatformMenu10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#componentComplete
    """
    #  void QQuickLabsPlatformMenu::componentComplete()
    self.uglySide.call(
        'ritual_ZN22QQuickLabsPlatformMenu17componentCompleteEv',
    )

  def updateIcon(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenu::updateIcon()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenu.html#updateIcon
    """
    #  void QQuickLabsPlatformMenu::updateIcon()
    self.uglySide.call('ritual_ZN22QQuickLabsPlatformMenu10updateIconEv')

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'QPlatformMenu *QQuickLabsPlatformMenu::create()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'QWidgetPlatform'.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.create' has no cute function yet. Qt's "
        "'QPlatformMenu *QQuickLabsPlatformMenu::create()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'QWidgetPlatform'.")

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuickLabsPlatformMenu::data()': leans on
    'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.data' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuickLabsPlatformMenu::data()': leans "
        "on 'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def data_append(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::data_append(QQmlListProperty<QObject>
    *property, QObject *object)': leans on
    'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.data_append' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenu::data_append(QQmlListProperty<QObject> "
        "*property, QObject *object)': leans on "
        "'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def destroy(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::destroy()': leans on
    'QQuickLabsPlatformMenu::parentMenuChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.destroy' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::destroy()': leans on "
        "'QQuickLabsPlatformMenu::parentMenuChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def icon(*__, **_) -> Never:
    """
    Qt's 'QQuickLabsPlatformIcon QQuickLabsPlatformMenu::icon() const': leans
    on 'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.icon' has no cute function yet. Qt's "
        "'QQuickLabsPlatformIcon QQuickLabsPlatformMenu::icon() const': "
        "leans on 'QQuickLabsPlatformMenu::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def iconLoader(*__, **_) -> Never:
    """
    Qt's 'QQuickLabsPlatformIconLoader *QQuickLabsPlatformMenu::iconLoader()
    const': leans on 'QQuickLabsPlatformMenu::staticMetaObject', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.iconLoader' has no cute function yet. Qt's "
        "'QQuickLabsPlatformIconLoader "
        "*QQuickLabsPlatformMenu::iconLoader() const': leans on "
        "'QQuickLabsPlatformMenu::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def insertItem(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::insertItem(int index,
    QQuickLabsPlatformMenuItem *item)': the compiler refuses its ritual as it
    would be written here: redefinition of 'index' with a different type:
    'const int' vs 'int'.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.insertItem' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::insertItem(int index, "
        "QQuickLabsPlatformMenuItem *item)': the compiler refuses its "
        "ritual as it would be written here: redefinition of 'index' with a "
        "different type: 'const int' vs 'int'.")

  @staticmethod
  def insertMenu(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::insertMenu(int index,
    QQuickLabsPlatformMenu *menu)': the compiler refuses its ritual as it
    would be written here: redefinition of 'index' with a different type:
    'const int' vs 'int'.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.insertMenu' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::insertMenu(int index, "
        "QQuickLabsPlatformMenu *menu)': the compiler refuses its ritual as "
        "it would be written here: redefinition of 'index' with a different "
        "type: 'const int' vs 'int'.")

  @staticmethod
  def items(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickLabsPlatformMenuItem>
    QQuickLabsPlatformMenu::items()': leans on
    'QQuickLabsPlatformMenu::itemsChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.items' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickLabsPlatformMenuItem> "
        "QQuickLabsPlatformMenu::items()': leans on "
        "'QQuickLabsPlatformMenu::itemsChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def items_append(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::items_append(
    QQmlListProperty<QQuickLabsPlatformMenuItem> *property,
    QQuickLabsPlatformMenuItem *item)': leans on
    'QQuickLabsPlatformMenu::itemsChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.items_append' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenu::items_append(QQmlListProperty<QQuickLabsPla"
        "tformMenuItem> *property, QQuickLabsPlatformMenuItem *item)': "
        "leans on 'QQuickLabsPlatformMenu::itemsChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def items_clear(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::items_clear(
    QQmlListProperty<QQuickLabsPlatformMenuItem> *property)': leans on
    'QQuickLabsPlatformMenu::itemsChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.items_clear' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenu::items_clear(QQmlListProperty<QQuickLabsPlat"
        "formMenuItem> *property)': leans on "
        "'QQuickLabsPlatformMenu::itemsChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def menuItem(*__, **_) -> Never:
    """
    Qt's 'QQuickLabsPlatformMenuItem *QQuickLabsPlatformMenu::menuItem()
    const': leans on 'QQuickLabsPlatformMenu::staticMetaObject', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.menuItem' has no cute function yet. Qt's "
        "'QQuickLabsPlatformMenuItem *QQuickLabsPlatformMenu::menuItem() "
        "const': leans on 'QQuickLabsPlatformMenu::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setEnabled(bool enabled)': leans on
    'QQuickLabsPlatformMenu::enabledChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setEnabled' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::setEnabled(bool enabled)': leans on "
        "'QQuickLabsPlatformMenu::enabledChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setFont(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setFont(const QFont &font)': leans on
    'QQuickLabsPlatformMenu::fontChanged()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setFont' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::setFont(const QFont &font)': leans "
        "on 'QQuickLabsPlatformMenu::fontChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setIcon(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setIcon(const QQuickLabsPlatformIcon
    &icon)': leans on 'QQuickLabsPlatformMenu::iconChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setIcon' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::setIcon(const QQuickLabsPlatformIcon "
        "&icon)': leans on 'QQuickLabsPlatformMenu::iconChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setMenuBar(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setMenuBar(QQuickLabsPlatformMenuBar
    *menuBar)': leans on 'QQuickLabsPlatformMenu::menuBarChanged()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setMenuBar' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::setMenuBar(QQuickLabsPlatformMenuBar "
        "*menuBar)': leans on 'QQuickLabsPlatformMenu::menuBarChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setMinimumWidth(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setMinimumWidth(int width)': leans on
    'QQuickLabsPlatformMenu::minimumWidthChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setMinimumWidth' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenu::setMinimumWidth(int width)': "
        "leans on 'QQuickLabsPlatformMenu::minimumWidthChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setParentMenu(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setParentMenu(QQuickLabsPlatformMenu
    *menu)': leans on 'QQuickLabsPlatformMenu::parentMenuChanged()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setParentMenu' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenu::setParentMenu(QQuickLabsPlatformMenu "
        "*menu)': leans on 'QQuickLabsPlatformMenu::parentMenuChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setSystemTrayIcon(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setSystemTrayIcon(
    QQuickLabsPlatformSystemTrayIcon *icon)': leans on
    'QQuickLabsPlatformMenu::parentMenuChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setSystemTrayIcon' has no cute function "
        "yet. Qt's 'void "
        "QQuickLabsPlatformMenu::setSystemTrayIcon(QQuickLabsPlatformSystemT"
        "rayIcon *icon)': leans on "
        "'QQuickLabsPlatformMenu::parentMenuChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setTitle(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setTitle(const QString &title)': leans
    on 'QQuickLabsPlatformMenu::titleChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setTitle' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::setTitle(const QString &title)': "
        "leans on 'QQuickLabsPlatformMenu::titleChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setType(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setType(QPlatformMenu::MenuType
    type)': leans on 'QQuickLabsPlatformMenu::typeChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setType' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::setType(QPlatformMenu::MenuType "
        "type)': leans on 'QQuickLabsPlatformMenu::typeChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setVisible(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::setVisible(bool visible)': leans on
    'QQuickLabsPlatformMenu::visibleChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.setVisible' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenu::setVisible(bool visible)': leans on "
        "'QQuickLabsPlatformMenu::visibleChanged()', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def sync(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::sync()': leans on
    'QQuickLabsPlatformMenu::create()', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.sync' has no cute function yet. Qt's 'void "
        "QQuickLabsPlatformMenu::sync()': leans on "
        "'QQuickLabsPlatformMenu::create()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def unparentSubmenus(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenu::unparentSubmenus()': leans on
    'QQuickLabsPlatformMenu::parentMenuChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenu.unparentSubmenus' has no cute function "
        "yet. Qt's 'void QQuickLabsPlatformMenu::unparentSubmenus()': leans "
        "on 'QQuickLabsPlatformMenu::parentMenuChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")


#  Qt's 'QList<QQuickLabsPlatformMenu *>': the list of
#  QQuickLabsPlatformMenu, which 'QList[QQuickLabsPlatformMenu]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QQuickLabsPlatformMenu.
QList.createSpecialization(
    QQuickLabsPlatformMenu, 'address',
    make='ritual_list_make_QQuickLabsPlatformMenu_ptr',
    add='ritual_list_add_QQuickLabsPlatformMenu_ptr',
    size='ritual_list_size_QQuickLabsPlatformMenu_ptr',
    at='ritual_list_at_QQuickLabsPlatformMenu_ptr',
    drop='ritual_list_drop_QQuickLabsPlatformMenu_ptr',
)
