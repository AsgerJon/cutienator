"""
QMenuPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmenu_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QMenuPrivate to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QHash, QList
from ..QtGui import QAction
from . import QWidget, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint, QPointF, QRect
  from ..QtGui import QPaintEvent, QPainter, QPlatformMenu, QPlatformMenuItem
  from ..QtGui import QScreen, QWindow
  from . import QMenu
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMenu = WAIT['QMenu']
  QPainter = WAIT['QPainter']
  QPlatformMenu = WAIT['QPlatformMenu']
  QPlatformMenuItem = WAIT['QPlatformMenuItem']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QScreen = WAIT['QScreen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMenuPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QMenuPrivate: a plain Python object standing in front
  of one C++ QMenuPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QMenuPrivate is built on
  Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMenuPrivate that has a ritual and that Python can
  call so far, 36 names in all: 'q_func', 'init', 'createPlatformMenu',
  'setPlatformMenu', 'syncPlatformMenu', 'copyActionToPlatformItem',
  'insertActionInPlatformMenu', 'get', 'scrollerHeight', 'isContextMenu',
  'actionRect', 'updateActionRects', 'popupGeometry',
  'useFullScreenForPopup', 'getLastVisibleAction', 'topCausedWidget',
  'actionAt', 'setFirstActionActive', 'setCurrentAction', 'popupAction',
  'setSyncAction', 'hideUpToMenuBar', 'hideMenu', 'transientParentWindow',
  'indexOf', 'setOverrideMenuAction', '_q_overrideMenuActionDestroyed',
  'activateAction', '_q_actionTriggered', '_q_actionHovered',
  '_q_platformMenuAboutToShow', 'hasMouseMoved', 'updateLayoutDirection',
  'drawTearOff', 'rect', 'considerAction'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QMenuPrivate that Python can read are attributes, 38 in
  all: 'actionRects', 'widgetItems', 'mousePopupPos', 'currentAction',
  'scroll', 'eventLoop', 'syncAction', 'searchBuffer', 'activeMenu',
  'causedPopup', 'defaultAction', 'menuAction', 'defaultMenuAction',
  'platformMenu', 'actionAboutToTrigger', 'noReplayFor',
  'scrollUpTearOffItem', 'scrollDownItem', 'maxIconWidth', 'tabWidth',
  'motions', 'mousePopupDelay', 'activationRecursionGuard', 'ncols',
  'popupScreen', 'itemsDirty', 'hasCheckableItems', 'lastContextMenu',
  'collapsibleSeparators', 'toolTipsVisible', 'delayedPopupGuard',
  'hasReceievedEnter', 'hasHadMouse', 'aboutToHide', 'tearoff', 'tornoff',
  'tearoffHighlighted', 'doChildEffects'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMenu *QMenuPrivate::q_func() const': takes in Python what
    'QMenu *QMenuPrivate::q_func()' takes.
  - Qt's 'QMenuPrivate::~QMenuPrivate()': the destructor: Python never
    removes a C++ QMenuPrivate.
  - Qt's 'void QMenuPrivate::popup(const QPoint &p, QAction *atAction,
    PositionFunction positionFunction)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QAction *QMenuPrivate::exec(const QPoint &p, QAction *action,
    PositionFunction positionFunction)': takes a type Python has no way to
    hand over yet.
  - Qt's 'void QMenuPrivate::scrollMenu(QMenuScroller::ScrollLocation
    location, bool active)': names the enum
    'QMenuPrivate::QMenuScroller::ScrollLocation', whose class cannot be
    named here.
  - Qt's 'void QMenuPrivate::scrollMenu(QMenuScroller::ScrollDirection
    direction, bool page, bool active)': names the enum
    'QMenuPrivate::QMenuScroller::ScrollDirection', whose class cannot be
    named here.
  - Qt's 'void QMenuPrivate::scrollMenu(QAction *action,
    QMenuScroller::ScrollLocation location, bool active)': names the enum
    'QMenuPrivate::QMenuScroller::ScrollLocation', whose class cannot be
    named here.
  - Qt's 'QList<QPointer<QWidget>> QMenuPrivate::calcCausedStack() const':
    gives a type Python has no way to take yet.
  - Qt's 'void QMenuPrivate::activateCausedStack(const
    QList<QPointer<QWidget>> &a0, QAction *a1, QAction::ActionEvent a2, bool
    a3)': names 'QList<QPointer<QWidget>>', which has no cute class yet.
  - Qt's 'void QMenuPrivate::drawScroller(QPainter *painter,
    ScrollerTearOffItem::Type type, const QRect &rect)': names the enum
    'QMenuPrivate::ScrollerTearOffItem::Type', whose class cannot be named
    here.
  - Qt's 'writes the data member struct QMenuScroller *
    QMenuPrivate::scroll': a data member of a type Python has no way to hand
    over yet.
  - Qt's 'writes the data member QPointer<QAction> QMenuPrivate::syncAction':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QMenu> QMenuPrivate::activeMenu': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QAction>
    QMenuPrivate::defaultAction': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member QPointer<QPlatformMenu>
    QMenuPrivate::platformMenu': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QAction>
    QMenuPrivate::actionAboutToTrigger': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QMenuPrivate::noReplayFor': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member QPointer<QScreen>
    QMenuPrivate::popupScreen': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  2 of the 50 functions Qt declares: 1 leans on 'QMenuPrivate; 1 leans on
  'QTornOffMenu.

  What to expect
  --------------

  - The C++ QMenuPrivate is created at the first use, not by
    'QMenuPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMenuPrivate.
  - Each name of Qt's QMenuPrivate that has no cute function yet, '__init__',
    'activateCausedStack', 'calcCausedStack', 'drawScroller', 'exec',
    'mouseEventTaken', 'popup', 'scrollMenu', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QMenuPrivate, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class SelectionDirection(CuteNum, scoped=True):
    """
    The enum 'QMenuPrivate::SelectionDirection' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Up = Kee[int](0)
    Down = Kee[int](1)

  class SelectionReason(CuteNum):
    """
    The enum 'QMenuPrivate::SelectionReason' of Qt, with the 3 names Qt gives
    in it.
    """

    SelectedFromKeyboard = Kee[int](0)
    SelectedFromAPI = Kee[int](1)
    SelectedFromElsewhere = Kee[int](2)

  #  The classes Qt writes inside QMenuPrivate, each a class in here as in
  #  C++.

  class DelayState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMenuPrivate::DelayState: a plain Python object
    standing in front of one C++ QMenuPrivate::DelayState.

    What exists
    -----------

    Every function of Qt's QMenuPrivate::DelayState that has a ritual and
    that Python can call so far, 3 names in all: 'initialize', 'start',
    'stop'. It can be made from Python, in 1 way; see '__init__'. The data
    members of Qt's QMenuPrivate::DelayState that Python can read are
    attributes, 2 in all: 'parent', 'action'; see the section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QMenuPrivate::DelayState is created at the first use, not by
      'QMenuPrivate::DelayState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QMenuPrivate::DelayState.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QAction = WAIT['QAction']
      QMenu = WAIT['QMenu']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMenuPrivate::DelayState'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMenuPrivate::DelayState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    parent = Field()
    action = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @parent.GET
    def _getParent(self) -> Optional[QMenu]:
      """
      Reads Qt's data member 'QMenu * QMenuPrivate::DelayState::parent'.
      """
      #  reads the data member QMenu * QMenuPrivate::DelayState::parent
      address = self.uglySide.call(
          'ritual_get_12QMenuPrivate10DelayState6parent',
      )
      from . import QMenu
      return QMenu._cuteAt(address)

    @action.GET
    def _getAction(self) -> Optional[QAction]:
      """
      Reads Qt's data member 'QAction * QMenuPrivate::DelayState::action'.
      """
      #  reads the data member QAction * QMenuPrivate::DelayState::action
      address = self.uglySide.call(
          'ritual_get_12QMenuPrivate10DelayState6action',
      )
      from ..QtGui import QAction
      return QAction._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @parent.SET
    def _setParent(self, value: QMenu) -> None:
      """
      Writes Qt's data member 'QMenu * QMenuPrivate::DelayState::parent'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QMenu
      if not isinstance(value, (QMenu, NoneType)):
        raise TypeException('parent', value, QMenu, NoneType)
      #  writes the data member QMenu * QMenuPrivate::DelayState::parent
      self.uglySide.call(
          'ritual_set_12QMenuPrivate10DelayState6parent',
          self._addressOf(value),
      )

    @action.SET
    def _setAction(self, value: QAction) -> None:
      """
      Writes Qt's data member 'QAction * QMenuPrivate::DelayState::action'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QAction
      if not isinstance(value, (QAction, NoneType)):
        raise TypeException('action', value, QAction, NoneType)
      #  writes the data member QAction * QMenuPrivate::DelayState::action
      self.uglySide.call(
          'ritual_set_12QMenuPrivate10DelayState6action',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMenuPrivate::DelayState::DelayState()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-delaystate.html#DelayState
      """
      #  QMenuPrivate::DelayState::DelayState()
      self._noteCreation(QMenuPrivate.DelayState, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN12QMenuPrivate10DelayStateC1Ev',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QMenu)
    @overload(NoneType)
    def initialize(self, parent: Optional[QMenu]) -> None:
      """
      Calls Qt's 'void QMenuPrivate::DelayState::initialize(QMenu *parent)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-delaystate.html#initialize

      Parameters
      ----------

      parent : Optional[QMenu]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QMenuPrivate::DelayState::initialize(QMenu *parent)
      self.uglySide.call(
          'ritual_ZN12QMenuPrivate10DelayState10initializeEP5QMenu',
          self._addressOf(parent),
      )

    @overload(int, QAction)
    @overload(int, NoneType)
    def start(self, timeout: int, toStartAction: Optional[QAction]) -> None:
      """
      Calls Qt's 'void QMenuPrivate::DelayState::start(int timeout, QAction
      *toStartAction)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-delaystate.html#start

      Parameters
      ----------

      timeout : int
        Passed on as it is.

      toStartAction : Optional[QAction]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QMenuPrivate::DelayState::start(int timeout, QAction
      #      *toStartAction)
      self.uglySide.call(
          'ritual_ZN12QMenuPrivate10DelayState5startEiP7QAction',
          timeout, self._addressOf(toStartAction),
      )

    def stop(self) -> None:
      """
      Calls Qt's 'void QMenuPrivate::DelayState::stop()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-delaystate.html#stop
      """
      #  void QMenuPrivate::DelayState::stop()
      self.uglySide.call('ritual_ZN12QMenuPrivate10DelayState4stopEv')

  class QMenuCaused(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMenuPrivate::QMenuCaused: a plain Python object
    standing in front of one C++ QMenuPrivate::QMenuCaused.

    C++ hands a QMenuPrivate::QMenuCaused around as a copy, so every C++
    QMenuPrivate::QMenuCaused behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QMenuPrivate::QMenuCaused yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QMenuPrivate::QMenuCaused that Python can read are attributes, 2 in all:
    'widget', 'action'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMenuPrivate::QMenuCaused::~QMenuCaused()': the destructor:
      Python removes its C++ QMenuPrivate::QMenuCaused by it, and has no
      other use for it.
    - Qt's 'writes the data member QPointer<QWidget>
      QMenuPrivate::QMenuCaused::widget': a data member of a type Python has
      no way to hand over yet.
    - Qt's 'writes the data member QPointer<QAction>
      QMenuPrivate::QMenuCaused::action': a data member of a type Python has
      no way to hand over yet.

    What to expect
    --------------

    - The C++ QMenuPrivate::QMenuCaused is created at the first use, not by
      'QMenuPrivate::QMenuCaused(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMenuPrivate::QMenuCaused back gives a copy the
      ritual made for Python, in a new cute QMenuPrivate::QMenuCaused.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMenuPrivate::QMenuCaused'

    #  Qt's '~QMenuPrivate::QMenuCaused()'. Naming it makes this a value
    #  class: Python owns every C++ QMenuPrivate::QMenuCaused behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QMenuPrivate11QMenuCausedD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMenuPrivate::QMenuCaused, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    widget = Field()
    action = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @widget.GET
    def _getWidget(self) -> Optional[QWidget]:
      """
      Reads Qt's data member 'QPointer<QWidget>
      QMenuPrivate::QMenuCaused::widget'.
      """
      #  reads the data member QPointer<QWidget>
      #      QMenuPrivate::QMenuCaused::widget
      address = self.uglySide.call(
          'ritual_get_12QMenuPrivate11QMenuCaused6widget',
      )
      from . import QWidget
      return QWidget._cuteAt(address)

    @action.GET
    def _getAction(self) -> Optional[QAction]:
      """
      Reads Qt's data member 'QPointer<QAction>
      QMenuPrivate::QMenuCaused::action'.
      """
      #  reads the data member QPointer<QAction>
      #      QMenuPrivate::QMenuCaused::action
      address = self.uglySide.call(
          'ritual_get_12QMenuPrivate11QMenuCaused6action',
      )
      from ..QtGui import QAction
      return QAction._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> QMenuCaused:
      """
      Gives a new QMenuPrivate::QMenuCaused made by Qt's copy constructor: a
      C++ QMenuPrivate::QMenuCaused of its own, which Python owns, holding
      what this one holds.
      """
      return QMenuPrivate.QMenuCaused(self)

    def __deepcopy__(self, memo: dict) -> QMenuCaused:
      """As '__copy__': C++ copies a QMenuPrivate::QMenuCaused whole."""
      return QMenuPrivate.QMenuCaused(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMenuPrivate::QMenuCaused::QMenuCaused()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-qmenucaused.html#QMenuCaused
      """
      #  QMenuPrivate::QMenuCaused::QMenuCaused()
      self._noteCreation(QMenuPrivate.QMenuCaused, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN12QMenuPrivate11QMenuCausedC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QMenuPrivate.QMenuCaused) -> None:
      """
      Notes what was given, for Qt's
      'QMenuPrivate::QMenuCaused::QMenuCaused(const QMenuPrivate::QMenuCaused
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-qmenucaused.html#QMenuCaused

      Parameters
      ----------

      other : QMenuPrivate.QMenuCaused
        Passed on as a value: Qt reads the C++ QMenuPrivate::QMenuCaused,
        which stays Python's own.
      """
      #  QMenuPrivate::QMenuCaused::QMenuCaused(const
      #      QMenuPrivate::QMenuCaused &other)
      self._noteCreation(QMenuPrivate.QMenuCaused, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN12QMenuPrivate11QMenuCausedC1ERKS0_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class QMenuScroller(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMenuPrivate::QMenuScroller: a plain Python object
    standing in front of one C++ QMenuPrivate::QMenuScroller.

    What exists
    -----------

    No function of Qt's QMenuPrivate::QMenuScroller yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QMenuPrivate::QMenuScroller that Python can read are attributes, 3 in
    all: 'scrollOffset', 'scrollFlags', 'scrollDirection'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMenuPrivate::QMenuScroller::~QMenuScroller()': the destructor:
      Python never removes a C++ QMenuPrivate::QMenuScroller.

    What to expect
    --------------

    - The C++ QMenuPrivate::QMenuScroller is created at the first use, not by
      'QMenuPrivate::QMenuScroller(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QMenuPrivate::QMenuScroller.
    """

    #  The enums Qt writes inside QMenuPrivate::QMenuScroller, each a class
    #  in here as in C++, and the names Qt has for the combinations of its
    #  flags enums.

    class ScrollDirection(CuteNum):
      """
      The enum 'QMenuPrivate::QMenuScroller::ScrollDirection' of Qt, with the
      3 names Qt gives in it.
      """

      ScrollNone = Kee[int](0)
      ScrollUp = Kee[int](1)
      ScrollDown = Kee[int](2)

    class ScrollLocation(CuteNum):
      """
      The enum 'QMenuPrivate::QMenuScroller::ScrollLocation' of Qt, with the
      4 names Qt gives in it.
      """

      ScrollStay = Kee[int](0)
      ScrollBottom = Kee[int](1)
      ScrollTop = Kee[int](2)
      ScrollCenter = Kee[int](3)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMenuPrivate::QMenuScroller'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMenuPrivate::QMenuScroller, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    scrollOffset = Field()
    scrollFlags = Field()
    scrollDirection = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @scrollOffset.GET
    def _getScrollOffset(self) -> int:
      """
      Reads Qt's data member 'int QMenuPrivate::QMenuScroller::scrollOffset'.
      """
      #  reads the data member int QMenuPrivate::QMenuScroller::scrollOffset
      return self.uglySide.call(
          'ritual_get_12QMenuPrivate13QMenuScroller12scrollOffset',
      )

    @scrollFlags.GET
    def _getScrollFlags(self) -> int:
      """
      Reads Qt's data member 'quint8
      QMenuPrivate::QMenuScroller::scrollFlags'.
      """
      #  reads the data member quint8
      #      QMenuPrivate::QMenuScroller::scrollFlags
      return self.uglySide.call(
          'ritual_get_12QMenuPrivate13QMenuScroller11scrollFlags',
      )

    @scrollDirection.GET
    def _getScrollDirection(self) -> int:
      """
      Reads Qt's data member 'quint8
      QMenuPrivate::QMenuScroller::scrollDirection'.
      """
      #  reads the data member quint8
      #      QMenuPrivate::QMenuScroller::scrollDirection
      return self.uglySide.call(
          'ritual_get_12QMenuPrivate13QMenuScroller15scrollDirection',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @scrollOffset.SET
    def _setScrollOffset(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QMenuPrivate::QMenuScroller::scrollOffset'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('scrollOffset', value, int)
      #  writes the data member int QMenuPrivate::QMenuScroller::scrollOffset
      self.uglySide.call(
          'ritual_set_12QMenuPrivate13QMenuScroller12scrollOffset', value,
      )

    @scrollFlags.SET
    def _setScrollFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8
      QMenuPrivate::QMenuScroller::scrollFlags'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('scrollFlags', value, int)
      #  writes the data member quint8
      #      QMenuPrivate::QMenuScroller::scrollFlags
      self.uglySide.call(
          'ritual_set_12QMenuPrivate13QMenuScroller11scrollFlags', value,
      )

    @scrollDirection.SET
    def _setScrollDirection(self, value: int) -> None:
      """
      Writes Qt's data member 'quint8
      QMenuPrivate::QMenuScroller::scrollDirection'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('scrollDirection', value, int)
      #  writes the data member quint8
      #      QMenuPrivate::QMenuScroller::scrollDirection
      self.uglySide.call(
          'ritual_set_12QMenuPrivate13QMenuScroller15scrollDirection', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QMenuPrivate::QMenuScroller::QMenuScroller()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-qmenuscroller.html#QMenuScroller
      """
      #  QMenuPrivate::QMenuScroller::QMenuScroller()
      self._noteCreation(
          QMenuPrivate.QMenuScroller, lambda: Rituals.callFrom(
              'QtWidgets', 'ritual_ZN12QMenuPrivate13QMenuScrollerC1Ev',
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class ScrollerTearOffItem(QWidget):
    """
    The cute side of Qt's QMenuPrivate::ScrollerTearOffItem: a plain Python
    object standing in front of one C++ QMenuPrivate::ScrollerTearOffItem.

    It is built on the cute 'QWidget', as Qt's
    QMenuPrivate::ScrollerTearOffItem is built on Qt's QWidget, and has
    everything that class has.

    What exists
    -----------

    Every function of Qt's QMenuPrivate::ScrollerTearOffItem that has a
    ritual and that Python can call so far, 2 names in all: 'paintEvent',
    'updateScrollerRects'. It can be made from Python, in 1 way; see
    '__init__'. The data members of Qt's QMenuPrivate::ScrollerTearOffItem
    that Python can read are attributes, 2 in all: 'menuPrivate',
    'scrollType'; see the section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QMenuPrivate::ScrollerTearOffItem is created at the first use,
      not by 'QMenuPrivate::ScrollerTearOffItem(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QMenuPrivate::ScrollerTearOffItem.
    - Qt tells when it has removed the C++ QMenuPrivate::ScrollerTearOffItem.
      Every call on the cute object, and every use of it as an argument, then
      raises 'RuntimeError', and nothing reaches C++.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QMenuPrivate = WAIT['QMenuPrivate']
      QPaintEvent = WAIT['QPaintEvent']
      QRect = WAIT['QRect']

    #  The enums Qt writes inside QMenuPrivate::ScrollerTearOffItem, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Type(CuteNum):
      """
      The enum 'QMenuPrivate::ScrollerTearOffItem::Type' of Qt, with the 2
      names Qt gives in it.
      """

      ScrollUp = Kee[int](0)
      ScrollDown = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMenuPrivate::ScrollerTearOffItem'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMenuPrivate::ScrollerTearOffItem, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    menuPrivate = Field()
    scrollType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @menuPrivate.GET
    def _getMenuPrivate(self) -> Optional[QMenuPrivate]:
      """
      Reads Qt's data member 'QMenuPrivate *
      QMenuPrivate::ScrollerTearOffItem::menuPrivate'.
      """
      #  reads the data member QMenuPrivate *
      #      QMenuPrivate::ScrollerTearOffItem::menuPrivate
      address = self.uglySide.call(
          'ritual_get_12QMenuPrivate19ScrollerTearOffItem11menuPrivate',
      )
      return QMenuPrivate._cuteAt(address)

    @scrollType.GET
    def _getScrollType(self) -> Type:
      """
      Reads Qt's data member 'QMenuPrivate::ScrollerTearOffItem::Type
      QMenuPrivate::ScrollerTearOffItem::scrollType'.
      """
      #  reads the data member Type
      #      QMenuPrivate::ScrollerTearOffItem::scrollType
      return QMenuPrivate.ScrollerTearOffItem.Type(self.uglySide.call(
          'ritual_get_12QMenuPrivate19ScrollerTearOffItem10scrollType',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @menuPrivate.SET
    def _setMenuPrivate(self, value: QMenuPrivate) -> None:
      """
      Writes Qt's data member 'QMenuPrivate *
      QMenuPrivate::ScrollerTearOffItem::menuPrivate'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QMenuPrivate, NoneType)):
        raise TypeException('menuPrivate', value, QMenuPrivate, NoneType)
      #  writes the data member QMenuPrivate *
      #      QMenuPrivate::ScrollerTearOffItem::menuPrivate
      self.uglySide.call(
          'ritual_set_12QMenuPrivate19ScrollerTearOffItem11menuPrivate',
          self._addressOf(value),
      )

    @scrollType.SET
    def _setScrollType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QMenuPrivate::ScrollerTearOffItem::Type
      QMenuPrivate::ScrollerTearOffItem::scrollType'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QMenuPrivate.ScrollerTearOffItem.Type):
        raise TypeException(
            'scrollType', value, QMenuPrivate.ScrollerTearOffItem.Type)
      #  writes the data member Type
      #      QMenuPrivate::ScrollerTearOffItem::scrollType
      self.uglySide.call(
          'ritual_set_12QMenuPrivate19ScrollerTearOffItem10scrollType',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(Type, QMenuPrivate)
    @overload(Type, NoneType)
    @overload(Type, QMenuPrivate, QWidget)
    @overload(Type, QMenuPrivate, NoneType)
    @overload(Type, NoneType, QWidget)
    @overload(Type, NoneType, NoneType)
    @overload(Type, QMenuPrivate, QWidget, Qt.WindowFlags)
    @overload(Type, QMenuPrivate, NoneType, Qt.WindowFlags)
    @overload(Type, NoneType, QWidget, Qt.WindowFlags)
    @overload(Type, NoneType, NoneType, Qt.WindowFlags)
    def __init__(
        self,
        type: Type,
        mPrivate: Optional[QMenuPrivate],
        parent: Optional[QWidget] = None,
        f: Qt.WindowFlags = Qt.WindowFlags(),
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMenuPrivate::ScrollerTearOffItem::ScrollerTearOffItem(Type type,
      QMenuPrivate *mPrivate, QWidget *parent, Qt::WindowFlags f)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-scrollertearoffitem.html

      Parameters
      ----------

      type : Type
        Passed on as its number.

      mPrivate : Optional[QMenuPrivate]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      parent : Optional[QWidget]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.

      f : Qt.WindowFlags
        Passed on as its number. May be left out, as in Qt: it is then
        Qt.WindowFlags().
      """
      #  QMenuPrivate::ScrollerTearOffItem::ScrollerTearOffItem(Type type,
      #      QMenuPrivate *mPrivate, QWidget *parent, Qt::WindowFlags f)
      self._noteCreation(
          QMenuPrivate.ScrollerTearOffItem, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN12QMenuPrivate19ScrollerTearOffItemC1ENS0_4TypeEPS_'
              'P7QWidget6QFlagsIN2Qt10WindowTypeEE',
              type.value, self._addressOf(mPrivate), self._addressOf(parent),
              f.value,
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QPaintEvent)
    @overload(NoneType)
    def paintEvent(self, e: Optional[QPaintEvent]) -> None:
      """
      Calls Qt's 'void
      QMenuPrivate::ScrollerTearOffItem::paintEvent(QPaintEvent *e)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-scrollertearoffitem.html#paintEvent

      Parameters
      ----------

      e : Optional[QPaintEvent]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  void QMenuPrivate::ScrollerTearOffItem::paintEvent(QPaintEvent *e)
      ritual = (
          'ritual_ZN12QMenuPrivate19ScrollerTearOffItem10paintEventEP11QPai'
          'ntEvent')
      if self.uglySide.isOurs():
        ritual = (
            'ritual_own_ZN12QMenuPrivate19ScrollerTearOffItem10paintEventEP'
            '11QPaintEvent')
      self.uglySide.call(ritual, self._addressOf(e))

    @overload(QRect)
    def updateScrollerRects(self, rect: QRect) -> None:
      """
      Calls Qt's 'void
      QMenuPrivate::ScrollerTearOffItem::updateScrollerRects(const QRect
      &rect)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qmenuprivate-scrollertearoffitem.html

      Parameters
      ----------

      rect : QRect
        Passed on as a value: Qt reads the C++ QRect, which stays Python's
        own.
      """
      #  void QMenuPrivate::ScrollerTearOffItem::updateScrollerRects(const
      #      QRect &rect)
      self.uglySide.call(
          'ritual_ZN12QMenuPrivate19ScrollerTearOffItem19updateScrollerRect'
          'sERK5QRect',
          self._valueOf(rect),
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QMenu)
  @overload(NoneType)
  def get(m: Optional[QMenu]) -> Optional[QMenuPrivate]:
    """
    Calls Qt's 'QMenuPrivate *QMenuPrivate::get(QMenu *m)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#get

    Parameters
    ----------

    m : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QMenuPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenuPrivate *QMenuPrivate::get(QMenu *m)
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QMenuPrivate3getEP5QMenu',
        CuteMixin._addressOf(m),
    )
    return QMenuPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMenuPrivate'

  #  A C++ QMenuPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMenuPrivate'

  #  The functions Qt calls itself that QMenuPrivate is the first to declare
  #  and that cannot be handed to Python yet, each as Qt declares it. A class
  #  of a program that writes one of them anew is refused, since Qt would
  #  never call what it wrote; see 'CuteMixin._refuseLeftOut'.
  __virtual_left_out__ = {
      'calcCausedStack': (
          'QList<QPointer<QWidget>> QMenuPrivate::calcCausedStack() const',
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMenuPrivate, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  actionRects = Field()
  widgetItems = Field()
  mousePopupPos = Field()
  currentAction = Field()
  scroll = Field()
  eventLoop = Field()
  syncAction = Field()
  searchBuffer = Field()
  activeMenu = Field()
  causedPopup = Field()
  defaultAction = Field()
  menuAction = Field()
  defaultMenuAction = Field()
  platformMenu = Field()
  actionAboutToTrigger = Field()
  noReplayFor = Field()
  scrollUpTearOffItem = Field()
  scrollDownItem = Field()
  maxIconWidth = Field()
  tabWidth = Field()
  motions = Field()
  mousePopupDelay = Field()
  activationRecursionGuard = Field()
  ncols = Field()
  popupScreen = Field()
  itemsDirty = Field()
  hasCheckableItems = Field()
  lastContextMenu = Field()
  collapsibleSeparators = Field()
  toolTipsVisible = Field()
  delayedPopupGuard = Field()
  hasReceievedEnter = Field()
  hasHadMouse = Field()
  aboutToHide = Field()
  tearoff = Field()
  tornoff = Field()
  tearoffHighlighted = Field()
  doChildEffects = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @actionRects.GET
  def _getActionRects(self) -> QList[QRect]:
    """
    Reads Qt's data member 'QList<QRect> QMenuPrivate::actionRects' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMenuPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRect> QMenuPrivate::actionRects
    address = self.uglySide.call('ritual_get_12QMenuPrivate11actionRects')
    from ..QtCore import QRect
    return QList[QRect]._cuteInside(address, self)

  @widgetItems.GET
  def _getWidgetItems(self) -> QHash[QAction, QWidget]:
    """
    Reads Qt's data member 'QHash<QAction *, QWidget *>
    QMenuPrivate::widgetItems' in place: what it gives stands for the member
    itself, and a change made through it changes this QMenuPrivate. It keeps
    this object alive while it is held.
    """
    #  reads the data member QHash<QAction *, QWidget *>
    #      QMenuPrivate::widgetItems
    address = self.uglySide.call('ritual_get_12QMenuPrivate11widgetItems')
    from . import QWidget
    return QHash[QAction, QWidget]._cuteInside(address, self)

  @mousePopupPos.GET
  def _getMousePopupPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QMenuPrivate::mousePopupPos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMenuPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF QMenuPrivate::mousePopupPos
    address = self.uglySide.call('ritual_get_12QMenuPrivate13mousePopupPos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @currentAction.GET
  def _getCurrentAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QMenuPrivate::currentAction'.
    """
    #  reads the data member QAction * QMenuPrivate::currentAction
    address = self.uglySide.call('ritual_get_12QMenuPrivate13currentAction')
    return QAction._cuteAt(address)

  @scroll.GET
  def _getScroll(self) -> Optional[int]:
    """
    Reads Qt's data member 'struct QMenuPrivate::QMenuScroller *
    QMenuPrivate::scroll'.
    """
    #  reads the data member struct QMenuScroller * QMenuPrivate::scroll
    return self.uglySide.call('ritual_get_12QMenuPrivate6scroll')

  @eventLoop.GET
  def _getEventLoop(self) -> Optional[QEventLoop]:
    """
    Reads Qt's data member 'QEventLoop * QMenuPrivate::eventLoop'.
    """
    #  reads the data member QEventLoop * QMenuPrivate::eventLoop
    address = self.uglySide.call('ritual_get_12QMenuPrivate9eventLoop')
    from ..QtCore import QEventLoop
    return QEventLoop._cuteAt(address)

  @syncAction.GET
  def _getSyncAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QPointer<QAction> QMenuPrivate::syncAction'.
    """
    #  reads the data member QPointer<QAction> QMenuPrivate::syncAction
    address = self.uglySide.call('ritual_get_12QMenuPrivate10syncAction')
    return QAction._cuteAt(address)

  @searchBuffer.GET
  def _getSearchBuffer(self) -> str:
    """
    Reads Qt's data member 'QString QMenuPrivate::searchBuffer'.
    """
    #  reads the data member QString QMenuPrivate::searchBuffer
    return self.uglySide.call('ritual_get_12QMenuPrivate12searchBuffer')

  @activeMenu.GET
  def _getActiveMenu(self) -> Optional[QMenu]:
    """
    Reads Qt's data member 'QPointer<QMenu> QMenuPrivate::activeMenu'.
    """
    #  reads the data member QPointer<QMenu> QMenuPrivate::activeMenu
    address = self.uglySide.call('ritual_get_12QMenuPrivate10activeMenu')
    from . import QMenu
    return QMenu._cuteAt(address)

  @causedPopup.GET
  def _getCausedPopup(self) -> QMenuCaused:
    """
    Reads Qt's data member 'QMenuPrivate::QMenuCaused
    QMenuPrivate::causedPopup' in place: what it gives stands for the member
    itself, and a change made through it changes this QMenuPrivate. It keeps
    this object alive while it is held.
    """
    #  reads the data member QMenuCaused QMenuPrivate::causedPopup
    address = self.uglySide.call('ritual_get_12QMenuPrivate11causedPopup')
    return QMenuPrivate.QMenuCaused._cuteInside(address, self)

  @defaultAction.GET
  def _getDefaultAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QPointer<QAction> QMenuPrivate::defaultAction'.
    """
    #  reads the data member QPointer<QAction> QMenuPrivate::defaultAction
    address = self.uglySide.call('ritual_get_12QMenuPrivate13defaultAction')
    return QAction._cuteAt(address)

  @menuAction.GET
  def _getMenuAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QMenuPrivate::menuAction'.
    """
    #  reads the data member QAction * QMenuPrivate::menuAction
    address = self.uglySide.call('ritual_get_12QMenuPrivate10menuAction')
    return QAction._cuteAt(address)

  @defaultMenuAction.GET
  def _getDefaultMenuAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QMenuPrivate::defaultMenuAction'.
    """
    #  reads the data member QAction * QMenuPrivate::defaultMenuAction
    address = self.uglySide.call(
        'ritual_get_12QMenuPrivate17defaultMenuAction',
    )
    return QAction._cuteAt(address)

  @platformMenu.GET
  def _getPlatformMenu(self) -> Optional[QPlatformMenu]:
    """
    Reads Qt's data member 'QPointer<QPlatformMenu>
    QMenuPrivate::platformMenu'.
    """
    #  reads the data member QPointer<QPlatformMenu>
    #      QMenuPrivate::platformMenu
    address = self.uglySide.call('ritual_get_12QMenuPrivate12platformMenu')
    from ..QtGui import QPlatformMenu
    return QPlatformMenu._cuteAt(address)

  @actionAboutToTrigger.GET
  def _getActionAboutToTrigger(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QPointer<QAction>
    QMenuPrivate::actionAboutToTrigger'.
    """
    #  reads the data member QPointer<QAction>
    #      QMenuPrivate::actionAboutToTrigger
    address = self.uglySide.call(
        'ritual_get_12QMenuPrivate20actionAboutToTrigger',
    )
    return QAction._cuteAt(address)

  @noReplayFor.GET
  def _getNoReplayFor(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget> QMenuPrivate::noReplayFor'.
    """
    #  reads the data member QPointer<QWidget> QMenuPrivate::noReplayFor
    address = self.uglySide.call('ritual_get_12QMenuPrivate11noReplayFor')
    from . import QWidget
    return QWidget._cuteAt(address)

  @scrollUpTearOffItem.GET
  def _getScrollUpTearOffItem(self) -> Optional[ScrollerTearOffItem]:
    """
    Reads Qt's data member 'QMenuPrivate::ScrollerTearOffItem *
    QMenuPrivate::scrollUpTearOffItem'.
    """
    #  reads the data member ScrollerTearOffItem *
    #      QMenuPrivate::scrollUpTearOffItem
    address = self.uglySide.call(
        'ritual_get_12QMenuPrivate19scrollUpTearOffItem',
    )
    return QMenuPrivate.ScrollerTearOffItem._cuteAt(address)

  @scrollDownItem.GET
  def _getScrollDownItem(self) -> Optional[ScrollerTearOffItem]:
    """
    Reads Qt's data member 'QMenuPrivate::ScrollerTearOffItem *
    QMenuPrivate::scrollDownItem'.
    """
    #  reads the data member ScrollerTearOffItem *
    #      QMenuPrivate::scrollDownItem
    address = self.uglySide.call('ritual_get_12QMenuPrivate14scrollDownItem')
    return QMenuPrivate.ScrollerTearOffItem._cuteAt(address)

  @maxIconWidth.GET
  def _getMaxIconWidth(self) -> int:
    """
    Reads Qt's data member 'uint QMenuPrivate::maxIconWidth'.
    """
    #  reads the data member uint QMenuPrivate::maxIconWidth
    return self.uglySide.call('ritual_get_12QMenuPrivate12maxIconWidth')

  @tabWidth.GET
  def _getTabWidth(self) -> int:
    """
    Reads Qt's data member 'uint QMenuPrivate::tabWidth'.
    """
    #  reads the data member uint QMenuPrivate::tabWidth
    return self.uglySide.call('ritual_get_12QMenuPrivate8tabWidth')

  @motions.GET
  def _getMotions(self) -> int:
    """
    Reads Qt's data member 'int QMenuPrivate::motions'.
    """
    #  reads the data member int QMenuPrivate::motions
    return self.uglySide.call('ritual_get_12QMenuPrivate7motions')

  @mousePopupDelay.GET
  def _getMousePopupDelay(self) -> int:
    """
    Reads Qt's data member 'int QMenuPrivate::mousePopupDelay'.
    """
    #  reads the data member int QMenuPrivate::mousePopupDelay
    return self.uglySide.call('ritual_get_12QMenuPrivate15mousePopupDelay')

  @activationRecursionGuard.GET
  def _getActivationRecursionGuard(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::activationRecursionGuard'.
    """
    #  reads the data member bool QMenuPrivate::activationRecursionGuard
    return self.uglySide.call(
        'ritual_get_12QMenuPrivate24activationRecursionGuard',
    )

  @ncols.GET
  def _getNcols(self) -> int:
    """
    Reads Qt's data member 'quint8 QMenuPrivate::ncols'.
    """
    #  reads the data member quint8 QMenuPrivate::ncols
    return self.uglySide.call('ritual_get_12QMenuPrivate5ncols')

  @popupScreen.GET
  def _getPopupScreen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QPointer<QScreen> QMenuPrivate::popupScreen'.
    """
    #  reads the data member QPointer<QScreen> QMenuPrivate::popupScreen
    address = self.uglySide.call('ritual_get_12QMenuPrivate11popupScreen')
    from ..QtGui import QScreen
    return QScreen._cuteAt(address)

  @itemsDirty.GET
  def _getItemsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::itemsDirty'.
    """
    #  reads the data member bool QMenuPrivate::itemsDirty
    return self.uglySide.call('ritual_get_12QMenuPrivate10itemsDirty')

  @hasCheckableItems.GET
  def _getHasCheckableItems(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::hasCheckableItems'.
    """
    #  reads the data member bool QMenuPrivate::hasCheckableItems
    return self.uglySide.call('ritual_get_12QMenuPrivate17hasCheckableItems')

  @lastContextMenu.GET
  def _getLastContextMenu(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::lastContextMenu'.
    """
    #  reads the data member bool QMenuPrivate::lastContextMenu
    return self.uglySide.call('ritual_get_12QMenuPrivate15lastContextMenu')

  @collapsibleSeparators.GET
  def _getCollapsibleSeparators(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::collapsibleSeparators'.
    """
    #  reads the data member bool QMenuPrivate::collapsibleSeparators
    return self.uglySide.call(
        'ritual_get_12QMenuPrivate21collapsibleSeparators',
    )

  @toolTipsVisible.GET
  def _getToolTipsVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::toolTipsVisible'.
    """
    #  reads the data member bool QMenuPrivate::toolTipsVisible
    return self.uglySide.call('ritual_get_12QMenuPrivate15toolTipsVisible')

  @delayedPopupGuard.GET
  def _getDelayedPopupGuard(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::delayedPopupGuard'.
    """
    #  reads the data member bool QMenuPrivate::delayedPopupGuard
    return self.uglySide.call('ritual_get_12QMenuPrivate17delayedPopupGuard')

  @hasReceievedEnter.GET
  def _getHasReceievedEnter(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::hasReceievedEnter'.
    """
    #  reads the data member bool QMenuPrivate::hasReceievedEnter
    return self.uglySide.call('ritual_get_12QMenuPrivate17hasReceievedEnter')

  @hasHadMouse.GET
  def _getHasHadMouse(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::hasHadMouse'.
    """
    #  reads the data member bool QMenuPrivate::hasHadMouse
    return self.uglySide.call('ritual_get_12QMenuPrivate11hasHadMouse')

  @aboutToHide.GET
  def _getAboutToHide(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::aboutToHide'.
    """
    #  reads the data member bool QMenuPrivate::aboutToHide
    return self.uglySide.call('ritual_get_12QMenuPrivate11aboutToHide')

  @tearoff.GET
  def _getTearoff(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::tearoff'.
    """
    #  reads the data member bool QMenuPrivate::tearoff
    return self.uglySide.call('ritual_get_12QMenuPrivate7tearoff')

  @tornoff.GET
  def _getTornoff(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::tornoff'.
    """
    #  reads the data member bool QMenuPrivate::tornoff
    return self.uglySide.call('ritual_get_12QMenuPrivate7tornoff')

  @tearoffHighlighted.GET
  def _getTearoffHighlighted(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::tearoffHighlighted'.
    """
    #  reads the data member bool QMenuPrivate::tearoffHighlighted
    return self.uglySide.call(
        'ritual_get_12QMenuPrivate18tearoffHighlighted',
    )

  @doChildEffects.GET
  def _getDoChildEffects(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuPrivate::doChildEffects'.
    """
    #  reads the data member bool QMenuPrivate::doChildEffects
    return self.uglySide.call('ritual_get_12QMenuPrivate14doChildEffects')

  def scrollerHeight(self) -> int:
    """
    Calls Qt's 'int QMenuPrivate::scrollerHeight() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#scrollerHeight
    """
    #  int QMenuPrivate::scrollerHeight() const
    return self.uglySide.call('ritual_ZNK12QMenuPrivate14scrollerHeightEv')

  def isContextMenu(self) -> bool:
    """
    Calls Qt's 'bool QMenuPrivate::isContextMenu() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#isContextMenu
    """
    #  bool QMenuPrivate::isContextMenu() const
    return self.uglySide.call('ritual_ZNK12QMenuPrivate13isContextMenuEv')

  @overload(QAction)
  @overload(NoneType)
  def actionRect(self, act: Optional[QAction]) -> QRect:
    """
    Calls Qt's 'QRect QMenuPrivate::actionRect(QAction *a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#actionRect

    Parameters
    ----------

    act : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QMenuPrivate::actionRect(QAction *a0) const
    address = self.uglySide.call(
        'ritual_ZNK12QMenuPrivate10actionRectEP7QAction',
        self._addressOf(act),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload()
  @overload(QScreen)
  @overload(NoneType)
  def popupGeometry(self, screen: Optional[QScreen] = None) -> QRect:
    """
    Calls Qt's 'QRect QMenuPrivate::popupGeometry(QScreen *screen) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#popupGeometry

    Parameters
    ----------

    screen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QMenuPrivate::popupGeometry(QScreen *screen) const
    address = self.uglySide.call(
        'ritual_ZNK12QMenuPrivate13popupGeometryEP7QScreen',
        self._addressOf(screen),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def useFullScreenForPopup(self) -> bool:
    """
    Calls Qt's 'bool QMenuPrivate::useFullScreenForPopup() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#useFullScreenForPopup
    """
    #  bool QMenuPrivate::useFullScreenForPopup() const
    return self.uglySide.call(
        'ritual_ZNK12QMenuPrivate21useFullScreenForPopupEv',
    )

  def getLastVisibleAction(self) -> int:
    """
    Calls Qt's 'int QMenuPrivate::getLastVisibleAction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#getLastVisibleAction
    """
    #  int QMenuPrivate::getLastVisibleAction() const
    return self.uglySide.call(
        'ritual_ZNK12QMenuPrivate20getLastVisibleActionEv',
    )

  def topCausedWidget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QMenuPrivate::topCausedWidget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#topCausedWidget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QMenuPrivate::topCausedWidget() const
    address = self.uglySide.call(
        'ritual_ZNK12QMenuPrivate15topCausedWidgetEv',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @overload(QPoint)
  def actionAt(self, p: QPoint) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QMenuPrivate::actionAt(QPoint p) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#actionAt

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QMenuPrivate::actionAt(QPoint p) const
    address = self.uglySide.call(
        'ritual_ZNK12QMenuPrivate8actionAtE6QPoint', self._valueOf(p),
    )
    return QAction._cuteAt(address)

  @overload(int)
  def actionAt(self, i: int) -> Optional[QAction]:
    """
    Calls Qt's 'QAction *QMenuPrivate::actionAt(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#actionAt

    Parameters
    ----------

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QAction]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAction *QMenuPrivate::actionAt(int i) const
    address = self.uglySide.call('ritual_ZNK12QMenuPrivate8actionAtEi', i)
    return QAction._cuteAt(address)

  def transientParentWindow(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QMenuPrivate::transientParentWindow() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#transientParentWindow

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QMenuPrivate::transientParentWindow() const
    address = self.uglySide.call(
        'ritual_ZNK12QMenuPrivate21transientParentWindowEv',
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  @overload(QAction)
  @overload(NoneType)
  def indexOf(self, act: Optional[QAction]) -> int:
    """
    Calls Qt's 'int QMenuPrivate::indexOf(QAction *act) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#indexOf

    Parameters
    ----------

    act : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  int QMenuPrivate::indexOf(QAction *act) const
    return self.uglySide.call(
        'ritual_ZNK12QMenuPrivate7indexOfEP7QAction', self._addressOf(act),
    )

  @overload(QPointF)
  def hasMouseMoved(self, globalPos: QPointF) -> bool:
    """
    Calls Qt's 'bool QMenuPrivate::hasMouseMoved(const QPointF &globalPos)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#hasMouseMoved

    Parameters
    ----------

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  bool QMenuPrivate::hasMouseMoved(const QPointF &globalPos) const
    return self.uglySide.call(
        'ritual_ZNK12QMenuPrivate13hasMouseMovedERK7QPointF',
        self._valueOf(globalPos, 'QPointF'),
    )

  def rect(self) -> QRect:
    """
    Calls Qt's 'QRect QMenuPrivate::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#rect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QMenuPrivate::rect() const
    address = self.uglySide.call('ritual_ZNK12QMenuPrivate4rectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QAction)
  @overload(NoneType)
  def considerAction(self, action: Optional[QAction]) -> bool:
    """
    Calls Qt's 'bool QMenuPrivate::considerAction(const QAction *action)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#considerAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMenuPrivate::considerAction(const QAction *action) const
    return self.uglySide.call(
        'ritual_ZNK12QMenuPrivate14considerActionEPK7QAction',
        self._addressOf(action),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @actionRects.SET
  def _setActionRects(self, value: QList[QRect]) -> None:
    """
    Writes Qt's data member 'QList<QRect> QMenuPrivate::actionRects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if isinstance(value, (list, tuple)):
      value = QList[QRect](value)
    if not isinstance(value, QList[QRect]):
      raise TypeException('actionRects', value, QList[QRect])
    #  writes the data member QList<QRect> QMenuPrivate::actionRects
    self.uglySide.call(
        'ritual_set_12QMenuPrivate11actionRects', self._valueOf(value),
    )

  @widgetItems.SET
  def _setWidgetItems(self, value: QHash[QAction, QWidget]) -> None:
    """
    Writes Qt's data member 'QHash<QAction *, QWidget *>
    QMenuPrivate::widgetItems'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QHash[QAction, QWidget](value)
    if not isinstance(value, QHash[QAction, QWidget]):
      raise TypeException('widgetItems', value, QHash[QAction, QWidget])
    #  writes the data member QHash<QAction *, QWidget *>
    #      QMenuPrivate::widgetItems
    self.uglySide.call(
        'ritual_set_12QMenuPrivate11widgetItems', self._valueOf(value),
    )

  @mousePopupPos.SET
  def _setMousePopupPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QMenuPrivate::mousePopupPos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('mousePopupPos', value, QPointF)
    #  writes the data member QPointF QMenuPrivate::mousePopupPos
    self.uglySide.call(
        'ritual_set_12QMenuPrivate13mousePopupPos',
        self._valueOf(value, 'QPointF'),
    )

  @currentAction.SET
  def _setCurrentAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QMenuPrivate::currentAction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('currentAction', value, QAction, NoneType)
    #  writes the data member QAction * QMenuPrivate::currentAction
    self.uglySide.call(
        'ritual_set_12QMenuPrivate13currentAction', self._addressOf(value),
    )

  @eventLoop.SET
  def _setEventLoop(self, value: QEventLoop) -> None:
    """
    Writes Qt's data member 'QEventLoop * QMenuPrivate::eventLoop'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QEventLoop
    if not isinstance(value, (QEventLoop, NoneType)):
      raise TypeException('eventLoop', value, QEventLoop, NoneType)
    #  writes the data member QEventLoop * QMenuPrivate::eventLoop
    self.uglySide.call(
        'ritual_set_12QMenuPrivate9eventLoop', self._addressOf(value),
    )

  @searchBuffer.SET
  def _setSearchBuffer(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMenuPrivate::searchBuffer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('searchBuffer', value, str)
    #  writes the data member QString QMenuPrivate::searchBuffer
    self.uglySide.call('ritual_set_12QMenuPrivate12searchBuffer', value)

  @causedPopup.SET
  def _setCausedPopup(self, value: QMenuCaused) -> None:
    """
    Writes Qt's data member 'QMenuPrivate::QMenuCaused
    QMenuPrivate::causedPopup'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QMenuPrivate.QMenuCaused):
      raise TypeException('causedPopup', value, QMenuPrivate.QMenuCaused)
    #  writes the data member QMenuCaused QMenuPrivate::causedPopup
    self.uglySide.call(
        'ritual_set_12QMenuPrivate11causedPopup', self._valueOf(value),
    )

  @menuAction.SET
  def _setMenuAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QMenuPrivate::menuAction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('menuAction', value, QAction, NoneType)
    #  writes the data member QAction * QMenuPrivate::menuAction
    self.uglySide.call(
        'ritual_set_12QMenuPrivate10menuAction', self._addressOf(value),
    )

  @defaultMenuAction.SET
  def _setDefaultMenuAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QMenuPrivate::defaultMenuAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('defaultMenuAction', value, QAction, NoneType)
    #  writes the data member QAction * QMenuPrivate::defaultMenuAction
    self.uglySide.call(
        'ritual_set_12QMenuPrivate17defaultMenuAction',
        self._addressOf(value),
    )

  @scrollUpTearOffItem.SET
  def _setScrollUpTearOffItem(self, value: ScrollerTearOffItem) -> None:
    """
    Writes Qt's data member 'QMenuPrivate::ScrollerTearOffItem *
    QMenuPrivate::scrollUpTearOffItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QMenuPrivate.ScrollerTearOffItem, NoneType)):
      raise TypeException(
          'scrollUpTearOffItem', value, QMenuPrivate.ScrollerTearOffItem, NoneType)
    #  writes the data member ScrollerTearOffItem *
    #      QMenuPrivate::scrollUpTearOffItem
    self.uglySide.call(
        'ritual_set_12QMenuPrivate19scrollUpTearOffItem',
        self._addressOf(value),
    )

  @scrollDownItem.SET
  def _setScrollDownItem(self, value: ScrollerTearOffItem) -> None:
    """
    Writes Qt's data member 'QMenuPrivate::ScrollerTearOffItem *
    QMenuPrivate::scrollDownItem'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QMenuPrivate.ScrollerTearOffItem, NoneType)):
      raise TypeException(
          'scrollDownItem', value, QMenuPrivate.ScrollerTearOffItem, NoneType)
    #  writes the data member ScrollerTearOffItem *
    #      QMenuPrivate::scrollDownItem
    self.uglySide.call(
        'ritual_set_12QMenuPrivate14scrollDownItem', self._addressOf(value),
    )

  @maxIconWidth.SET
  def _setMaxIconWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuPrivate::maxIconWidth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maxIconWidth', value, int)
    #  writes the data member uint QMenuPrivate::maxIconWidth
    self.uglySide.call('ritual_set_12QMenuPrivate12maxIconWidth', value)

  @tabWidth.SET
  def _setTabWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QMenuPrivate::tabWidth'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('tabWidth', value, int)
    #  writes the data member uint QMenuPrivate::tabWidth
    self.uglySide.call('ritual_set_12QMenuPrivate8tabWidth', value)

  @motions.SET
  def _setMotions(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMenuPrivate::motions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('motions', value, int)
    #  writes the data member int QMenuPrivate::motions
    self.uglySide.call('ritual_set_12QMenuPrivate7motions', value)

  @mousePopupDelay.SET
  def _setMousePopupDelay(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMenuPrivate::mousePopupDelay'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mousePopupDelay', value, int)
    #  writes the data member int QMenuPrivate::mousePopupDelay
    self.uglySide.call('ritual_set_12QMenuPrivate15mousePopupDelay', value)

  @activationRecursionGuard.SET
  def _setActivationRecursionGuard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::activationRecursionGuard'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('activationRecursionGuard', value, bool)
    #  writes the data member bool QMenuPrivate::activationRecursionGuard
    self.uglySide.call(
        'ritual_set_12QMenuPrivate24activationRecursionGuard', value,
    )

  @ncols.SET
  def _setNcols(self, value: int) -> None:
    """
    Writes Qt's data member 'quint8 QMenuPrivate::ncols'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ncols', value, int)
    #  writes the data member quint8 QMenuPrivate::ncols
    self.uglySide.call('ritual_set_12QMenuPrivate5ncols', value)

  @itemsDirty.SET
  def _setItemsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::itemsDirty'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('itemsDirty', value, bool)
    #  writes the data member bool QMenuPrivate::itemsDirty
    self.uglySide.call('ritual_set_12QMenuPrivate10itemsDirty', value)

  @hasCheckableItems.SET
  def _setHasCheckableItems(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::hasCheckableItems'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasCheckableItems', value, bool)
    #  writes the data member bool QMenuPrivate::hasCheckableItems
    self.uglySide.call('ritual_set_12QMenuPrivate17hasCheckableItems', value)

  @lastContextMenu.SET
  def _setLastContextMenu(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::lastContextMenu'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('lastContextMenu', value, bool)
    #  writes the data member bool QMenuPrivate::lastContextMenu
    self.uglySide.call('ritual_set_12QMenuPrivate15lastContextMenu', value)

  @collapsibleSeparators.SET
  def _setCollapsibleSeparators(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::collapsibleSeparators'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('collapsibleSeparators', value, bool)
    #  writes the data member bool QMenuPrivate::collapsibleSeparators
    self.uglySide.call(
        'ritual_set_12QMenuPrivate21collapsibleSeparators', value,
    )

  @toolTipsVisible.SET
  def _setToolTipsVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::toolTipsVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('toolTipsVisible', value, bool)
    #  writes the data member bool QMenuPrivate::toolTipsVisible
    self.uglySide.call('ritual_set_12QMenuPrivate15toolTipsVisible', value)

  @delayedPopupGuard.SET
  def _setDelayedPopupGuard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::delayedPopupGuard'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('delayedPopupGuard', value, bool)
    #  writes the data member bool QMenuPrivate::delayedPopupGuard
    self.uglySide.call('ritual_set_12QMenuPrivate17delayedPopupGuard', value)

  @hasReceievedEnter.SET
  def _setHasReceievedEnter(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::hasReceievedEnter'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasReceievedEnter', value, bool)
    #  writes the data member bool QMenuPrivate::hasReceievedEnter
    self.uglySide.call('ritual_set_12QMenuPrivate17hasReceievedEnter', value)

  @hasHadMouse.SET
  def _setHasHadMouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::hasHadMouse'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasHadMouse', value, bool)
    #  writes the data member bool QMenuPrivate::hasHadMouse
    self.uglySide.call('ritual_set_12QMenuPrivate11hasHadMouse', value)

  @aboutToHide.SET
  def _setAboutToHide(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::aboutToHide'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('aboutToHide', value, bool)
    #  writes the data member bool QMenuPrivate::aboutToHide
    self.uglySide.call('ritual_set_12QMenuPrivate11aboutToHide', value)

  @tearoff.SET
  def _setTearoff(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::tearoff'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tearoff', value, bool)
    #  writes the data member bool QMenuPrivate::tearoff
    self.uglySide.call('ritual_set_12QMenuPrivate7tearoff', value)

  @tornoff.SET
  def _setTornoff(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::tornoff'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tornoff', value, bool)
    #  writes the data member bool QMenuPrivate::tornoff
    self.uglySide.call('ritual_set_12QMenuPrivate7tornoff', value)

  @tearoffHighlighted.SET
  def _setTearoffHighlighted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::tearoffHighlighted'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('tearoffHighlighted', value, bool)
    #  writes the data member bool QMenuPrivate::tearoffHighlighted
    self.uglySide.call(
        'ritual_set_12QMenuPrivate18tearoffHighlighted', value,
    )

  @doChildEffects.SET
  def _setDoChildEffects(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuPrivate::doChildEffects'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('doChildEffects', value, bool)
    #  writes the data member bool QMenuPrivate::doChildEffects
    self.uglySide.call('ritual_set_12QMenuPrivate14doChildEffects', value)

  @overload(QPlatformMenu)
  @overload(NoneType)
  def setPlatformMenu(self, menu: Optional[QPlatformMenu]) -> None:
    """
    Calls Qt's 'void QMenuPrivate::setPlatformMenu(QPlatformMenu *menu)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#setPlatformMenu

    Parameters
    ----------

    menu : Optional[QPlatformMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMenuPrivate::setPlatformMenu(QPlatformMenu *menu)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate15setPlatformMenuEP13QPlatformMenu',
        self._addressOf(menu),
    )

  def setFirstActionActive(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::setFirstActionActive()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#setFirstActionActive
    """
    #  void QMenuPrivate::setFirstActionActive()
    self.uglySide.call('ritual_ZN12QMenuPrivate20setFirstActionActiveEv')

  @overload(QAction)
  @overload(NoneType)
  @overload(QAction, int)
  @overload(NoneType, int)
  @overload(QAction, int, SelectionReason)
  @overload(NoneType, int, SelectionReason)
  @overload(QAction, int, SelectionReason, SelectionDirection)
  @overload(NoneType, int, SelectionReason, SelectionDirection)
  @overload(QAction, int, SelectionReason, SelectionDirection, bool)
  @overload(NoneType, int, SelectionReason, SelectionDirection, bool)
  def setCurrentAction(
      self,
      action: Optional[QAction],
      popup: int = -1,
      reason: SelectionReason = SelectionReason.SelectedFromElsewhere,
      direction: SelectionDirection = SelectionDirection.Down,
      activateFirst: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QMenuPrivate::setCurrentAction(QAction *a0, int popup,
    SelectionReason reason, SelectionDirection direction, bool
    activateFirst)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#setCurrentAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    popup : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    reason : SelectionReason
      Passed on as its number. May be left out, as in Qt: it is then
      SelectionReason.SelectedFromElsewhere.

    direction : SelectionDirection
      Passed on as its number. May be left out, as in Qt: it is then
      SelectionDirection.Down.

    activateFirst : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QMenuPrivate::setCurrentAction(QAction *a0, int popup,
    #      SelectionReason reason, SelectionDirection direction, bool
    #      activateFirst)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate16setCurrentActionEP7QActioniNS_15Selection'
        'ReasonENS_18SelectionDirectionEb',
        self._addressOf(action), popup, reason.value, direction.value,
        activateFirst,
    )

  def setSyncAction(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::setSyncAction()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#setSyncAction
    """
    #  void QMenuPrivate::setSyncAction()
    self.uglySide.call('ritual_ZN12QMenuPrivate13setSyncActionEv')

  @overload(QAction)
  @overload(NoneType)
  def setOverrideMenuAction(self, a: Optional[QAction]) -> None:
    """
    Calls Qt's 'void QMenuPrivate::setOverrideMenuAction(QAction *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#setOverrideMenuAction

    Parameters
    ----------

    a : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMenuPrivate::setOverrideMenuAction(QAction *a0)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate21setOverrideMenuActionEP7QAction',
        self._addressOf(a),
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
    Qt's 'QMenuPrivate::QMenuPrivate()': leans on
    'QTornOffMenu::staticMetaObject', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMenuPrivate.__init__' has no cute function yet. Qt's "
        "'QMenuPrivate::QMenuPrivate()': leans on "
        "'QTornOffMenu::staticMetaObject', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QMenu]:
    """
    Calls Qt's 'QMenu *QMenuPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#q_func

    Returns
    -------

    Optional[QMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenu *QMenuPrivate::q_func()
    address = self.uglySide.call('ritual_ZN12QMenuPrivate6q_funcEv')
    from . import QMenu
    return QMenu._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#init
    """
    #  void QMenuPrivate::init()
    self.uglySide.call('ritual_ZN12QMenuPrivate4initEv')

  def createPlatformMenu(self) -> Optional[QPlatformMenu]:
    """
    Calls Qt's 'QPlatformMenu *QMenuPrivate::createPlatformMenu()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#createPlatformMenu

    Returns
    -------

    Optional[QPlatformMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenu *QMenuPrivate::createPlatformMenu()
    address = self.uglySide.call(
        'ritual_ZN12QMenuPrivate18createPlatformMenuEv',
    )
    from ..QtGui import QPlatformMenu
    return QPlatformMenu._cuteAt(address)

  def syncPlatformMenu(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::syncPlatformMenu()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#syncPlatformMenu
    """
    #  void QMenuPrivate::syncPlatformMenu()
    self.uglySide.call('ritual_ZN12QMenuPrivate16syncPlatformMenuEv')

  @overload(QAction, QPlatformMenuItem)
  @overload(QAction, NoneType)
  @overload(NoneType, QPlatformMenuItem)
  @overload(NoneType, NoneType)
  def copyActionToPlatformItem(
      self,
      action: Optional[QAction],
      item: Optional[QPlatformMenuItem],
  ) -> None:
    """
    Calls Qt's 'void QMenuPrivate::copyActionToPlatformItem(const QAction
    *action, QPlatformMenuItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#copyActionToPlatformItem

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QPlatformMenuItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMenuPrivate::copyActionToPlatformItem(const QAction *action,
    #      QPlatformMenuItem *item)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate24copyActionToPlatformItemEPK7QActionP17QPl'
        'atformMenuItem',
        self._addressOf(action), self._addressOf(item),
    )

  @overload(QAction, QPlatformMenuItem)
  @overload(QAction, NoneType)
  @overload(NoneType, QPlatformMenuItem)
  @overload(NoneType, NoneType)
  def insertActionInPlatformMenu(
      self,
      action: Optional[QAction],
      beforeItem: Optional[QPlatformMenuItem],
  ) -> Optional[QPlatformMenuItem]:
    """
    Calls Qt's 'QPlatformMenuItem
    *QMenuPrivate::insertActionInPlatformMenu(const QAction *action,
    QPlatformMenuItem *beforeItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#insertActionInPlatformMenu

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    beforeItem : Optional[QPlatformMenuItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QPlatformMenuItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformMenuItem *QMenuPrivate::insertActionInPlatformMenu(const
    #      QAction *action, QPlatformMenuItem *beforeItem)
    address = self.uglySide.call(
        'ritual_ZN12QMenuPrivate26insertActionInPlatformMenuEPK7QActionP17Q'
        'PlatformMenuItem',
        self._addressOf(action), self._addressOf(beforeItem),
    )
    from ..QtGui import QPlatformMenuItem
    return QPlatformMenuItem._cuteAt(address)

  @overload()
  def updateActionRects(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::updateActionRects() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#updateActionRects
    """
    #  void QMenuPrivate::updateActionRects() const
    self.uglySide.call('ritual_ZNK12QMenuPrivate17updateActionRectsEv')

  @overload(QRect)
  def updateActionRects(self, screen: QRect) -> None:
    """
    Calls Qt's 'void QMenuPrivate::updateActionRects(const QRect &screen)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#updateActionRects

    Parameters
    ----------

    screen : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QMenuPrivate::updateActionRects(const QRect &screen) const
    self.uglySide.call(
        'ritual_ZNK12QMenuPrivate17updateActionRectsERK5QRect',
        self._valueOf(screen),
    )

  @overload(QAction, int, bool)
  @overload(NoneType, int, bool)
  def popupAction(
      self,
      action: Optional[QAction],
      delay: int,
      activateFirst: bool,
  ) -> None:
    """
    Calls Qt's 'void QMenuPrivate::popupAction(QAction *a0, int a1, bool
    a2)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#popupAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    delay : int
      Passed on as it is.

    activateFirst : bool
      Passed on as it is.
    """
    #  void QMenuPrivate::popupAction(QAction *a0, int a1, bool a2)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate11popupActionEP7QActionib',
        self._addressOf(action), delay, activateFirst,
    )

  def hideUpToMenuBar(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::hideUpToMenuBar()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#hideUpToMenuBar
    """
    #  void QMenuPrivate::hideUpToMenuBar()
    self.uglySide.call('ritual_ZN12QMenuPrivate15hideUpToMenuBarEv')

  @overload(QMenu)
  @overload(NoneType)
  def hideMenu(self, menu: Optional[QMenu]) -> None:
    """
    Calls Qt's 'void QMenuPrivate::hideMenu(QMenu *menu)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#hideMenu

    Parameters
    ----------

    menu : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMenuPrivate::hideMenu(QMenu *menu)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate8hideMenuEP5QMenu', self._addressOf(menu),
    )

  def _q_overrideMenuActionDestroyed(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::_q_overrideMenuActionDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#_q_overrideMenuActionDestroyed
    """
    #  void QMenuPrivate::_q_overrideMenuActionDestroyed()
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate30_q_overrideMenuActionDestroyedEv',
    )

  @overload(QAction, QAction.ActionEvent)
  @overload(NoneType, QAction.ActionEvent)
  @overload(QAction, QAction.ActionEvent, bool)
  @overload(NoneType, QAction.ActionEvent, bool)
  def activateAction(
      self,
      action: Optional[QAction],
      action_e: QAction.ActionEvent,
      self_: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QMenuPrivate::activateAction(QAction *a0,
    QAction::ActionEvent a1, bool self_)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#activateAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    action_e : QAction.ActionEvent
      Passed on as its number.

    self_ : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QMenuPrivate::activateAction(QAction *a0, QAction::ActionEvent
    #      a1, bool self_)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate14activateActionEP7QActionNS0_11ActionEvent'
        'Eb',
        self._addressOf(action), action_e.value, self_,
    )

  def _q_actionTriggered(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::_q_actionTriggered()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#_q_actionTriggered
    """
    #  void QMenuPrivate::_q_actionTriggered()
    self.uglySide.call('ritual_ZN12QMenuPrivate18_q_actionTriggeredEv')

  def _q_actionHovered(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::_q_actionHovered()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#_q_actionHovered
    """
    #  void QMenuPrivate::_q_actionHovered()
    self.uglySide.call('ritual_ZN12QMenuPrivate16_q_actionHoveredEv')

  def _q_platformMenuAboutToShow(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::_q_platformMenuAboutToShow()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#_q_platformMenuAboutToShow
    """
    #  void QMenuPrivate::_q_platformMenuAboutToShow()
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate26_q_platformMenuAboutToShowEv',
    )

  def updateLayoutDirection(self) -> None:
    """
    Calls Qt's 'void QMenuPrivate::updateLayoutDirection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenuprivate.html#updateLayoutDirection
    """
    #  void QMenuPrivate::updateLayoutDirection()
    self.uglySide.call('ritual_ZN12QMenuPrivate21updateLayoutDirectionEv')

  @overload(QPainter, QRect)
  @overload(NoneType, QRect)
  def drawTearOff(self, painter: Optional[QPainter], rect: QRect) -> None:
    """
    Calls Qt's 'void QMenuPrivate::drawTearOff(QPainter *painter, const QRect
    &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenuprivate.html#drawTearOff

    Parameters
    ----------

    painter : Optional[QPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QMenuPrivate::drawTearOff(QPainter *painter, const QRect &rect)
    self.uglySide.call(
        'ritual_ZN12QMenuPrivate11drawTearOffEP8QPainterRK5QRect',
        self._addressOf(painter), self._valueOf(rect),
    )

  @staticmethod
  def activateCausedStack(*__, **_) -> Never:
    """
    Qt's 'void QMenuPrivate::activateCausedStack(const
    QList<QPointer<QWidget>> &a0, QAction *a1, QAction::ActionEvent a2, bool
    a3)': names 'QList<QPointer<QWidget>>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QMenuPrivate.activateCausedStack' has no cute function yet. Qt's "
        "'void QMenuPrivate::activateCausedStack(const "
        "QList<QPointer<QWidget>> &a0, QAction *a1, QAction::ActionEvent "
        "a2, bool a3)': names 'QList<QPointer<QWidget>>', which has no cute "
        "class yet.")

  @staticmethod
  def calcCausedStack(*__, **_) -> Never:
    """
    Qt's 'QList<QPointer<QWidget>> QMenuPrivate::calcCausedStack() const':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QMenuPrivate.calcCausedStack' has no cute function yet. Qt's "
        "'QList<QPointer<QWidget>> QMenuPrivate::calcCausedStack() const': "
        "gives a type Python has no way to take yet.")

  @staticmethod
  def drawScroller(*__, **_) -> Never:
    """
    Qt's 'void QMenuPrivate::drawScroller(QPainter *painter,
    ScrollerTearOffItem::Type type, const QRect &rect)': names the enum
    'QMenuPrivate::ScrollerTearOffItem::Type', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QMenuPrivate.drawScroller' has no cute function yet. Qt's 'void "
        "QMenuPrivate::drawScroller(QPainter *painter, "
        "ScrollerTearOffItem::Type type, const QRect &rect)': names the "
        "enum 'QMenuPrivate::ScrollerTearOffItem::Type', whose class cannot "
        "be named here.")

  @staticmethod
  def exec(*__, **_) -> Never:
    """
    Qt's 'QAction *QMenuPrivate::exec(const QPoint &p, QAction *action,
    PositionFunction positionFunction)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QMenuPrivate.exec' has no cute function yet. Qt's 'QAction "
        "*QMenuPrivate::exec(const QPoint &p, QAction *action, "
        "PositionFunction positionFunction)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def mouseEventTaken(*__, **_) -> Never:
    """
    Qt's 'bool QMenuPrivate::mouseEventTaken(QMouseEvent *a0)': leans on
    'QMenuPrivate::mouseDown', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMenuPrivate.mouseEventTaken' has no cute function yet. Qt's "
        "'bool QMenuPrivate::mouseEventTaken(QMouseEvent *a0)': leans on "
        "'QMenuPrivate::mouseDown', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def popup(*__, **_) -> Never:
    """
    Qt's 'void QMenuPrivate::popup(const QPoint &p, QAction *atAction,
    PositionFunction positionFunction)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QMenuPrivate.popup' has no cute function yet. Qt's 'void "
        "QMenuPrivate::popup(const QPoint &p, QAction *atAction, "
        "PositionFunction positionFunction)': takes a type Python has no "
        "way to hand over yet.")

  @staticmethod
  def scrollMenu(*__, **_) -> Never:
    """
    - Qt's 'void QMenuPrivate::scrollMenu(QMenuScroller::ScrollLocation
      location, bool active)': names the enum
      'QMenuPrivate::QMenuScroller::ScrollLocation', whose class cannot be
      named here.
    - Qt's 'void QMenuPrivate::scrollMenu(QMenuScroller::ScrollDirection
      direction, bool page, bool active)': names the enum
      'QMenuPrivate::QMenuScroller::ScrollDirection', whose class cannot be
      named here.
    - Qt's 'void QMenuPrivate::scrollMenu(QAction *action,
      QMenuScroller::ScrollLocation location, bool active)': names the enum
      'QMenuPrivate::QMenuScroller::ScrollLocation', whose class cannot be
      named here.
    """
    raise NotImplementedError(
        "'QMenuPrivate.scrollMenu' has no cute function yet. Qt's 'void "
        "QMenuPrivate::scrollMenu(QMenuScroller::ScrollLocation location, "
        "bool active)': names the enum "
        "'QMenuPrivate::QMenuScroller::ScrollLocation', whose class cannot "
        "be named here. Qt's 'void "
        "QMenuPrivate::scrollMenu(QMenuScroller::ScrollDirection direction, "
        "bool page, bool active)': names the enum "
        "'QMenuPrivate::QMenuScroller::ScrollDirection', whose class cannot "
        "be named here. Qt's 'void QMenuPrivate::scrollMenu(QAction "
        "*action, QMenuScroller::ScrollLocation location, bool active)': "
        "names the enum 'QMenuPrivate::QMenuScroller::ScrollLocation', "
        "whose class cannot be named here.")
