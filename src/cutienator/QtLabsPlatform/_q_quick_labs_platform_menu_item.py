"""
QQuickLabsPlatformMenuItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformmenuitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickLabsPlatformMenuItem to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QPlatformMenuItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickLabsPlatformIcon, QQuickLabsPlatformMenu
  from . import QQuickLabsPlatformMenuItemGroup
  from ..QtCore import QEvent, QMetaObject, QVariant
  from ..QtGui import QFont
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickLabsPlatformMenuItem(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickLabsPlatformMenuItem: a plain Python object
  standing in front of one C++ QQuickLabsPlatformMenuItem.

  What exists
  -----------

  Every function of Qt's QQuickLabsPlatformMenuItem that has a ritual and
  that Python can call so far, 39 names in all: 'metaObject',
  'qmlExtendedNamespace', 'handle', 'menu', 'subMenu', 'group', 'isEnabled',
  'isVisible', 'isSeparator', 'isCheckable', 'isChecked', 'role', 'text',
  'shortcut', 'font', 'icon', 'toggle', 'triggered', 'hovered',
  'menuChanged', 'subMenuChanged', 'groupChanged', 'enabledChanged',
  'visibleChanged', 'separatorChanged', 'checkableChanged', 'checkedChanged',
  'roleChanged', 'textChanged', 'shortcutChanged', 'fontChanged',
  'iconChanged', 'classBegin', 'componentComplete', 'event', 'activate',
  'updateIcon', 'addShortcut', 'removeShortcut'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's QQuickLabsPlatformMenuItem that Python can read
  are attributes, 16 in all: 'm_complete', 'm_enabled', 'm_visible',
  'm_separator', 'm_checkable', 'm_checked', 'm_role', 'm_text',
  'm_shortcut', 'm_font', 'm_menu', 'm_subMenu', 'm_group', 'm_iconLoader',
  'm_handle', 'm_shortcutId'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickLabsPlatformMenuItem::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickLabsPlatformMenuItem::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'void QQuickLabsPlatformMenuItem::qt_qmlMarker_extendedNamespace()':
    one of Qt's own inner workings.
  - Qt's 'QQuickLabsPlatformMenuItem::~QQuickLabsPlatformMenuItem()': the
    destructor: Python never removes a C++ QQuickLabsPlatformMenuItem.

  What has no ritual
  ------------------

  20 of the 63 functions Qt declares: 17 leans on
  'QQuickLabsPlatformMenuItem; 2 not a gap; 1 Qt's library has no name for
  it, and its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuickLabsPlatformMenuItem is created at the first use, not by
    'QQuickLabsPlatformMenuItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickLabsPlatformMenuItem.
  - Qt tells when it has removed the C++ QQuickLabsPlatformMenuItem. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickLabsPlatformMenuItem that has no cute function
    yet, '__init__', 'create', 'iconLoader', 'setCheckable', 'setChecked',
    'setEnabled', 'setFont', 'setGroup', 'setIcon', 'setMenu', 'setRole',
    'setSeparator', 'setShortcut', 'setSubMenu', 'setText', 'setVisible',
    'sync', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def qmlExtendedNamespace() -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuickLabsPlatformMenuItem::qmlExtendedNamespace()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickLabsPlatformMenuItem::qmlExtendedNamespace()
    address = Rituals.callFrom(
        'QtLabsPlatform',
        'ritual_ZN26QQuickLabsPlatformMenuItem20qmlExtendedNamespaceEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickLabsPlatformMenuItem'
  #  The signals Qt declares in QQuickLabsPlatformMenuItem, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = (
      'triggered', 'hovered', 'menuChanged', 'subMenuChanged',
      'groupChanged', 'enabledChanged', 'visibleChanged', 'separatorChanged',
      'checkableChanged', 'checkedChanged', 'roleChanged', 'textChanged',
      'shortcutChanged', 'fontChanged', 'iconChanged',
  )

  #  A C++ QQuickLabsPlatformMenuItem Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickLabsPlatformMenuItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickLabsPlatformMenuItem, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_complete = Field()
  m_enabled = Field()
  m_visible = Field()
  m_separator = Field()
  m_checkable = Field()
  m_checked = Field()
  m_role = Field()
  m_text = Field()
  m_shortcut = Field()
  m_font = Field()
  m_menu = Field()
  m_subMenu = Field()
  m_group = Field()
  m_iconLoader = Field()
  m_handle = Field()
  m_shortcutId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_complete.GET
  def _getM_complete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenuItem::m_complete'.
    """
    #  reads the data member bool QQuickLabsPlatformMenuItem::m_complete
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem10m_complete',
    )

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenuItem::m_enabled'.
    """
    #  reads the data member bool QQuickLabsPlatformMenuItem::m_enabled
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem9m_enabled',
    )

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenuItem::m_visible'.
    """
    #  reads the data member bool QQuickLabsPlatformMenuItem::m_visible
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem9m_visible',
    )

  @m_separator.GET
  def _getM_separator(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenuItem::m_separator'.
    """
    #  reads the data member bool QQuickLabsPlatformMenuItem::m_separator
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem11m_separator',
    )

  @m_checkable.GET
  def _getM_checkable(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenuItem::m_checkable'.
    """
    #  reads the data member bool QQuickLabsPlatformMenuItem::m_checkable
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem11m_checkable',
    )

  @m_checked.GET
  def _getM_checked(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickLabsPlatformMenuItem::m_checked'.
    """
    #  reads the data member bool QQuickLabsPlatformMenuItem::m_checked
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem9m_checked',
    )

  @m_role.GET
  def _getM_role(self) -> QPlatformMenuItem.MenuRole:
    """
    Reads Qt's data member 'QPlatformMenuItem::MenuRole
    QQuickLabsPlatformMenuItem::m_role'.
    """
    #  reads the data member QPlatformMenuItem::MenuRole
    #      QQuickLabsPlatformMenuItem::m_role
    return QPlatformMenuItem.MenuRole(self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem6m_role',
    ))

  @m_text.GET
  def _getM_text(self) -> str:
    """
    Reads Qt's data member 'QString QQuickLabsPlatformMenuItem::m_text'.
    """
    #  reads the data member QString QQuickLabsPlatformMenuItem::m_text
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem6m_text',
    )

  @m_shortcut.GET
  def _getM_shortcut(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QQuickLabsPlatformMenuItem::m_shortcut'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickLabsPlatformMenuItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVariant QQuickLabsPlatformMenuItem::m_shortcut
    address = self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem10m_shortcut',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @m_font.GET
  def _getM_font(self) -> QFont:
    """
    Reads Qt's data member 'QFont QQuickLabsPlatformMenuItem::m_font' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickLabsPlatformMenuItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QFont QQuickLabsPlatformMenuItem::m_font
    address = self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem6m_font',
    )
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @m_menu.GET
  def _getM_menu(self) -> Optional[QQuickLabsPlatformMenu]:
    """
    Reads Qt's data member 'QQuickLabsPlatformMenu *
    QQuickLabsPlatformMenuItem::m_menu'.
    """
    #  reads the data member QQuickLabsPlatformMenu *
    #      QQuickLabsPlatformMenuItem::m_menu
    address = self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem6m_menu',
    )
    from . import QQuickLabsPlatformMenu
    return QQuickLabsPlatformMenu._cuteAt(address)

  @m_subMenu.GET
  def _getM_subMenu(self) -> Optional[QQuickLabsPlatformMenu]:
    """
    Reads Qt's data member 'QQuickLabsPlatformMenu *
    QQuickLabsPlatformMenuItem::m_subMenu'.
    """
    #  reads the data member QQuickLabsPlatformMenu *
    #      QQuickLabsPlatformMenuItem::m_subMenu
    address = self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem9m_subMenu',
    )
    from . import QQuickLabsPlatformMenu
    return QQuickLabsPlatformMenu._cuteAt(address)

  @m_group.GET
  def _getM_group(self) -> Optional[QQuickLabsPlatformMenuItemGroup]:
    """
    Reads Qt's data member 'QQuickLabsPlatformMenuItemGroup *
    QQuickLabsPlatformMenuItem::m_group'.
    """
    #  reads the data member QQuickLabsPlatformMenuItemGroup *
    #      QQuickLabsPlatformMenuItem::m_group
    address = self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem7m_group',
    )
    from . import QQuickLabsPlatformMenuItemGroup
    return QQuickLabsPlatformMenuItemGroup._cuteAt(address)

  @m_iconLoader.GET
  def _getM_iconLoader(self) -> Optional[QQuickLabsPlatformIconLoader]:
    """
    Reads Qt's data member 'QQuickLabsPlatformIconLoader *
    QQuickLabsPlatformMenuItem::m_iconLoader'.
    """
    #  reads the data member QQuickLabsPlatformIconLoader *
    #      QQuickLabsPlatformMenuItem::m_iconLoader
    address = self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem12m_iconLoader',
    )
    from . import QQuickLabsPlatformIconLoader
    return QQuickLabsPlatformIconLoader._cuteAt(address)

  @m_handle.GET
  def _getM_handle(self) -> Optional[QPlatformMenuItem]:
    """
    Reads Qt's data member 'QPlatformMenuItem *
    QQuickLabsPlatformMenuItem::m_handle'.
    """
    #  reads the data member QPlatformMenuItem *
    #      QQuickLabsPlatformMenuItem::m_handle
    address = self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem8m_handle',
    )
    return QPlatformMenuItem._cuteAt(address)

  @m_shortcutId.GET
  def _getM_shortcutId(self) -> int:
    """
    Reads Qt's data member 'int QQuickLabsPlatformMenuItem::m_shortcutId'.
    """
    #  reads the data member int QQuickLabsPlatformMenuItem::m_shortcutId
    return self.uglySide.call(
        'ritual_get_26QQuickLabsPlatformMenuItem12m_shortcutId',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickLabsPlatformMenuItem::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickLabsPlatformMenuItem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def handle(self) -> Optional[QPlatformMenuItem]:
    """
    Calls Qt's 'QPlatformMenuItem *QQuickLabsPlatformMenuItem::handle()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#handle

    Returns
    -------

    Optional[QPlatformMenuItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenuItem *QQuickLabsPlatformMenuItem::handle() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem6handleEv',
    )
    return QPlatformMenuItem._cuteAt(address)

  def menu(self) -> Optional[QQuickLabsPlatformMenu]:
    """
    Calls Qt's 'QQuickLabsPlatformMenu *QQuickLabsPlatformMenuItem::menu()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#menu

    Returns
    -------

    Optional[QQuickLabsPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformMenu *QQuickLabsPlatformMenuItem::menu() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem4menuEv',
    )
    from . import QQuickLabsPlatformMenu
    return QQuickLabsPlatformMenu._cuteAt(address)

  def subMenu(self) -> Optional[QQuickLabsPlatformMenu]:
    """
    Calls Qt's 'QQuickLabsPlatformMenu *QQuickLabsPlatformMenuItem::subMenu()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#subMenu

    Returns
    -------

    Optional[QQuickLabsPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformMenu *QQuickLabsPlatformMenuItem::subMenu() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem7subMenuEv',
    )
    from . import QQuickLabsPlatformMenu
    return QQuickLabsPlatformMenu._cuteAt(address)

  def group(self) -> Optional[QQuickLabsPlatformMenuItemGroup]:
    """
    Calls Qt's 'QQuickLabsPlatformMenuItemGroup
    *QQuickLabsPlatformMenuItem::group() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#group

    Returns
    -------

    Optional[QQuickLabsPlatformMenuItemGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickLabsPlatformMenuItemGroup *QQuickLabsPlatformMenuItem::group()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem5groupEv',
    )
    from . import QQuickLabsPlatformMenuItemGroup
    return QQuickLabsPlatformMenuItemGroup._cuteAt(address)

  def isEnabled(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenuItem::isEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#isEnabled
    """
    #  bool QQuickLabsPlatformMenuItem::isEnabled() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem9isEnabledEv',
    )

  def isVisible(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenuItem::isVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#isVisible
    """
    #  bool QQuickLabsPlatformMenuItem::isVisible() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem9isVisibleEv',
    )

  def isSeparator(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenuItem::isSeparator() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#isSeparator
    """
    #  bool QQuickLabsPlatformMenuItem::isSeparator() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem11isSeparatorEv',
    )

  def isCheckable(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenuItem::isCheckable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#isCheckable
    """
    #  bool QQuickLabsPlatformMenuItem::isCheckable() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem11isCheckableEv',
    )

  def isChecked(self) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenuItem::isChecked() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#isChecked
    """
    #  bool QQuickLabsPlatformMenuItem::isChecked() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem9isCheckedEv',
    )

  def role(self) -> QPlatformMenuItem.MenuRole:
    """
    Calls Qt's 'QPlatformMenuItem::MenuRole
    QQuickLabsPlatformMenuItem::role() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#role

    Returns
    -------

    QPlatformMenuItem.MenuRole
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPlatformMenuItem.MenuRole(number)' gives.
    """
    #  QPlatformMenuItem::MenuRole QQuickLabsPlatformMenuItem::role() const
    return QPlatformMenuItem.MenuRole(self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem4roleEv',
    ))

  def text(self) -> str:
    """
    Calls Qt's 'QString QQuickLabsPlatformMenuItem::text() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickLabsPlatformMenuItem::text() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem4textEv',
    )

  def shortcut(self) -> QVariant:
    """
    Calls Qt's 'QVariant QQuickLabsPlatformMenuItem::shortcut() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#shortcut

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QQuickLabsPlatformMenuItem::shortcut() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem8shortcutEv',
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QQuickLabsPlatformMenuItem::font() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QQuickLabsPlatformMenuItem::font() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem4fontEv',
    )
    from ..QtGui import QFont
    return QFont._cuteOwning(address)

  def icon(self) -> QQuickLabsPlatformIcon:
    """
    Calls Qt's 'QQuickLabsPlatformIcon QQuickLabsPlatformMenuItem::icon()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#icon

    Returns
    -------

    QQuickLabsPlatformIcon
      A new cute QQuickLabsPlatformIcon around the copy Qt gave back. Python
      owns it.
    """
    #  QQuickLabsPlatformIcon QQuickLabsPlatformMenuItem::icon() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickLabsPlatformMenuItem4iconEv',
    )
    from . import QQuickLabsPlatformIcon
    return QQuickLabsPlatformIcon._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_complete.SET
  def _setM_complete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenuItem::m_complete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_complete', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenuItem::m_complete
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem10m_complete', value,
    )

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenuItem::m_enabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenuItem::m_enabled
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem9m_enabled', value,
    )

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenuItem::m_visible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenuItem::m_visible
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem9m_visible', value,
    )

  @m_separator.SET
  def _setM_separator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenuItem::m_separator'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_separator', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenuItem::m_separator
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem11m_separator', value,
    )

  @m_checkable.SET
  def _setM_checkable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenuItem::m_checkable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_checkable', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenuItem::m_checkable
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem11m_checkable', value,
    )

  @m_checked.SET
  def _setM_checked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickLabsPlatformMenuItem::m_checked'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_checked', value, bool)
    #  writes the data member bool QQuickLabsPlatformMenuItem::m_checked
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem9m_checked', value,
    )

  @m_role.SET
  def _setM_role(self, value: QPlatformMenuItem.MenuRole) -> None:
    """
    Writes Qt's data member 'QPlatformMenuItem::MenuRole
    QQuickLabsPlatformMenuItem::m_role'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QPlatformMenuItem.MenuRole):
      raise TypeException('m_role', value, QPlatformMenuItem.MenuRole)
    #  writes the data member QPlatformMenuItem::MenuRole
    #      QQuickLabsPlatformMenuItem::m_role
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem6m_role', value.value,
    )

  @m_text.SET
  def _setM_text(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickLabsPlatformMenuItem::m_text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_text', value, str)
    #  writes the data member QString QQuickLabsPlatformMenuItem::m_text
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem6m_text', value,
    )

  @m_shortcut.SET
  def _setM_shortcut(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    QQuickLabsPlatformMenuItem::m_shortcut'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_shortcut', value, QVariant)
    #  writes the data member QVariant QQuickLabsPlatformMenuItem::m_shortcut
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem10m_shortcut',
        self._valueOf(value),
    )

  @m_font.SET
  def _setM_font(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QQuickLabsPlatformMenuItem::m_font'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('m_font', value, QFont)
    #  writes the data member QFont QQuickLabsPlatformMenuItem::m_font
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem6m_font',
        self._valueOf(value),
    )

  @m_menu.SET
  def _setM_menu(self, value: QQuickLabsPlatformMenu) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformMenu *
    QQuickLabsPlatformMenuItem::m_menu'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformMenu
    if not isinstance(value, (QQuickLabsPlatformMenu, NoneType)):
      raise TypeException('m_menu', value, QQuickLabsPlatformMenu, NoneType)
    #  writes the data member QQuickLabsPlatformMenu *
    #      QQuickLabsPlatformMenuItem::m_menu
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem6m_menu',
        self._addressOf(value),
    )

  @m_subMenu.SET
  def _setM_subMenu(self, value: QQuickLabsPlatformMenu) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformMenu *
    QQuickLabsPlatformMenuItem::m_subMenu'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformMenu
    if not isinstance(value, (QQuickLabsPlatformMenu, NoneType)):
      raise TypeException(
          'm_subMenu', value, QQuickLabsPlatformMenu, NoneType)
    #  writes the data member QQuickLabsPlatformMenu *
    #      QQuickLabsPlatformMenuItem::m_subMenu
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem9m_subMenu',
        self._addressOf(value),
    )

  @m_group.SET
  def _setM_group(self, value: QQuickLabsPlatformMenuItemGroup) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformMenuItemGroup *
    QQuickLabsPlatformMenuItem::m_group'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformMenuItemGroup
    if not isinstance(value, (QQuickLabsPlatformMenuItemGroup, NoneType)):
      raise TypeException(
          'm_group', value, QQuickLabsPlatformMenuItemGroup, NoneType)
    #  writes the data member QQuickLabsPlatformMenuItemGroup *
    #      QQuickLabsPlatformMenuItem::m_group
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem7m_group',
        self._addressOf(value),
    )

  @m_iconLoader.SET
  def _setM_iconLoader(self, value: QQuickLabsPlatformIconLoader) -> None:
    """
    Writes Qt's data member 'QQuickLabsPlatformIconLoader *
    QQuickLabsPlatformMenuItem::m_iconLoader'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickLabsPlatformIconLoader
    if not isinstance(value, (QQuickLabsPlatformIconLoader, NoneType)):
      raise TypeException(
          'm_iconLoader', value, QQuickLabsPlatformIconLoader, NoneType)
    #  writes the data member QQuickLabsPlatformIconLoader *
    #      QQuickLabsPlatformMenuItem::m_iconLoader
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem12m_iconLoader',
        self._addressOf(value),
    )

  @m_handle.SET
  def _setM_handle(self, value: QPlatformMenuItem) -> None:
    """
    Writes Qt's data member 'QPlatformMenuItem *
    QQuickLabsPlatformMenuItem::m_handle'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QPlatformMenuItem, NoneType)):
      raise TypeException('m_handle', value, QPlatformMenuItem, NoneType)
    #  writes the data member QPlatformMenuItem *
    #      QQuickLabsPlatformMenuItem::m_handle
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem8m_handle',
        self._addressOf(value),
    )

  @m_shortcutId.SET
  def _setM_shortcutId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickLabsPlatformMenuItem::m_shortcutId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortcutId', value, int)
    #  writes the data member int QQuickLabsPlatformMenuItem::m_shortcutId
    self.uglySide.call(
        'ritual_set_26QQuickLabsPlatformMenuItem12m_shortcutId', value,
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
    Qt's 'QQuickLabsPlatformMenuItem::QQuickLabsPlatformMenuItem(QObject
    *parent)': leans on
    'QQuickLabsPlatformMenuItem::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.__init__' has no cute function yet. "
        "Qt's "
        "'QQuickLabsPlatformMenuItem::QQuickLabsPlatformMenuItem(QObject "
        "*parent)': leans on "
        "'QQuickLabsPlatformMenuItem::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def toggle(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::toggle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#toggle
    """
    #  void QQuickLabsPlatformMenuItem::toggle()
    self.uglySide.call('ritual_ZN26QQuickLabsPlatformMenuItem6toggleEv')

  def triggered(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::triggered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#triggered
    """
    #  void QQuickLabsPlatformMenuItem::triggered()
    self.uglySide.call('ritual_ZN26QQuickLabsPlatformMenuItem9triggeredEv')

  def hovered(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::hovered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#hovered
    """
    #  void QQuickLabsPlatformMenuItem::hovered()
    self.uglySide.call('ritual_ZN26QQuickLabsPlatformMenuItem7hoveredEv')

  def menuChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::menuChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#menuChanged
    """
    #  void QQuickLabsPlatformMenuItem::menuChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem11menuChangedEv',
    )

  def subMenuChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::subMenuChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#subMenuChanged
    """
    #  void QQuickLabsPlatformMenuItem::subMenuChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem14subMenuChangedEv',
    )

  def groupChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::groupChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#groupChanged
    """
    #  void QQuickLabsPlatformMenuItem::groupChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem12groupChangedEv',
    )

  def enabledChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::enabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#enabledChanged
    """
    #  void QQuickLabsPlatformMenuItem::enabledChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem14enabledChangedEv',
    )

  def visibleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::visibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#visibleChanged
    """
    #  void QQuickLabsPlatformMenuItem::visibleChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem14visibleChangedEv',
    )

  def separatorChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::separatorChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#separatorChanged
    """
    #  void QQuickLabsPlatformMenuItem::separatorChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem16separatorChangedEv',
    )

  def checkableChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::checkableChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#checkableChanged
    """
    #  void QQuickLabsPlatformMenuItem::checkableChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem16checkableChangedEv',
    )

  def checkedChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::checkedChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#checkedChanged
    """
    #  void QQuickLabsPlatformMenuItem::checkedChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem14checkedChangedEv',
    )

  def roleChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::roleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#roleChanged
    """
    #  void QQuickLabsPlatformMenuItem::roleChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem11roleChangedEv',
    )

  def textChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::textChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#textChanged
    """
    #  void QQuickLabsPlatformMenuItem::textChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem11textChangedEv',
    )

  def shortcutChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::shortcutChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#shortcutChanged
    """
    #  void QQuickLabsPlatformMenuItem::shortcutChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem15shortcutChangedEv',
    )

  def fontChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::fontChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#fontChanged
    """
    #  void QQuickLabsPlatformMenuItem::fontChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem11fontChangedEv',
    )

  def iconChanged(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::iconChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#iconChanged
    """
    #  void QQuickLabsPlatformMenuItem::iconChanged()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem11iconChangedEv',
    )

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#classBegin
    """
    #  void QQuickLabsPlatformMenuItem::classBegin()
    ritual = 'ritual_ZN26QQuickLabsPlatformMenuItem10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN26QQuickLabsPlatformMenuItem10classBeginEv'
    self.uglySide.call(ritual)

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#componentComplete
    """
    #  void QQuickLabsPlatformMenuItem::componentComplete()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem17componentCompleteEv',
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickLabsPlatformMenuItem::event(QEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickLabsPlatformMenuItem::event(QEvent *e)
    return self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem5eventEP6QEvent',
        self._addressOf(e),
    )

  def activate(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::activate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#activate
    """
    #  void QQuickLabsPlatformMenuItem::activate()
    self.uglySide.call('ritual_ZN26QQuickLabsPlatformMenuItem8activateEv')

  def updateIcon(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::updateIcon()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#updateIcon
    """
    #  void QQuickLabsPlatformMenuItem::updateIcon()
    self.uglySide.call('ritual_ZN26QQuickLabsPlatformMenuItem10updateIconEv')

  def addShortcut(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::addShortcut()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#addShortcut
    """
    #  void QQuickLabsPlatformMenuItem::addShortcut()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem11addShortcutEv',
    )

  def removeShortcut(self) -> None:
    """
    Calls Qt's 'void QQuickLabsPlatformMenuItem::removeShortcut()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicklabsplatformmenuitem.html#removeShortcut
    """
    #  void QQuickLabsPlatformMenuItem::removeShortcut()
    self.uglySide.call(
        'ritual_ZN26QQuickLabsPlatformMenuItem14removeShortcutEv',
    )

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'QPlatformMenuItem *QQuickLabsPlatformMenuItem::create()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'QWidgetPlatform'.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.create' has no cute function yet. Qt's "
        "'QPlatformMenuItem *QQuickLabsPlatformMenuItem::create()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'QWidgetPlatform'.")

  @staticmethod
  def iconLoader(*__, **_) -> Never:
    """
    Qt's 'QQuickLabsPlatformIconLoader
    *QQuickLabsPlatformMenuItem::iconLoader() const': leans on
    'QQuickLabsPlatformMenuItem::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.iconLoader' has no cute function yet. "
        "Qt's 'QQuickLabsPlatformIconLoader "
        "*QQuickLabsPlatformMenuItem::iconLoader() const': leans on "
        "'QQuickLabsPlatformMenuItem::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setCheckable(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setCheckable(bool checkable)':
    leans on 'QQuickLabsPlatformMenuItem::checkableChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setCheckable' has no cute function "
        "yet. Qt's 'void QQuickLabsPlatformMenuItem::setCheckable(bool "
        "checkable)': leans on "
        "'QQuickLabsPlatformMenuItem::checkableChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setChecked(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setChecked(bool checked)': leans
    on 'QQuickLabsPlatformMenuItem::checkedChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setChecked' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuItem::setChecked(bool checked)': "
        "leans on 'QQuickLabsPlatformMenuItem::checkedChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setEnabled(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setEnabled(bool enabled)': leans
    on 'QQuickLabsPlatformMenuItem::enabledChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setEnabled' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuItem::setEnabled(bool enabled)': "
        "leans on 'QQuickLabsPlatformMenuItem::enabledChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setFont(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setFont(const QFont &font)': leans
    on 'QQuickLabsPlatformMenuItem::fontChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setFont' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuItem::setFont(const QFont "
        "&font)': leans on 'QQuickLabsPlatformMenuItem::fontChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setGroup(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickLabsPlatformMenuItem::setGroup(QQuickLabsPlatformMenuItemGroup
    *group)': leans on 'QQuickLabsPlatformMenuItem::groupChanged()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setGroup' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenuItem::setGroup(QQuickLabsPlatformMenuItemGrou"
        "p *group)': leans on 'QQuickLabsPlatformMenuItem::groupChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setIcon(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setIcon(const
    QQuickLabsPlatformIcon &icon)': leans on
    'QQuickLabsPlatformMenuItem::iconChanged()', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setIcon' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuItem::setIcon(const "
        "QQuickLabsPlatformIcon &icon)': leans on "
        "'QQuickLabsPlatformMenuItem::iconChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setMenu(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setMenu(QQuickLabsPlatformMenu
    *menu)': leans on 'QQuickLabsPlatformMenuItem::menuChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setMenu' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenuItem::setMenu(QQuickLabsPlatformMenu "
        "*menu)': leans on 'QQuickLabsPlatformMenuItem::menuChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setRole(*__, **_) -> Never:
    """
    Qt's 'void
    QQuickLabsPlatformMenuItem::setRole(QPlatformMenuItem::MenuRole role)':
    leans on 'QQuickLabsPlatformMenuItem::roleChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setRole' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenuItem::setRole(QPlatformMenuItem::MenuRole "
        "role)': leans on 'QQuickLabsPlatformMenuItem::roleChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setSeparator(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setSeparator(bool separator)':
    leans on 'QQuickLabsPlatformMenuItem::separatorChanged()', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setSeparator' has no cute function "
        "yet. Qt's 'void QQuickLabsPlatformMenuItem::setSeparator(bool "
        "separator)': leans on "
        "'QQuickLabsPlatformMenuItem::separatorChanged()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setShortcut(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setShortcut(const QVariant
    &shortcut)': leans on 'QQuickLabsPlatformMenuItem::shortcutChanged()',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setShortcut' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuItem::setShortcut(const QVariant "
        "&shortcut)': leans on "
        "'QQuickLabsPlatformMenuItem::shortcutChanged()', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setSubMenu(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setSubMenu(QQuickLabsPlatformMenu
    *menu)': leans on 'QQuickLabsPlatformMenuItem::subMenuChanged()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setSubMenu' has no cute function yet. "
        "Qt's 'void "
        "QQuickLabsPlatformMenuItem::setSubMenu(QQuickLabsPlatformMenu "
        "*menu)': leans on 'QQuickLabsPlatformMenuItem::subMenuChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setText(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setText(const QString &text)':
    leans on 'QQuickLabsPlatformMenuItem::textChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setText' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuItem::setText(const QString "
        "&text)': leans on 'QQuickLabsPlatformMenuItem::textChanged()', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setVisible(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::setVisible(bool visible)': leans
    on 'QQuickLabsPlatformMenuItem::visibleChanged()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.setVisible' has no cute function yet. "
        "Qt's 'void QQuickLabsPlatformMenuItem::setVisible(bool visible)': "
        "leans on 'QQuickLabsPlatformMenuItem::visibleChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def sync(*__, **_) -> Never:
    """
    Qt's 'void QQuickLabsPlatformMenuItem::sync()': leans on
    'QQuickLabsPlatformMenuItem::create()', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickLabsPlatformMenuItem.sync' has no cute function yet. Qt's "
        "'void QQuickLabsPlatformMenuItem::sync()': leans on "
        "'QQuickLabsPlatformMenuItem::create()', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")


#  Qt's 'QList<QQuickLabsPlatformMenuItem *>': the list of
#  QQuickLabsPlatformMenuItem, which 'QList[QQuickLabsPlatformMenuItem]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QQuickLabsPlatformMenuItem.
QList.createSpecialization(
    QQuickLabsPlatformMenuItem, 'address',
    make='ritual_list_make_QQuickLabsPlatformMenuItem_ptr',
    add='ritual_list_add_QQuickLabsPlatformMenuItem_ptr',
    size='ritual_list_size_QQuickLabsPlatformMenuItem_ptr',
    at='ritual_list_at_QQuickLabsPlatformMenuItem_ptr',
    drop='ritual_list_drop_QQuickLabsPlatformMenuItem_ptr',
)
