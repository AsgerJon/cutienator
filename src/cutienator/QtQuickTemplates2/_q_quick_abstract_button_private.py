"""
QQuickAbstractButtonPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickabstractbutton_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickAbstractButtonPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList
from ..QtQml import QQml
from . import QQuickAbstractButton, QQuickControlPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAbstractButtonPrivate(QQuickControlPrivate):
  """
  The cute side of Qt's QQuickAbstractButtonPrivate: a plain Python object
  standing in front of one C++ QQuickAbstractButtonPrivate.

  It is built on the cute 'QQuickControlPrivate', as Qt's
  QQuickAbstractButtonPrivate is built on Qt's QQuickControlPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAbstractButtonPrivate that has a ritual and
  that Python can call so far, 35 names in all: 'q_func', 'get',
  'centerPressPoint', 'setPressPoint', 'setMovePoint', 'handlePress',
  'handleMove', 'handleRelease', 'handleUngrab', 'acceptKeyClick',
  'accessiblePressAction', 'accessibleToggleAction',
  'isPressAndHoldConnected', 'isDoubleClickConnected', 'startPressAndHold',
  'stopPressAndHold', 'startRepeatDelay', 'startPressRepeat',
  'stopPressRepeat', 'grabShortcut', 'ungrabShortcut', 'findCheckedButton',
  'findExclusiveButtons', 'actionTextChange', 'setText', 'init',
  'updateEffectiveIcon', 'click', 'trigger', 'toggle', 'cancelIndicator',
  'executeIndicator', 'itemImplicitWidthChanged',
  'itemImplicitHeightChanged', 'itemDestroyed'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  QQuickAbstractButtonPrivate that Python can read are attributes, 30 in all:
  'explicitText', 'down', 'explicitDown', 'pressed', 'keepPressed',
  'checked', 'checkable', 'autoExclusive', 'autoRepeat', 'wasHeld',
  'wasDoubleClick', 'wasEnabledBeforeTrigger', 'holdTimer', 'delayTimer',
  'repeatTimer', 'repeatDelay', 'repeatInterval', 'animateTimer',
  'shortcutId', 'shortcut', 'lastTouchReleaseTimestamp', 'text', 'icon',
  'effectiveIcon', 'pressPoint', 'movePoint', 'pressButtons', 'display',
  'group', 'action'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickAbstractButton *QQuickAbstractButtonPrivate::q_func()
    const': takes in Python what 'QQuickAbstractButton
    *QQuickAbstractButtonPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickAction>
    QQuickAbstractButtonPrivate::action': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickAbstractButtonPrivate is created at the first use, not by
    'QQuickAbstractButtonPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAbstractButtonPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickAbstractButton)
  @overload(NoneType)
  def get(
      button: Optional[QQuickAbstractButton],
  ) -> Optional[QQuickAbstractButtonPrivate]:
    """
    Calls Qt's 'QQuickAbstractButtonPrivate
    *QQuickAbstractButtonPrivate::get(QQuickAbstractButton *button)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#get

    Parameters
    ----------

    button : Optional[QQuickAbstractButton]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickAbstractButtonPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAbstractButtonPrivate
    #      *QQuickAbstractButtonPrivate::get(QQuickAbstractButton *button)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN27QQuickAbstractButtonPrivate3getEP20QQuickAbstractButton',
        CuteMixin._addressOf(button),
    )
    return QQuickAbstractButtonPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAbstractButtonPrivate'

  #  A C++ QQuickAbstractButtonPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAbstractButtonPrivate'

  #  The functions Qt calls itself that QQuickAbstractButtonPrivate is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'acceptKeyClick': (
          ('_ZNK27QQuickAbstractButtonPrivate14acceptKeyClickEN2Qt3KeyE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtCore:Qt.Key'),
           )),
      ),
      'accessiblePressAction': (
          ('_ZN27QQuickAbstractButtonPrivate21accessiblePressActionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'accessibleToggleAction': (
          ('_ZN27QQuickAbstractButtonPrivate22accessibleToggleActionEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAbstractButtonPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  explicitText = Field()
  down = Field()
  explicitDown = Field()
  pressed = Field()
  keepPressed = Field()
  checked = Field()
  checkable = Field()
  autoExclusive = Field()
  autoRepeat = Field()
  wasHeld = Field()
  wasDoubleClick = Field()
  wasEnabledBeforeTrigger = Field()
  holdTimer = Field()
  delayTimer = Field()
  repeatTimer = Field()
  repeatDelay = Field()
  repeatInterval = Field()
  animateTimer = Field()
  shortcutId = Field()
  shortcut = Field()
  lastTouchReleaseTimestamp = Field()
  text = Field()
  icon = Field()
  effectiveIcon = Field()
  pressPoint = Field()
  movePoint = Field()
  pressButtons = Field()
  display = Field()
  group = Field()
  action = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @explicitText.GET
  def _getExplicitText(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::explicitText'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::explicitText
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate12explicitText',
    )

  @down.GET
  def _getDown(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::down'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::down
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate4down',
    )

  @explicitDown.GET
  def _getExplicitDown(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::explicitDown'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::explicitDown
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate12explicitDown',
    )

  @pressed.GET
  def _getPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::pressed'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::pressed
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate7pressed',
    )

  @keepPressed.GET
  def _getKeepPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::keepPressed'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::keepPressed
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate11keepPressed',
    )

  @checked.GET
  def _getChecked(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::checked'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::checked
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate7checked',
    )

  @checkable.GET
  def _getCheckable(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::checkable'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::checkable
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate9checkable',
    )

  @autoExclusive.GET
  def _getAutoExclusive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::autoExclusive'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::autoExclusive
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate13autoExclusive',
    )

  @autoRepeat.GET
  def _getAutoRepeat(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::autoRepeat'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::autoRepeat
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate10autoRepeat',
    )

  @wasHeld.GET
  def _getWasHeld(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickAbstractButtonPrivate::wasHeld'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::wasHeld
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate7wasHeld',
    )

  @wasDoubleClick.GET
  def _getWasDoubleClick(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickAbstractButtonPrivate::wasDoubleClick'.
    """
    #  reads the data member bool QQuickAbstractButtonPrivate::wasDoubleClick
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate14wasDoubleClick',
    )

  @wasEnabledBeforeTrigger.GET
  def _getWasEnabledBeforeTrigger(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickAbstractButtonPrivate::wasEnabledBeforeTrigger'.
    """
    #  reads the data member bool
    #      QQuickAbstractButtonPrivate::wasEnabledBeforeTrigger
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate23wasEnabledBeforeTrigger',
    )

  @holdTimer.GET
  def _getHoldTimer(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractButtonPrivate::holdTimer'.
    """
    #  reads the data member int QQuickAbstractButtonPrivate::holdTimer
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate9holdTimer',
    )

  @delayTimer.GET
  def _getDelayTimer(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractButtonPrivate::delayTimer'.
    """
    #  reads the data member int QQuickAbstractButtonPrivate::delayTimer
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate10delayTimer',
    )

  @repeatTimer.GET
  def _getRepeatTimer(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractButtonPrivate::repeatTimer'.
    """
    #  reads the data member int QQuickAbstractButtonPrivate::repeatTimer
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate11repeatTimer',
    )

  @repeatDelay.GET
  def _getRepeatDelay(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractButtonPrivate::repeatDelay'.
    """
    #  reads the data member int QQuickAbstractButtonPrivate::repeatDelay
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate11repeatDelay',
    )

  @repeatInterval.GET
  def _getRepeatInterval(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractButtonPrivate::repeatInterval'.
    """
    #  reads the data member int QQuickAbstractButtonPrivate::repeatInterval
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate14repeatInterval',
    )

  @animateTimer.GET
  def _getAnimateTimer(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractButtonPrivate::animateTimer'.
    """
    #  reads the data member int QQuickAbstractButtonPrivate::animateTimer
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate12animateTimer',
    )

  @shortcutId.GET
  def _getShortcutId(self) -> int:
    """
    Reads Qt's data member 'int QQuickAbstractButtonPrivate::shortcutId'.
    """
    #  reads the data member int QQuickAbstractButtonPrivate::shortcutId
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate10shortcutId',
    )

  @shortcut.GET
  def _getShortcut(self) -> QKeySequence:
    """
    Reads Qt's data member 'QKeySequence
    QQuickAbstractButtonPrivate::shortcut' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickAbstractButtonPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QKeySequence
    #      QQuickAbstractButtonPrivate::shortcut
    address = self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate8shortcut',
    )
    from ..QtGui import QKeySequence
    return QKeySequence._cuteInside(address, self)

  @lastTouchReleaseTimestamp.GET
  def _getLastTouchReleaseTimestamp(self) -> float:
    """
    Reads Qt's data member 'qreal
    QQuickAbstractButtonPrivate::lastTouchReleaseTimestamp'.
    """
    #  reads the data member qreal
    #      QQuickAbstractButtonPrivate::lastTouchReleaseTimestamp
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate25lastTouchReleaseTimestam'
        'p',
    )

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QQuickAbstractButtonPrivate::text'.
    """
    #  reads the data member QString QQuickAbstractButtonPrivate::text
    return self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate4text',
    )

  @icon.GET
  def _getIcon(self) -> QQuickIcon:
    """
    Reads Qt's data member 'QQuickIcon QQuickAbstractButtonPrivate::icon' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickAbstractButtonPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QQuickIcon QQuickAbstractButtonPrivate::icon
    address = self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate4icon',
    )
    from . import QQuickIcon
    return QQuickIcon._cuteInside(address, self)

  @effectiveIcon.GET
  def _getEffectiveIcon(self) -> QQuickIcon:
    """
    Reads Qt's data member 'QQuickIcon
    QQuickAbstractButtonPrivate::effectiveIcon' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickAbstractButtonPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuickIcon
    #      QQuickAbstractButtonPrivate::effectiveIcon
    address = self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate13effectiveIcon',
    )
    from . import QQuickIcon
    return QQuickIcon._cuteInside(address, self)

  @pressPoint.GET
  def _getPressPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickAbstractButtonPrivate::pressPoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickAbstractButtonPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickAbstractButtonPrivate::pressPoint
    address = self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate10pressPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @movePoint.GET
  def _getMovePoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickAbstractButtonPrivate::movePoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickAbstractButtonPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickAbstractButtonPrivate::movePoint
    address = self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate9movePoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @pressButtons.GET
  def _getPressButtons(self) -> Qt.MouseButtons:
    """
    Reads Qt's data member 'Qt::MouseButtons
    QQuickAbstractButtonPrivate::pressButtons'.
    """
    #  reads the data member Qt::MouseButtons
    #      QQuickAbstractButtonPrivate::pressButtons
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate12pressButtons',
    ))

  @display.GET
  def _getDisplay(self) -> QQuickAbstractButton.Display:
    """
    Reads Qt's data member 'QQuickAbstractButton::Display
    QQuickAbstractButtonPrivate::display'.
    """
    #  reads the data member QQuickAbstractButton::Display
    #      QQuickAbstractButtonPrivate::display
    return QQuickAbstractButton.Display(self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate7display',
    ))

  @group.GET
  def _getGroup(self) -> Optional[QQuickButtonGroup]:
    """
    Reads Qt's data member 'QQuickButtonGroup *
    QQuickAbstractButtonPrivate::group'.
    """
    #  reads the data member QQuickButtonGroup *
    #      QQuickAbstractButtonPrivate::group
    address = self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate5group',
    )
    from . import QQuickButtonGroup
    return QQuickButtonGroup._cuteAt(address)

  @action.GET
  def _getAction(self) -> Optional[QQuickAction]:
    """
    Reads Qt's data member 'QPointer<QQuickAction>
    QQuickAbstractButtonPrivate::action'.
    """
    #  reads the data member QPointer<QQuickAction>
    #      QQuickAbstractButtonPrivate::action
    address = self.uglySide.call(
        'ritual_get_27QQuickAbstractButtonPrivate6action',
    )
    from . import QQuickAction
    return QQuickAction._cuteAt(address)

  def centerPressPoint(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickAbstractButtonPrivate::centerPressPoint()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#centerPressPoint

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickAbstractButtonPrivate::centerPressPoint() const
    address = self.uglySide.call(
        'ritual_ZNK27QQuickAbstractButtonPrivate16centerPressPointEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(Qt.Key)
  def acceptKeyClick(self, key: Qt.Key) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractButtonPrivate::acceptKeyClick(Qt::Key key)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#acceptKeyClick

    Parameters
    ----------

    key : Qt.Key
      Passed on as its number.
    """
    #  bool QQuickAbstractButtonPrivate::acceptKeyClick(Qt::Key key) const
    ritual = (
        'ritual_ZNK27QQuickAbstractButtonPrivate14acceptKeyClickEN2Qt3KeyE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK27QQuickAbstractButtonPrivate14acceptKeyClickEN2Qt'
          '3KeyE')
    return self.uglySide.call(ritual, key.value)

  def findCheckedButton(self) -> Optional[QQuickAbstractButton]:
    """
    Calls Qt's 'QQuickAbstractButton
    *QQuickAbstractButtonPrivate::findCheckedButton() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#findCheckedButton

    Returns
    -------

    Optional[QQuickAbstractButton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAbstractButton *QQuickAbstractButtonPrivate::findCheckedButton()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK27QQuickAbstractButtonPrivate17findCheckedButtonEv',
    )
    return QQuickAbstractButton._cuteAt(address)

  def findExclusiveButtons(self) -> QList[QQuickAbstractButton]:
    """
    Calls Qt's 'QList<QQuickAbstractButton *>
    QQuickAbstractButtonPrivate::findExclusiveButtons() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html

    Returns
    -------

    QList[QQuickAbstractButton]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickAbstractButton *>
    #      QQuickAbstractButtonPrivate::findExclusiveButtons() const
    address = self.uglySide.call(
        'ritual_ZNK27QQuickAbstractButtonPrivate20findExclusiveButtonsEv',
    )
    return QList[QQuickAbstractButton]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @explicitText.SET
  def _setExplicitText(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::explicitText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitText', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::explicitText
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate12explicitText', value,
    )

  @down.SET
  def _setDown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::down'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('down', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::down
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate4down', value,
    )

  @explicitDown.SET
  def _setExplicitDown(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::explicitDown'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitDown', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::explicitDown
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate12explicitDown', value,
    )

  @pressed.SET
  def _setPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::pressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pressed', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::pressed
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate7pressed', value,
    )

  @keepPressed.SET
  def _setKeepPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::keepPressed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('keepPressed', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::keepPressed
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate11keepPressed', value,
    )

  @checked.SET
  def _setChecked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::checked'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('checked', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::checked
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate7checked', value,
    )

  @checkable.SET
  def _setCheckable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::checkable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('checkable', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::checkable
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate9checkable', value,
    )

  @autoExclusive.SET
  def _setAutoExclusive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAbstractButtonPrivate::autoExclusive'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoExclusive', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::autoExclusive
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate13autoExclusive', value,
    )

  @autoRepeat.SET
  def _setAutoRepeat(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::autoRepeat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoRepeat', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::autoRepeat
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate10autoRepeat', value,
    )

  @wasHeld.SET
  def _setWasHeld(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickAbstractButtonPrivate::wasHeld'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wasHeld', value, bool)
    #  writes the data member bool QQuickAbstractButtonPrivate::wasHeld
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate7wasHeld', value,
    )

  @wasDoubleClick.SET
  def _setWasDoubleClick(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAbstractButtonPrivate::wasDoubleClick'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wasDoubleClick', value, bool)
    #  writes the data member bool
    #      QQuickAbstractButtonPrivate::wasDoubleClick
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate14wasDoubleClick', value,
    )

  @wasEnabledBeforeTrigger.SET
  def _setWasEnabledBeforeTrigger(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAbstractButtonPrivate::wasEnabledBeforeTrigger'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('wasEnabledBeforeTrigger', value, bool)
    #  writes the data member bool
    #      QQuickAbstractButtonPrivate::wasEnabledBeforeTrigger
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate23wasEnabledBeforeTrigger',
        value,
    )

  @holdTimer.SET
  def _setHoldTimer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAbstractButtonPrivate::holdTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('holdTimer', value, int)
    #  writes the data member int QQuickAbstractButtonPrivate::holdTimer
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate9holdTimer', value,
    )

  @delayTimer.SET
  def _setDelayTimer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAbstractButtonPrivate::delayTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('delayTimer', value, int)
    #  writes the data member int QQuickAbstractButtonPrivate::delayTimer
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate10delayTimer', value,
    )

  @repeatTimer.SET
  def _setRepeatTimer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAbstractButtonPrivate::repeatTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('repeatTimer', value, int)
    #  writes the data member int QQuickAbstractButtonPrivate::repeatTimer
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate11repeatTimer', value,
    )

  @repeatDelay.SET
  def _setRepeatDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAbstractButtonPrivate::repeatDelay'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('repeatDelay', value, int)
    #  writes the data member int QQuickAbstractButtonPrivate::repeatDelay
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate11repeatDelay', value,
    )

  @repeatInterval.SET
  def _setRepeatInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickAbstractButtonPrivate::repeatInterval'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('repeatInterval', value, int)
    #  writes the data member int QQuickAbstractButtonPrivate::repeatInterval
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate14repeatInterval', value,
    )

  @animateTimer.SET
  def _setAnimateTimer(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAbstractButtonPrivate::animateTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('animateTimer', value, int)
    #  writes the data member int QQuickAbstractButtonPrivate::animateTimer
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate12animateTimer', value,
    )

  @shortcutId.SET
  def _setShortcutId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAbstractButtonPrivate::shortcutId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('shortcutId', value, int)
    #  writes the data member int QQuickAbstractButtonPrivate::shortcutId
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate10shortcutId', value,
    )

  @shortcut.SET
  def _setShortcut(self, value: QKeySequence) -> None:
    """
    Writes Qt's data member 'QKeySequence
    QQuickAbstractButtonPrivate::shortcut'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QKeySequence
    if not isinstance(value, QKeySequence):
      raise TypeException('shortcut', value, QKeySequence)
    #  writes the data member QKeySequence
    #      QQuickAbstractButtonPrivate::shortcut
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate8shortcut',
        self._valueOf(value),
    )

  @lastTouchReleaseTimestamp.SET
  def _setLastTouchReleaseTimestamp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickAbstractButtonPrivate::lastTouchReleaseTimestamp'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lastTouchReleaseTimestamp', value, int, float)
    #  writes the data member qreal
    #      QQuickAbstractButtonPrivate::lastTouchReleaseTimestamp
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate25lastTouchReleaseTimestam'
        'p',
        value,
    )

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQuickAbstractButtonPrivate::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QQuickAbstractButtonPrivate::text
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate4text', value,
    )

  @icon.SET
  def _setIcon(self, value: QQuickIcon) -> None:
    """
    Writes Qt's data member 'QQuickIcon QQuickAbstractButtonPrivate::icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickIcon
    if not isinstance(value, QQuickIcon):
      raise TypeException('icon', value, QQuickIcon)
    #  writes the data member QQuickIcon QQuickAbstractButtonPrivate::icon
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate4icon',
        self._valueOf(value),
    )

  @effectiveIcon.SET
  def _setEffectiveIcon(self, value: QQuickIcon) -> None:
    """
    Writes Qt's data member 'QQuickIcon
    QQuickAbstractButtonPrivate::effectiveIcon'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickIcon
    if not isinstance(value, QQuickIcon):
      raise TypeException('effectiveIcon', value, QQuickIcon)
    #  writes the data member QQuickIcon
    #      QQuickAbstractButtonPrivate::effectiveIcon
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate13effectiveIcon',
        self._valueOf(value),
    )

  @pressPoint.SET
  def _setPressPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickAbstractButtonPrivate::pressPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pressPoint', value, QPointF)
    #  writes the data member QPointF QQuickAbstractButtonPrivate::pressPoint
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate10pressPoint',
        self._valueOf(value, 'QPointF'),
    )

  @movePoint.SET
  def _setMovePoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QQuickAbstractButtonPrivate::movePoint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('movePoint', value, QPointF)
    #  writes the data member QPointF QQuickAbstractButtonPrivate::movePoint
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate9movePoint',
        self._valueOf(value, 'QPointF'),
    )

  @pressButtons.SET
  def _setPressButtons(self, value: Qt.MouseButtons) -> None:
    """
    Writes Qt's data member 'Qt::MouseButtons
    QQuickAbstractButtonPrivate::pressButtons'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.MouseButtons):
      raise TypeException('pressButtons', value, Qt.MouseButtons)
    #  writes the data member Qt::MouseButtons
    #      QQuickAbstractButtonPrivate::pressButtons
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate12pressButtons',
        value.value,
    )

  @display.SET
  def _setDisplay(self, value: QQuickAbstractButton.Display) -> None:
    """
    Writes Qt's data member 'QQuickAbstractButton::Display
    QQuickAbstractButtonPrivate::display'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAbstractButton.Display):
      raise TypeException('display', value, QQuickAbstractButton.Display)
    #  writes the data member QQuickAbstractButton::Display
    #      QQuickAbstractButtonPrivate::display
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate7display', value.value,
    )

  @group.SET
  def _setGroup(self, value: QQuickButtonGroup) -> None:
    """
    Writes Qt's data member 'QQuickButtonGroup *
    QQuickAbstractButtonPrivate::group'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickButtonGroup
    if not isinstance(value, (QQuickButtonGroup, NoneType)):
      raise TypeException('group', value, QQuickButtonGroup, NoneType)
    #  writes the data member QQuickButtonGroup *
    #      QQuickAbstractButtonPrivate::group
    self.uglySide.call(
        'ritual_set_27QQuickAbstractButtonPrivate5group',
        self._addressOf(value),
    )

  @overload(QPointF)
  def setPressPoint(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::setPressPoint(const QPointF
    &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#setPressPoint

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickAbstractButtonPrivate::setPressPoint(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate13setPressPointERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  @overload(QPointF)
  def setMovePoint(self, point: QPointF) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::setMovePoint(const QPointF
    &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#setMovePoint

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QQuickAbstractButtonPrivate::setMovePoint(const QPointF &point)
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate12setMovePointERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  @overload(str, QQml.PropertyUtils.State)
  def setText(
      self,
      text: str,
      propertyState: QQml.PropertyUtils.State,
  ) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::setText(const QString
    &text, QQml::PropertyUtils::State propertyState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    propertyState : QQml.PropertyUtils.State
      Passed on as its number.
    """
    #  void QQuickAbstractButtonPrivate::setText(const QString &text,
    #      QQml::PropertyUtils::State propertyState)
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate7setTextERK7QStringN4QQml13P'
        'ropertyUtils5StateE',
        text, propertyState.value,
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
    'QQuickAbstractButtonPrivate::QQuickAbstractButtonPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html
    """
    #  QQuickAbstractButtonPrivate::QQuickAbstractButtonPrivate()
    self._noteCreation(QQuickAbstractButtonPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN27QQuickAbstractButtonPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickAbstractButton]:
    """
    Calls Qt's 'QQuickAbstractButton *QQuickAbstractButtonPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#q_func

    Returns
    -------

    Optional[QQuickAbstractButton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAbstractButton *QQuickAbstractButtonPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate6q_funcEv',
    )
    return QQuickAbstractButton._cuteAt(address)

  @overload(QPointF, int)
  def handlePress(self, point: QPointF, timestamp: int) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractButtonPrivate::handlePress(const QPointF
    &point, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#handlePress

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickAbstractButtonPrivate::handlePress(const QPointF &point,
    #      ulong timestamp)
    ritual = (
        'ritual_ZN27QQuickAbstractButtonPrivate11handlePressERK7QPointFm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate11handlePressERK7QPoin'
          'tFm')
    return self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), timestamp,
    )

  @overload(QPointF, int)
  def handleMove(self, point: QPointF, timestamp: int) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractButtonPrivate::handleMove(const QPointF
    &point, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#handleMove

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickAbstractButtonPrivate::handleMove(const QPointF &point,
    #      ulong timestamp)
    ritual = 'ritual_ZN27QQuickAbstractButtonPrivate10handleMoveERK7QPointFm'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate10handleMoveERK7QPoint'
          'Fm')
    return self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), timestamp,
    )

  @overload(QPointF, int)
  def handleRelease(self, point: QPointF, timestamp: int) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractButtonPrivate::handleRelease(const QPointF
    &point, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#handleRelease

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickAbstractButtonPrivate::handleRelease(const QPointF &point,
    #      ulong timestamp)
    ritual = (
        'ritual_ZN27QQuickAbstractButtonPrivate13handleReleaseERK7QPointFm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate13handleReleaseERK7QPo'
          'intFm')
    return self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), timestamp,
    )

  def handleUngrab(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::handleUngrab()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#handleUngrab
    """
    #  void QQuickAbstractButtonPrivate::handleUngrab()
    ritual = 'ritual_ZN27QQuickAbstractButtonPrivate12handleUngrabEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN27QQuickAbstractButtonPrivate12handleUngrabEv'
    self.uglySide.call(ritual)

  def accessiblePressAction(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::accessiblePressAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html
    """
    #  void QQuickAbstractButtonPrivate::accessiblePressAction()
    ritual = (
        'ritual_ZN27QQuickAbstractButtonPrivate21accessiblePressActionEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate21accessiblePressActio'
          'nEv')
    self.uglySide.call(ritual)

  def accessibleToggleAction(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::accessibleToggleAction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html
    """
    #  void QQuickAbstractButtonPrivate::accessibleToggleAction()
    ritual = (
        'ritual_ZN27QQuickAbstractButtonPrivate22accessibleToggleActionEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate22accessibleToggleActi'
          'onEv')
    self.uglySide.call(ritual)

  def isPressAndHoldConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractButtonPrivate::isPressAndHoldConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html
    """
    #  bool QQuickAbstractButtonPrivate::isPressAndHoldConnected()
    return self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate23isPressAndHoldConnectedEv',
    )

  def isDoubleClickConnected(self) -> bool:
    """
    Calls Qt's 'bool QQuickAbstractButtonPrivate::isDoubleClickConnected()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html
    """
    #  bool QQuickAbstractButtonPrivate::isDoubleClickConnected()
    return self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate22isDoubleClickConnectedEv',
    )

  def startPressAndHold(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::startPressAndHold()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#startPressAndHold
    """
    #  void QQuickAbstractButtonPrivate::startPressAndHold()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate17startPressAndHoldEv',
    )

  def stopPressAndHold(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::stopPressAndHold()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#stopPressAndHold
    """
    #  void QQuickAbstractButtonPrivate::stopPressAndHold()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate16stopPressAndHoldEv',
    )

  def startRepeatDelay(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::startRepeatDelay()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#startRepeatDelay
    """
    #  void QQuickAbstractButtonPrivate::startRepeatDelay()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate16startRepeatDelayEv',
    )

  def startPressRepeat(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::startPressRepeat()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#startPressRepeat
    """
    #  void QQuickAbstractButtonPrivate::startPressRepeat()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate16startPressRepeatEv',
    )

  def stopPressRepeat(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::stopPressRepeat()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#stopPressRepeat
    """
    #  void QQuickAbstractButtonPrivate::stopPressRepeat()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate15stopPressRepeatEv',
    )

  def grabShortcut(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::grabShortcut()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#grabShortcut
    """
    #  void QQuickAbstractButtonPrivate::grabShortcut()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate12grabShortcutEv',
    )

  def ungrabShortcut(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::ungrabShortcut()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#ungrabShortcut
    """
    #  void QQuickAbstractButtonPrivate::ungrabShortcut()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate14ungrabShortcutEv',
    )

  def actionTextChange(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::actionTextChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#actionTextChange
    """
    #  void QQuickAbstractButtonPrivate::actionTextChange()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate16actionTextChangeEv',
    )

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#init
    """
    #  void QQuickAbstractButtonPrivate::init()
    self.uglySide.call('ritual_ZN27QQuickAbstractButtonPrivate4initEv')

  def updateEffectiveIcon(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::updateEffectiveIcon()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html
    """
    #  void QQuickAbstractButtonPrivate::updateEffectiveIcon()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate19updateEffectiveIconEv',
    )

  def click(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::click()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#click
    """
    #  void QQuickAbstractButtonPrivate::click()
    self.uglySide.call('ritual_ZN27QQuickAbstractButtonPrivate5clickEv')

  @overload()
  @overload(bool)
  def trigger(self, doubleClick: bool = False) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::trigger(bool doubleClick)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#trigger

    Parameters
    ----------

    doubleClick : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickAbstractButtonPrivate::trigger(bool doubleClick)
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate7triggerEb', doubleClick,
    )

  @overload(bool)
  def toggle(self, value: bool) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::toggle(bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#toggle

    Parameters
    ----------

    value : bool
      Passed on as it is.
    """
    #  void QQuickAbstractButtonPrivate::toggle(bool value)
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate6toggleEb', value,
    )

  def cancelIndicator(self) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::cancelIndicator()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#cancelIndicator
    """
    #  void QQuickAbstractButtonPrivate::cancelIndicator()
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate15cancelIndicatorEv',
    )

  @overload()
  @overload(bool)
  def executeIndicator(self, complete: bool = False) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::executeIndicator(bool
    complete)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#executeIndicator

    Parameters
    ----------

    complete : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickAbstractButtonPrivate::executeIndicator(bool complete)
    self.uglySide.call(
        'ritual_ZN27QQuickAbstractButtonPrivate16executeIndicatorEb',
        complete,
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickAbstractButtonPrivate::itemImplicitWidthChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractButtonPrivate::itemImplicitWidthChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN27QQuickAbstractButtonPrivate24itemImplicitWidthChangedEP'
        '10QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate24itemImplicitWidthCha'
          'ngedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickAbstractButtonPrivate::itemImplicitHeightChanged(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractButtonPrivate::itemImplicitHeightChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN27QQuickAbstractButtonPrivate25itemImplicitHeightChangedE'
        'P10QQuickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate25itemImplicitHeightCh'
          'angedEP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemDestroyed(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickAbstractButtonPrivate::itemDestroyed(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickabstractbuttonprivate.html#itemDestroyed

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAbstractButtonPrivate::itemDestroyed(QQuickItem *item)
    ritual = (
        'ritual_ZN27QQuickAbstractButtonPrivate13itemDestroyedEP10QQuickIte'
        'm')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAbstractButtonPrivate13itemDestroyedEP10QQu'
          'ickItem')
    self.uglySide.call(ritual, self._addressOf(item))
