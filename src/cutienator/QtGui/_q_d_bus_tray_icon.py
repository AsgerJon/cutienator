"""
QDBusTrayIcon binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qdbustrayicon_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QDBusTrayIcon to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QSet
from . import QPlatformSystemTrayIcon

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QRect, QTemporaryFile
  from . import QDBusPlatformMenu, QIcon, QPlatformMenu
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIcon = WAIT['QIcon']
  QPlatformMenu = WAIT['QPlatformMenu']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDBusTrayIcon(QPlatformSystemTrayIcon):
  """
  The cute side of Qt's QDBusTrayIcon: a plain Python object standing in
  front of one C++ QDBusTrayIcon.

  It is built on the cute 'QPlatformSystemTrayIcon', as Qt's QDBusTrayIcon is
  built on Qt's QPlatformSystemTrayIcon, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDBusTrayIcon that has a ritual and that Python can
  call so far, 34 names in all: 'metaObject', 'init', 'cleanup',
  'updateIcon', 'updateToolTip', 'updateMenu', 'createMenu', 'showMessage',
  'isSystemTrayAvailable', 'supportsMessages', 'geometry', 'category',
  'status', 'tooltip', 'iconName', 'icon', 'isRequestingAttention',
  'attentionTitle', 'attentionMessage', 'attentionIconName', 'attentionIcon',
  'instanceId', 'menu', 'categoryChanged', 'statusChanged', 'tooltipChanged',
  'iconChanged', 'attention', 'menuChanged', 'attentionTimerExpired',
  'actionInvoked', 'notificationClosed', 'watcherServiceRegistered',
  'tempIcon'. None can be made from Python: one comes out of a function of
  another class that gives one back. The data members of Qt's QDBusTrayIcon
  that Python can read are attributes, 20 in all: 'm_dbusConnection',
  'm_adaptor', 'm_menuAdaptor', 'm_menu', 'm_notifier', 'm_instanceId',
  'm_category', 'm_defaultStatus', 'm_status', 'm_tooltip', 'm_messageTitle',
  'm_message', 'm_icon', 'm_tempIcon', 'm_iconName', 'm_attentionIcon',
  'm_tempAttentionIcon', 'm_attentionIconName', 'm_registered',
  'm_ownMessageIDs'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDBusTrayIcon::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QDBusTrayIcon::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QDBusTrayIcon::~QDBusTrayIcon()': the destructor: Python never
    removes a C++ QDBusTrayIcon.

  What has no ritual
  ------------------

  6 of the 43 functions Qt declares: 2 not a gap; 2 leans on 'QDBusTrayIcon;
  1 Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file; 1 leans on 'vtable for QDBusMenuConnection',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QDBusTrayIcon is created at the first use, not by
    'QDBusTrayIcon(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDBusTrayIcon.
  - Qt tells when it has removed the C++ QDBusTrayIcon. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QDBusTrayIcon that has no cute function yet,
    '__init__', 'dBusConnection', 'setStatus', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusTrayIcon'
  #  The signals Qt declares in QDBusTrayIcon, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = (
      'categoryChanged', 'statusChanged', 'tooltipChanged', 'iconChanged',
      'attention', 'menuChanged',
  )

  #  A C++ QDBusTrayIcon Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDBusTrayIcon'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDBusTrayIcon, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_dbusConnection = Field()
  m_adaptor = Field()
  m_menuAdaptor = Field()
  m_menu = Field()
  m_notifier = Field()
  m_instanceId = Field()
  m_category = Field()
  m_defaultStatus = Field()
  m_status = Field()
  m_tooltip = Field()
  m_messageTitle = Field()
  m_message = Field()
  m_icon = Field()
  m_tempIcon = Field()
  m_iconName = Field()
  m_attentionIcon = Field()
  m_tempAttentionIcon = Field()
  m_attentionIconName = Field()
  m_registered = Field()
  m_ownMessageIDs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dbusConnection.GET
  def _getM_dbusConnection(self) -> Optional[QDBusMenuConnection]:
    """
    Reads Qt's data member 'QDBusMenuConnection *
    QDBusTrayIcon::m_dbusConnection'.
    """
    #  reads the data member QDBusMenuConnection *
    #      QDBusTrayIcon::m_dbusConnection
    address = self.uglySide.call(
        'ritual_get_13QDBusTrayIcon16m_dbusConnection',
    )
    from . import QDBusMenuConnection
    return QDBusMenuConnection._cuteAt(address)

  @m_adaptor.GET
  def _getM_adaptor(self) -> Optional[QStatusNotifierItemAdaptor]:
    """
    Reads Qt's data member 'QStatusNotifierItemAdaptor *
    QDBusTrayIcon::m_adaptor'.
    """
    #  reads the data member QStatusNotifierItemAdaptor *
    #      QDBusTrayIcon::m_adaptor
    address = self.uglySide.call('ritual_get_13QDBusTrayIcon9m_adaptor')
    from . import QStatusNotifierItemAdaptor
    return QStatusNotifierItemAdaptor._cuteAt(address)

  @m_menuAdaptor.GET
  def _getM_menuAdaptor(self) -> Optional[QDBusMenuAdaptor]:
    """
    Reads Qt's data member 'QDBusMenuAdaptor * QDBusTrayIcon::m_menuAdaptor'.
    """
    #  reads the data member QDBusMenuAdaptor * QDBusTrayIcon::m_menuAdaptor
    address = self.uglySide.call('ritual_get_13QDBusTrayIcon13m_menuAdaptor')
    from . import QDBusMenuAdaptor
    return QDBusMenuAdaptor._cuteAt(address)

  @m_menu.GET
  def _getM_menu(self) -> Optional[QDBusPlatformMenu]:
    """
    Reads Qt's data member 'QDBusPlatformMenu * QDBusTrayIcon::m_menu'.
    """
    #  reads the data member QDBusPlatformMenu * QDBusTrayIcon::m_menu
    address = self.uglySide.call('ritual_get_13QDBusTrayIcon6m_menu')
    from . import QDBusPlatformMenu
    return QDBusPlatformMenu._cuteAt(address)

  @m_notifier.GET
  def _getM_notifier(self) -> Optional[QXdgNotificationInterface]:
    """
    Reads Qt's data member 'QXdgNotificationInterface *
    QDBusTrayIcon::m_notifier'.
    """
    #  reads the data member QXdgNotificationInterface *
    #      QDBusTrayIcon::m_notifier
    address = self.uglySide.call('ritual_get_13QDBusTrayIcon10m_notifier')
    from . import QXdgNotificationInterface
    return QXdgNotificationInterface._cuteAt(address)

  @m_instanceId.GET
  def _getM_instanceId(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_instanceId'.
    """
    #  reads the data member QString QDBusTrayIcon::m_instanceId
    return self.uglySide.call('ritual_get_13QDBusTrayIcon12m_instanceId')

  @m_category.GET
  def _getM_category(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_category'.
    """
    #  reads the data member QString QDBusTrayIcon::m_category
    return self.uglySide.call('ritual_get_13QDBusTrayIcon10m_category')

  @m_defaultStatus.GET
  def _getM_defaultStatus(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_defaultStatus'.
    """
    #  reads the data member QString QDBusTrayIcon::m_defaultStatus
    return self.uglySide.call('ritual_get_13QDBusTrayIcon15m_defaultStatus')

  @m_status.GET
  def _getM_status(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_status'.
    """
    #  reads the data member QString QDBusTrayIcon::m_status
    return self.uglySide.call('ritual_get_13QDBusTrayIcon8m_status')

  @m_tooltip.GET
  def _getM_tooltip(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_tooltip'.
    """
    #  reads the data member QString QDBusTrayIcon::m_tooltip
    return self.uglySide.call('ritual_get_13QDBusTrayIcon9m_tooltip')

  @m_messageTitle.GET
  def _getM_messageTitle(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_messageTitle'.
    """
    #  reads the data member QString QDBusTrayIcon::m_messageTitle
    return self.uglySide.call('ritual_get_13QDBusTrayIcon14m_messageTitle')

  @m_message.GET
  def _getM_message(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_message'.
    """
    #  reads the data member QString QDBusTrayIcon::m_message
    return self.uglySide.call('ritual_get_13QDBusTrayIcon9m_message')

  @m_icon.GET
  def _getM_icon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QDBusTrayIcon::m_icon' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDBusTrayIcon. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon QDBusTrayIcon::m_icon
    address = self.uglySide.call('ritual_get_13QDBusTrayIcon6m_icon')
    from . import QIcon
    return QIcon._cuteInside(address, self)

  @m_tempIcon.GET
  def _getM_tempIcon(self) -> Optional[QTemporaryFile]:
    """
    Reads Qt's data member 'QTemporaryFile * QDBusTrayIcon::m_tempIcon'.
    """
    #  reads the data member QTemporaryFile * QDBusTrayIcon::m_tempIcon
    address = self.uglySide.call('ritual_get_13QDBusTrayIcon10m_tempIcon')
    from ..QtCore import QTemporaryFile
    return QTemporaryFile._cuteAt(address)

  @m_iconName.GET
  def _getM_iconName(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_iconName'.
    """
    #  reads the data member QString QDBusTrayIcon::m_iconName
    return self.uglySide.call('ritual_get_13QDBusTrayIcon10m_iconName')

  @m_attentionIcon.GET
  def _getM_attentionIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QDBusTrayIcon::m_attentionIcon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QDBusTrayIcon. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon QDBusTrayIcon::m_attentionIcon
    address = self.uglySide.call(
        'ritual_get_13QDBusTrayIcon15m_attentionIcon',
    )
    from . import QIcon
    return QIcon._cuteInside(address, self)

  @m_tempAttentionIcon.GET
  def _getM_tempAttentionIcon(self) -> Optional[QTemporaryFile]:
    """
    Reads Qt's data member 'QTemporaryFile *
    QDBusTrayIcon::m_tempAttentionIcon'.
    """
    #  reads the data member QTemporaryFile *
    #      QDBusTrayIcon::m_tempAttentionIcon
    address = self.uglySide.call(
        'ritual_get_13QDBusTrayIcon19m_tempAttentionIcon',
    )
    from ..QtCore import QTemporaryFile
    return QTemporaryFile._cuteAt(address)

  @m_attentionIconName.GET
  def _getM_attentionIconName(self) -> str:
    """
    Reads Qt's data member 'QString QDBusTrayIcon::m_attentionIconName'.
    """
    #  reads the data member QString QDBusTrayIcon::m_attentionIconName
    return self.uglySide.call(
        'ritual_get_13QDBusTrayIcon19m_attentionIconName',
    )

  @m_registered.GET
  def _getM_registered(self) -> bool:
    """
    Reads Qt's data member 'bool QDBusTrayIcon::m_registered'.
    """
    #  reads the data member bool QDBusTrayIcon::m_registered
    return self.uglySide.call('ritual_get_13QDBusTrayIcon12m_registered')

  @m_ownMessageIDs.GET
  def _getM_ownMessageIDs(self) -> QSet['quint32']:
    """
    Reads Qt's data member 'QSet<uint> QDBusTrayIcon::m_ownMessageIDs' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDBusTrayIcon. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSet<uint> QDBusTrayIcon::m_ownMessageIDs
    address = self.uglySide.call(
        'ritual_get_13QDBusTrayIcon15m_ownMessageIDs',
    )
    return QSet['quint32']._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QDBusTrayIcon::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDBusTrayIcon::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QDBusTrayIcon10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def createMenu(self) -> Optional[QPlatformMenu]:
    """
    Calls Qt's 'QPlatformMenu *QDBusTrayIcon::createMenu() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#createMenu

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenu *QDBusTrayIcon::createMenu() const
    address = self.uglySide.call('ritual_ZNK13QDBusTrayIcon10createMenuEv')
    from . import QPlatformMenu
    return QPlatformMenu._cuteAt(address)

  def isSystemTrayAvailable(self) -> bool:
    """
    Calls Qt's 'bool QDBusTrayIcon::isSystemTrayAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#isSystemTrayAvailable
    """
    #  bool QDBusTrayIcon::isSystemTrayAvailable() const
    return self.uglySide.call(
        'ritual_ZNK13QDBusTrayIcon21isSystemTrayAvailableEv',
    )

  def supportsMessages(self) -> bool:
    """
    Calls Qt's 'bool QDBusTrayIcon::supportsMessages() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#supportsMessages
    """
    #  bool QDBusTrayIcon::supportsMessages() const
    ritual = 'ritual_ZNK13QDBusTrayIcon16supportsMessagesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QDBusTrayIcon16supportsMessagesEv'
    return self.uglySide.call(ritual)

  def geometry(self) -> QRect:
    """
    Calls Qt's 'QRect QDBusTrayIcon::geometry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#geometry

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QDBusTrayIcon::geometry() const
    ritual = 'ritual_ZNK13QDBusTrayIcon8geometryEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK13QDBusTrayIcon8geometryEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def category(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::category() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#category

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::category() const
    return self.uglySide.call('ritual_ZNK13QDBusTrayIcon8categoryEv')

  def status(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::status() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#status

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::status() const
    return self.uglySide.call('ritual_ZNK13QDBusTrayIcon6statusEv')

  def tooltip(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::tooltip() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#tooltip

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::tooltip() const
    return self.uglySide.call('ritual_ZNK13QDBusTrayIcon7tooltipEv')

  def iconName(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::iconName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#iconName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::iconName() const
    return self.uglySide.call('ritual_ZNK13QDBusTrayIcon8iconNameEv')

  def icon(self) -> QIcon:
    """
    Calls Qt's 'const QIcon &QDBusTrayIcon::icon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#icon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  const QIcon &QDBusTrayIcon::icon() const
    address = self.uglySide.call('ritual_ZNK13QDBusTrayIcon4iconEv')
    from . import QIcon
    return QIcon._cuteOwning(address)

  def isRequestingAttention(self) -> bool:
    """
    Calls Qt's 'bool QDBusTrayIcon::isRequestingAttention() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#isRequestingAttention
    """
    #  bool QDBusTrayIcon::isRequestingAttention() const
    return self.uglySide.call(
        'ritual_ZNK13QDBusTrayIcon21isRequestingAttentionEv',
    )

  def attentionTitle(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::attentionTitle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#attentionTitle

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::attentionTitle() const
    return self.uglySide.call('ritual_ZNK13QDBusTrayIcon14attentionTitleEv')

  def attentionMessage(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::attentionMessage() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#attentionMessage

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::attentionMessage() const
    return self.uglySide.call(
        'ritual_ZNK13QDBusTrayIcon16attentionMessageEv',
    )

  def attentionIconName(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::attentionIconName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#attentionIconName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::attentionIconName() const
    return self.uglySide.call(
        'ritual_ZNK13QDBusTrayIcon17attentionIconNameEv',
    )

  def attentionIcon(self) -> QIcon:
    """
    Calls Qt's 'const QIcon &QDBusTrayIcon::attentionIcon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#attentionIcon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  const QIcon &QDBusTrayIcon::attentionIcon() const
    address = self.uglySide.call(
        'ritual_ZNK13QDBusTrayIcon13attentionIconEv',
    )
    from . import QIcon
    return QIcon._cuteOwning(address)

  def instanceId(self) -> str:
    """
    Calls Qt's 'QString QDBusTrayIcon::instanceId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#instanceId

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QDBusTrayIcon::instanceId() const
    return self.uglySide.call('ritual_ZNK13QDBusTrayIcon10instanceIdEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_dbusConnection.SET
  def _setM_dbusConnection(self, value: QDBusMenuConnection) -> None:
    """
    Writes Qt's data member 'QDBusMenuConnection *
    QDBusTrayIcon::m_dbusConnection'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDBusMenuConnection
    if not isinstance(value, (QDBusMenuConnection, NoneType)):
      raise TypeException(
          'm_dbusConnection', value, QDBusMenuConnection, NoneType)
    #  writes the data member QDBusMenuConnection *
    #      QDBusTrayIcon::m_dbusConnection
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon16m_dbusConnection',
        self._addressOf(value),
    )

  @m_adaptor.SET
  def _setM_adaptor(self, value: QStatusNotifierItemAdaptor) -> None:
    """
    Writes Qt's data member 'QStatusNotifierItemAdaptor *
    QDBusTrayIcon::m_adaptor'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QStatusNotifierItemAdaptor
    if not isinstance(value, (QStatusNotifierItemAdaptor, NoneType)):
      raise TypeException(
          'm_adaptor', value, QStatusNotifierItemAdaptor, NoneType)
    #  writes the data member QStatusNotifierItemAdaptor *
    #      QDBusTrayIcon::m_adaptor
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon9m_adaptor', self._addressOf(value),
    )

  @m_menuAdaptor.SET
  def _setM_menuAdaptor(self, value: QDBusMenuAdaptor) -> None:
    """
    Writes Qt's data member 'QDBusMenuAdaptor *
    QDBusTrayIcon::m_menuAdaptor'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QDBusMenuAdaptor
    if not isinstance(value, (QDBusMenuAdaptor, NoneType)):
      raise TypeException('m_menuAdaptor', value, QDBusMenuAdaptor, NoneType)
    #  writes the data member QDBusMenuAdaptor * QDBusTrayIcon::m_menuAdaptor
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon13m_menuAdaptor', self._addressOf(value),
    )

  @m_menu.SET
  def _setM_menu(self, value: QDBusPlatformMenu) -> None:
    """
    Writes Qt's data member 'QDBusPlatformMenu * QDBusTrayIcon::m_menu'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QDBusPlatformMenu
    if not isinstance(value, (QDBusPlatformMenu, NoneType)):
      raise TypeException('m_menu', value, QDBusPlatformMenu, NoneType)
    #  writes the data member QDBusPlatformMenu * QDBusTrayIcon::m_menu
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon6m_menu', self._addressOf(value),
    )

  @m_notifier.SET
  def _setM_notifier(self, value: QXdgNotificationInterface) -> None:
    """
    Writes Qt's data member 'QXdgNotificationInterface *
    QDBusTrayIcon::m_notifier'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QXdgNotificationInterface
    if not isinstance(value, (QXdgNotificationInterface, NoneType)):
      raise TypeException(
          'm_notifier', value, QXdgNotificationInterface, NoneType)
    #  writes the data member QXdgNotificationInterface *
    #      QDBusTrayIcon::m_notifier
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon10m_notifier', self._addressOf(value),
    )

  @m_instanceId.SET
  def _setM_instanceId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_instanceId'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_instanceId', value, str)
    #  writes the data member QString QDBusTrayIcon::m_instanceId
    self.uglySide.call('ritual_set_13QDBusTrayIcon12m_instanceId', value)

  @m_category.SET
  def _setM_category(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_category'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_category', value, str)
    #  writes the data member QString QDBusTrayIcon::m_category
    self.uglySide.call('ritual_set_13QDBusTrayIcon10m_category', value)

  @m_defaultStatus.SET
  def _setM_defaultStatus(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_defaultStatus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_defaultStatus', value, str)
    #  writes the data member QString QDBusTrayIcon::m_defaultStatus
    self.uglySide.call('ritual_set_13QDBusTrayIcon15m_defaultStatus', value)

  @m_status.SET
  def _setM_status(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_status'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_status', value, str)
    #  writes the data member QString QDBusTrayIcon::m_status
    self.uglySide.call('ritual_set_13QDBusTrayIcon8m_status', value)

  @m_tooltip.SET
  def _setM_tooltip(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_tooltip'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_tooltip', value, str)
    #  writes the data member QString QDBusTrayIcon::m_tooltip
    self.uglySide.call('ritual_set_13QDBusTrayIcon9m_tooltip', value)

  @m_messageTitle.SET
  def _setM_messageTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_messageTitle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_messageTitle', value, str)
    #  writes the data member QString QDBusTrayIcon::m_messageTitle
    self.uglySide.call('ritual_set_13QDBusTrayIcon14m_messageTitle', value)

  @m_message.SET
  def _setM_message(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_message'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_message', value, str)
    #  writes the data member QString QDBusTrayIcon::m_message
    self.uglySide.call('ritual_set_13QDBusTrayIcon9m_message', value)

  @m_icon.SET
  def _setM_icon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QDBusTrayIcon::m_icon'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('m_icon', value, QIcon)
    #  writes the data member QIcon QDBusTrayIcon::m_icon
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon6m_icon', self._valueOf(value),
    )

  @m_tempIcon.SET
  def _setM_tempIcon(self, value: QTemporaryFile) -> None:
    """
    Writes Qt's data member 'QTemporaryFile * QDBusTrayIcon::m_tempIcon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QTemporaryFile
    if not isinstance(value, (QTemporaryFile, NoneType)):
      raise TypeException('m_tempIcon', value, QTemporaryFile, NoneType)
    #  writes the data member QTemporaryFile * QDBusTrayIcon::m_tempIcon
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon10m_tempIcon', self._addressOf(value),
    )

  @m_iconName.SET
  def _setM_iconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_iconName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_iconName', value, str)
    #  writes the data member QString QDBusTrayIcon::m_iconName
    self.uglySide.call('ritual_set_13QDBusTrayIcon10m_iconName', value)

  @m_attentionIcon.SET
  def _setM_attentionIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QDBusTrayIcon::m_attentionIcon'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('m_attentionIcon', value, QIcon)
    #  writes the data member QIcon QDBusTrayIcon::m_attentionIcon
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon15m_attentionIcon', self._valueOf(value),
    )

  @m_tempAttentionIcon.SET
  def _setM_tempAttentionIcon(self, value: QTemporaryFile) -> None:
    """
    Writes Qt's data member 'QTemporaryFile *
    QDBusTrayIcon::m_tempAttentionIcon'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QTemporaryFile
    if not isinstance(value, (QTemporaryFile, NoneType)):
      raise TypeException(
          'm_tempAttentionIcon', value, QTemporaryFile, NoneType)
    #  writes the data member QTemporaryFile *
    #      QDBusTrayIcon::m_tempAttentionIcon
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon19m_tempAttentionIcon',
        self._addressOf(value),
    )

  @m_attentionIconName.SET
  def _setM_attentionIconName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDBusTrayIcon::m_attentionIconName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_attentionIconName', value, str)
    #  writes the data member QString QDBusTrayIcon::m_attentionIconName
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon19m_attentionIconName', value,
    )

  @m_registered.SET
  def _setM_registered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDBusTrayIcon::m_registered'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_registered', value, bool)
    #  writes the data member bool QDBusTrayIcon::m_registered
    self.uglySide.call('ritual_set_13QDBusTrayIcon12m_registered', value)

  @m_ownMessageIDs.SET
  def _setM_ownMessageIDs(self, value: QSet['quint32']) -> None:
    """
    Writes Qt's data member 'QSet<uint> QDBusTrayIcon::m_ownMessageIDs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet['quint32'](value)
    if not isinstance(value, QSet['quint32']):
      raise TypeException('m_ownMessageIDs', value, QSet['quint32'])
    #  writes the data member QSet<uint> QDBusTrayIcon::m_ownMessageIDs
    self.uglySide.call(
        'ritual_set_13QDBusTrayIcon15m_ownMessageIDs', self._valueOf(value),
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
    Qt's 'QDBusTrayIcon::QDBusTrayIcon()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'instanceCount'.
    """
    raise NotImplementedError(
        "'QDBusTrayIcon.__init__' has no cute function yet. Qt's "
        "'QDBusTrayIcon::QDBusTrayIcon()': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'instanceCount'.")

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

  def init(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#init
    """
    #  void QDBusTrayIcon::init()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon4initEv')

  def cleanup(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#cleanup
    """
    #  void QDBusTrayIcon::cleanup()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon7cleanupEv')

  @overload(QIcon)
  def updateIcon(self, icon: QIcon) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::updateIcon(const QIcon &icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#updateIcon

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.
    """
    #  void QDBusTrayIcon::updateIcon(const QIcon &icon)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon10updateIconERK5QIcon', self._valueOf(icon),
    )

  @overload(str)
  def updateToolTip(self, tooltip: str) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::updateToolTip(const QString &tooltip)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#updateToolTip

    Parameters
    ----------

    tooltip : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusTrayIcon::updateToolTip(const QString &tooltip)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon13updateToolTipERK7QString', tooltip,
    )

  @overload(QPlatformMenu)
  @overload(NoneType)
  def updateMenu(self, menu: Optional[QPlatformMenu]) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::updateMenu(QPlatformMenu *menu)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#updateMenu

    Parameters
    ----------

    menu : Optional[QPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDBusTrayIcon::updateMenu(QPlatformMenu *menu)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon10updateMenuEP13QPlatformMenu',
        self._addressOf(menu),
    )

  @overload(str, str, QIcon, QPlatformSystemTrayIcon.MessageIcon, int)
  def showMessage(
      self,
      title: str,
      msg: str,
      icon: QIcon,
      iconType: QPlatformSystemTrayIcon.MessageIcon,
      msecs: int,
  ) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::showMessage(const QString &title, const
    QString &msg, const QIcon &icon, MessageIcon iconType, int msecs)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#showMessage

    Parameters
    ----------

    title : str
      Passed on as it is: a QString is made of it for the call.

    msg : str
      Passed on as it is: a QString is made of it for the call.

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.

    iconType : QPlatformSystemTrayIcon.MessageIcon
      Passed on as its number.

    msecs : int
      Passed on as it is.
    """
    #  void QDBusTrayIcon::showMessage(const QString &title, const QString
    #      &msg, const QIcon &icon, MessageIcon iconType, int msecs)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon11showMessageERK7QStringS2_RK5QIconN23QPla'
        'tformSystemTrayIcon11MessageIconEi',
        title, msg, self._valueOf(icon), iconType.value, msecs,
    )

  def menu(self) -> Optional[QDBusPlatformMenu]:
    """
    Calls Qt's 'QDBusPlatformMenu *QDBusTrayIcon::menu()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#menu

    Returns
    -------

    Optional[QDBusPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDBusPlatformMenu *QDBusTrayIcon::menu()
    address = self.uglySide.call('ritual_ZN13QDBusTrayIcon4menuEv')
    from . import QDBusPlatformMenu
    return QDBusPlatformMenu._cuteAt(address)

  def categoryChanged(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::categoryChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#categoryChanged
    """
    #  void QDBusTrayIcon::categoryChanged()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon15categoryChangedEv')

  @overload(str)
  def statusChanged(self, arg: str) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::statusChanged(QString arg)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#statusChanged

    Parameters
    ----------

    arg : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusTrayIcon::statusChanged(QString arg)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon13statusChangedE7QString', arg,
    )

  def tooltipChanged(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::tooltipChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#tooltipChanged
    """
    #  void QDBusTrayIcon::tooltipChanged()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon14tooltipChangedEv')

  def iconChanged(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::iconChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#iconChanged
    """
    #  void QDBusTrayIcon::iconChanged()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon11iconChangedEv')

  def attention(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::attention()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#attention
    """
    #  void QDBusTrayIcon::attention()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon9attentionEv')

  def menuChanged(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::menuChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#menuChanged
    """
    #  void QDBusTrayIcon::menuChanged()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon11menuChangedEv')

  def attentionTimerExpired(self) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::attentionTimerExpired()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#attentionTimerExpired
    """
    #  void QDBusTrayIcon::attentionTimerExpired()
    self.uglySide.call('ritual_ZN13QDBusTrayIcon21attentionTimerExpiredEv')

  @overload(int, str)
  def actionInvoked(self, id: int, action: str) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::actionInvoked(uint id, const QString
    &action)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#actionInvoked

    Parameters
    ----------

    id : int
      Passed on as it is.

    action : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusTrayIcon::actionInvoked(uint id, const QString &action)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon13actionInvokedEjRK7QString', id, action,
    )

  @overload(int, int)
  def notificationClosed(self, id: int, reason: int) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::notificationClosed(uint id, uint
    reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#notificationClosed

    Parameters
    ----------

    id : int
      Passed on as it is.

    reason : int
      Passed on as it is.
    """
    #  void QDBusTrayIcon::notificationClosed(uint id, uint reason)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon18notificationClosedEjj', id, reason,
    )

  @overload(str)
  def watcherServiceRegistered(self, serviceName: str) -> None:
    """
    Calls Qt's 'void QDBusTrayIcon::watcherServiceRegistered(const QString
    &serviceName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdbustrayicon.html#watcherServiceRegistered

    Parameters
    ----------

    serviceName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QDBusTrayIcon::watcherServiceRegistered(const QString
    #      &serviceName)
    self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon24watcherServiceRegisteredERK7QString',
        serviceName,
    )

  @overload(QIcon)
  def tempIcon(self, icon: QIcon) -> Optional[QTemporaryFile]:
    """
    Calls Qt's 'QTemporaryFile *QDBusTrayIcon::tempIcon(const QIcon &icon)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbustrayicon.html#tempIcon

    Parameters
    ----------

    icon : QIcon
      Passed on as a value: Qt reads the C++ QIcon, which stays Python's own.

    Returns
    -------

    Optional[QTemporaryFile]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTemporaryFile *QDBusTrayIcon::tempIcon(const QIcon &icon)
    address = self.uglySide.call(
        'ritual_ZN13QDBusTrayIcon8tempIconERK5QIcon', self._valueOf(icon),
    )
    from ..QtCore import QTemporaryFile
    return QTemporaryFile._cuteAt(address)

  @staticmethod
  def dBusConnection(*__, **_) -> Never:
    """
    Qt's 'QDBusMenuConnection *QDBusTrayIcon::dBusConnection()': leans on
    'vtable for QDBusMenuConnection', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusTrayIcon.dBusConnection' has no cute function yet. Qt's "
        "'QDBusMenuConnection *QDBusTrayIcon::dBusConnection()': leans on "
        "'vtable for QDBusMenuConnection', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setStatus(*__, **_) -> Never:
    """
    Qt's 'void QDBusTrayIcon::setStatus(const QString &status)': leans on
    'QDBusTrayIcon::statusChanged(QString)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDBusTrayIcon.setStatus' has no cute function yet. Qt's 'void "
        "QDBusTrayIcon::setStatus(const QString &status)': leans on "
        "'QDBusTrayIcon::statusChanged(QString)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
