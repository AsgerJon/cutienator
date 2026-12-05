"""
QAbstractButtonPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qabstractbutton_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractButtonPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QSizePolicy, QStyle, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractButton

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractButtonPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QAbstractButtonPrivate: a plain Python object
  standing in front of one C++ QAbstractButtonPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QAbstractButtonPrivate is
  built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractButtonPrivate that has a ritual and that
  Python can call so far, 13 names in all: 'q_func', 'init', 'click',
  'refresh', 'queryButtonList', 'queryCheckedButton', 'notifyChecked',
  'fixFocusPolicy', 'emitPressed', 'emitReleased', 'emitClicked',
  'emitToggled', 'styleButtonState'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QAbstractButtonPrivate that Python
  can read are attributes, 17 in all: 'text', 'icon', 'iconSize', 'shortcut',
  'shortcutId', 'checkable', 'checked', 'autoRepeat', 'autoExclusive',
  'down', 'blockRefresh', 'pressed', 'group', 'autoRepeatDelay',
  'autoRepeatInterval', 'controlType', 'sizeHint'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractButton *QAbstractButtonPrivate::q_func() const':
    takes in Python what 'QAbstractButton *QAbstractButtonPrivate::q_func()'
    takes.

  What has no ritual
  ------------------

  1 of the 16 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QAbstractButtonPrivate is created at the first use, not by
    'QAbstractButtonPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractButtonPrivate.
  - Each name of Qt's QAbstractButtonPrivate that has no cute function yet,
    'moveFocus', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractButtonPrivate'

  #  What C++ makes a QAbstractButtonPrivate of, unasked, where a
  #  QAbstractButtonPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QAbstractButtonPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSizePolicy.ControlType',)

  #  A C++ QAbstractButtonPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractButtonPrivate'

  #  The functions Qt calls itself that QAbstractButtonPrivate is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'styleButtonState': (
          ('_ZNK22QAbstractButtonPrivate16styleButtonStateE6QFlagsIN6QStyle'
           '9StateFlagEE',
           ('int', 'flags', 'QtWidgets:QStyle.StateFlag'),
           (
               ('int', 'flags', 'QtWidgets:QStyle.StateFlag'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractButtonPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  text = Field()
  icon = Field()
  iconSize = Field()
  shortcut = Field()
  shortcutId = Field()
  checkable = Field()
  checked = Field()
  autoRepeat = Field()
  autoExclusive = Field()
  down = Field()
  blockRefresh = Field()
  pressed = Field()
  group = Field()
  autoRepeatDelay = Field()
  autoRepeatInterval = Field()
  controlType = Field()
  sizeHint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QAbstractButtonPrivate::text'.
    """
    #  reads the data member QString QAbstractButtonPrivate::text
    return self.uglySide.call('ritual_get_22QAbstractButtonPrivate4text')

  @icon.GET
  def _getIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QAbstractButtonPrivate::icon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractButtonPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QIcon QAbstractButtonPrivate::icon
    address = self.uglySide.call('ritual_get_22QAbstractButtonPrivate4icon')
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QAbstractButtonPrivate::iconSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractButtonPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QAbstractButtonPrivate::iconSize
    address = self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate8iconSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @shortcut.GET
  def _getShortcut(self) -> QKeySequence:
    """
    Reads Qt's data member 'QKeySequence QAbstractButtonPrivate::shortcut' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QAbstractButtonPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QKeySequence QAbstractButtonPrivate::shortcut
    address = self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate8shortcut',
    )
    from ..QtGui import QKeySequence
    return QKeySequence._cuteInside(address, self)

  @shortcutId.GET
  def _getShortcutId(self) -> int:
    """
    Reads Qt's data member 'int QAbstractButtonPrivate::shortcutId'.
    """
    #  reads the data member int QAbstractButtonPrivate::shortcutId
    return self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate10shortcutId',
    )

  @checkable.GET
  def _getCheckable(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractButtonPrivate::checkable'.
    """
    #  reads the data member uint QAbstractButtonPrivate::checkable
    return self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate9checkable',
    )

  @checked.GET
  def _getChecked(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractButtonPrivate::checked'.
    """
    #  reads the data member uint QAbstractButtonPrivate::checked
    return self.uglySide.call('ritual_get_22QAbstractButtonPrivate7checked')

  @autoRepeat.GET
  def _getAutoRepeat(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractButtonPrivate::autoRepeat'.
    """
    #  reads the data member uint QAbstractButtonPrivate::autoRepeat
    return self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate10autoRepeat',
    )

  @autoExclusive.GET
  def _getAutoExclusive(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractButtonPrivate::autoExclusive'.
    """
    #  reads the data member uint QAbstractButtonPrivate::autoExclusive
    return self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate13autoExclusive',
    )

  @down.GET
  def _getDown(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractButtonPrivate::down'.
    """
    #  reads the data member uint QAbstractButtonPrivate::down
    return self.uglySide.call('ritual_get_22QAbstractButtonPrivate4down')

  @blockRefresh.GET
  def _getBlockRefresh(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractButtonPrivate::blockRefresh'.
    """
    #  reads the data member uint QAbstractButtonPrivate::blockRefresh
    return self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate12blockRefresh',
    )

  @pressed.GET
  def _getPressed(self) -> int:
    """
    Reads Qt's data member 'uint QAbstractButtonPrivate::pressed'.
    """
    #  reads the data member uint QAbstractButtonPrivate::pressed
    return self.uglySide.call('ritual_get_22QAbstractButtonPrivate7pressed')

  @group.GET
  def _getGroup(self) -> Optional[QButtonGroup]:
    """
    Reads Qt's data member 'QButtonGroup * QAbstractButtonPrivate::group'.
    """
    #  reads the data member QButtonGroup * QAbstractButtonPrivate::group
    address = self.uglySide.call('ritual_get_22QAbstractButtonPrivate5group')
    from . import QButtonGroup
    return QButtonGroup._cuteAt(address)

  @autoRepeatDelay.GET
  def _getAutoRepeatDelay(self) -> int:
    """
    Reads Qt's data member 'int QAbstractButtonPrivate::autoRepeatDelay'.
    """
    #  reads the data member int QAbstractButtonPrivate::autoRepeatDelay
    return self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate15autoRepeatDelay',
    )

  @autoRepeatInterval.GET
  def _getAutoRepeatInterval(self) -> int:
    """
    Reads Qt's data member 'int QAbstractButtonPrivate::autoRepeatInterval'.
    """
    #  reads the data member int QAbstractButtonPrivate::autoRepeatInterval
    return self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate18autoRepeatInterval',
    )

  @controlType.GET
  def _getControlType(self) -> QSizePolicy.ControlType:
    """
    Reads Qt's data member 'QSizePolicy::ControlType
    QAbstractButtonPrivate::controlType'.
    """
    #  reads the data member QSizePolicy::ControlType
    #      QAbstractButtonPrivate::controlType
    return QSizePolicy.ControlType(self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate11controlType',
    ))

  @sizeHint.GET
  def _getSizeHint(self) -> QSize:
    """
    Reads Qt's data member 'QSize QAbstractButtonPrivate::sizeHint' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QAbstractButtonPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSize QAbstractButtonPrivate::sizeHint
    address = self.uglySide.call(
        'ritual_get_22QAbstractButtonPrivate8sizeHint',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  def queryButtonList(self) -> QList[QAbstractButton]:
    """
    Calls Qt's 'QList<QAbstractButton *>
    QAbstractButtonPrivate::queryButtonList() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#queryButtonList

    Returns
    -------

    QList[QAbstractButton]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QAbstractButton *> QAbstractButtonPrivate::queryButtonList()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK22QAbstractButtonPrivate15queryButtonListEv',
    )
    from . import QAbstractButton
    return QList[QAbstractButton]._cuteOwning(address)

  def queryCheckedButton(self) -> Optional[QAbstractButton]:
    """
    Calls Qt's 'QAbstractButton *QAbstractButtonPrivate::queryCheckedButton()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#queryCheckedButton

    Returns
    -------

    Optional[QAbstractButton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractButton *QAbstractButtonPrivate::queryCheckedButton() const
    address = self.uglySide.call(
        'ritual_ZNK22QAbstractButtonPrivate18queryCheckedButtonEv',
    )
    from . import QAbstractButton
    return QAbstractButton._cuteAt(address)

  @overload(QStyle.State)
  def styleButtonState(self, state: QStyle.State) -> QStyle.State:
    """
    Calls Qt's 'QStyle::State
    QAbstractButtonPrivate::styleButtonState(QStyle::State state) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#styleButtonState

    Parameters
    ----------

    state : QStyle.State
      Passed on as its number.

    Returns
    -------

    QStyle.State
      The value standing for the combination Qt gave back.
    """
    #  QStyle::State QAbstractButtonPrivate::styleButtonState(QStyle::State
    #      state) const
    ritual = (
        'ritual_ZNK22QAbstractButtonPrivate16styleButtonStateE6QFlagsIN6QSt'
        'yle9StateFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK22QAbstractButtonPrivate16styleButtonStateE6QFlags'
          'IN6QStyle9StateFlagEE')
    return QStyle.State(self.uglySide.call(ritual, state.value))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QAbstractButtonPrivate::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QAbstractButtonPrivate::text
    self.uglySide.call('ritual_set_22QAbstractButtonPrivate4text', value)

  @icon.SET
  def _setIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QAbstractButtonPrivate::icon'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('icon', value, QIcon)
    #  writes the data member QIcon QAbstractButtonPrivate::icon
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate4icon', self._valueOf(value),
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QAbstractButtonPrivate::iconSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QAbstractButtonPrivate::iconSize
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate8iconSize', self._valueOf(value),
    )

  @shortcut.SET
  def _setShortcut(self, value: QKeySequence) -> None:
    """
    Writes Qt's data member 'QKeySequence QAbstractButtonPrivate::shortcut'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QKeySequence
    if not isinstance(value, QKeySequence):
      raise TypeException('shortcut', value, QKeySequence)
    #  writes the data member QKeySequence QAbstractButtonPrivate::shortcut
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate8shortcut', self._valueOf(value),
    )

  @shortcutId.SET
  def _setShortcutId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractButtonPrivate::shortcutId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shortcutId', value, int)
    #  writes the data member int QAbstractButtonPrivate::shortcutId
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate10shortcutId', value,
    )

  @checkable.SET
  def _setCheckable(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractButtonPrivate::checkable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('checkable', value, int)
    #  writes the data member uint QAbstractButtonPrivate::checkable
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate9checkable', value,
    )

  @checked.SET
  def _setChecked(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractButtonPrivate::checked'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('checked', value, int)
    #  writes the data member uint QAbstractButtonPrivate::checked
    self.uglySide.call('ritual_set_22QAbstractButtonPrivate7checked', value)

  @autoRepeat.SET
  def _setAutoRepeat(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractButtonPrivate::autoRepeat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoRepeat', value, int)
    #  writes the data member uint QAbstractButtonPrivate::autoRepeat
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate10autoRepeat', value,
    )

  @autoExclusive.SET
  def _setAutoExclusive(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractButtonPrivate::autoExclusive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoExclusive', value, int)
    #  writes the data member uint QAbstractButtonPrivate::autoExclusive
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate13autoExclusive', value,
    )

  @down.SET
  def _setDown(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractButtonPrivate::down'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('down', value, int)
    #  writes the data member uint QAbstractButtonPrivate::down
    self.uglySide.call('ritual_set_22QAbstractButtonPrivate4down', value)

  @blockRefresh.SET
  def _setBlockRefresh(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractButtonPrivate::blockRefresh'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('blockRefresh', value, int)
    #  writes the data member uint QAbstractButtonPrivate::blockRefresh
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate12blockRefresh', value,
    )

  @pressed.SET
  def _setPressed(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QAbstractButtonPrivate::pressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pressed', value, int)
    #  writes the data member uint QAbstractButtonPrivate::pressed
    self.uglySide.call('ritual_set_22QAbstractButtonPrivate7pressed', value)

  @group.SET
  def _setGroup(self, value: QButtonGroup) -> None:
    """
    Writes Qt's data member 'QButtonGroup * QAbstractButtonPrivate::group'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QButtonGroup
    if not isinstance(value, (QButtonGroup, NoneType)):
      raise TypeException('group', value, QButtonGroup, NoneType)
    #  writes the data member QButtonGroup * QAbstractButtonPrivate::group
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate5group', self._addressOf(value),
    )

  @autoRepeatDelay.SET
  def _setAutoRepeatDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractButtonPrivate::autoRepeatDelay'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoRepeatDelay', value, int)
    #  writes the data member int QAbstractButtonPrivate::autoRepeatDelay
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate15autoRepeatDelay', value,
    )

  @autoRepeatInterval.SET
  def _setAutoRepeatInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractButtonPrivate::autoRepeatInterval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('autoRepeatInterval', value, int)
    #  writes the data member int QAbstractButtonPrivate::autoRepeatInterval
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate18autoRepeatInterval', value,
    )

  @controlType.SET
  def _setControlType(self, value: QSizePolicy.ControlType) -> None:
    """
    Writes Qt's data member 'QSizePolicy::ControlType
    QAbstractButtonPrivate::controlType'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QSizePolicy.ControlType):
      raise TypeException('controlType', value, QSizePolicy.ControlType)
    #  writes the data member QSizePolicy::ControlType
    #      QAbstractButtonPrivate::controlType
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate11controlType', value.value,
    )

  @sizeHint.SET
  def _setSizeHint(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QAbstractButtonPrivate::sizeHint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('sizeHint', value, QSize)
    #  writes the data member QSize QAbstractButtonPrivate::sizeHint
    self.uglySide.call(
        'ritual_set_22QAbstractButtonPrivate8sizeHint', self._valueOf(value),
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
  @overload(QSizePolicy.ControlType)
  def __init__(
      self,
      type: QSizePolicy.ControlType = QSizePolicy.ControlType.DefaultType,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractButtonPrivate::QAbstractButtonPrivate(QSizePolicy::ControlType
    type)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#QAbstractButtonPrivate

    Parameters
    ----------

    type : QSizePolicy.ControlType
      Passed on as its number. May be left out, as in Qt: it is then
      QSizePolicy.ControlType.DefaultType.
    """
    #  QAbstractButtonPrivate::QAbstractButtonPrivate(QSizePolicy::
    #      ControlType type)
    self._noteCreation(QAbstractButtonPrivate, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QAbstractButtonPrivateC1EN11QSizePolicy11ControlTypeE',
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

  def q_func(self) -> Optional[QAbstractButton]:
    """
    Calls Qt's 'QAbstractButton *QAbstractButtonPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractbuttonprivate.html#q_func

    Returns
    -------

    Optional[QAbstractButton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractButton *QAbstractButtonPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QAbstractButtonPrivate6q_funcEv',
    )
    from . import QAbstractButton
    return QAbstractButton._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractbuttonprivate.html#init
    """
    #  void QAbstractButtonPrivate::init()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate4initEv')

  def click(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::click()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractbuttonprivate.html#click
    """
    #  void QAbstractButtonPrivate::click()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate5clickEv')

  def refresh(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::refresh()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#refresh
    """
    #  void QAbstractButtonPrivate::refresh()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate7refreshEv')

  def notifyChecked(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::notifyChecked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#notifyChecked
    """
    #  void QAbstractButtonPrivate::notifyChecked()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate13notifyCheckedEv')

  def fixFocusPolicy(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::fixFocusPolicy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#fixFocusPolicy
    """
    #  void QAbstractButtonPrivate::fixFocusPolicy()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate14fixFocusPolicyEv')

  def emitPressed(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::emitPressed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#emitPressed
    """
    #  void QAbstractButtonPrivate::emitPressed()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate11emitPressedEv')

  def emitReleased(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::emitReleased()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#emitReleased
    """
    #  void QAbstractButtonPrivate::emitReleased()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate12emitReleasedEv')

  def emitClicked(self) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::emitClicked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#emitClicked
    """
    #  void QAbstractButtonPrivate::emitClicked()
    self.uglySide.call('ritual_ZN22QAbstractButtonPrivate11emitClickedEv')

  @overload(bool)
  def emitToggled(self, checked: bool) -> None:
    """
    Calls Qt's 'void QAbstractButtonPrivate::emitToggled(bool checked)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractbuttonprivate.html#emitToggled

    Parameters
    ----------

    checked : bool
      Passed on as it is.
    """
    #  void QAbstractButtonPrivate::emitToggled(bool checked)
    self.uglySide.call(
        'ritual_ZN22QAbstractButtonPrivate11emitToggledEb', checked,
    )

  @staticmethod
  def moveFocus(*__, **_) -> Never:
    """
    Qt's 'void QAbstractButtonPrivate::moveFocus(int key)': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: use of undeclared identifier 'qt_tab_all_widgets'.
    """
    raise NotImplementedError(
        "'QAbstractButtonPrivate.moveFocus' has no cute function yet. Qt's "
        "'void QAbstractButtonPrivate::moveFocus(int key)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'qt_tab_all_widgets'.")
