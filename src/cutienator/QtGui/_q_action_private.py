"""
QActionPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qaction_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QActionPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObjectPrivate
from . import QAction

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject
  from . import QShortcutMap
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QShortcutMap = WAIT['QShortcutMap']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QActionPrivate(QObjectPrivate):
  """
  The cute side of Qt's QActionPrivate: a plain Python object standing in
  front of one C++ QActionPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QActionPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QActionPrivate that has a ritual and that Python can
  call so far, 12 names in all: 'q_func', 'destroy', 'contextMatcher', 'get',
  'setEnabled', 'setVisible', 'menu', 'setMenu', 'redoGrab',
  'setShortcutEnabled', 'showStatusText', 'sendDataChanged'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QActionPrivate that Python can read are attributes, 27 in all: 'group',
  'text', 'iconText', 'icon', 'tooltip', 'statustip', 'whatsthis',
  'shortcuts', 'userData', 'associatedObjects', 'shortcutIds',
  'shortcutContext', 'autorepeat', 'font', 'enabled', 'explicitEnabled',
  'explicitEnabledValue', 'visible', 'forceInvisible', 'checkable',
  'checked', 'separator', 'fontSet', 'iconVisibleInMenu',
  'shortcutVisibleInContextMenu', 'menuRole', 'priority'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAction *QActionPrivate::q_func() const': takes in Python
    what 'QAction *QActionPrivate::q_func()' takes.
  - Qt's 'QActionPrivate::~QActionPrivate()': the destructor: Python never
    removes a C++ QActionPrivate.
  - Qt's 'writes the data member QPointer<QActionGroup>
    QActionPrivate::group': a data member of a type Python has no way to hand
    over yet.

  What has no ritual
  ------------------

  1 of the 16 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QActionPrivate is created at the first use, not by
    'QActionPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QActionPrivate.
  - Each name of Qt's QActionPrivate that has no cute function yet,
    'redoGrabAlternate', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  - A class of a program built on QActionPrivate writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QAction)
  @overload(NoneType)
  def get(q: Optional[QAction]) -> Optional[QActionPrivate]:
    """
    Calls Qt's 'QActionPrivate *QActionPrivate::get(QAction *q)'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#get

    Parameters
    ----------

    q : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QActionPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QActionPrivate *QActionPrivate::get(QAction *q)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN14QActionPrivate3getEP7QAction',
        CuteMixin._addressOf(q),
    )
    return QActionPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QActionPrivate'

  #  A C++ QActionPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QActionPrivate'

  #  The functions Qt calls itself that QActionPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'destroy': (
          ('_ZN14QActionPrivate7destroyEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'contextMatcher': (
          ('_ZNK14QActionPrivate14contextMatcherEv',
           ('address', 'memory', ''),
           ()),
      ),
      'menu': (
          ('_ZNK14QActionPrivate4menuEv',
           ('address', 'address', 'QtCore:QObject'),
           ()),
      ),
      'setMenu': (
          ('_ZN14QActionPrivate7setMenuEP7QObject',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QObject'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QActionPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  group = Field()
  text = Field()
  iconText = Field()
  icon = Field()
  tooltip = Field()
  statustip = Field()
  whatsthis = Field()
  shortcuts = Field()
  userData = Field()
  associatedObjects = Field()
  shortcutIds = Field()
  shortcutContext = Field()
  autorepeat = Field()
  font = Field()
  enabled = Field()
  explicitEnabled = Field()
  explicitEnabledValue = Field()
  visible = Field()
  forceInvisible = Field()
  checkable = Field()
  checked = Field()
  separator = Field()
  fontSet = Field()
  iconVisibleInMenu = Field()
  shortcutVisibleInContextMenu = Field()
  menuRole = Field()
  priority = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @group.GET
  def _getGroup(self) -> Optional[QActionGroup]:
    """
    Reads Qt's data member 'QPointer<QActionGroup> QActionPrivate::group'.
    """
    #  reads the data member QPointer<QActionGroup> QActionPrivate::group
    address = self.uglySide.call('ritual_get_14QActionPrivate5group')
    from . import QActionGroup
    return QActionGroup._cuteAt(address)

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QActionPrivate::text'.
    """
    #  reads the data member QString QActionPrivate::text
    return self.uglySide.call('ritual_get_14QActionPrivate4text')

  @iconText.GET
  def _getIconText(self) -> str:
    """
    Reads Qt's data member 'QString QActionPrivate::iconText'.
    """
    #  reads the data member QString QActionPrivate::iconText
    return self.uglySide.call('ritual_get_14QActionPrivate8iconText')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QActionPrivate::icon' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon QActionPrivate::icon
    address = self.uglySide.call('ritual_get_14QActionPrivate4icon')
    from . import QIcon
    return QIcon._cuteInside(address, self)

  @tooltip.GET
  def _getTooltip(self) -> str:
    """
    Reads Qt's data member 'QString QActionPrivate::tooltip'.
    """
    #  reads the data member QString QActionPrivate::tooltip
    return self.uglySide.call('ritual_get_14QActionPrivate7tooltip')

  @statustip.GET
  def _getStatustip(self) -> str:
    """
    Reads Qt's data member 'QString QActionPrivate::statustip'.
    """
    #  reads the data member QString QActionPrivate::statustip
    return self.uglySide.call('ritual_get_14QActionPrivate9statustip')

  @whatsthis.GET
  def _getWhatsthis(self) -> str:
    """
    Reads Qt's data member 'QString QActionPrivate::whatsthis'.
    """
    #  reads the data member QString QActionPrivate::whatsthis
    return self.uglySide.call('ritual_get_14QActionPrivate9whatsthis')

  @shortcuts.GET
  def _getShortcuts(self) -> QList[QKeySequence]:
    """
    Reads Qt's data member 'QList<QKeySequence> QActionPrivate::shortcuts' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QActionPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<QKeySequence> QActionPrivate::shortcuts
    address = self.uglySide.call('ritual_get_14QActionPrivate9shortcuts')
    from . import QKeySequence
    return QList[QKeySequence]._cuteInside(address, self)

  @userData.GET
  def _getUserData(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant QActionPrivate::userData' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariant QActionPrivate::userData
    address = self.uglySide.call('ritual_get_14QActionPrivate8userData')
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  @associatedObjects.GET
  def _getAssociatedObjects(self) -> QList[QObject]:
    """
    Reads Qt's data member 'QObjectList QActionPrivate::associatedObjects' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QActionPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QObjectList QActionPrivate::associatedObjects
    address = self.uglySide.call(
        'ritual_get_14QActionPrivate17associatedObjects',
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteInside(address, self)

  @shortcutIds.GET
  def _getShortcutIds(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QActionPrivate::shortcutIds' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<int> QActionPrivate::shortcutIds
    address = self.uglySide.call('ritual_get_14QActionPrivate11shortcutIds')
    return QList[int]._cuteInside(address, self)

  @shortcutContext.GET
  def _getShortcutContext(self) -> Qt.ShortcutContext:
    """
    Reads Qt's data member 'Qt::ShortcutContext
    QActionPrivate::shortcutContext'.
    """
    #  reads the data member Qt::ShortcutContext
    #      QActionPrivate::shortcutContext
    return Qt.ShortcutContext(self.uglySide.call(
        'ritual_get_14QActionPrivate15shortcutContext',
    ))

  @autorepeat.GET
  def _getAutorepeat(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::autorepeat'.
    """
    #  reads the data member uint QActionPrivate::autorepeat
    return self.uglySide.call('ritual_get_14QActionPrivate10autorepeat')

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QActionPrivate::font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QActionPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QActionPrivate::font
    address = self.uglySide.call('ritual_get_14QActionPrivate4font')
    from . import QFont
    return QFont._cuteInside(address, self)

  @enabled.GET
  def _getEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::enabled'.
    """
    #  reads the data member uint QActionPrivate::enabled
    return self.uglySide.call('ritual_get_14QActionPrivate7enabled')

  @explicitEnabled.GET
  def _getExplicitEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::explicitEnabled'.
    """
    #  reads the data member uint QActionPrivate::explicitEnabled
    return self.uglySide.call('ritual_get_14QActionPrivate15explicitEnabled')

  @explicitEnabledValue.GET
  def _getExplicitEnabledValue(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::explicitEnabledValue'.
    """
    #  reads the data member uint QActionPrivate::explicitEnabledValue
    return self.uglySide.call(
        'ritual_get_14QActionPrivate20explicitEnabledValue',
    )

  @visible.GET
  def _getVisible(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::visible'.
    """
    #  reads the data member uint QActionPrivate::visible
    return self.uglySide.call('ritual_get_14QActionPrivate7visible')

  @forceInvisible.GET
  def _getForceInvisible(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::forceInvisible'.
    """
    #  reads the data member uint QActionPrivate::forceInvisible
    return self.uglySide.call('ritual_get_14QActionPrivate14forceInvisible')

  @checkable.GET
  def _getCheckable(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::checkable'.
    """
    #  reads the data member uint QActionPrivate::checkable
    return self.uglySide.call('ritual_get_14QActionPrivate9checkable')

  @checked.GET
  def _getChecked(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::checked'.
    """
    #  reads the data member uint QActionPrivate::checked
    return self.uglySide.call('ritual_get_14QActionPrivate7checked')

  @separator.GET
  def _getSeparator(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::separator'.
    """
    #  reads the data member uint QActionPrivate::separator
    return self.uglySide.call('ritual_get_14QActionPrivate9separator')

  @fontSet.GET
  def _getFontSet(self) -> int:
    """
    Reads Qt's data member 'uint QActionPrivate::fontSet'.
    """
    #  reads the data member uint QActionPrivate::fontSet
    return self.uglySide.call('ritual_get_14QActionPrivate7fontSet')

  @iconVisibleInMenu.GET
  def _getIconVisibleInMenu(self) -> int:
    """
    Reads Qt's data member 'int QActionPrivate::iconVisibleInMenu'.
    """
    #  reads the data member int QActionPrivate::iconVisibleInMenu
    return self.uglySide.call(
        'ritual_get_14QActionPrivate17iconVisibleInMenu',
    )

  @shortcutVisibleInContextMenu.GET
  def _getShortcutVisibleInContextMenu(self) -> int:
    """
    Reads Qt's data member 'int
    QActionPrivate::shortcutVisibleInContextMenu'.
    """
    #  reads the data member int QActionPrivate::shortcutVisibleInContextMenu
    return self.uglySide.call(
        'ritual_get_14QActionPrivate28shortcutVisibleInContextMenu',
    )

  @menuRole.GET
  def _getMenuRole(self) -> QAction.MenuRole:
    """
    Reads Qt's data member 'QAction::MenuRole QActionPrivate::menuRole'.
    """
    #  reads the data member QAction::MenuRole QActionPrivate::menuRole
    return QAction.MenuRole(self.uglySide.call(
        'ritual_get_14QActionPrivate8menuRole',
    ))

  @priority.GET
  def _getPriority(self) -> QAction.Priority:
    """
    Reads Qt's data member 'QAction::Priority QActionPrivate::priority'.
    """
    #  reads the data member QAction::Priority QActionPrivate::priority
    return QAction.Priority(self.uglySide.call(
        'ritual_get_14QActionPrivate8priority',
    ))

  def contextMatcher(self) -> Optional[int]:
    """
    Calls Qt's 'QShortcutMap::ContextMatcher QActionPrivate::contextMatcher()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#contextMatcher

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'bool (*)(QObject *, Qt::ShortcutContext)',
      as a number; None when Qt gave back no address.
    """
    #  QShortcutMap::ContextMatcher QActionPrivate::contextMatcher() const
    ritual = 'ritual_ZNK14QActionPrivate14contextMatcherEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QActionPrivate14contextMatcherEv'
    return self.uglySide.call(ritual)

  def menu(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QActionPrivate::menu() const'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#menu

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QActionPrivate::menu() const
    ritual = 'ritual_ZNK14QActionPrivate4menuEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QActionPrivate4menuEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QActionPrivate::text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QActionPrivate::text
    self.uglySide.call('ritual_set_14QActionPrivate4text', value)

  @iconText.SET
  def _setIconText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QActionPrivate::iconText'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('iconText', value, str)
    #  writes the data member QString QActionPrivate::iconText
    self.uglySide.call('ritual_set_14QActionPrivate8iconText', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QActionPrivate::icon'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QActionPrivate::icon
    self.uglySide.call(
        'ritual_set_14QActionPrivate4icon', self._valueOf(value),
    )

  @tooltip.SET
  def _setTooltip(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QActionPrivate::tooltip'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('tooltip', value, str)
    #  writes the data member QString QActionPrivate::tooltip
    self.uglySide.call('ritual_set_14QActionPrivate7tooltip', value)

  @statustip.SET
  def _setStatustip(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QActionPrivate::statustip'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('statustip', value, str)
    #  writes the data member QString QActionPrivate::statustip
    self.uglySide.call('ritual_set_14QActionPrivate9statustip', value)

  @whatsthis.SET
  def _setWhatsthis(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QActionPrivate::whatsthis'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('whatsthis', value, str)
    #  writes the data member QString QActionPrivate::whatsthis
    self.uglySide.call('ritual_set_14QActionPrivate9whatsthis', value)

  @shortcuts.SET
  def _setShortcuts(self, value: QList[QKeySequence]) -> None:
    """
    Writes Qt's data member 'QList<QKeySequence> QActionPrivate::shortcuts'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QKeySequence
    if isinstance(value, (list, tuple)):
      value = QList[QKeySequence](value)
    if not isinstance(value, QList[QKeySequence]):
      raise TypeException('shortcuts', value, QList[QKeySequence])
    #  writes the data member QList<QKeySequence> QActionPrivate::shortcuts
    self.uglySide.call(
        'ritual_set_14QActionPrivate9shortcuts', self._valueOf(value),
    )

  @userData.SET
  def _setUserData(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant QActionPrivate::userData'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('userData', value, QVariant)
    #  writes the data member QVariant QActionPrivate::userData
    self.uglySide.call(
        'ritual_set_14QActionPrivate8userData', self._valueOf(value),
    )

  @associatedObjects.SET
  def _setAssociatedObjects(self, value: QList[QObject]) -> None:
    """
    Writes Qt's data member 'QObjectList QActionPrivate::associatedObjects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if isinstance(value, (list, tuple)):
      value = QList[QObject](value)
    if not isinstance(value, QList[QObject]):
      raise TypeException('associatedObjects', value, QList[QObject])
    #  writes the data member QObjectList QActionPrivate::associatedObjects
    self.uglySide.call(
        'ritual_set_14QActionPrivate17associatedObjects',
        self._valueOf(value),
    )

  @shortcutIds.SET
  def _setShortcutIds(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QActionPrivate::shortcutIds'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('shortcutIds', value, QList[int])
    #  writes the data member QList<int> QActionPrivate::shortcutIds
    self.uglySide.call(
        'ritual_set_14QActionPrivate11shortcutIds', self._valueOf(value),
    )

  @shortcutContext.SET
  def _setShortcutContext(self, value: Qt.ShortcutContext) -> None:
    """
    Writes Qt's data member 'Qt::ShortcutContext
    QActionPrivate::shortcutContext'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ShortcutContext):
      raise TypeException('shortcutContext', value, Qt.ShortcutContext)
    #  writes the data member Qt::ShortcutContext
    #      QActionPrivate::shortcutContext
    self.uglySide.call(
        'ritual_set_14QActionPrivate15shortcutContext', value.value,
    )

  @autorepeat.SET
  def _setAutorepeat(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::autorepeat'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autorepeat', value, int)
    #  writes the data member uint QActionPrivate::autorepeat
    self.uglySide.call('ritual_set_14QActionPrivate10autorepeat', value)

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QActionPrivate::font'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QActionPrivate::font
    self.uglySide.call(
        'ritual_set_14QActionPrivate4font', self._valueOf(value),
    )

  @enabled.SET
  def _setEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::enabled'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('enabled', value, int)
    #  writes the data member uint QActionPrivate::enabled
    self.uglySide.call('ritual_set_14QActionPrivate7enabled', value)

  @explicitEnabled.SET
  def _setExplicitEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::explicitEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitEnabled', value, int)
    #  writes the data member uint QActionPrivate::explicitEnabled
    self.uglySide.call('ritual_set_14QActionPrivate15explicitEnabled', value)

  @explicitEnabledValue.SET
  def _setExplicitEnabledValue(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::explicitEnabledValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitEnabledValue', value, int)
    #  writes the data member uint QActionPrivate::explicitEnabledValue
    self.uglySide.call(
        'ritual_set_14QActionPrivate20explicitEnabledValue', value,
    )

  @visible.SET
  def _setVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::visible'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visible', value, int)
    #  writes the data member uint QActionPrivate::visible
    self.uglySide.call('ritual_set_14QActionPrivate7visible', value)

  @forceInvisible.SET
  def _setForceInvisible(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::forceInvisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('forceInvisible', value, int)
    #  writes the data member uint QActionPrivate::forceInvisible
    self.uglySide.call('ritual_set_14QActionPrivate14forceInvisible', value)

  @checkable.SET
  def _setCheckable(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::checkable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('checkable', value, int)
    #  writes the data member uint QActionPrivate::checkable
    self.uglySide.call('ritual_set_14QActionPrivate9checkable', value)

  @checked.SET
  def _setChecked(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::checked'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('checked', value, int)
    #  writes the data member uint QActionPrivate::checked
    self.uglySide.call('ritual_set_14QActionPrivate7checked', value)

  @separator.SET
  def _setSeparator(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::separator'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('separator', value, int)
    #  writes the data member uint QActionPrivate::separator
    self.uglySide.call('ritual_set_14QActionPrivate9separator', value)

  @fontSet.SET
  def _setFontSet(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QActionPrivate::fontSet'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fontSet', value, int)
    #  writes the data member uint QActionPrivate::fontSet
    self.uglySide.call('ritual_set_14QActionPrivate7fontSet', value)

  @iconVisibleInMenu.SET
  def _setIconVisibleInMenu(self, value: int) -> None:
    """
    Writes Qt's data member 'int QActionPrivate::iconVisibleInMenu'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('iconVisibleInMenu', value, int)
    #  writes the data member int QActionPrivate::iconVisibleInMenu
    self.uglySide.call(
        'ritual_set_14QActionPrivate17iconVisibleInMenu', value,
    )

  @shortcutVisibleInContextMenu.SET
  def _setShortcutVisibleInContextMenu(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QActionPrivate::shortcutVisibleInContextMenu'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shortcutVisibleInContextMenu', value, int)
    #  writes the data member int
    #      QActionPrivate::shortcutVisibleInContextMenu
    self.uglySide.call(
        'ritual_set_14QActionPrivate28shortcutVisibleInContextMenu', value,
    )

  @menuRole.SET
  def _setMenuRole(self, value: QAction.MenuRole) -> None:
    """
    Writes Qt's data member 'QAction::MenuRole QActionPrivate::menuRole'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAction.MenuRole):
      raise TypeException('menuRole', value, QAction.MenuRole)
    #  writes the data member QAction::MenuRole QActionPrivate::menuRole
    self.uglySide.call('ritual_set_14QActionPrivate8menuRole', value.value)

  @priority.SET
  def _setPriority(self, value: QAction.Priority) -> None:
    """
    Writes Qt's data member 'QAction::Priority QActionPrivate::priority'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAction.Priority):
      raise TypeException('priority', value, QAction.Priority)
    #  writes the data member QAction::Priority QActionPrivate::priority
    self.uglySide.call('ritual_set_14QActionPrivate8priority', value.value)

  @overload(bool, bool)
  def setEnabled(self, enable: bool, byGroup: bool) -> bool:
    """
    Calls Qt's 'bool QActionPrivate::setEnabled(bool enable, bool byGroup)'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#setEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.

    byGroup : bool
      Passed on as it is.
    """
    #  bool QActionPrivate::setEnabled(bool enable, bool byGroup)
    return self.uglySide.call(
        'ritual_ZN14QActionPrivate10setEnabledEbb', enable, byGroup,
    )

  @overload(bool)
  def setVisible(self, b: bool) -> None:
    """
    Calls Qt's 'void QActionPrivate::setVisible(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#setVisible

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QActionPrivate::setVisible(bool b)
    self.uglySide.call('ritual_ZN14QActionPrivate10setVisibleEb', b)

  @overload(QObject)
  @overload(NoneType)
  def setMenu(self, menu: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QActionPrivate::setMenu(QObject *menu)'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#setMenu

    Parameters
    ----------

    menu : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QActionPrivate::setMenu(QObject *menu)
    ritual = 'ritual_ZN14QActionPrivate7setMenuEP7QObject'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QActionPrivate7setMenuEP7QObject'
    self.uglySide.call(ritual, self._addressOf(menu, 'QObject'))

  @overload(bool, QShortcutMap)
  def setShortcutEnabled(self, enable: bool, map: QShortcutMap) -> None:
    """
    Calls Qt's 'void QActionPrivate::setShortcutEnabled(bool enable,
    QShortcutMap &map)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qactionprivate.html#setShortcutEnabled

    Parameters
    ----------

    enable : bool
      Passed on as it is.

    map : QShortcutMap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QActionPrivate::setShortcutEnabled(bool enable, QShortcutMap
    #      &map)
    self.uglySide.call(
        'ritual_ZN14QActionPrivate18setShortcutEnabledEbR12QShortcutMap',
        enable, self._addressOf(map),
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
    Notes what was given, for Qt's 'QActionPrivate::QActionPrivate()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#QActionPrivate
    """
    #  QActionPrivate::QActionPrivate()
    self._noteCreation(QActionPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QActionPrivateC1Ev',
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

  def q_func(self) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QActionPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#q_func

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QActionPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QActionPrivate6q_funcEv')
    return QAction._cuteAt(address)

  def destroy(self) -> None:
    """
    Calls Qt's 'void QActionPrivate::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#destroy
    """
    #  void QActionPrivate::destroy()
    ritual = 'ritual_ZN14QActionPrivate7destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QActionPrivate7destroyEv'
    self.uglySide.call(ritual)

  @overload(QShortcutMap)
  def redoGrab(self, map: QShortcutMap) -> None:
    """
    Calls Qt's 'void QActionPrivate::redoGrab(QShortcutMap &map)'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#redoGrab

    Parameters
    ----------

    map : QShortcutMap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QActionPrivate::redoGrab(QShortcutMap &map)
    self.uglySide.call(
        'ritual_ZN14QActionPrivate8redoGrabER12QShortcutMap',
        self._addressOf(map),
    )

  @overload(QObject, str)
  @overload(NoneType, str)
  def showStatusText(self, widget: Optional[QObject], str: str) -> bool:
    """
    Calls Qt's 'bool QActionPrivate::showStatusText(QObject *widget, const
    QString &str)'.

    Qt's own words: https://doc.qt.io/qt-6/qactionprivate.html#showStatusText

    Parameters
    ----------

    widget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    str : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QActionPrivate::showStatusText(QObject *widget, const QString
    #      &str)
    return self.uglySide.call(
        'ritual_ZN14QActionPrivate14showStatusTextEP7QObjectRK7QString',
        self._addressOf(widget, 'QObject'), str,
    )

  def sendDataChanged(self) -> None:
    """
    Calls Qt's 'void QActionPrivate::sendDataChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qactionprivate.html#sendDataChanged
    """
    #  void QActionPrivate::sendDataChanged()
    self.uglySide.call('ritual_ZN14QActionPrivate15sendDataChangedEv')

  @staticmethod
  def redoGrabAlternate(*__, **_) -> Never:
    """
    Qt's 'void QActionPrivate::redoGrabAlternate(QShortcutMap &map)': cannot
    be called and cannot be called through the meta-object and cannot be
    copied: no header file has its code, Qt's source does not mark it or its
    class for use from outside Qt or writes it 'inline' or nowhere, and it is
    no signal, slot or invokable function giving back nothing, of a class
    built on QObject, and Qt's source has no code for it that could be told
    from the rest.
    """
    raise NotImplementedError(
        "'QActionPrivate.redoGrabAlternate' has no cute function yet. Qt's "
        "'void QActionPrivate::redoGrabAlternate(QShortcutMap &map)': "
        "cannot be called and cannot be called through the meta-object and "
        "cannot be copied: no header file has its code, Qt's source does "
        "not mark it or its class for use from outside Qt or writes it "
        "'inline' or nowhere, and it is no signal, slot or invokable "
        "function giving back nothing, of a class built on QObject, and "
        "Qt's source has no code for it that could be told from the rest.")
