"""
QQuickNativeMenuItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquicknativemenuitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickNativeMenuItem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QPlatformMenuItem
  from ..QtQuick import QQuickItem
  from . import QQuickAction, QQuickIcon, QQuickMenu, QQuickMenuSeparator
  from . import QQuickNativeIconLoader
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickItem = WAIT['QQuickItem']
  QQuickMenu = WAIT['QQuickMenu']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickNativeMenuItem(QObject):
  """
  The cute side of Qt's QQuickNativeMenuItem: a plain Python object standing
  in front of one C++ QQuickNativeMenuItem.

  It is built on the cute 'QObject', as Qt's QQuickNativeMenuItem is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickNativeMenuItem that has a ritual and that
  Python can call so far, 15 names in all: 'metaObject', 'tr',
  'createFromNonNativeItem', 'action', 'subMenu', 'separator', 'handle',
  'sync', 'effectiveIcon', 'iconLoader', 'reloadIcon', 'debugText',
  'updateIcon', 'addShortcut', 'removeShortcut'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQuickNativeMenuItem
  that Python can read are attributes, 6 in all: 'm_parentMenu',
  'm_nonNativeItem', 'm_type', 'm_iconLoader', 'm_shortcutId', 'm_syncing';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickNativeMenuItem::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickNativeMenuItem::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickNativeMenuItem::~QQuickNativeMenuItem()': the destructor:
    Python never removes a C++ QQuickNativeMenuItem.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickNativeMenuItem is created at the first use, not by
    'QQuickNativeMenuItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickNativeMenuItem.
  - Qt tells when it has removed the C++ QQuickNativeMenuItem. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickNativeMenuItem, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QQuickNativeMenuItem::Type' of Qt, with the 5 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Unknown = Kee[int](0)
    Action = Kee[int](1)
    MenuItem = Kee[int](2)
    Separator = Kee[int](3)
    SubMenu = Kee[int](4)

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
    Calls Qt's 'QString QQuickNativeMenuItem::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativemenuitem.html#tr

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
    #  QString QQuickNativeMenuItem::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN20QQuickNativeMenuItem2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QQuickMenu, QQuickItem)
  @overload(QQuickMenu, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def createFromNonNativeItem(
      parentMenu: Optional[QQuickMenu],
      nonNativeItem: Optional[QQuickItem],
  ) -> Optional[QQuickNativeMenuItem]:
    """
    Calls Qt's 'QQuickNativeMenuItem
    *QQuickNativeMenuItem::createFromNonNativeItem(QQuickMenu *parentMenu,
    QQuickItem *nonNativeItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#createFromNonNativeItem

    Parameters
    ----------

    parentMenu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nonNativeItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickNativeMenuItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickNativeMenuItem
    #      *QQuickNativeMenuItem::createFromNonNativeItem(QQuickMenu
    #      *parentMenu, QQuickItem *nonNativeItem)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickNativeMenuItem23createFromNonNativeItemEP10QQuick'
        'MenuP10QQuickItem',
        CuteMixin._addressOf(parentMenu),
        CuteMixin._addressOf(nonNativeItem),
    )
    return QQuickNativeMenuItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickNativeMenuItem'

  #  A C++ QQuickNativeMenuItem Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickNativeMenuItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickNativeMenuItem, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_parentMenu = Field()
  m_nonNativeItem = Field()
  m_type = Field()
  m_iconLoader = Field()
  m_shortcutId = Field()
  m_syncing = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parentMenu.GET
  def _getM_parentMenu(self) -> Optional[QQuickMenu]:
    """
    Reads Qt's data member 'QQuickMenu * QQuickNativeMenuItem::m_parentMenu'.
    """
    #  reads the data member QQuickMenu * QQuickNativeMenuItem::m_parentMenu
    address = self.uglySide.call(
        'ritual_get_20QQuickNativeMenuItem12m_parentMenu',
    )
    from . import QQuickMenu
    return QQuickMenu._cuteAt(address)

  @m_nonNativeItem.GET
  def _getM_nonNativeItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickNativeMenuItem::m_nonNativeItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickNativeMenuItem::m_nonNativeItem
    address = self.uglySide.call(
        'ritual_get_20QQuickNativeMenuItem15m_nonNativeItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_type.GET
  def _getM_type(self) -> Type:
    """
    Reads Qt's data member 'QQuickNativeMenuItem::Type
    QQuickNativeMenuItem::m_type'.
    """
    #  reads the data member Type QQuickNativeMenuItem::m_type
    return QQuickNativeMenuItem.Type(self.uglySide.call(
        'ritual_get_20QQuickNativeMenuItem6m_type',
    ))

  @m_iconLoader.GET
  def _getM_iconLoader(self) -> Optional[QQuickNativeIconLoader]:
    """
    Reads Qt's data member 'QQuickNativeIconLoader *
    QQuickNativeMenuItem::m_iconLoader'.
    """
    #  reads the data member QQuickNativeIconLoader *
    #      QQuickNativeMenuItem::m_iconLoader
    address = self.uglySide.call(
        'ritual_get_20QQuickNativeMenuItem12m_iconLoader',
    )
    from . import QQuickNativeIconLoader
    return QQuickNativeIconLoader._cuteAt(address)

  @m_shortcutId.GET
  def _getM_shortcutId(self) -> int:
    """
    Reads Qt's data member 'int QQuickNativeMenuItem::m_shortcutId'.
    """
    #  reads the data member int QQuickNativeMenuItem::m_shortcutId
    return self.uglySide.call(
        'ritual_get_20QQuickNativeMenuItem12m_shortcutId',
    )

  @m_syncing.GET
  def _getM_syncing(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickNativeMenuItem::m_syncing'.
    """
    #  reads the data member bool QQuickNativeMenuItem::m_syncing
    return self.uglySide.call('ritual_get_20QQuickNativeMenuItem9m_syncing')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickNativeMenuItem::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickNativeMenuItem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickNativeMenuItem10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def action(self) -> Optional[QQuickAction]:
    """
    Calls Qt's 'QQuickAction *QQuickNativeMenuItem::action() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativemenuitem.html#action

    Returns
    -------

    Optional[QQuickAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAction *QQuickNativeMenuItem::action() const
    address = self.uglySide.call('ritual_ZNK20QQuickNativeMenuItem6actionEv')
    from . import QQuickAction
    return QQuickAction._cuteAt(address)

  def subMenu(self) -> Optional[QQuickMenu]:
    """
    Calls Qt's 'QQuickMenu *QQuickNativeMenuItem::subMenu() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativemenuitem.html#subMenu

    Returns
    -------

    Optional[QQuickMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMenu *QQuickNativeMenuItem::subMenu() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickNativeMenuItem7subMenuEv',
    )
    from . import QQuickMenu
    return QQuickMenu._cuteAt(address)

  def separator(self) -> Optional[QQuickMenuSeparator]:
    """
    Calls Qt's 'QQuickMenuSeparator *QQuickNativeMenuItem::separator()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#separator

    Returns
    -------

    Optional[QQuickMenuSeparator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickMenuSeparator *QQuickNativeMenuItem::separator() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickNativeMenuItem9separatorEv',
    )
    from . import QQuickMenuSeparator
    return QQuickMenuSeparator._cuteAt(address)

  def handle(self) -> Optional[QPlatformMenuItem]:
    """
    Calls Qt's 'QPlatformMenuItem *QQuickNativeMenuItem::handle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativemenuitem.html#handle

    Returns
    -------

    Optional[QPlatformMenuItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenuItem *QQuickNativeMenuItem::handle() const
    address = self.uglySide.call('ritual_ZNK20QQuickNativeMenuItem6handleEv')
    from ..QtGui import QPlatformMenuItem
    return QPlatformMenuItem._cuteAt(address)

  def effectiveIcon(self) -> QQuickIcon:
    """
    Calls Qt's 'QQuickIcon QQuickNativeMenuItem::effectiveIcon() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#effectiveIcon

    Returns
    -------

    QQuickIcon
      A new cute QQuickIcon around the copy Qt gave back. Python owns it.
    """
    #  QQuickIcon QQuickNativeMenuItem::effectiveIcon() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickNativeMenuItem13effectiveIconEv',
    )
    from . import QQuickIcon
    return QQuickIcon._cuteOwning(address)

  def iconLoader(self) -> Optional[QQuickNativeIconLoader]:
    """
    Calls Qt's 'QQuickNativeIconLoader *QQuickNativeMenuItem::iconLoader()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#iconLoader

    Returns
    -------

    Optional[QQuickNativeIconLoader]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickNativeIconLoader *QQuickNativeMenuItem::iconLoader() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuickNativeMenuItem10iconLoaderEv',
    )
    from . import QQuickNativeIconLoader
    return QQuickNativeIconLoader._cuteAt(address)

  def debugText(self) -> str:
    """
    Calls Qt's 'QString QQuickNativeMenuItem::debugText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#debugText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickNativeMenuItem::debugText() const
    return self.uglySide.call('ritual_ZNK20QQuickNativeMenuItem9debugTextEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_parentMenu.SET
  def _setM_parentMenu(self, value: QQuickMenu) -> None:
    """
    Writes Qt's data member 'QQuickMenu *
    QQuickNativeMenuItem::m_parentMenu'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickMenu
    if not isinstance(value, (QQuickMenu, NoneType)):
      raise TypeException('m_parentMenu', value, QQuickMenu, NoneType)
    #  writes the data member QQuickMenu * QQuickNativeMenuItem::m_parentMenu
    self.uglySide.call(
        'ritual_set_20QQuickNativeMenuItem12m_parentMenu',
        self._addressOf(value),
    )

  @m_nonNativeItem.SET
  def _setM_nonNativeItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickNativeMenuItem::m_nonNativeItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_nonNativeItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickNativeMenuItem::m_nonNativeItem
    self.uglySide.call(
        'ritual_set_20QQuickNativeMenuItem15m_nonNativeItem',
        self._addressOf(value),
    )

  @m_type.SET
  def _setM_type(self, value: Type) -> None:
    """
    Writes Qt's data member 'QQuickNativeMenuItem::Type
    QQuickNativeMenuItem::m_type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickNativeMenuItem.Type):
      raise TypeException('m_type', value, QQuickNativeMenuItem.Type)
    #  writes the data member Type QQuickNativeMenuItem::m_type
    self.uglySide.call(
        'ritual_set_20QQuickNativeMenuItem6m_type', value.value,
    )

  @m_iconLoader.SET
  def _setM_iconLoader(self, value: QQuickNativeIconLoader) -> None:
    """
    Writes Qt's data member 'QQuickNativeIconLoader *
    QQuickNativeMenuItem::m_iconLoader'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickNativeIconLoader
    if not isinstance(value, (QQuickNativeIconLoader, NoneType)):
      raise TypeException(
          'm_iconLoader', value, QQuickNativeIconLoader, NoneType)
    #  writes the data member QQuickNativeIconLoader *
    #      QQuickNativeMenuItem::m_iconLoader
    self.uglySide.call(
        'ritual_set_20QQuickNativeMenuItem12m_iconLoader',
        self._addressOf(value),
    )

  @m_shortcutId.SET
  def _setM_shortcutId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickNativeMenuItem::m_shortcutId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_shortcutId', value, int)
    #  writes the data member int QQuickNativeMenuItem::m_shortcutId
    self.uglySide.call(
        'ritual_set_20QQuickNativeMenuItem12m_shortcutId', value,
    )

  @m_syncing.SET
  def _setM_syncing(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickNativeMenuItem::m_syncing'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_syncing', value, bool)
    #  writes the data member bool QQuickNativeMenuItem::m_syncing
    self.uglySide.call('ritual_set_20QQuickNativeMenuItem9m_syncing', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickMenu, QQuickItem, Type)
  @overload(QQuickMenu, NoneType, Type)
  @overload(NoneType, QQuickItem, Type)
  @overload(NoneType, NoneType, Type)
  def __init__(
      self,
      parentMenu: Optional[QQuickMenu],
      nonNativeItem: Optional[QQuickItem],
      type: Type,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickNativeMenuItem::QQuickNativeMenuItem(QQuickMenu *parentMenu,
    QQuickItem *nonNativeItem, Type type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#QQuickNativeMenuItem

    Parameters
    ----------

    parentMenu : Optional[QQuickMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nonNativeItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Type
      Passed on as its number.
    """
    #  QQuickNativeMenuItem::QQuickNativeMenuItem(QQuickMenu *parentMenu,
    #      QQuickItem *nonNativeItem, Type type)
    self._noteCreation(QQuickNativeMenuItem, lambda: Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN20QQuickNativeMenuItemC1EP10QQuickMenuP10QQuickItemNS_4Ty'
        'peE',
        self._addressOf(parentMenu), self._addressOf(nonNativeItem),
        type.value,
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

  def sync(self) -> None:
    """
    Calls Qt's 'void QQuickNativeMenuItem::sync()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicknativemenuitem.html#sync
    """
    #  void QQuickNativeMenuItem::sync()
    self.uglySide.call('ritual_ZN20QQuickNativeMenuItem4syncEv')

  def reloadIcon(self) -> None:
    """
    Calls Qt's 'void QQuickNativeMenuItem::reloadIcon()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#reloadIcon
    """
    #  void QQuickNativeMenuItem::reloadIcon()
    self.uglySide.call('ritual_ZN20QQuickNativeMenuItem10reloadIconEv')

  def updateIcon(self) -> None:
    """
    Calls Qt's 'void QQuickNativeMenuItem::updateIcon()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#updateIcon
    """
    #  void QQuickNativeMenuItem::updateIcon()
    self.uglySide.call('ritual_ZN20QQuickNativeMenuItem10updateIconEv')

  def addShortcut(self) -> None:
    """
    Calls Qt's 'void QQuickNativeMenuItem::addShortcut()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#addShortcut
    """
    #  void QQuickNativeMenuItem::addShortcut()
    self.uglySide.call('ritual_ZN20QQuickNativeMenuItem11addShortcutEv')

  def removeShortcut(self) -> None:
    """
    Calls Qt's 'void QQuickNativeMenuItem::removeShortcut()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicknativemenuitem.html#removeShortcut
    """
    #  void QQuickNativeMenuItem::removeShortcut()
    self.uglySide.call('ritual_ZN20QQuickNativeMenuItem14removeShortcutEv')


#  Qt's 'QList<QQuickNativeMenuItem *>': the list of QQuickNativeMenuItem,
#  which 'QList[QQuickNativeMenuItem]' gives. It is made here, so that there
#  is one as soon as there can be a QQuickNativeMenuItem.
QList.createSpecialization(
    QQuickNativeMenuItem, 'address',
    make='ritual_list_make_QQuickNativeMenuItem_ptr',
    add='ritual_list_add_QQuickNativeMenuItem_ptr',
    size='ritual_list_size_QQuickNativeMenuItem_ptr',
    at='ritual_list_at_QQuickNativeMenuItem_ptr',
    drop='ritual_list_drop_QQuickNativeMenuItem_ptr',
)
