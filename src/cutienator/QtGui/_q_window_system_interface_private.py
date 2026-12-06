"""
QWindowSystemInterfacePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes made
#  here are lost, save 'toNativeTouchPoints', written by hand on 2026-12-06
#  and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QEventLoop, QList
from . import QWindowSystemInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPoint, QPointF, QRect, QUrl
  from . import QEventPoint, QInputDevice, QPointingDevice, QRegion, QScreen
  from . import QWindow, QWindowSystemEventHandler
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QWindow = WAIT['QWindow']
  QWindowSystemEventHandler = WAIT['QWindowSystemEventHandler']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowSystemInterfacePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWindowSystemInterfacePrivate: a plain Python object
  standing in front of one C++ QWindowSystemInterfacePrivate.

  C++ hands a QWindowSystemInterfacePrivate around as a copy, so every C++
  QWindowSystemInterfacePrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QWindowSystemInterfacePrivate that has a ritual and
  that Python can call so far, 10 names in all: 'windowSystemEventsQueued',
  'nonUserInputEventsQueued', 'getWindowSystemEvent',
  'getNonUserInputWindowSystemEvent', 'peekWindowSystemEvent',
  'removeWindowSystemEvent', 'fromNativeTouchPoints', 'toNativeTouchPoint',
  'installWindowSystemEventHandler', 'removeWindowSystemEventhandler'. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWindowSystemInterfacePrivate::~QWindowSystemInterfacePrivate()':
    the destructor: Python removes its C++ QWindowSystemInterfacePrivate by
    it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QWindowSystemInterfacePrivate is created at the first use, not by
    'QWindowSystemInterfacePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWindowSystemInterfacePrivate back gives a copy the
    ritual made for Python, in a new cute QWindowSystemInterfacePrivate.
  - Qt's template taking the type from the argument, 'toNativeTouchPoints',
    is written by hand: the type is that of the list given, a
    'QList[QEventPoint]', as C++ takes it, so 'toNativeTouchPoints(points,
    window)'. Each point goes through 'toNativeTouchPoint', as in Qt's
    template, and no ritual of its own is needed.
  """

  #  The enums Qt writes inside QWindowSystemInterfacePrivate, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class EventType(CuteNum):
    """
    The enum 'QWindowSystemInterfacePrivate::EventType' of Qt, with the 33
    names Qt gives in it.
    """

    UserInputEvent = Kee[int](256)
    Close = Kee[int](257)
    GeometryChange = Kee[int](2)
    Enter = Kee[int](259)
    Leave = Kee[int](260)
    FocusWindow = Kee[int](5)
    WindowStateChanged = Kee[int](6)
    Mouse = Kee[int](263)
    Wheel = Kee[int](265)
    Key = Kee[int](266)
    Touch = Kee[int](267)
    ScreenOrientation = Kee[int](12)
    ScreenGeometry = Kee[int](13)
    ScreenAvailableGeometry = Kee[int](14)
    ScreenLogicalDotsPerInch = Kee[int](15)
    ScreenRefreshRate = Kee[int](16)
    ThemeChange = Kee[int](17)
    Expose = Kee[int](18)
    FileOpen = Kee[int](275)
    Tablet = Kee[int](276)
    TabletEnterProximity = Kee[int](277)
    TabletLeaveProximity = Kee[int](278)
    PlatformPanel = Kee[int](279)
    ContextMenu = Kee[int](280)
    EnterWhatsThisMode = Kee[int](281)
    Gesture = Kee[int](282)
    ApplicationStateChanged = Kee[int](25)
    FlushEvents = Kee[int](32)
    WindowScreenChanged = Kee[int](33)
    SafeAreaMarginsChanged = Kee[int](34)
    ApplicationTermination = Kee[int](35)
    Paint = Kee[int](36)
    WindowDevicePixelRatioChanged = Kee[int](37)

  #  The classes Qt writes inside QWindowSystemInterfacePrivate, each a class
  #  in here as in C++.

  class ApplicationStateChangedEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent.

    C++ hands a QWindowSystemInterfacePrivate::ApplicationStateChangedEvent
    around as a copy, so every C++
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent that Python
    can read are attributes, 2 in all: 'newState', 'forcePropagate'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      ~ApplicationStateChangedEvent()': the destructor: Python removes its
      C++ QWindowSystemInterfacePrivate::ApplicationStateChangedEvent by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ApplicationStateChangedEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::ApplicationStateChangedEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent back gives
      a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ApplicationStateChangedEvent'

    #  What C++ makes a
    #  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent of,
    #  unasked, where a
    #  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent is taken
    #  makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('Qt.ApplicationState',)

    #  Qt's '~QWindowSystemInterfacePrivate::ApplicationStateChangedEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate28ApplicationStateChangedEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    newState = Field()
    forcePropagate = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @newState.GET
    def _getNewState(self) -> Qt.ApplicationState:
      """
      Reads Qt's data member 'Qt::ApplicationState
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::newState'.
      """
      #  reads the data member Qt::ApplicationState
      #      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      #      newState
      return Qt.ApplicationState(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate28ApplicationStateChan'
          'gedEvent8newState',
      ))

    @forcePropagate.GET
    def _getForcePropagate(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::forcePropagate'.
      """
      #  reads the data member bool
      #      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      #      forcePropagate
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate28ApplicationStateChan'
          'gedEvent14forcePropagate',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @newState.SET
    def _setNewState(self, value: Qt.ApplicationState) -> None:
      """
      Writes Qt's data member 'Qt::ApplicationState
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::newState'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.ApplicationState):
        raise TypeException('newState', value, Qt.ApplicationState)
      #  writes the data member Qt::ApplicationState
      #      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      #      newState
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate28ApplicationStateChan'
          'gedEvent8newState',
          value.value,
      )

    @forcePropagate.SET
    def _setForcePropagate(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::forcePropagate'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('forcePropagate', value, bool)
      #  writes the data member bool
      #      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      #      forcePropagate
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate28ApplicationStateChan'
          'gedEvent14forcePropagate',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ApplicationStateChangedEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::ApplicationStateChangedEvent
      made by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ApplicationStateChangedEvent(self)

    def __deepcopy__(self, memo: dict) -> ApplicationStateChangedEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ApplicationStateChangedEvent whole."""
      return QWindowSystemInterfacePrivate.ApplicationStateChangedEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(Qt.ApplicationState)
    @overload(Qt.ApplicationState, bool)
    def __init__(
        self,
        newState: Qt.ApplicationState,
        forcePropagate: bool = False,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      ApplicationStateChangedEvent(Qt::ApplicationState newState, bool
      forcePropagate)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-applicationstatechangedevent.html

      Parameters
      ----------

      newState : Qt.ApplicationState
        Passed on as its number.

      forcePropagate : bool
        Passed on as it is. May be left out, as in Qt: it is then False.
      """
      #  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      #      ApplicationStateChangedEvent(Qt::ApplicationState newState, bool
      #      forcePropagate)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ApplicationStateChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate28ApplicationStateCh'
              'angedEventC1EN2Qt16ApplicationStateEb',
              newState.value, forcePropagate,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ApplicationStateChangedEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      ApplicationStateChangedEvent(const
      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-applicationstatechangedevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ApplicationStateChangedEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ApplicationStateChangedEvent, which
        stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::
      #      ApplicationStateChangedEvent(const
      #      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent
      #      &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ApplicationStateChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate28ApplicationStateCh'
              'angedEventC1ERKS0_',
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

  class CloseEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::CloseEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::CloseEvent.

    C++ hands a QWindowSystemInterfacePrivate::CloseEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::CloseEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::CloseEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::CloseEvent that Python can read are
    attributes, 1 in all: 'window'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::CloseEvent::~CloseEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::CloseEvent by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::CloseEvent::window': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::CloseEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::CloseEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::CloseEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::CloseEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::CloseEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::CloseEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::CloseEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10CloseEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::CloseEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    window = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::CloseEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::CloseEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10CloseEvent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CloseEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::CloseEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::CloseEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.CloseEvent(self)

    def __deepcopy__(self, memo: dict) -> CloseEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::CloseEvent whole."""
      return QWindowSystemInterfacePrivate.CloseEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow)
    @overload(NoneType)
    def __init__(self, w: Optional[QWindow]) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::CloseEvent::CloseEvent(QWindow *w)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-closeevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QWindowSystemInterfacePrivate::CloseEvent::CloseEvent(QWindow *w)
      self._noteCreation(
          QWindowSystemInterfacePrivate.CloseEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10CloseEventC1EP7QWi'
              'ndow',
              self._addressOf(w),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.CloseEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::CloseEvent::CloseEvent(const
      QWindowSystemInterfacePrivate::CloseEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-closeevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.CloseEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::CloseEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::CloseEvent::CloseEvent(const
      #      QWindowSystemInterfacePrivate::CloseEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.CloseEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10CloseEventC1ERKS0_',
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

  class ContextMenuEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::ContextMenuEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::ContextMenuEvent.

    C++ hands a QWindowSystemInterfacePrivate::ContextMenuEvent around as a
    copy, so every C++ QWindowSystemInterfacePrivate::ContextMenuEvent behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::ContextMenuEvent yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QWindowSystemInterfacePrivate::ContextMenuEvent that Python can
    read are attributes, 5 in all: 'window', 'mouseTriggered', 'pos',
    'globalPos', 'modifiers'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterfacePrivate::ContextMenuEvent::~ContextMenuEvent()':
      the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::ContextMenuEvent by it, and has no other
      use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::ContextMenuEvent::window': a data member
      of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ContextMenuEvent is created at
      the first use, not by
      'QWindowSystemInterfacePrivate::ContextMenuEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::ContextMenuEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ContextMenuEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPoint = WAIT['QPoint']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ContextMenuEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::ContextMenuEvent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ContextMenuEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate16ContextMenuEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::ContextMenuEvent, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    window = Field()
    mouseTriggered = Field()
    pos = Field()
    globalPos = Field()
    modifiers = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::ContextMenuEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent6win'
          'dow',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @mouseTriggered.GET
    def _getMouseTriggered(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowSystemInterfacePrivate::ContextMenuEvent::mouseTriggered'.
      """
      #  reads the data member bool
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::mouseTriggered
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent14mo'
          'useTriggered',
      )

    @pos.GET
    def _getPos(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::ContextMenuEvent::pos' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::ContextMenuEvent. It keeps
      this object alive while it is held.
      """
      #  reads the data member QPoint
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::pos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent3pos',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    @globalPos.GET
    def _getGlobalPos(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::ContextMenuEvent::globalPos' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QWindowSystemInterfacePrivate::ContextMenuEvent. It
      keeps this object alive while it is held.
      """
      #  reads the data member QPoint
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::globalPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent9glo'
          'balPos',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    @modifiers.GET
    def _getModifiers(self) -> Qt.KeyboardModifiers:
      """
      Reads Qt's data member 'Qt::KeyboardModifiers
      QWindowSystemInterfacePrivate::ContextMenuEvent::modifiers'.
      """
      #  reads the data member Qt::KeyboardModifiers
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::modifiers
      return Qt.KeyboardModifiers(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16ContextMenuEvent9mod'
          'ifiers',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @mouseTriggered.SET
    def _setMouseTriggered(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowSystemInterfacePrivate::ContextMenuEvent::mouseTriggered'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('mouseTriggered', value, bool)
      #  writes the data member bool
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::mouseTriggered
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent14mo'
          'useTriggered',
          value,
      )

    @pos.SET
    def _setPos(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::ContextMenuEvent::pos'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('pos', value, QPoint)
      #  writes the data member QPoint
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::pos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent3pos',
          self._valueOf(value),
      )

    @globalPos.SET
    def _setGlobalPos(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::ContextMenuEvent::globalPos'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('globalPos', value, QPoint)
      #  writes the data member QPoint
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::globalPos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent9glo'
          'balPos',
          self._valueOf(value),
      )

    @modifiers.SET
    def _setModifiers(self, value: Qt.KeyboardModifiers) -> None:
      """
      Writes Qt's data member 'Qt::KeyboardModifiers
      QWindowSystemInterfacePrivate::ContextMenuEvent::modifiers'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.KeyboardModifiers):
        raise TypeException('modifiers', value, Qt.KeyboardModifiers)
      #  writes the data member Qt::KeyboardModifiers
      #      QWindowSystemInterfacePrivate::ContextMenuEvent::modifiers
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate16ContextMenuEvent9mod'
          'ifiers',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ContextMenuEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::ContextMenuEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::ContextMenuEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ContextMenuEvent(self)

    def __deepcopy__(self, memo: dict) -> ContextMenuEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ContextMenuEvent whole."""
      return QWindowSystemInterfacePrivate.ContextMenuEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, bool, QPoint, QPoint, Qt.KeyboardModifiers)
    @overload(NoneType, bool, QPoint, QPoint, Qt.KeyboardModifiers)
    def __init__(
        self,
        w: Optional[QWindow],
        mouseTriggered: bool,
        pos: QPoint,
        globalPos: QPoint,
        modifiers: Qt.KeyboardModifiers,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ContextMenuEvent::ContextMenuEvent(
      QWindow *w, bool mouseTriggered, const QPoint &pos, const QPoint
      &globalPos, Qt::KeyboardModifiers modifiers)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-contextmenuevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      mouseTriggered : bool
        Passed on as it is.

      pos : QPoint
        Passed on as a value: Qt reads the C++ QPoint, which stays Python's
        own.

      globalPos : QPoint
        Passed on as a value: Qt reads the C++ QPoint, which stays Python's
        own.

      modifiers : Qt.KeyboardModifiers
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::ContextMenuEvent::
      #      ContextMenuEvent(QWindow *w, bool mouseTriggered, const QPoint
      #      &pos, const QPoint &globalPos, Qt::KeyboardModifiers modifiers)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ContextMenuEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16ContextMenuEventC1'
              'EP7QWindowbRK6QPointS5_6QFlagsIN2Qt16KeyboardModifierEE',
              self._addressOf(w), mouseTriggered, self._valueOf(pos),
              self._valueOf(globalPos), modifiers.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ContextMenuEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ContextMenuEvent::ContextMenuEvent(
      const QWindowSystemInterfacePrivate::ContextMenuEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-contextmenuevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ContextMenuEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ContextMenuEvent, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::ContextMenuEvent::
      #      ContextMenuEvent(const
      #      QWindowSystemInterfacePrivate::ContextMenuEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ContextMenuEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16ContextMenuEventC1'
              'ERKS0_',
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

  class EnterEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::EnterEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::EnterEvent.

    C++ hands a QWindowSystemInterfacePrivate::EnterEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::EnterEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::EnterEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::EnterEvent that Python can read are
    attributes, 3 in all: 'enter', 'localPos', 'globalPos'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::EnterEvent::~EnterEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::EnterEvent by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::EnterEvent::enter': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::EnterEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::EnterEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::EnterEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::EnterEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPointF = WAIT['QPointF']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::EnterEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::EnterEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::EnterEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10EnterEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::EnterEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    enter = Field()
    localPos = Field()
    globalPos = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @enter.GET
    def _getEnter(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::EnterEvent::enter'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::EnterEvent::enter
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10EnterEvent5enter',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @localPos.GET
    def _getLocalPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::EnterEvent::localPos'.
      """
      #  reads the data member const QPointF
      #      QWindowSystemInterfacePrivate::EnterEvent::localPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10EnterEvent8localPos',
      )
      from ..QtCore import QPointF
      return QPointF._cuteOwning(address)

    @globalPos.GET
    def _getGlobalPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::EnterEvent::globalPos'.
      """
      #  reads the data member const QPointF
      #      QWindowSystemInterfacePrivate::EnterEvent::globalPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10EnterEvent9globalPos',
      )
      from ..QtCore import QPointF
      return QPointF._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> EnterEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::EnterEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::EnterEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.EnterEvent(self)

    def __deepcopy__(self, memo: dict) -> EnterEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::EnterEvent whole."""
      return QWindowSystemInterfacePrivate.EnterEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, QPointF, QPointF)
    @overload(NoneType, QPointF, QPointF)
    def __init__(
        self,
        enter: Optional[QWindow],
        local: QPointF,
        global_: QPointF,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::EnterEvent::EnterEvent(QWindow *enter,
      const QPointF &local, const QPointF &global)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-enterevent.html

      Parameters
      ----------

      enter : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      local : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      global_ : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::EnterEvent::EnterEvent(QWindow
      #      *enter, const QPointF &local, const QPointF &global)
      self._noteCreation(
          QWindowSystemInterfacePrivate.EnterEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10EnterEventC1EP7QWi'
              'ndowRK7QPointFS5_',
              self._addressOf(enter), self._valueOf(local, 'QPointF'),
              self._valueOf(global_, 'QPointF'),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.EnterEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::EnterEvent::EnterEvent(const
      QWindowSystemInterfacePrivate::EnterEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-enterevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.EnterEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::EnterEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::EnterEvent::EnterEvent(const
      #      QWindowSystemInterfacePrivate::EnterEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.EnterEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10EnterEventC1ERKS0_',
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

  class ExposeEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::ExposeEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::ExposeEvent.

    C++ hands a QWindowSystemInterfacePrivate::ExposeEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::ExposeEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::ExposeEvent yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QWindowSystemInterfacePrivate::ExposeEvent that Python can read are
    attributes, 3 in all: 'window', 'isExposed', 'region'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::ExposeEvent::~ExposeEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::ExposeEvent by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::ExposeEvent::window': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ExposeEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::ExposeEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::ExposeEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ExposeEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRegion = WAIT['QRegion']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ExposeEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::ExposeEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ExposeEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate11ExposeEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::ExposeEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    window = Field()
    isExposed = Field()
    region = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::ExposeEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::ExposeEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11ExposeEvent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @isExposed.GET
    def _getIsExposed(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowSystemInterfacePrivate::ExposeEvent::isExposed'.
      """
      #  reads the data member bool
      #      QWindowSystemInterfacePrivate::ExposeEvent::isExposed
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11ExposeEvent9isExpose'
          'd',
      )

    @region.GET
    def _getRegion(self) -> QRegion:
      """
      Reads Qt's data member 'QRegion
      QWindowSystemInterfacePrivate::ExposeEvent::region' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::ExposeEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRegion
      #      QWindowSystemInterfacePrivate::ExposeEvent::region
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11ExposeEvent6region',
      )
      from . import QRegion
      return QRegion._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @isExposed.SET
    def _setIsExposed(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowSystemInterfacePrivate::ExposeEvent::isExposed'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isExposed', value, bool)
      #  writes the data member bool
      #      QWindowSystemInterfacePrivate::ExposeEvent::isExposed
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11ExposeEvent9isExpose'
          'd',
          value,
      )

    @region.SET
    def _setRegion(self, value: QRegion) -> None:
      """
      Writes Qt's data member 'QRegion
      QWindowSystemInterfacePrivate::ExposeEvent::region'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QRegion
      if not isinstance(value, QRegion):
        raise TypeException('region', value, QRegion)
      #  writes the data member QRegion
      #      QWindowSystemInterfacePrivate::ExposeEvent::region
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11ExposeEvent6region',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExposeEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::ExposeEvent made by Qt's
      copy constructor: a C++ QWindowSystemInterfacePrivate::ExposeEvent of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ExposeEvent(self)

    def __deepcopy__(self, memo: dict) -> ExposeEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ExposeEvent whole."""
      return QWindowSystemInterfacePrivate.ExposeEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, QRegion)
    @overload(NoneType, QRegion)
    def __init__(self, window: Optional[QWindow], region: QRegion) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ExposeEvent::ExposeEvent(QWindow
      *window, const QRegion &region)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-exposeevent.html

      Parameters
      ----------

      window : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      region : QRegion
        Passed on as a value: Qt reads the C++ QRegion, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::ExposeEvent::ExposeEvent(QWindow
      #      *window, const QRegion &region)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ExposeEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate11ExposeEventC1EP7QW'
              'indowRK7QRegion',
              self._addressOf(window), self._valueOf(region),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ExposeEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ExposeEvent::ExposeEvent(const
      QWindowSystemInterfacePrivate::ExposeEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-exposeevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ExposeEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ExposeEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::ExposeEvent::ExposeEvent(const
      #      QWindowSystemInterfacePrivate::ExposeEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ExposeEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate11ExposeEventC1ERKS0'
              '_',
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

  class FileOpenEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::FileOpenEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::FileOpenEvent.

    C++ hands a QWindowSystemInterfacePrivate::FileOpenEvent around as a
    copy, so every C++ QWindowSystemInterfacePrivate::FileOpenEvent behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::FileOpenEvent yet. It
    can be made from Python, in 3 ways; see '__init__'. The data members of
    Qt's QWindowSystemInterfacePrivate::FileOpenEvent that Python can read
    are attributes, 1 in all: 'url'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::FileOpenEvent::~FileOpenEvent()':
      the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::FileOpenEvent by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::FileOpenEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::FileOpenEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::FileOpenEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::FileOpenEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QUrl = WAIT['QUrl']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::FileOpenEvent'

    #  What C++ makes a QWindowSystemInterfacePrivate::FileOpenEvent of,
    #  unasked, where a QWindowSystemInterfacePrivate::FileOpenEvent is
    #  taken: the one argument of each constructor Qt does not declare
    #  'explicit'. A call given one of these where a
    #  QWindowSystemInterfacePrivate::FileOpenEvent is taken makes one of it;
    #  see 'CuteSpace'.
    __implicit_from__ = ('str', 'QUrl',)

    #  Qt's '~QWindowSystemInterfacePrivate::FileOpenEvent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::FileOpenEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::FileOpenEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    url = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @url.GET
    def _getUrl(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl
      QWindowSystemInterfacePrivate::FileOpenEvent::url' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::FileOpenEvent. It keeps
      this object alive while it is held.
      """
      #  reads the data member QUrl
      #      QWindowSystemInterfacePrivate::FileOpenEvent::url
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate13FileOpenEvent3url',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @url.SET
    def _setUrl(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl
      QWindowSystemInterfacePrivate::FileOpenEvent::url'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('url', value, QUrl)
      #  writes the data member QUrl
      #      QWindowSystemInterfacePrivate::FileOpenEvent::url
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate13FileOpenEvent3url',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FileOpenEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::FileOpenEvent made by Qt's
      copy constructor: a C++ QWindowSystemInterfacePrivate::FileOpenEvent of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.FileOpenEvent(self)

    def __deepcopy__(self, memo: dict) -> FileOpenEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::FileOpenEvent whole."""
      return QWindowSystemInterfacePrivate.FileOpenEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(str)
    def __init__(self, fileName: str) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const
      QString &fileName)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-fileopenevent.html

      Parameters
      ----------

      fileName : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const
      #      QString &fileName)
      self._noteCreation(
          QWindowSystemInterfacePrivate.FileOpenEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventC1ERK'
              '7QString',
              fileName,
          ))

    @overload(QUrl)
    def __init__(self, url: QUrl) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const QUrl
      &url)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-fileopenevent.html

      Parameters
      ----------

      url : QUrl
        Passed on as a value: Qt reads the C++ QUrl, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const
      #      QUrl &url)
      self._noteCreation(
          QWindowSystemInterfacePrivate.FileOpenEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventC1ERK'
              '4QUrl',
              self._valueOf(url),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.FileOpenEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const
      QWindowSystemInterfacePrivate::FileOpenEvent &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-fileopenevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.FileOpenEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::FileOpenEvent, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::FileOpenEvent::FileOpenEvent(const
      #      QWindowSystemInterfacePrivate::FileOpenEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.FileOpenEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate13FileOpenEventC1ERK'
              'S0_',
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

  class FlushEventsEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::FlushEventsEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::FlushEventsEvent.

    C++ hands a QWindowSystemInterfacePrivate::FlushEventsEvent around as a
    copy, so every C++ QWindowSystemInterfacePrivate::FlushEventsEvent behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::FlushEventsEvent yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QWindowSystemInterfacePrivate::FlushEventsEvent that Python can
    read are attributes, 1 in all: 'flags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterfacePrivate::FlushEventsEvent::~FlushEventsEvent()':
      the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::FlushEventsEvent by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::FlushEventsEvent is created at
      the first use, not by
      'QWindowSystemInterfacePrivate::FlushEventsEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::FlushEventsEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::FlushEventsEvent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::FlushEventsEvent'

    #  What C++ makes a QWindowSystemInterfacePrivate::FlushEventsEvent of,
    #  unasked, where a QWindowSystemInterfacePrivate::FlushEventsEvent is
    #  taken: the one argument of each constructor Qt does not declare
    #  'explicit'. A call given one of these where a
    #  QWindowSystemInterfacePrivate::FlushEventsEvent is taken makes one of
    #  it; see 'CuteSpace'.
    __implicit_from__ = ('QEventLoop.ProcessEventsFlag',)

    #  Qt's '~QWindowSystemInterfacePrivate::FlushEventsEvent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::FlushEventsEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate16FlushEventsEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::FlushEventsEvent, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.GET
    def _getFlags(self) -> QEventLoop.ProcessEventsFlags:
      """
      Reads Qt's data member 'QEventLoop::ProcessEventsFlags
      QWindowSystemInterfacePrivate::FlushEventsEvent::flags'.
      """
      #  reads the data member QEventLoop::ProcessEventsFlags
      #      QWindowSystemInterfacePrivate::FlushEventsEvent::flags
      return QEventLoop.ProcessEventsFlags(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16FlushEventsEvent5fla'
          'gs',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.SET
    def _setFlags(self, value: QEventLoop.ProcessEventsFlags) -> None:
      """
      Writes Qt's data member 'QEventLoop::ProcessEventsFlags
      QWindowSystemInterfacePrivate::FlushEventsEvent::flags'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QEventLoop.ProcessEventsFlags):
        raise TypeException('flags', value, QEventLoop.ProcessEventsFlags)
      #  writes the data member QEventLoop::ProcessEventsFlags
      #      QWindowSystemInterfacePrivate::FlushEventsEvent::flags
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate16FlushEventsEvent5fla'
          'gs',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FlushEventsEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::FlushEventsEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::FlushEventsEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.FlushEventsEvent(self)

    def __deepcopy__(self, memo: dict) -> FlushEventsEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::FlushEventsEvent whole."""
      return QWindowSystemInterfacePrivate.FlushEventsEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QEventLoop.ProcessEventsFlags)
    def __init__(
        self,
        f: QEventLoop.ProcessEventsFlags = (
            QEventLoop.ProcessEventsFlags.AllEvents),
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::FlushEventsEvent::FlushEventsEvent(
      QEventLoop::ProcessEventsFlags f)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-flusheventsevent.html

      Parameters
      ----------

      f : QEventLoop.ProcessEventsFlags
        Passed on as its number. May be left out, as in Qt: it is then
        QEventLoop.ProcessEventsFlags.AllEvents.
      """
      #  QWindowSystemInterfacePrivate::FlushEventsEvent::
      #      FlushEventsEvent(QEventLoop::ProcessEventsFlags f)
      self._noteCreation(
          QWindowSystemInterfacePrivate.FlushEventsEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16FlushEventsEventC1'
              'E6QFlagsIN10QEventLoop17ProcessEventsFlagEE',
              f.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.FlushEventsEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::FlushEventsEvent::FlushEventsEvent(
      const QWindowSystemInterfacePrivate::FlushEventsEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-flusheventsevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.FlushEventsEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::FlushEventsEvent, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::FlushEventsEvent::
      #      FlushEventsEvent(const
      #      QWindowSystemInterfacePrivate::FlushEventsEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.FlushEventsEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16FlushEventsEventC1'
              'ERKS0_',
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

  class FocusWindowEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::FocusWindowEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::FocusWindowEvent.

    C++ hands a QWindowSystemInterfacePrivate::FocusWindowEvent around as a
    copy, so every C++ QWindowSystemInterfacePrivate::FocusWindowEvent behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::FocusWindowEvent yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QWindowSystemInterfacePrivate::FocusWindowEvent that Python can
    read are attributes, 2 in all: 'focused', 'reason'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterfacePrivate::FocusWindowEvent::~FocusWindowEvent()':
      the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::FocusWindowEvent by it, and has no other
      use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::FocusWindowEvent::focused': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::FocusWindowEvent is created at
      the first use, not by
      'QWindowSystemInterfacePrivate::FocusWindowEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::FocusWindowEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::FocusWindowEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::FocusWindowEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::FocusWindowEvent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::FocusWindowEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate16FocusWindowEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::FocusWindowEvent, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    focused = Field()
    reason = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @focused.GET
    def _getFocused(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::FocusWindowEvent::focused'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::FocusWindowEvent::focused
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16FocusWindowEvent7foc'
          'used',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @reason.GET
    def _getReason(self) -> Qt.FocusReason:
      """
      Reads Qt's data member 'Qt::FocusReason
      QWindowSystemInterfacePrivate::FocusWindowEvent::reason'.
      """
      #  reads the data member Qt::FocusReason
      #      QWindowSystemInterfacePrivate::FocusWindowEvent::reason
      return Qt.FocusReason(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate16FocusWindowEvent6rea'
          'son',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @reason.SET
    def _setReason(self, value: Qt.FocusReason) -> None:
      """
      Writes Qt's data member 'Qt::FocusReason
      QWindowSystemInterfacePrivate::FocusWindowEvent::reason'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.FocusReason):
        raise TypeException('reason', value, Qt.FocusReason)
      #  writes the data member Qt::FocusReason
      #      QWindowSystemInterfacePrivate::FocusWindowEvent::reason
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate16FocusWindowEvent6rea'
          'son',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FocusWindowEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::FocusWindowEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::FocusWindowEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.FocusWindowEvent(self)

    def __deepcopy__(self, memo: dict) -> FocusWindowEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::FocusWindowEvent whole."""
      return QWindowSystemInterfacePrivate.FocusWindowEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, Qt.FocusReason)
    @overload(NoneType, Qt.FocusReason)
    def __init__(
        self,
        focusedWindow: Optional[QWindow],
        r: Qt.FocusReason,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::FocusWindowEvent::FocusWindowEvent(
      QWindow *focusedWindow, Qt::FocusReason r)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-focuswindowevent.html

      Parameters
      ----------

      focusedWindow : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      r : Qt.FocusReason
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::FocusWindowEvent::
      #      FocusWindowEvent(QWindow *focusedWindow, Qt::FocusReason r)
      self._noteCreation(
          QWindowSystemInterfacePrivate.FocusWindowEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16FocusWindowEventC1'
              'EP7QWindowN2Qt11FocusReasonE',
              self._addressOf(focusedWindow), r.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.FocusWindowEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::FocusWindowEvent::FocusWindowEvent(
      const QWindowSystemInterfacePrivate::FocusWindowEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-focuswindowevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.FocusWindowEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::FocusWindowEvent, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::FocusWindowEvent::
      #      FocusWindowEvent(const
      #      QWindowSystemInterfacePrivate::FocusWindowEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.FocusWindowEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16FocusWindowEventC1'
              'ERKS0_',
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

  class GeometryChangeEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::GeometryChangeEvent:
    a plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::GeometryChangeEvent.

    C++ hands a QWindowSystemInterfacePrivate::GeometryChangeEvent around as
    a copy, so every C++ QWindowSystemInterfacePrivate::GeometryChangeEvent
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::GeometryChangeEvent
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QWindowSystemInterfacePrivate::GeometryChangeEvent that
    Python can read are attributes, 3 in all: 'window', 'requestedGeometry',
    'newGeometry'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::GeometryChangeEvent::
      ~GeometryChangeEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::GeometryChangeEvent by it, and has no
      other use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::GeometryChangeEvent::window': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::GeometryChangeEvent is created
      at the first use, not by
      'QWindowSystemInterfacePrivate::GeometryChangeEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::GeometryChangeEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::GeometryChangeEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRect = WAIT['QRect']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::GeometryChangeEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::GeometryChangeEvent()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::GeometryChangeEvent behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate19GeometryChangeEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::GeometryChangeEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    window = Field()
    requestedGeometry = Field()
    newGeometry = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::GeometryChangeEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::GeometryChangeEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate19GeometryChangeEvent6'
          'window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @requestedGeometry.GET
    def _getRequestedGeometry(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QWindowSystemInterfacePrivate::GeometryChangeEvent::requestedGeometry'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QWindowSystemInterfacePrivate::GeometryChangeEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRect
      #      QWindowSystemInterfacePrivate::GeometryChangeEvent::
      #      requestedGeometry
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate19GeometryChangeEvent1'
          '7requestedGeometry',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @newGeometry.GET
    def _getNewGeometry(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QWindowSystemInterfacePrivate::GeometryChangeEvent::newGeometry' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QWindowSystemInterfacePrivate::GeometryChangeEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRect
      #      QWindowSystemInterfacePrivate::GeometryChangeEvent::newGeometry
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate19GeometryChangeEvent1'
          '1newGeometry',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @requestedGeometry.SET
    def _setRequestedGeometry(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QWindowSystemInterfacePrivate::GeometryChangeEvent::requestedGeometry'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('requestedGeometry', value, QRect)
      #  writes the data member QRect
      #      QWindowSystemInterfacePrivate::GeometryChangeEvent::
      #      requestedGeometry
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate19GeometryChangeEvent1'
          '7requestedGeometry',
          self._valueOf(value),
      )

    @newGeometry.SET
    def _setNewGeometry(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QWindowSystemInterfacePrivate::GeometryChangeEvent::newGeometry'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('newGeometry', value, QRect)
      #  writes the data member QRect
      #      QWindowSystemInterfacePrivate::GeometryChangeEvent::newGeometry
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate19GeometryChangeEvent1'
          '1newGeometry',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GeometryChangeEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::GeometryChangeEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::GeometryChangeEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.GeometryChangeEvent(self)

    def __deepcopy__(self, memo: dict) -> GeometryChangeEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::GeometryChangeEvent whole."""
      return QWindowSystemInterfacePrivate.GeometryChangeEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, QRect, QRect)
    @overload(NoneType, QRect, QRect)
    def __init__(
        self,
        window: Optional[QWindow],
        requestedGeometry: QRect,
        newGeometry: QRect,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::GeometryChangeEvent::
      GeometryChangeEvent(QWindow *window, QRect requestedGeometry, QRect
      newGeometry)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-geometrychangeevent.html

      Parameters
      ----------

      window : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      requestedGeometry : QRect
        Passed on as a value: Qt reads the C++ QRect, which stays Python's
        own.

      newGeometry : QRect
        Passed on as a value: Qt reads the C++ QRect, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::GeometryChangeEvent::
      #      GeometryChangeEvent(QWindow *window, QRect requestedGeometry,
      #      QRect newGeometry)
      self._noteCreation(
          QWindowSystemInterfacePrivate.GeometryChangeEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate19GeometryChangeEven'
              'tC1EP7QWindow5QRectS3_',
              self._addressOf(window), self._valueOf(requestedGeometry),
              self._valueOf(newGeometry),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.GeometryChangeEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::GeometryChangeEvent::
      GeometryChangeEvent(const
      QWindowSystemInterfacePrivate::GeometryChangeEvent &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-geometrychangeevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.GeometryChangeEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::GeometryChangeEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::GeometryChangeEvent::
      #      GeometryChangeEvent(const
      #      QWindowSystemInterfacePrivate::GeometryChangeEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.GeometryChangeEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate19GeometryChangeEven'
              'tC1ERKS0_',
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

  class GestureEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::GestureEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::GestureEvent.

    C++ hands a QWindowSystemInterfacePrivate::GestureEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::GestureEvent behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::GestureEvent yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QWindowSystemInterfacePrivate::GestureEvent that Python can read are
    attributes, 8 in all: 'type', 'pos', 'globalPos', 'delta', 'fingerCount',
    'realValue', 'sequenceId', 'intValue'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::GestureEvent::~GestureEvent()':
      the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::GestureEvent by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::GestureEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::GestureEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::GestureEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::GestureEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPointF = WAIT['QPointF']
      QPointingDevice = WAIT['QPointingDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::GestureEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::GestureEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::GestureEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate12GestureEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::GestureEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    type = Field()
    pos = Field()
    globalPos = Field()
    delta = Field()
    fingerCount = Field()
    realValue = Field()
    sequenceId = Field()
    intValue = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Qt.NativeGestureType:
      """
      Reads Qt's data member 'Qt::NativeGestureType
      QWindowSystemInterfacePrivate::GestureEvent::type'.
      """
      #  reads the data member Qt::NativeGestureType
      #      QWindowSystemInterfacePrivate::GestureEvent::type
      return Qt.NativeGestureType(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent4type',
      ))

    @pos.GET
    def _getPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::GestureEvent::pos' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::GestureEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::GestureEvent::pos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent3pos',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @globalPos.GET
    def _getGlobalPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::GestureEvent::globalPos' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::GestureEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::GestureEvent::globalPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent9globalP'
          'os',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @delta.GET
    def _getDelta(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::GestureEvent::delta' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::GestureEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::GestureEvent::delta
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent5delta',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @fingerCount.GET
    def _getFingerCount(self) -> int:
      """
      Reads Qt's data member 'int
      QWindowSystemInterfacePrivate::GestureEvent::fingerCount'.
      """
      #  reads the data member int
      #      QWindowSystemInterfacePrivate::GestureEvent::fingerCount
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent11finger'
          'Count',
      )

    @realValue.GET
    def _getRealValue(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::GestureEvent::realValue'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::GestureEvent::realValue
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent9realVal'
          'ue',
      )

    @sequenceId.GET
    def _getSequenceId(self) -> int:
      """
      Reads Qt's data member 'ulong
      QWindowSystemInterfacePrivate::GestureEvent::sequenceId'.
      """
      #  reads the data member ulong
      #      QWindowSystemInterfacePrivate::GestureEvent::sequenceId
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent10sequen'
          'ceId',
      )

    @intValue.GET
    def _getIntValue(self) -> int:
      """
      Reads Qt's data member 'quint64
      QWindowSystemInterfacePrivate::GestureEvent::intValue'.
      """
      #  reads the data member quint64
      #      QWindowSystemInterfacePrivate::GestureEvent::intValue
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate12GestureEvent8intValu'
          'e',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Qt.NativeGestureType) -> None:
      """
      Writes Qt's data member 'Qt::NativeGestureType
      QWindowSystemInterfacePrivate::GestureEvent::type'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.NativeGestureType):
        raise TypeException('type', value, Qt.NativeGestureType)
      #  writes the data member Qt::NativeGestureType
      #      QWindowSystemInterfacePrivate::GestureEvent::type
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent4type',
          value.value,
      )

    @pos.SET
    def _setPos(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::GestureEvent::pos'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('pos', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::GestureEvent::pos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent3pos',
          self._valueOf(value, 'QPointF'),
      )

    @globalPos.SET
    def _setGlobalPos(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::GestureEvent::globalPos'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('globalPos', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::GestureEvent::globalPos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent9globalP'
          'os',
          self._valueOf(value, 'QPointF'),
      )

    @delta.SET
    def _setDelta(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::GestureEvent::delta'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('delta', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::GestureEvent::delta
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent5delta',
          self._valueOf(value, 'QPointF'),
      )

    @fingerCount.SET
    def _setFingerCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QWindowSystemInterfacePrivate::GestureEvent::fingerCount'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fingerCount', value, int)
      #  writes the data member int
      #      QWindowSystemInterfacePrivate::GestureEvent::fingerCount
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent11finger'
          'Count',
          value,
      )

    @realValue.SET
    def _setRealValue(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::GestureEvent::realValue'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('realValue', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::GestureEvent::realValue
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent9realVal'
          'ue',
          value,
      )

    @sequenceId.SET
    def _setSequenceId(self, value: int) -> None:
      """
      Writes Qt's data member 'ulong
      QWindowSystemInterfacePrivate::GestureEvent::sequenceId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sequenceId', value, int)
      #  writes the data member ulong
      #      QWindowSystemInterfacePrivate::GestureEvent::sequenceId
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent10sequen'
          'ceId',
          value,
      )

    @intValue.SET
    def _setIntValue(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QWindowSystemInterfacePrivate::GestureEvent::intValue'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('intValue', value, int)
      #  writes the data member quint64
      #      QWindowSystemInterfacePrivate::GestureEvent::intValue
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate12GestureEvent8intValu'
          'e',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> GestureEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::GestureEvent made by Qt's
      copy constructor: a C++ QWindowSystemInterfacePrivate::GestureEvent of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.GestureEvent(self)

    def __deepcopy__(self, memo: dict) -> GestureEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::GestureEvent whole."""
      return QWindowSystemInterfacePrivate.GestureEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(
        QWindow, int, Qt.NativeGestureType, QPointingDevice, int, QPointF,
        QPointF, float, QPointF,
    )
    @overload(
        QWindow, int, Qt.NativeGestureType, NoneType, int, QPointF, QPointF,
        float, QPointF,
    )
    @overload(
        NoneType, int, Qt.NativeGestureType, QPointingDevice, int, QPointF,
        QPointF, float, QPointF,
    )
    @overload(
        NoneType, int, Qt.NativeGestureType, NoneType, int, QPointF, QPointF,
        float, QPointF,
    )
    def __init__(
        self,
        window: Optional[QWindow],
        time: int,
        type: Qt.NativeGestureType,
        dev: Optional[QPointingDevice],
        fingerCount: int,
        pos: QPointF,
        globalPos: QPointF,
        realValue: float,
        delta: QPointF,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::GestureEvent::GestureEvent(QWindow
      *window, ulong time, Qt::NativeGestureType type, const QPointingDevice
      *dev, int fingerCount, QPointF pos, QPointF globalPos, qreal realValue,
      QPointF delta)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-gestureevent.html

      Parameters
      ----------

      window : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      type : Qt.NativeGestureType
        Passed on as its number.

      dev : Optional[QPointingDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      fingerCount : int
        Passed on as it is.

      pos : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      globalPos : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      realValue : float
        Passed on as it is.

      delta : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::GestureEvent::GestureEvent(QWindow
      #      *window, ulong time, Qt::NativeGestureType type, const
      #      QPointingDevice *dev, int fingerCount, QPointF pos, QPointF
      #      globalPos, qreal realValue, QPointF delta)
      self._noteCreation(
          QWindowSystemInterfacePrivate.GestureEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate12GestureEventC1EP7Q'
              'WindowmN2Qt17NativeGestureTypeEPK15QPointingDevicei7QPointFS'
              '8_dS8_',
              self._addressOf(window), time, type.value,
              self._addressOf(dev), fingerCount, self._valueOf(pos,
              'QPointF'), self._valueOf(globalPos, 'QPointF'), realValue,
              self._valueOf(delta, 'QPointF'),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.GestureEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::GestureEvent::GestureEvent(const
      QWindowSystemInterfacePrivate::GestureEvent &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-gestureevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.GestureEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::GestureEvent, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::GestureEvent::GestureEvent(const
      #      QWindowSystemInterfacePrivate::GestureEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.GestureEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate12GestureEventC1ERKS'
              '0_',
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

  class InputEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::InputEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::InputEvent.

    C++ hands a QWindowSystemInterfacePrivate::InputEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::InputEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::InputEvent yet. It can
    be made from Python, in 1 way; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::InputEvent that Python can read are
    attributes, 2 in all: 'modifiers', 'device'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::InputEvent::InputEvent(QWindow *w,
      ulong time, EventType t, Qt::KeyboardModifiers mods, const QInputDevice
      *dev)': names the enum 'QWindowSystemInterfacePrivate::EventType',
      whose class cannot be named here.
    - Qt's 'QWindowSystemInterfacePrivate::InputEvent::~InputEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::InputEvent by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::InputEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::InputEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::InputEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::InputEvent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::InputEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::InputEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::InputEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10InputEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::InputEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    modifiers = Field()
    device = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @modifiers.GET
    def _getModifiers(self) -> Qt.KeyboardModifiers:
      """
      Reads Qt's data member 'Qt::KeyboardModifiers
      QWindowSystemInterfacePrivate::InputEvent::modifiers'.
      """
      #  reads the data member Qt::KeyboardModifiers
      #      QWindowSystemInterfacePrivate::InputEvent::modifiers
      return Qt.KeyboardModifiers(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10InputEvent9modifiers',
      ))

    @device.GET
    def _getDevice(self) -> Optional[QInputDevice]:
      """
      Reads Qt's data member 'const QInputDevice *
      QWindowSystemInterfacePrivate::InputEvent::device'.
      """
      #  reads the data member const QInputDevice *
      #      QWindowSystemInterfacePrivate::InputEvent::device
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10InputEvent6device',
      )
      from . import QInputDevice
      return QInputDevice._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @modifiers.SET
    def _setModifiers(self, value: Qt.KeyboardModifiers) -> None:
      """
      Writes Qt's data member 'Qt::KeyboardModifiers
      QWindowSystemInterfacePrivate::InputEvent::modifiers'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.KeyboardModifiers):
        raise TypeException('modifiers', value, Qt.KeyboardModifiers)
      #  writes the data member Qt::KeyboardModifiers
      #      QWindowSystemInterfacePrivate::InputEvent::modifiers
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10InputEvent9modifiers',
          value.value,
      )

    @device.SET
    def _setDevice(self, value: QInputDevice) -> None:
      """
      Writes Qt's data member 'const QInputDevice *
      QWindowSystemInterfacePrivate::InputEvent::device'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QInputDevice
      if not isinstance(value, (QInputDevice, NoneType)):
        raise TypeException('device', value, QInputDevice, NoneType)
      #  writes the data member const QInputDevice *
      #      QWindowSystemInterfacePrivate::InputEvent::device
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10InputEvent6device',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> InputEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::InputEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::InputEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.InputEvent(self)

    def __deepcopy__(self, memo: dict) -> InputEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::InputEvent whole."""
      return QWindowSystemInterfacePrivate.InputEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.InputEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::InputEvent::InputEvent(const
      QWindowSystemInterfacePrivate::InputEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-inputevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.InputEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::InputEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::InputEvent::InputEvent(const
      #      QWindowSystemInterfacePrivate::InputEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.InputEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10InputEventC1ERKS0_',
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

  class KeyEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::KeyEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::KeyEvent.

    C++ hands a QWindowSystemInterfacePrivate::KeyEvent around as a copy, so
    every C++ QWindowSystemInterfacePrivate::KeyEvent behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::KeyEvent yet. It can
    be made from Python, in 3 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::KeyEvent that Python can read are
    attributes, 9 in all: 'source', 'key', 'unicode', 'repeat',
    'repeatCount', 'keyType', 'nativeScanCode', 'nativeVirtualKey',
    'nativeModifiers'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::KeyEvent::~KeyEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::KeyEvent by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::KeyEvent is created at the first
      use, not by 'QWindowSystemInterfacePrivate::KeyEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::KeyEvent back gives
      a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::KeyEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QInputDevice = WAIT['QInputDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::KeyEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::KeyEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::KeyEvent behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate8KeyEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::KeyEvent, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    source = Field()
    key = Field()
    unicode = Field()
    repeat = Field()
    repeatCount = Field()
    keyType = Field()
    nativeScanCode = Field()
    nativeVirtualKey = Field()
    nativeModifiers = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @source.GET
    def _getSource(self) -> Optional[QInputDevice]:
      """
      Reads Qt's data member 'const QInputDevice *
      QWindowSystemInterfacePrivate::KeyEvent::source'.
      """
      #  reads the data member const QInputDevice *
      #      QWindowSystemInterfacePrivate::KeyEvent::source
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent6source',
      )
      from . import QInputDevice
      return QInputDevice._cuteAt(address)

    @key.GET
    def _getKey(self) -> int:
      """
      Reads Qt's data member 'int
      QWindowSystemInterfacePrivate::KeyEvent::key'.
      """
      #  reads the data member int
      #      QWindowSystemInterfacePrivate::KeyEvent::key
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent3key',
      )

    @unicode.GET
    def _getUnicode(self) -> str:
      """
      Reads Qt's data member 'QString
      QWindowSystemInterfacePrivate::KeyEvent::unicode'.
      """
      #  reads the data member QString
      #      QWindowSystemInterfacePrivate::KeyEvent::unicode
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent7unicode',
      )

    @repeat.GET
    def _getRepeat(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowSystemInterfacePrivate::KeyEvent::repeat'.
      """
      #  reads the data member bool
      #      QWindowSystemInterfacePrivate::KeyEvent::repeat
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent6repeat',
      )

    @repeatCount.GET
    def _getRepeatCount(self) -> int:
      """
      Reads Qt's data member 'ushort
      QWindowSystemInterfacePrivate::KeyEvent::repeatCount'.
      """
      #  reads the data member ushort
      #      QWindowSystemInterfacePrivate::KeyEvent::repeatCount
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent11repeatCount',
      )

    @keyType.GET
    def _getKeyType(self) -> QEvent.Type:
      """
      Reads Qt's data member 'QEvent::Type
      QWindowSystemInterfacePrivate::KeyEvent::keyType'.
      """
      #  reads the data member QEvent::Type
      #      QWindowSystemInterfacePrivate::KeyEvent::keyType
      return QEvent.Type(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent7keyType',
      ))

    @nativeScanCode.GET
    def _getNativeScanCode(self) -> int:
      """
      Reads Qt's data member 'quint32
      QWindowSystemInterfacePrivate::KeyEvent::nativeScanCode'.
      """
      #  reads the data member quint32
      #      QWindowSystemInterfacePrivate::KeyEvent::nativeScanCode
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent14nativeScanC'
          'ode',
      )

    @nativeVirtualKey.GET
    def _getNativeVirtualKey(self) -> int:
      """
      Reads Qt's data member 'quint32
      QWindowSystemInterfacePrivate::KeyEvent::nativeVirtualKey'.
      """
      #  reads the data member quint32
      #      QWindowSystemInterfacePrivate::KeyEvent::nativeVirtualKey
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent16nativeVirtu'
          'alKey',
      )

    @nativeModifiers.GET
    def _getNativeModifiers(self) -> int:
      """
      Reads Qt's data member 'quint32
      QWindowSystemInterfacePrivate::KeyEvent::nativeModifiers'.
      """
      #  reads the data member quint32
      #      QWindowSystemInterfacePrivate::KeyEvent::nativeModifiers
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate8KeyEvent15nativeModif'
          'iers',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @source.SET
    def _setSource(self, value: QInputDevice) -> None:
      """
      Writes Qt's data member 'const QInputDevice *
      QWindowSystemInterfacePrivate::KeyEvent::source'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QInputDevice
      if not isinstance(value, (QInputDevice, NoneType)):
        raise TypeException('source', value, QInputDevice, NoneType)
      #  writes the data member const QInputDevice *
      #      QWindowSystemInterfacePrivate::KeyEvent::source
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent6source',
          self._addressOf(value),
      )

    @key.SET
    def _setKey(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QWindowSystemInterfacePrivate::KeyEvent::key'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('key', value, int)
      #  writes the data member int
      #      QWindowSystemInterfacePrivate::KeyEvent::key
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent3key', value,
      )

    @unicode.SET
    def _setUnicode(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QWindowSystemInterfacePrivate::KeyEvent::unicode'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('unicode', value, str)
      #  writes the data member QString
      #      QWindowSystemInterfacePrivate::KeyEvent::unicode
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent7unicode',
          value,
      )

    @repeat.SET
    def _setRepeat(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowSystemInterfacePrivate::KeyEvent::repeat'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('repeat', value, bool)
      #  writes the data member bool
      #      QWindowSystemInterfacePrivate::KeyEvent::repeat
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent6repeat',
          value,
      )

    @repeatCount.SET
    def _setRepeatCount(self, value: int) -> None:
      """
      Writes Qt's data member 'ushort
      QWindowSystemInterfacePrivate::KeyEvent::repeatCount'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('repeatCount', value, int)
      #  writes the data member ushort
      #      QWindowSystemInterfacePrivate::KeyEvent::repeatCount
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent11repeatCount',
          value,
      )

    @keyType.SET
    def _setKeyType(self, value: QEvent.Type) -> None:
      """
      Writes Qt's data member 'QEvent::Type
      QWindowSystemInterfacePrivate::KeyEvent::keyType'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QEvent.Type):
        raise TypeException('keyType', value, QEvent.Type)
      #  writes the data member QEvent::Type
      #      QWindowSystemInterfacePrivate::KeyEvent::keyType
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent7keyType',
          value.value,
      )

    @nativeScanCode.SET
    def _setNativeScanCode(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QWindowSystemInterfacePrivate::KeyEvent::nativeScanCode'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nativeScanCode', value, int)
      #  writes the data member quint32
      #      QWindowSystemInterfacePrivate::KeyEvent::nativeScanCode
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent14nativeScanC'
          'ode',
          value,
      )

    @nativeVirtualKey.SET
    def _setNativeVirtualKey(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QWindowSystemInterfacePrivate::KeyEvent::nativeVirtualKey'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nativeVirtualKey', value, int)
      #  writes the data member quint32
      #      QWindowSystemInterfacePrivate::KeyEvent::nativeVirtualKey
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent16nativeVirtu'
          'alKey',
          value,
      )

    @nativeModifiers.SET
    def _setNativeModifiers(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QWindowSystemInterfacePrivate::KeyEvent::nativeModifiers'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nativeModifiers', value, int)
      #  writes the data member quint32
      #      QWindowSystemInterfacePrivate::KeyEvent::nativeModifiers
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate8KeyEvent15nativeModif'
          'iers',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> KeyEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::KeyEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::KeyEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.KeyEvent(self)

    def __deepcopy__(self, memo: dict) -> KeyEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::KeyEvent whole."""
      return QWindowSystemInterfacePrivate.KeyEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers)
    @overload(NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers)
    @overload(QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str)
    @overload(NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str)
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool,
        int,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int,
        QInputDevice,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool, int,
        NoneType,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool,
        int, QInputDevice,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, str, bool,
        int, NoneType,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        t: QEvent.Type,
        k: int,
        mods: Qt.KeyboardModifiers,
        text: str = '',
        autorep: bool = False,
        count: int = 1,
        device: Optional[QInputDevice] = ...,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(QWindow *w, ulong
      time, QEvent::Type t, int k, Qt::KeyboardModifiers mods, const QString
      &text, bool autorep, ushort count, const QInputDevice *device)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-keyevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      t : QEvent.Type
        Passed on as its number.

      k : int
        Passed on as it is.

      mods : Qt.KeyboardModifiers
        Passed on as its number.

      text : str
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then ''.

      autorep : bool
        Passed on as it is. May be left out, as in Qt: it is then False.

      count : int
        Passed on as it is. May be left out, as in Qt: it is then 1.

      device : Optional[QInputDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: what
        'QInputDevice.primaryKeyboard()' gives is then passed on.
      """
      #  QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(QWindow *w, ulong
      #      time, QEvent::Type t, int k, Qt::KeyboardModifiers mods, const
      #      QString &text, bool autorep, ushort count, const QInputDevice
      #      *device)
      if device is ...:
        from . import QInputDevice
        device = QInputDevice.primaryKeyboard()
      self._noteCreation(
          QWindowSystemInterfacePrivate.KeyEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate8KeyEventC1EP7QWindo'
              'wmN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEERK7QStringb'
              'tPK12QInputDevice',
              self._addressOf(w), time, t.value, k, mods.value, text,
              autorep, count, self._addressOf(device),
          ))

    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool, int,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool, int,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool, int, QInputDevice,
    )
    @overload(
        QWindow, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool, int, NoneType,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool, int, QInputDevice,
    )
    @overload(
        NoneType, int, QEvent.Type, int, Qt.KeyboardModifiers, int, int, int,
        str, bool, int, NoneType,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        t: QEvent.Type,
        k: int,
        mods: Qt.KeyboardModifiers,
        nativeSC: int,
        nativeVK: int,
        nativeMods: int,
        text: str = '',
        autorep: bool = False,
        count: int = 1,
        device: Optional[QInputDevice] = ...,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(QWindow *w, ulong
      time, QEvent::Type t, int k, Qt::KeyboardModifiers mods, quint32
      nativeSC, quint32 nativeVK, quint32 nativeMods, const QString &text,
      bool autorep, ushort count, const QInputDevice *device)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-keyevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      t : QEvent.Type
        Passed on as its number.

      k : int
        Passed on as it is.

      mods : Qt.KeyboardModifiers
        Passed on as its number.

      nativeSC : int
        Passed on as it is.

      nativeVK : int
        Passed on as it is.

      nativeMods : int
        Passed on as it is.

      text : str
        Passed on as it is: a QString is made of it for the call. May be left
        out, as in Qt: it is then ''.

      autorep : bool
        Passed on as it is. May be left out, as in Qt: it is then False.

      count : int
        Passed on as it is. May be left out, as in Qt: it is then 1.

      device : Optional[QInputDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: what
        'QInputDevice.primaryKeyboard()' gives is then passed on.
      """
      #  QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(QWindow *w, ulong
      #      time, QEvent::Type t, int k, Qt::KeyboardModifiers mods, quint32
      #      nativeSC, quint32 nativeVK, quint32 nativeMods, const QString
      #      &text, bool autorep, ushort count, const QInputDevice *device)
      if device is ...:
        from . import QInputDevice
        device = QInputDevice.primaryKeyboard()
      self._noteCreation(
          QWindowSystemInterfacePrivate.KeyEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate8KeyEventC1EP7QWindo'
              'wmN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEEjjjRK7QStri'
              'ngbtPK12QInputDevice',
              self._addressOf(w), time, t.value, k, mods.value, nativeSC,
              nativeVK, nativeMods, text, autorep, count,
              self._addressOf(device),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.KeyEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(const
      QWindowSystemInterfacePrivate::KeyEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-keyevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.KeyEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::KeyEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::KeyEvent::KeyEvent(const
      #      QWindowSystemInterfacePrivate::KeyEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.KeyEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate8KeyEventC1ERKS0_',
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

  class LeaveEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::LeaveEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::LeaveEvent.

    C++ hands a QWindowSystemInterfacePrivate::LeaveEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::LeaveEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::LeaveEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::LeaveEvent that Python can read are
    attributes, 1 in all: 'leave'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::LeaveEvent::~LeaveEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::LeaveEvent by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::LeaveEvent::leave': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::LeaveEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::LeaveEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::LeaveEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::LeaveEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::LeaveEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::LeaveEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::LeaveEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10LeaveEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::LeaveEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    leave = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @leave.GET
    def _getLeave(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::LeaveEvent::leave'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::LeaveEvent::leave
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10LeaveEvent5leave',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> LeaveEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::LeaveEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::LeaveEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.LeaveEvent(self)

    def __deepcopy__(self, memo: dict) -> LeaveEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::LeaveEvent whole."""
      return QWindowSystemInterfacePrivate.LeaveEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow)
    @overload(NoneType)
    def __init__(self, leave: Optional[QWindow]) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::LeaveEvent::LeaveEvent(QWindow
      *leave)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-leaveevent.html

      Parameters
      ----------

      leave : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QWindowSystemInterfacePrivate::LeaveEvent::LeaveEvent(QWindow
      #      *leave)
      self._noteCreation(
          QWindowSystemInterfacePrivate.LeaveEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10LeaveEventC1EP7QWi'
              'ndow',
              self._addressOf(leave),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.LeaveEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::LeaveEvent::LeaveEvent(const
      QWindowSystemInterfacePrivate::LeaveEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-leaveevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.LeaveEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::LeaveEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::LeaveEvent::LeaveEvent(const
      #      QWindowSystemInterfacePrivate::LeaveEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.LeaveEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10LeaveEventC1ERKS0_',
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

  class MouseEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::MouseEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::MouseEvent.

    C++ hands a QWindowSystemInterfacePrivate::MouseEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::MouseEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::MouseEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::MouseEvent that Python can read are
    attributes, 8 in all: 'localPos', 'globalPos', 'buttons', 'source',
    'nonClientArea', 'button', 'buttonType', 'eventPointId'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::MouseEvent::~MouseEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::MouseEvent by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::MouseEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::MouseEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::MouseEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::MouseEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPointF = WAIT['QPointF']
      QPointingDevice = WAIT['QPointingDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::MouseEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::MouseEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::MouseEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10MouseEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::MouseEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    localPos = Field()
    globalPos = Field()
    buttons = Field()
    source = Field()
    nonClientArea = Field()
    button = Field()
    buttonType = Field()
    eventPointId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @localPos.GET
    def _getLocalPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::MouseEvent::localPos' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::MouseEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::MouseEvent::localPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent8localPos',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @globalPos.GET
    def _getGlobalPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::MouseEvent::globalPos' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::MouseEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::MouseEvent::globalPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent9globalPos',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @buttons.GET
    def _getButtons(self) -> Qt.MouseButtons:
      """
      Reads Qt's data member 'Qt::MouseButtons
      QWindowSystemInterfacePrivate::MouseEvent::buttons'.
      """
      #  reads the data member Qt::MouseButtons
      #      QWindowSystemInterfacePrivate::MouseEvent::buttons
      return Qt.MouseButtons(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent7buttons',
      ))

    @source.GET
    def _getSource(self) -> Qt.MouseEventSource:
      """
      Reads Qt's data member 'Qt::MouseEventSource
      QWindowSystemInterfacePrivate::MouseEvent::source'.
      """
      #  reads the data member Qt::MouseEventSource
      #      QWindowSystemInterfacePrivate::MouseEvent::source
      return Qt.MouseEventSource(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent6source',
      ))

    @nonClientArea.GET
    def _getNonClientArea(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowSystemInterfacePrivate::MouseEvent::nonClientArea'.
      """
      #  reads the data member bool
      #      QWindowSystemInterfacePrivate::MouseEvent::nonClientArea
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent13nonClien'
          'tArea',
      )

    @button.GET
    def _getButton(self) -> Qt.MouseButton:
      """
      Reads Qt's data member 'Qt::MouseButton
      QWindowSystemInterfacePrivate::MouseEvent::button'.
      """
      #  reads the data member Qt::MouseButton
      #      QWindowSystemInterfacePrivate::MouseEvent::button
      return Qt.MouseButton(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent6button',
      ))

    @buttonType.GET
    def _getButtonType(self) -> QEvent.Type:
      """
      Reads Qt's data member 'QEvent::Type
      QWindowSystemInterfacePrivate::MouseEvent::buttonType'.
      """
      #  reads the data member QEvent::Type
      #      QWindowSystemInterfacePrivate::MouseEvent::buttonType
      return QEvent.Type(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent10buttonTy'
          'pe',
      ))

    @eventPointId.GET
    def _getEventPointId(self) -> int:
      """
      Reads Qt's data member 'int
      QWindowSystemInterfacePrivate::MouseEvent::eventPointId'.
      """
      #  reads the data member int
      #      QWindowSystemInterfacePrivate::MouseEvent::eventPointId
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10MouseEvent12eventPoi'
          'ntId',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @localPos.SET
    def _setLocalPos(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::MouseEvent::localPos'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('localPos', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::MouseEvent::localPos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent8localPos',
          self._valueOf(value, 'QPointF'),
      )

    @globalPos.SET
    def _setGlobalPos(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::MouseEvent::globalPos'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('globalPos', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::MouseEvent::globalPos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent9globalPos',
          self._valueOf(value, 'QPointF'),
      )

    @buttons.SET
    def _setButtons(self, value: Qt.MouseButtons) -> None:
      """
      Writes Qt's data member 'Qt::MouseButtons
      QWindowSystemInterfacePrivate::MouseEvent::buttons'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.MouseButtons):
        raise TypeException('buttons', value, Qt.MouseButtons)
      #  writes the data member Qt::MouseButtons
      #      QWindowSystemInterfacePrivate::MouseEvent::buttons
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent7buttons',
          value.value,
      )

    @source.SET
    def _setSource(self, value: Qt.MouseEventSource) -> None:
      """
      Writes Qt's data member 'Qt::MouseEventSource
      QWindowSystemInterfacePrivate::MouseEvent::source'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.MouseEventSource):
        raise TypeException('source', value, Qt.MouseEventSource)
      #  writes the data member Qt::MouseEventSource
      #      QWindowSystemInterfacePrivate::MouseEvent::source
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent6source',
          value.value,
      )

    @nonClientArea.SET
    def _setNonClientArea(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowSystemInterfacePrivate::MouseEvent::nonClientArea'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('nonClientArea', value, bool)
      #  writes the data member bool
      #      QWindowSystemInterfacePrivate::MouseEvent::nonClientArea
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent13nonClien'
          'tArea',
          value,
      )

    @button.SET
    def _setButton(self, value: Qt.MouseButton) -> None:
      """
      Writes Qt's data member 'Qt::MouseButton
      QWindowSystemInterfacePrivate::MouseEvent::button'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.MouseButton):
        raise TypeException('button', value, Qt.MouseButton)
      #  writes the data member Qt::MouseButton
      #      QWindowSystemInterfacePrivate::MouseEvent::button
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent6button',
          value.value,
      )

    @buttonType.SET
    def _setButtonType(self, value: QEvent.Type) -> None:
      """
      Writes Qt's data member 'QEvent::Type
      QWindowSystemInterfacePrivate::MouseEvent::buttonType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QEvent.Type):
        raise TypeException('buttonType', value, QEvent.Type)
      #  writes the data member QEvent::Type
      #      QWindowSystemInterfacePrivate::MouseEvent::buttonType
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent10buttonTy'
          'pe',
          value.value,
      )

    @eventPointId.SET
    def _setEventPointId(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QWindowSystemInterfacePrivate::MouseEvent::eventPointId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('eventPointId', value, int)
      #  writes the data member int
      #      QWindowSystemInterfacePrivate::MouseEvent::eventPointId
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10MouseEvent12eventPoi'
          'ntId',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MouseEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::MouseEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::MouseEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.MouseEvent(self)

    def __deepcopy__(self, memo: dict) -> MouseEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::MouseEvent whole."""
      return QWindowSystemInterfacePrivate.MouseEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(
        QWindow, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
    )
    @overload(
        NoneType, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
    )
    @overload(
        QWindow, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource,
    )
    @overload(
        NoneType, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource,
    )
    @overload(
        QWindow, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool,
    )
    @overload(
        NoneType, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool,
    )
    @overload(
        QWindow, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, QPointingDevice,
    )
    @overload(
        QWindow, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, NoneType,
    )
    @overload(
        NoneType, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, QPointingDevice,
    )
    @overload(
        NoneType, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, NoneType,
    )
    @overload(
        QWindow, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, QPointingDevice, int,
    )
    @overload(
        QWindow, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, NoneType, int,
    )
    @overload(
        NoneType, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, QPointingDevice, int,
    )
    @overload(
        NoneType, int, QPointF, QPointF, Qt.MouseButtons,
        Qt.KeyboardModifiers, Qt.MouseButton, QEvent.Type,
        Qt.MouseEventSource, bool, NoneType, int,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        local: QPointF,
        global_: QPointF,
        state: Qt.MouseButtons,
        mods: Qt.KeyboardModifiers,
        b: Qt.MouseButton,
        type: QEvent.Type,
        src: Qt.MouseEventSource = (
            Qt.MouseEventSource.MouseEventNotSynthesized),
        frame: bool = False,
        device: Optional[QPointingDevice] = ...,
        evPtId: int = -1,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::MouseEvent::MouseEvent(QWindow *w,
      ulong time, const QPointF &local, const QPointF &global,
      Qt::MouseButtons state, Qt::KeyboardModifiers mods, Qt::MouseButton b,
      QEvent::Type type, Qt::MouseEventSource src, bool frame, const
      QPointingDevice *device, int evPtId)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-mouseevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      local : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      global_ : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      state : Qt.MouseButtons
        Passed on as its number.

      mods : Qt.KeyboardModifiers
        Passed on as its number.

      b : Qt.MouseButton
        Passed on as its number.

      type : QEvent.Type
        Passed on as its number.

      src : Qt.MouseEventSource
        Passed on as its number. May be left out, as in Qt: it is then
        Qt.MouseEventSource.MouseEventNotSynthesized.

      frame : bool
        Passed on as it is. May be left out, as in Qt: it is then False.

      device : Optional[QPointingDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: what
        'QPointingDevice.primaryPointingDevice()' gives is then passed on.

      evPtId : int
        Passed on as it is. May be left out, as in Qt: it is then -1.
      """
      #  QWindowSystemInterfacePrivate::MouseEvent::MouseEvent(QWindow *w,
      #      ulong time, const QPointF &local, const QPointF &global,
      #      Qt::MouseButtons state, Qt::KeyboardModifiers mods,
      #      Qt::MouseButton b, QEvent::Type type, Qt::MouseEventSource src,
      #      bool frame, const QPointingDevice *device, int evPtId)
      if device is ...:
        from . import QPointingDevice
        device = QPointingDevice.primaryPointingDevice()
      self._noteCreation(
          QWindowSystemInterfacePrivate.MouseEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10MouseEventC1EP7QWi'
              'ndowmRK7QPointFS5_6QFlagsIN2Qt11MouseButtonEES6_INS7_16Keybo'
              'ardModifierEES8_N6QEvent4TypeENS7_16MouseEventSourceEbPK15QP'
              'ointingDevicei',
              self._addressOf(w), time, self._valueOf(local, 'QPointF'),
              self._valueOf(global_, 'QPointF'), state.value, mods.value,
              b.value, type.value, src.value, frame, self._addressOf(device),
              evPtId,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.MouseEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::MouseEvent::MouseEvent(const
      QWindowSystemInterfacePrivate::MouseEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-mouseevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.MouseEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::MouseEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::MouseEvent::MouseEvent(const
      #      QWindowSystemInterfacePrivate::MouseEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.MouseEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10MouseEventC1ERKS0_',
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

  class PaintEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::PaintEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::PaintEvent.

    C++ hands a QWindowSystemInterfacePrivate::PaintEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::PaintEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::PaintEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::PaintEvent that Python can read are
    attributes, 2 in all: 'window', 'region'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::PaintEvent::~PaintEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::PaintEvent by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::PaintEvent::window': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::PaintEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::PaintEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::PaintEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::PaintEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRegion = WAIT['QRegion']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::PaintEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::PaintEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::PaintEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10PaintEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::PaintEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    window = Field()
    region = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::PaintEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::PaintEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10PaintEvent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @region.GET
    def _getRegion(self) -> QRegion:
      """
      Reads Qt's data member 'QRegion
      QWindowSystemInterfacePrivate::PaintEvent::region' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::PaintEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRegion
      #      QWindowSystemInterfacePrivate::PaintEvent::region
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10PaintEvent6region',
      )
      from . import QRegion
      return QRegion._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @region.SET
    def _setRegion(self, value: QRegion) -> None:
      """
      Writes Qt's data member 'QRegion
      QWindowSystemInterfacePrivate::PaintEvent::region'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QRegion
      if not isinstance(value, QRegion):
        raise TypeException('region', value, QRegion)
      #  writes the data member QRegion
      #      QWindowSystemInterfacePrivate::PaintEvent::region
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10PaintEvent6region',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PaintEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::PaintEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::PaintEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.PaintEvent(self)

    def __deepcopy__(self, memo: dict) -> PaintEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::PaintEvent whole."""
      return QWindowSystemInterfacePrivate.PaintEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, QRegion)
    @overload(NoneType, QRegion)
    def __init__(self, window: Optional[QWindow], region: QRegion) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::PaintEvent::PaintEvent(QWindow *window,
      const QRegion &region)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-paintevent.html

      Parameters
      ----------

      window : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      region : QRegion
        Passed on as a value: Qt reads the C++ QRegion, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::PaintEvent::PaintEvent(QWindow
      #      *window, const QRegion &region)
      self._noteCreation(
          QWindowSystemInterfacePrivate.PaintEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10PaintEventC1EP7QWi'
              'ndowRK7QRegion',
              self._addressOf(window), self._valueOf(region),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.PaintEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::PaintEvent::PaintEvent(const
      QWindowSystemInterfacePrivate::PaintEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-paintevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.PaintEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::PaintEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::PaintEvent::PaintEvent(const
      #      QWindowSystemInterfacePrivate::PaintEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.PaintEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10PaintEventC1ERKS0_',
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

  class PlatformPanelEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::PlatformPanelEvent:
    a plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::PlatformPanelEvent.

    C++ hands a QWindowSystemInterfacePrivate::PlatformPanelEvent around as a
    copy, so every C++ QWindowSystemInterfacePrivate::PlatformPanelEvent
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::PlatformPanelEvent
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QWindowSystemInterfacePrivate::PlatformPanelEvent that
    Python can read are attributes, 1 in all: 'window'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::PlatformPanelEvent::
      ~PlatformPanelEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::PlatformPanelEvent by it, and has no
      other use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::PlatformPanelEvent::window': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::PlatformPanelEvent is created at
      the first use, not by
      'QWindowSystemInterfacePrivate::PlatformPanelEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::PlatformPanelEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::PlatformPanelEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::PlatformPanelEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::PlatformPanelEvent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::PlatformPanelEvent behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate18PlatformPanelEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::PlatformPanelEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    window = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::PlatformPanelEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::PlatformPanelEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate18PlatformPanelEvent6w'
          'indow',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PlatformPanelEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::PlatformPanelEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::PlatformPanelEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.PlatformPanelEvent(self)

    def __deepcopy__(self, memo: dict) -> PlatformPanelEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::PlatformPanelEvent whole."""
      return QWindowSystemInterfacePrivate.PlatformPanelEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow)
    @overload(NoneType)
    def __init__(self, w: Optional[QWindow]) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::PlatformPanelEvent::PlatformPanelEvent(
      QWindow *w)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-platformpanelevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QWindowSystemInterfacePrivate::PlatformPanelEvent::
      #      PlatformPanelEvent(QWindow *w)
      self._noteCreation(
          QWindowSystemInterfacePrivate.PlatformPanelEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate18PlatformPanelEvent'
              'C1EP7QWindow',
              self._addressOf(w),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.PlatformPanelEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::PlatformPanelEvent::PlatformPanelEvent(
      const QWindowSystemInterfacePrivate::PlatformPanelEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-platformpanelevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.PlatformPanelEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::PlatformPanelEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::PlatformPanelEvent::
      #      PlatformPanelEvent(const
      #      QWindowSystemInterfacePrivate::PlatformPanelEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.PlatformPanelEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate18PlatformPanelEvent'
              'C1ERKS0_',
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

  class PointerEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::PointerEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::PointerEvent.

    C++ hands a QWindowSystemInterfacePrivate::PointerEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::PointerEvent behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::PointerEvent yet. It
    can be made from Python, in 1 way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::PointerEvent::PointerEvent(QWindow
      *w, ulong time, EventType t, Qt::KeyboardModifiers mods, const
      QPointingDevice *device)': names the enum
      'QWindowSystemInterfacePrivate::EventType', whose class cannot be named
      here.
    - Qt's 'QWindowSystemInterfacePrivate::PointerEvent::~PointerEvent()':
      the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::PointerEvent by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::PointerEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::PointerEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::PointerEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::PointerEvent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::PointerEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::PointerEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::PointerEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate12PointerEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PointerEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::PointerEvent made by Qt's
      copy constructor: a C++ QWindowSystemInterfacePrivate::PointerEvent of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.PointerEvent(self)

    def __deepcopy__(self, memo: dict) -> PointerEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::PointerEvent whole."""
      return QWindowSystemInterfacePrivate.PointerEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.PointerEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::PointerEvent::PointerEvent(const
      QWindowSystemInterfacePrivate::PointerEvent &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-pointerevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.PointerEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::PointerEvent, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::PointerEvent::PointerEvent(const
      #      QWindowSystemInterfacePrivate::PointerEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.PointerEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate12PointerEventC1ERKS'
              '0_',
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

  class SafeAreaMarginsChangedEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent.

    C++ hands a QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent
    around as a copy, so every C++
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent that Python
    can read are attributes, 1 in all: 'window'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::
      ~SafeAreaMarginsChangedEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent by it, and
      has no other use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::window': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent back gives a
      copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent'

    #  What C++ makes a
    #  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent of,
    #  unasked, where a
    #  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent is taken:
    #  the one argument of each constructor Qt does not declare 'explicit'. A
    #  call given one of these where a
    #  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent is taken
    #  makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QWindow',)

    #  Qt's '~QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate27SafeAreaMarginsChangedEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    window = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::
      #      window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate27SafeAreaMarginsChang'
          'edEvent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SafeAreaMarginsChangedEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent
      made by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.SafeAreaMarginsChangedEvent(self)

    def __deepcopy__(self, memo: dict) -> SafeAreaMarginsChangedEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent whole."""
      return QWindowSystemInterfacePrivate.SafeAreaMarginsChangedEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow)
    @overload(NoneType)
    def __init__(self, w: Optional[QWindow]) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::
      SafeAreaMarginsChangedEvent(QWindow *w)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-safeareamarginschangedevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::
      #      SafeAreaMarginsChangedEvent(QWindow *w)
      self._noteCreation(
          QWindowSystemInterfacePrivate.SafeAreaMarginsChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate27SafeAreaMarginsCha'
              'ngedEventC1EP7QWindow',
              self._addressOf(w),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.SafeAreaMarginsChangedEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::
      SafeAreaMarginsChangedEvent(const
      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-safeareamarginschangedevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.SafeAreaMarginsChangedEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent, which
        stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::
      #      SafeAreaMarginsChangedEvent(const
      #      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent
      #      &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.SafeAreaMarginsChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate27SafeAreaMarginsCha'
              'ngedEventC1ERKS0_',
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

  class ScreenGeometryEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::ScreenGeometryEvent:
    a plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::ScreenGeometryEvent.

    C++ hands a QWindowSystemInterfacePrivate::ScreenGeometryEvent around as
    a copy, so every C++ QWindowSystemInterfacePrivate::ScreenGeometryEvent
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::ScreenGeometryEvent
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QWindowSystemInterfacePrivate::ScreenGeometryEvent that
    Python can read are attributes, 3 in all: 'screen', 'geometry',
    'availableGeometry'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::ScreenGeometryEvent::
      ~ScreenGeometryEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::ScreenGeometryEvent by it, and has no
      other use for it.
    - Qt's 'writes the data member QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenGeometryEvent::screen': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ScreenGeometryEvent is created
      at the first use, not by
      'QWindowSystemInterfacePrivate::ScreenGeometryEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::ScreenGeometryEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ScreenGeometryEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRect = WAIT['QRect']
      QScreen = WAIT['QScreen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ScreenGeometryEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::ScreenGeometryEvent()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ScreenGeometryEvent behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate19ScreenGeometryEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::ScreenGeometryEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    screen = Field()
    geometry = Field()
    availableGeometry = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @screen.GET
    def _getScreen(self) -> Optional[QScreen]:
      """
      Reads Qt's data member 'QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenGeometryEvent::screen'.
      """
      #  reads the data member QPointer<QScreen>
      #      QWindowSystemInterfacePrivate::ScreenGeometryEvent::screen
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate19ScreenGeometryEvent6'
          'screen',
      )
      from . import QScreen
      return QScreen._cuteAt(address)

    @geometry.GET
    def _getGeometry(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QWindowSystemInterfacePrivate::ScreenGeometryEvent::geometry' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QWindowSystemInterfacePrivate::ScreenGeometryEvent. It
      keeps this object alive while it is held.
      """
      #  reads the data member QRect
      #      QWindowSystemInterfacePrivate::ScreenGeometryEvent::geometry
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate19ScreenGeometryEvent8'
          'geometry',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @availableGeometry.GET
    def _getAvailableGeometry(self) -> QRect:
      """
      Reads Qt's data member 'QRect
      QWindowSystemInterfacePrivate::ScreenGeometryEvent::availableGeometry'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QWindowSystemInterfacePrivate::ScreenGeometryEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRect
      #      QWindowSystemInterfacePrivate::ScreenGeometryEvent::
      #      availableGeometry
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate19ScreenGeometryEvent1'
          '7availableGeometry',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @geometry.SET
    def _setGeometry(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QWindowSystemInterfacePrivate::ScreenGeometryEvent::geometry'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('geometry', value, QRect)
      #  writes the data member QRect
      #      QWindowSystemInterfacePrivate::ScreenGeometryEvent::geometry
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate19ScreenGeometryEvent8'
          'geometry',
          self._valueOf(value),
      )

    @availableGeometry.SET
    def _setAvailableGeometry(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect
      QWindowSystemInterfacePrivate::ScreenGeometryEvent::availableGeometry'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('availableGeometry', value, QRect)
      #  writes the data member QRect
      #      QWindowSystemInterfacePrivate::ScreenGeometryEvent::
      #      availableGeometry
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate19ScreenGeometryEvent1'
          '7availableGeometry',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScreenGeometryEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::ScreenGeometryEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::ScreenGeometryEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ScreenGeometryEvent(self)

    def __deepcopy__(self, memo: dict) -> ScreenGeometryEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ScreenGeometryEvent whole."""
      return QWindowSystemInterfacePrivate.ScreenGeometryEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QScreen, QRect, QRect)
    @overload(NoneType, QRect, QRect)
    def __init__(self, s: Optional[QScreen], g: QRect, ag: QRect) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenGeometryEvent::
      ScreenGeometryEvent(QScreen *s, const QRect &g, const QRect &ag)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screengeometryevent.html

      Parameters
      ----------

      s : Optional[QScreen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      g : QRect
        Passed on as a value: Qt reads the C++ QRect, which stays Python's
        own.

      ag : QRect
        Passed on as a value: Qt reads the C++ QRect, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::ScreenGeometryEvent::
      #      ScreenGeometryEvent(QScreen *s, const QRect &g, const QRect &ag)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenGeometryEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate19ScreenGeometryEven'
              'tC1EP7QScreenRK5QRectS5_',
              self._addressOf(s), self._valueOf(g), self._valueOf(ag),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ScreenGeometryEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenGeometryEvent::
      ScreenGeometryEvent(const
      QWindowSystemInterfacePrivate::ScreenGeometryEvent &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screengeometryevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ScreenGeometryEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ScreenGeometryEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::ScreenGeometryEvent::
      #      ScreenGeometryEvent(const
      #      QWindowSystemInterfacePrivate::ScreenGeometryEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenGeometryEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate19ScreenGeometryEven'
              'tC1ERKS0_',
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

  class ScreenLogicalDotsPerInchEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent.

    C++ hands a QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent
    around as a copy, so every C++
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent behind a
    cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent that Python
    can read are attributes, 3 in all: 'screen', 'dpiX', 'dpiY'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      ~ScreenLogicalDotsPerInchEvent()': the destructor: Python removes its
      C++ QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent by it,
      and has no other use for it.
    - Qt's 'writes the data member QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::screen':
      a data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent back gives
      a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QScreen = WAIT['QScreen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent'

    #  Qt's
    #  '~QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    screen = Field()
    dpiX = Field()
    dpiY = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @screen.GET
    def _getScreen(self) -> Optional[QScreen]:
      """
      Reads Qt's data member 'QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::screen'.
      """
      #  reads the data member QPointer<QScreen>
      #      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      #      screen
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPer'
          'InchEvent6screen',
      )
      from . import QScreen
      return QScreen._cuteAt(address)

    @dpiX.GET
    def _getDpiX(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiX'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      #      dpiX
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPer'
          'InchEvent4dpiX',
      )

    @dpiY.GET
    def _getDpiY(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiY'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      #      dpiY
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPer'
          'InchEvent4dpiY',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @dpiX.SET
    def _setDpiX(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiX'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dpiX', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      #      dpiX
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPer'
          'InchEvent4dpiX',
          value,
      )

    @dpiY.SET
    def _setDpiY(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiY'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('dpiY', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      #      dpiY
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPer'
          'InchEvent4dpiY',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScreenLogicalDotsPerInchEvent:
      """
      Gives a new
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ScreenLogicalDotsPerInchEvent(self)

    def __deepcopy__(self, memo: dict) -> ScreenLogicalDotsPerInchEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent whole."""
      return QWindowSystemInterfacePrivate.ScreenLogicalDotsPerInchEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QScreen, float, float)
    @overload(NoneType, float, float)
    def __init__(self, s: Optional[QScreen], dx: float, dy: float) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      ScreenLogicalDotsPerInchEvent(QScreen *s, qreal dx, qreal dy)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screenlogicaldotsperinchevent.html

      Parameters
      ----------

      s : Optional[QScreen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      dx : float
        Passed on as it is.

      dy : float
        Passed on as it is.
      """
      #  QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      #      ScreenLogicalDotsPerInchEvent(QScreen *s, qreal dx, qreal dy)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenLogicalDotsPerInchEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate29ScreenLogicalDotsP'
              'erInchEventC1EP7QScreendd',
              self._addressOf(s), dx, dy,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ScreenLogicalDotsPerInchEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      ScreenLogicalDotsPerInchEvent(const
      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screenlogicaldotsperinchevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ScreenLogicalDotsPerInchEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent, which
        stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::
      #      ScreenLogicalDotsPerInchEvent(const
      #      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent
      #      &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenLogicalDotsPerInchEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate29ScreenLogicalDotsP'
              'erInchEventC1ERKS0_',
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

  class ScreenOrientationEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::ScreenOrientationEvent: a plain Python
    object standing in front of one C++
    QWindowSystemInterfacePrivate::ScreenOrientationEvent.

    C++ hands a QWindowSystemInterfacePrivate::ScreenOrientationEvent around
    as a copy, so every C++
    QWindowSystemInterfacePrivate::ScreenOrientationEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::ScreenOrientationEvent
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QWindowSystemInterfacePrivate::ScreenOrientationEvent
    that Python can read are attributes, 2 in all: 'screen', 'orientation';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::ScreenOrientationEvent::
      ~ScreenOrientationEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::ScreenOrientationEvent by it, and has no
      other use for it.
    - Qt's 'writes the data member QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenOrientationEvent::screen': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ScreenOrientationEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::ScreenOrientationEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::ScreenOrientationEvent back gives a copy
      the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ScreenOrientationEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QScreen = WAIT['QScreen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ScreenOrientationEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::ScreenOrientationEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ScreenOrientationEvent behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate22ScreenOrientationEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::ScreenOrientationEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    screen = Field()
    orientation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @screen.GET
    def _getScreen(self) -> Optional[QScreen]:
      """
      Reads Qt's data member 'QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenOrientationEvent::screen'.
      """
      #  reads the data member QPointer<QScreen>
      #      QWindowSystemInterfacePrivate::ScreenOrientationEvent::screen
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate22ScreenOrientationEve'
          'nt6screen',
      )
      from . import QScreen
      return QScreen._cuteAt(address)

    @orientation.GET
    def _getOrientation(self) -> Qt.ScreenOrientation:
      """
      Reads Qt's data member 'Qt::ScreenOrientation
      QWindowSystemInterfacePrivate::ScreenOrientationEvent::orientation'.
      """
      #  reads the data member Qt::ScreenOrientation
      #      QWindowSystemInterfacePrivate::ScreenOrientationEvent::
      #      orientation
      return Qt.ScreenOrientation(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate22ScreenOrientationEve'
          'nt11orientation',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @orientation.SET
    def _setOrientation(self, value: Qt.ScreenOrientation) -> None:
      """
      Writes Qt's data member 'Qt::ScreenOrientation
      QWindowSystemInterfacePrivate::ScreenOrientationEvent::orientation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.ScreenOrientation):
        raise TypeException('orientation', value, Qt.ScreenOrientation)
      #  writes the data member Qt::ScreenOrientation
      #      QWindowSystemInterfacePrivate::ScreenOrientationEvent::
      #      orientation
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate22ScreenOrientationEve'
          'nt11orientation',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScreenOrientationEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::ScreenOrientationEvent made
      by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::ScreenOrientationEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ScreenOrientationEvent(self)

    def __deepcopy__(self, memo: dict) -> ScreenOrientationEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ScreenOrientationEvent whole."""
      return QWindowSystemInterfacePrivate.ScreenOrientationEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QScreen, Qt.ScreenOrientation)
    @overload(NoneType, Qt.ScreenOrientation)
    def __init__(
        self,
        s: Optional[QScreen],
        o: Qt.ScreenOrientation,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenOrientationEvent::
      ScreenOrientationEvent(QScreen *s, Qt::ScreenOrientation o)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screenorientationevent.html

      Parameters
      ----------

      s : Optional[QScreen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      o : Qt.ScreenOrientation
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::ScreenOrientationEvent::
      #      ScreenOrientationEvent(QScreen *s, Qt::ScreenOrientation o)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenOrientationEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate22ScreenOrientationE'
              'ventC1EP7QScreenN2Qt17ScreenOrientationE',
              self._addressOf(s), o.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ScreenOrientationEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenOrientationEvent::
      ScreenOrientationEvent(const
      QWindowSystemInterfacePrivate::ScreenOrientationEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screenorientationevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ScreenOrientationEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ScreenOrientationEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::ScreenOrientationEvent::
      #      ScreenOrientationEvent(const
      #      QWindowSystemInterfacePrivate::ScreenOrientationEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenOrientationEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate22ScreenOrientationE'
              'ventC1ERKS0_',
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

  class ScreenRefreshRateEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::ScreenRefreshRateEvent: a plain Python
    object standing in front of one C++
    QWindowSystemInterfacePrivate::ScreenRefreshRateEvent.

    C++ hands a QWindowSystemInterfacePrivate::ScreenRefreshRateEvent around
    as a copy, so every C++
    QWindowSystemInterfacePrivate::ScreenRefreshRateEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::ScreenRefreshRateEvent
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QWindowSystemInterfacePrivate::ScreenRefreshRateEvent
    that Python can read are attributes, 2 in all: 'screen', 'rate'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::
      ~ScreenRefreshRateEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent by it, and has no
      other use for it.
    - Qt's 'writes the data member QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::screen': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ScreenRefreshRateEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::ScreenRefreshRateEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent back gives a copy
      the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QScreen = WAIT['QScreen']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ScreenRefreshRateEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::ScreenRefreshRateEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ScreenRefreshRateEvent behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate22ScreenRefreshRateEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::ScreenRefreshRateEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    screen = Field()
    rate = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @screen.GET
    def _getScreen(self) -> Optional[QScreen]:
      """
      Reads Qt's data member 'QPointer<QScreen>
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::screen'.
      """
      #  reads the data member QPointer<QScreen>
      #      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::screen
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate22ScreenRefreshRateEve'
          'nt6screen',
      )
      from . import QScreen
      return QScreen._cuteAt(address)

    @rate.GET
    def _getRate(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::rate'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::rate
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate22ScreenRefreshRateEve'
          'nt4rate',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @rate.SET
    def _setRate(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::rate'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rate', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::rate
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate22ScreenRefreshRateEve'
          'nt4rate',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScreenRefreshRateEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::ScreenRefreshRateEvent made
      by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ScreenRefreshRateEvent(self)

    def __deepcopy__(self, memo: dict) -> ScreenRefreshRateEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ScreenRefreshRateEvent whole."""
      return QWindowSystemInterfacePrivate.ScreenRefreshRateEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QScreen, float)
    @overload(NoneType, float)
    def __init__(self, s: Optional[QScreen], r: float) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::
      ScreenRefreshRateEvent(QScreen *s, qreal r)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screenrefreshrateevent.html

      Parameters
      ----------

      s : Optional[QScreen]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      r : float
        Passed on as it is.
      """
      #  QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::
      #      ScreenRefreshRateEvent(QScreen *s, qreal r)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenRefreshRateEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate22ScreenRefreshRateE'
              'ventC1EP7QScreend',
              self._addressOf(s), r,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ScreenRefreshRateEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::
      ScreenRefreshRateEvent(const
      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-screenrefreshrateevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ScreenRefreshRateEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ScreenRefreshRateEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::ScreenRefreshRateEvent::
      #      ScreenRefreshRateEvent(const
      #      QWindowSystemInterfacePrivate::ScreenRefreshRateEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ScreenRefreshRateEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate22ScreenRefreshRateE'
              'ventC1ERKS0_',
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

  class TabletEnterProximityEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::TabletEnterProximityEvent: a plain Python
    object standing in front of one C++
    QWindowSystemInterfacePrivate::TabletEnterProximityEvent.

    C++ hands a QWindowSystemInterfacePrivate::TabletEnterProximityEvent
    around as a copy, so every C++
    QWindowSystemInterfacePrivate::TabletEnterProximityEvent behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::TabletEnterProximityEvent yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::TabletEnterProximityEvent::
      ~TabletEnterProximityEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::TabletEnterProximityEvent by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::TabletEnterProximityEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::TabletEnterProximityEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::TabletEnterProximityEvent back gives a
      copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::TabletEnterProximityEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPointF = WAIT['QPointF']
      QPointingDevice = WAIT['QPointingDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::TabletEnterProximityEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::TabletEnterProximityEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::TabletEnterProximityEvent behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate25TabletEnterProximityEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TabletEnterProximityEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::TabletEnterProximityEvent
      made by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::TabletEnterProximityEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.TabletEnterProximityEvent(self)

    def __deepcopy__(self, memo: dict) -> TabletEnterProximityEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::TabletEnterProximityEvent whole."""
      return QWindowSystemInterfacePrivate.TabletEnterProximityEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(
        QWindow, int, QPointF, QPointF, QPointingDevice, Qt.MouseButtons,
        float, float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        QWindow, int, QPointF, QPointF, NoneType, Qt.MouseButtons, float,
        float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPointingDevice, Qt.MouseButtons,
        float, float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QPointF, QPointF, NoneType, Qt.MouseButtons, float,
        float, float, float, float, Qt.KeyboardModifiers,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        local: QPointF,
        global_: QPointF,
        device: Optional[QPointingDevice],
        b: Qt.MouseButtons,
        xTilt: float,
        yTilt: float,
        tpressure: float,
        rotation: float,
        z: float,
        mods: Qt.KeyboardModifiers,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TabletEnterProximityEvent::
      TabletEnterProximityEvent(QWindow *w, ulong time, const QPointF &local,
      const QPointF &global, const QPointingDevice *device, Qt::MouseButtons
      b, qreal xTilt, qreal yTilt, qreal tpressure, qreal rotation, qreal z,
      Qt::KeyboardModifiers mods)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-tabletenterproximityevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      local : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      global_ : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      device : Optional[QPointingDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      b : Qt.MouseButtons
        Passed on as its number.

      xTilt : float
        Passed on as it is.

      yTilt : float
        Passed on as it is.

      tpressure : float
        Passed on as it is.

      rotation : float
        Passed on as it is.

      z : float
        Passed on as it is.

      mods : Qt.KeyboardModifiers
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::TabletEnterProximityEvent::
      #      TabletEnterProximityEvent(QWindow *w, ulong time, const QPointF
      #      &local, const QPointF &global, const QPointingDevice *device,
      #      Qt::MouseButtons b, qreal xTilt, qreal yTilt, qreal tpressure,
      #      qreal rotation, qreal z, Qt::KeyboardModifiers mods)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TabletEnterProximityEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate25TabletEnterProximi'
              'tyEventC1EP7QWindowmRK7QPointFS5_PK15QPointingDevice6QFlagsI'
              'N2Qt11MouseButtonEEdddddS9_INSA_16KeyboardModifierEE',
              self._addressOf(w), time, self._valueOf(local, 'QPointF'),
              self._valueOf(global_, 'QPointF'), self._addressOf(device),
              b.value, xTilt, yTilt, tpressure, rotation, z, mods.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.TabletEnterProximityEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TabletEnterProximityEvent::
      TabletEnterProximityEvent(const
      QWindowSystemInterfacePrivate::TabletEnterProximityEvent &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-tabletenterproximityevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.TabletEnterProximityEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::TabletEnterProximityEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::TabletEnterProximityEvent::
      #      TabletEnterProximityEvent(const
      #      QWindowSystemInterfacePrivate::TabletEnterProximityEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TabletEnterProximityEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate25TabletEnterProximi'
              'tyEventC1ERKS0_',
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

  class TabletEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::TabletEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::TabletEvent.

    C++ hands a QWindowSystemInterfacePrivate::TabletEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::TabletEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QWindowSystemInterfacePrivate::TabletEvent that
    has a ritual and that Python can call so far, 1 name in all:
    'setPlatformSynthesizesMouse'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::TabletEvent that Python can read are
    attributes, 9 in all: 'buttons', 'local', 'global_', 'pressure', 'xTilt',
    'yTilt', 'tangentialPressure', 'rotation', 'z'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::TabletEvent::~TabletEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::TabletEvent by it, and has no other use
      for it.

    What has no ritual
    ------------------

    1 of the 5 functions Qt declares: 1 cannot be called and cannot be called
    through the meta-object and cannot be copied.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::TabletEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::TabletEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::TabletEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::TabletEvent.
    - Each name of Qt's QWindowSystemInterfacePrivate::TabletEvent that has
      no cute function yet, 'handleTabletEvent', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPointF = WAIT['QPointF']
      QPointingDevice = WAIT['QPointingDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @staticmethod
    @overload(bool)
    def setPlatformSynthesizesMouse(v: bool) -> None:
      """
      Calls Qt's 'void QWindowSystemInterfacePrivate::TabletEvent::
      setPlatformSynthesizesMouse(bool v)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-tabletevent.html

      Parameters
      ----------

      v : bool
        Passed on as it is.
      """
      #  void QWindowSystemInterfacePrivate::TabletEvent::
      #      setPlatformSynthesizesMouse(bool v)
      Rituals.callFrom(
          'QtGui',
          'ritual_ZN29QWindowSystemInterfacePrivate11TabletEvent27setPlatfo'
          'rmSynthesizesMouseEb',
          v,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::TabletEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::TabletEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::TabletEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate11TabletEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::TabletEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    buttons = Field()
    local = Field()
    global_ = Field()
    pressure = Field()
    xTilt = Field()
    yTilt = Field()
    tangentialPressure = Field()
    rotation = Field()
    z = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buttons.GET
    def _getButtons(self) -> Qt.MouseButtons:
      """
      Reads Qt's data member 'Qt::MouseButtons
      QWindowSystemInterfacePrivate::TabletEvent::buttons'.
      """
      #  reads the data member Qt::MouseButtons
      #      QWindowSystemInterfacePrivate::TabletEvent::buttons
      return Qt.MouseButtons(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent7buttons',
      ))

    @local.GET
    def _getLocal(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::TabletEvent::local' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::TabletEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::TabletEvent::local
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent5local',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @global_.GET
    def _getGlobal_(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::TabletEvent::global' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::TabletEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::TabletEvent::global
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent6global',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @pressure.GET
    def _getPressure(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::pressure'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::pressure
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent8pressure',
      )

    @xTilt.GET
    def _getXTilt(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::xTilt'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::xTilt
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent5xTilt',
      )

    @yTilt.GET
    def _getYTilt(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::yTilt'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::yTilt
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent5yTilt',
      )

    @tangentialPressure.GET
    def _getTangentialPressure(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::tangentialPressure'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::tangentialPressure
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent18tangent'
          'ialPressure',
      )

    @rotation.GET
    def _getRotation(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::rotation'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::rotation
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent8rotation',
      )

    @z.GET
    def _getZ(self) -> float:
      """
      Reads Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::z'.
      """
      #  reads the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::z
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate11TabletEvent1z',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @buttons.SET
    def _setButtons(self, value: Qt.MouseButtons) -> None:
      """
      Writes Qt's data member 'Qt::MouseButtons
      QWindowSystemInterfacePrivate::TabletEvent::buttons'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.MouseButtons):
        raise TypeException('buttons', value, Qt.MouseButtons)
      #  writes the data member Qt::MouseButtons
      #      QWindowSystemInterfacePrivate::TabletEvent::buttons
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent7buttons',
          value.value,
      )

    @local.SET
    def _setLocal(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::TabletEvent::local'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('local', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::TabletEvent::local
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent5local',
          self._valueOf(value, 'QPointF'),
      )

    @global_.SET
    def _setGlobal_(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::TabletEvent::global'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('global_', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::TabletEvent::global
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent6global',
          self._valueOf(value, 'QPointF'),
      )

    @pressure.SET
    def _setPressure(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::pressure'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('pressure', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::pressure
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent8pressure',
          value,
      )

    @xTilt.SET
    def _setXTilt(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::xTilt'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('xTilt', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::xTilt
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent5xTilt',
          value,
      )

    @yTilt.SET
    def _setYTilt(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::yTilt'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('yTilt', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::yTilt
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent5yTilt',
          value,
      )

    @tangentialPressure.SET
    def _setTangentialPressure(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::tangentialPressure'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('tangentialPressure', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::tangentialPressure
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent18tangent'
          'ialPressure',
          value,
      )

    @rotation.SET
    def _setRotation(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::rotation'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rotation', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::rotation
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent8rotation',
          value,
      )

    @z.SET
    def _setZ(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QWindowSystemInterfacePrivate::TabletEvent::z'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('z', value, int, float)
      #  writes the data member qreal
      #      QWindowSystemInterfacePrivate::TabletEvent::z
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate11TabletEvent1z', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TabletEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::TabletEvent made by Qt's
      copy constructor: a C++ QWindowSystemInterfacePrivate::TabletEvent of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.TabletEvent(self)

    def __deepcopy__(self, memo: dict) -> TabletEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::TabletEvent whole."""
      return QWindowSystemInterfacePrivate.TabletEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(
        QWindow, int, QPointF, QPointF, QPointingDevice, Qt.MouseButtons,
        float, float, float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        QWindow, int, QPointF, QPointF, NoneType, Qt.MouseButtons, float,
        float, float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPointingDevice, Qt.MouseButtons,
        float, float, float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QPointF, QPointF, NoneType, Qt.MouseButtons, float,
        float, float, float, float, float, Qt.KeyboardModifiers,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        local: QPointF,
        global_: QPointF,
        device: Optional[QPointingDevice],
        b: Qt.MouseButtons,
        pressure: float,
        xTilt: float,
        yTilt: float,
        tpressure: float,
        rotation: float,
        z: float,
        mods: Qt.KeyboardModifiers,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TabletEvent::TabletEvent(QWindow *w,
      ulong time, const QPointF &local, const QPointF &global, const
      QPointingDevice *device, Qt::MouseButtons b, qreal pressure, qreal
      xTilt, qreal yTilt, qreal tpressure, qreal rotation, qreal z,
      Qt::KeyboardModifiers mods)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-tabletevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      local : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      global_ : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      device : Optional[QPointingDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      b : Qt.MouseButtons
        Passed on as its number.

      pressure : float
        Passed on as it is.

      xTilt : float
        Passed on as it is.

      yTilt : float
        Passed on as it is.

      tpressure : float
        Passed on as it is.

      rotation : float
        Passed on as it is.

      z : float
        Passed on as it is.

      mods : Qt.KeyboardModifiers
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::TabletEvent::TabletEvent(QWindow *w,
      #      ulong time, const QPointF &local, const QPointF &global, const
      #      QPointingDevice *device, Qt::MouseButtons b, qreal pressure,
      #      qreal xTilt, qreal yTilt, qreal tpressure, qreal rotation, qreal
      #      z, Qt::KeyboardModifiers mods)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TabletEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate11TabletEventC1EP7QW'
              'indowmRK7QPointFS5_PK15QPointingDevice6QFlagsIN2Qt11MouseBut'
              'tonEEddddddS9_INSA_16KeyboardModifierEE',
              self._addressOf(w), time, self._valueOf(local, 'QPointF'),
              self._valueOf(global_, 'QPointF'), self._addressOf(device),
              b.value, pressure, xTilt, yTilt, tpressure, rotation, z,
              mods.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.TabletEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TabletEvent::TabletEvent(const
      QWindowSystemInterfacePrivate::TabletEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-tabletevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.TabletEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::TabletEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::TabletEvent::TabletEvent(const
      #      QWindowSystemInterfacePrivate::TabletEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TabletEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate11TabletEventC1ERKS0'
              '_',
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

    @staticmethod
    def handleTabletEvent(*__, **_) -> Never:
      """
      Qt's 'void
      QWindowSystemInterfacePrivate::TabletEvent::handleTabletEvent(QWindow
      *w, const QPointF &local, const QPointF &global, int device, int
      pointerType, Qt::MouseButtons buttons, qreal pressure, qreal xTilt,
      qreal yTilt, qreal tangentialPressure, qreal rotation, qreal z, qint64
      uid, Qt::KeyboardModifiers modifiers)': cannot be called and cannot be
      called through the meta-object and cannot be copied: no header file has
      its code, Qt's source does not mark it or its class for use from
      outside Qt or writes it 'inline' or nowhere, and it is no signal, slot
      or invokable function giving back nothing, of a class built on QObject,
      and Qt's source has no code for it that could be told from the rest.
      """
      raise NotImplementedError(
          "'QWindowSystemInterfacePrivate.TabletEvent.handleTabletEvent' "
          "has no cute function yet. Qt's 'void "
          "QWindowSystemInterfacePrivate::TabletEvent::handleTabletEvent(QWi"
          "ndow *w, const QPointF &local, const QPointF &global, int "
          "device, int pointerType, Qt::MouseButtons buttons, qreal "
          "pressure, qreal xTilt, qreal yTilt, qreal tangentialPressure, "
          "qreal rotation, qreal z, qint64 uid, Qt::KeyboardModifiers "
          "modifiers)': cannot be called and cannot be called through the "
          "meta-object and cannot be copied: no header file has its code, "
          "Qt's source does not mark it or its class for use from outside "
          "Qt or writes it 'inline' or nowhere, and it is no signal, slot "
          "or invokable function giving back nothing, of a class built on "
          "QObject, and Qt's source has no code for it that could be told "
          "from the rest.")

  class TabletLeaveProximityEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::TabletLeaveProximityEvent: a plain Python
    object standing in front of one C++
    QWindowSystemInterfacePrivate::TabletLeaveProximityEvent.

    C++ hands a QWindowSystemInterfacePrivate::TabletLeaveProximityEvent
    around as a copy, so every C++
    QWindowSystemInterfacePrivate::TabletLeaveProximityEvent behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::TabletLeaveProximityEvent yet. It can be
    made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::
      ~TabletLeaveProximityEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::TabletLeaveProximityEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::TabletLeaveProximityEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent back gives a
      copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPointF = WAIT['QPointF']
      QPointingDevice = WAIT['QPointingDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::TabletLeaveProximityEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::TabletLeaveProximityEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::TabletLeaveProximityEvent behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate25TabletLeaveProximityEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TabletLeaveProximityEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::TabletLeaveProximityEvent
      made by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.TabletLeaveProximityEvent(self)

    def __deepcopy__(self, memo: dict) -> TabletLeaveProximityEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::TabletLeaveProximityEvent whole."""
      return QWindowSystemInterfacePrivate.TabletLeaveProximityEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(
        QWindow, int, QPointF, QPointF, QPointingDevice, Qt.MouseButtons,
        float, float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        QWindow, int, QPointF, QPointF, NoneType, Qt.MouseButtons, float,
        float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPointingDevice, Qt.MouseButtons,
        float, float, float, float, float, Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QPointF, QPointF, NoneType, Qt.MouseButtons, float,
        float, float, float, float, Qt.KeyboardModifiers,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        local: QPointF,
        global_: QPointF,
        device: Optional[QPointingDevice],
        b: Qt.MouseButtons,
        xTilt: float,
        yTilt: float,
        tpressure: float,
        rotation: float,
        z: float,
        mods: Qt.KeyboardModifiers,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::
      TabletLeaveProximityEvent(QWindow *w, ulong time, const QPointF &local,
      const QPointF &global, const QPointingDevice *device, Qt::MouseButtons
      b, qreal xTilt, qreal yTilt, qreal tpressure, qreal rotation, qreal z,
      Qt::KeyboardModifiers mods)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-tabletleaveproximityevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      local : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      global_ : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      device : Optional[QPointingDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      b : Qt.MouseButtons
        Passed on as its number.

      xTilt : float
        Passed on as it is.

      yTilt : float
        Passed on as it is.

      tpressure : float
        Passed on as it is.

      rotation : float
        Passed on as it is.

      z : float
        Passed on as it is.

      mods : Qt.KeyboardModifiers
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::
      #      TabletLeaveProximityEvent(QWindow *w, ulong time, const QPointF
      #      &local, const QPointF &global, const QPointingDevice *device,
      #      Qt::MouseButtons b, qreal xTilt, qreal yTilt, qreal tpressure,
      #      qreal rotation, qreal z, Qt::KeyboardModifiers mods)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TabletLeaveProximityEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate25TabletLeaveProximi'
              'tyEventC1EP7QWindowmRK7QPointFS5_PK15QPointingDevice6QFlagsI'
              'N2Qt11MouseButtonEEdddddS9_INSA_16KeyboardModifierEE',
              self._addressOf(w), time, self._valueOf(local, 'QPointF'),
              self._valueOf(global_, 'QPointF'), self._addressOf(device),
              b.value, xTilt, yTilt, tpressure, rotation, z, mods.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.TabletLeaveProximityEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::
      TabletLeaveProximityEvent(const
      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-tabletleaveproximityevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.TabletLeaveProximityEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::TabletLeaveProximityEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::
      #      TabletLeaveProximityEvent(const
      #      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TabletLeaveProximityEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate25TabletLeaveProximi'
              'tyEventC1ERKS0_',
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

  class ThemeChangeEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::ThemeChangeEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::ThemeChangeEvent.

    C++ hands a QWindowSystemInterfacePrivate::ThemeChangeEvent around as a
    copy, so every C++ QWindowSystemInterfacePrivate::ThemeChangeEvent behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::ThemeChangeEvent yet.
    It can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterfacePrivate::ThemeChangeEvent::~ThemeChangeEvent()':
      the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::ThemeChangeEvent by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::ThemeChangeEvent is created at
      the first use, not by
      'QWindowSystemInterfacePrivate::ThemeChangeEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::ThemeChangeEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::ThemeChangeEvent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::ThemeChangeEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::ThemeChangeEvent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::ThemeChangeEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate16ThemeChangeEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ThemeChangeEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::ThemeChangeEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::ThemeChangeEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.ThemeChangeEvent(self)

    def __deepcopy__(self, memo: dict) -> ThemeChangeEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::ThemeChangeEvent whole."""
      return QWindowSystemInterfacePrivate.ThemeChangeEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ThemeChangeEvent::ThemeChangeEvent()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-themechangeevent.html
      """
      #  QWindowSystemInterfacePrivate::ThemeChangeEvent::ThemeChangeEvent()
      self._noteCreation(
          QWindowSystemInterfacePrivate.ThemeChangeEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16ThemeChangeEventC1'
              'Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.ThemeChangeEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::ThemeChangeEvent::ThemeChangeEvent(
      const QWindowSystemInterfacePrivate::ThemeChangeEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-themechangeevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.ThemeChangeEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::ThemeChangeEvent, which stays Python's
        own.
      """
      #  QWindowSystemInterfacePrivate::ThemeChangeEvent::
      #      ThemeChangeEvent(const
      #      QWindowSystemInterfacePrivate::ThemeChangeEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.ThemeChangeEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate16ThemeChangeEventC1'
              'ERKS0_',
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

  class TouchEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::TouchEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::TouchEvent.

    C++ hands a QWindowSystemInterfacePrivate::TouchEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::TouchEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::TouchEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::TouchEvent that Python can read are
    attributes, 2 in all: 'points', 'touchType'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::TouchEvent::~TouchEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::TouchEvent by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::TouchEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::TouchEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::TouchEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::TouchEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QEventPoint = WAIT['QEventPoint']
      QPointingDevice = WAIT['QPointingDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::TouchEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::TouchEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::TouchEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10TouchEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::TouchEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    points = Field()
    touchType = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @points.GET
    def _getPoints(self) -> QList[QEventPoint]:
      """
      Reads Qt's data member 'QList<QEventPoint>
      QWindowSystemInterfacePrivate::TouchEvent::points' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::TouchEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QEventPoint>
      #      QWindowSystemInterfacePrivate::TouchEvent::points
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10TouchEvent6points',
      )
      from . import QEventPoint
      return QList[QEventPoint]._cuteInside(address, self)

    @touchType.GET
    def _getTouchType(self) -> QEvent.Type:
      """
      Reads Qt's data member 'QEvent::Type
      QWindowSystemInterfacePrivate::TouchEvent::touchType'.
      """
      #  reads the data member QEvent::Type
      #      QWindowSystemInterfacePrivate::TouchEvent::touchType
      return QEvent.Type(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10TouchEvent9touchType',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @points.SET
    def _setPoints(self, value: QList[QEventPoint]) -> None:
      """
      Writes Qt's data member 'QList<QEventPoint>
      QWindowSystemInterfacePrivate::TouchEvent::points'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QEventPoint
      if isinstance(value, (list, tuple)):
        value = QList[QEventPoint](value)
      if not isinstance(value, QList[QEventPoint]):
        raise TypeException('points', value, QList[QEventPoint])
      #  writes the data member QList<QEventPoint>
      #      QWindowSystemInterfacePrivate::TouchEvent::points
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10TouchEvent6points',
          self._valueOf(value),
      )

    @touchType.SET
    def _setTouchType(self, value: QEvent.Type) -> None:
      """
      Writes Qt's data member 'QEvent::Type
      QWindowSystemInterfacePrivate::TouchEvent::touchType'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QEvent.Type):
        raise TypeException('touchType', value, QEvent.Type)
      #  writes the data member QEvent::Type
      #      QWindowSystemInterfacePrivate::TouchEvent::touchType
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10TouchEvent9touchType',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TouchEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::TouchEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::TouchEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.TouchEvent(self)

    def __deepcopy__(self, memo: dict) -> TouchEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::TouchEvent whole."""
      return QWindowSystemInterfacePrivate.TouchEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(
        QWindow, int, QEvent.Type, QPointingDevice, QList[QEventPoint],
        Qt.KeyboardModifiers,
    )
    @overload(
        QWindow, int, QEvent.Type, NoneType, QList[QEventPoint],
        Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QEvent.Type, QPointingDevice, QList[QEventPoint],
        Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QEvent.Type, NoneType, QList[QEventPoint],
        Qt.KeyboardModifiers,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        t: QEvent.Type,
        device: Optional[QPointingDevice],
        p: QList[QEventPoint],
        mods: Qt.KeyboardModifiers,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TouchEvent::TouchEvent(QWindow *w,
      ulong time, QEvent::Type t, const QPointingDevice *device, const
      QList<QEventPoint> &p, Qt::KeyboardModifiers mods)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-touchevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      t : QEvent.Type
        Passed on as its number.

      device : Optional[QPointingDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      p : QList[QEventPoint]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.

      mods : Qt.KeyboardModifiers
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::TouchEvent::TouchEvent(QWindow *w,
      #      ulong time, QEvent::Type t, const QPointingDevice *device, const
      #      QList<QEventPoint> &p, Qt::KeyboardModifiers mods)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TouchEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10TouchEventC1EP7QWi'
              'ndowmN6QEvent4TypeEPK15QPointingDeviceRK5QListI11QEventPoint'
              'E6QFlagsIN2Qt16KeyboardModifierEE',
              self._addressOf(w), time, t.value, self._addressOf(device),
              self._valueOf(p), mods.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.TouchEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::TouchEvent::TouchEvent(const
      QWindowSystemInterfacePrivate::TouchEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-touchevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.TouchEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::TouchEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::TouchEvent::TouchEvent(const
      #      QWindowSystemInterfacePrivate::TouchEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.TouchEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10TouchEventC1ERKS0_',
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

  class UserEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::UserEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::UserEvent.

    C++ hands a QWindowSystemInterfacePrivate::UserEvent around as a copy, so
    every C++ QWindowSystemInterfacePrivate::UserEvent behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::UserEvent yet. It can
    be made from Python, in 1 way; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::UserEvent that Python can read are
    attributes, 2 in all: 'window', 'timestamp'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::UserEvent::UserEvent(QWindow *w,
      ulong time, EventType t)': names the enum
      'QWindowSystemInterfacePrivate::EventType', whose class cannot be named
      here.
    - Qt's 'QWindowSystemInterfacePrivate::UserEvent::~UserEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::UserEvent by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::UserEvent::window': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::UserEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::UserEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::UserEvent back gives
      a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::UserEvent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::UserEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::UserEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::UserEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate9UserEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::UserEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    window = Field()
    timestamp = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::UserEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::UserEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate9UserEvent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @timestamp.GET
    def _getTimestamp(self) -> int:
      """
      Reads Qt's data member 'unsigned long
      QWindowSystemInterfacePrivate::UserEvent::timestamp'.
      """
      #  reads the data member unsigned long
      #      QWindowSystemInterfacePrivate::UserEvent::timestamp
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate9UserEvent9timestamp',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @timestamp.SET
    def _setTimestamp(self, value: int) -> None:
      """
      Writes Qt's data member 'unsigned long
      QWindowSystemInterfacePrivate::UserEvent::timestamp'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timestamp', value, int)
      #  writes the data member unsigned long
      #      QWindowSystemInterfacePrivate::UserEvent::timestamp
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate9UserEvent9timestamp',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> UserEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::UserEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::UserEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.UserEvent(self)

    def __deepcopy__(self, memo: dict) -> UserEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::UserEvent whole."""
      return QWindowSystemInterfacePrivate.UserEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.UserEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::UserEvent::UserEvent(const
      QWindowSystemInterfacePrivate::UserEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-userevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.UserEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::UserEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::UserEvent::UserEvent(const
      #      QWindowSystemInterfacePrivate::UserEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.UserEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate9UserEventC1ERKS0_',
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

  class WheelEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::WheelEvent: a plain
    Python object standing in front of one C++
    QWindowSystemInterfacePrivate::WheelEvent.

    C++ hands a QWindowSystemInterfacePrivate::WheelEvent around as a copy,
    so every C++ QWindowSystemInterfacePrivate::WheelEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWindowSystemInterfacePrivate::WheelEvent yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::WheelEvent that Python can read are
    attributes, 9 in all: 'pixelDelta', 'angleDelta', 'qt4Delta',
    'qt4Orientation', 'localPos', 'globalPos', 'phase', 'source', 'inverted';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::WheelEvent::~WheelEvent()': the
      destructor: Python removes its C++
      QWindowSystemInterfacePrivate::WheelEvent by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::WheelEvent is created at the
      first use, not by 'QWindowSystemInterfacePrivate::WheelEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::WheelEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::WheelEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QPoint = WAIT['QPoint']
      QPointF = WAIT['QPointF']
      QPointingDevice = WAIT['QPointingDevice']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::WheelEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::WheelEvent()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::WheelEvent behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate10WheelEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWindowSystemInterfacePrivate::WheelEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    pixelDelta = Field()
    angleDelta = Field()
    qt4Delta = Field()
    qt4Orientation = Field()
    localPos = Field()
    globalPos = Field()
    phase = Field()
    source = Field()
    inverted = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pixelDelta.GET
    def _getPixelDelta(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::WheelEvent::pixelDelta' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::WheelEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint
      #      QWindowSystemInterfacePrivate::WheelEvent::pixelDelta
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent10pixelDel'
          'ta',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    @angleDelta.GET
    def _getAngleDelta(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::WheelEvent::angleDelta' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::WheelEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint
      #      QWindowSystemInterfacePrivate::WheelEvent::angleDelta
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent10angleDel'
          'ta',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    @qt4Delta.GET
    def _getQt4Delta(self) -> int:
      """
      Reads Qt's data member 'int
      QWindowSystemInterfacePrivate::WheelEvent::qt4Delta'.
      """
      #  reads the data member int
      #      QWindowSystemInterfacePrivate::WheelEvent::qt4Delta
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent8qt4Delta',
      )

    @qt4Orientation.GET
    def _getQt4Orientation(self) -> Qt.Orientation:
      """
      Reads Qt's data member 'Qt::Orientation
      QWindowSystemInterfacePrivate::WheelEvent::qt4Orientation'.
      """
      #  reads the data member Qt::Orientation
      #      QWindowSystemInterfacePrivate::WheelEvent::qt4Orientation
      return Qt.Orientation(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent14qt4Orien'
          'tation',
      ))

    @localPos.GET
    def _getLocalPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::WheelEvent::localPos' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::WheelEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::WheelEvent::localPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent8localPos',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @globalPos.GET
    def _getGlobalPos(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::WheelEvent::globalPos' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QWindowSystemInterfacePrivate::WheelEvent. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPointF
      #      QWindowSystemInterfacePrivate::WheelEvent::globalPos
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent9globalPos',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @phase.GET
    def _getPhase(self) -> Qt.ScrollPhase:
      """
      Reads Qt's data member 'Qt::ScrollPhase
      QWindowSystemInterfacePrivate::WheelEvent::phase'.
      """
      #  reads the data member Qt::ScrollPhase
      #      QWindowSystemInterfacePrivate::WheelEvent::phase
      return Qt.ScrollPhase(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent5phase',
      ))

    @source.GET
    def _getSource(self) -> Qt.MouseEventSource:
      """
      Reads Qt's data member 'Qt::MouseEventSource
      QWindowSystemInterfacePrivate::WheelEvent::source'.
      """
      #  reads the data member Qt::MouseEventSource
      #      QWindowSystemInterfacePrivate::WheelEvent::source
      return Qt.MouseEventSource(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent6source',
      ))

    @inverted.GET
    def _getInverted(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowSystemInterfacePrivate::WheelEvent::inverted'.
      """
      #  reads the data member bool
      #      QWindowSystemInterfacePrivate::WheelEvent::inverted
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate10WheelEvent8inverted',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pixelDelta.SET
    def _setPixelDelta(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::WheelEvent::pixelDelta'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('pixelDelta', value, QPoint)
      #  writes the data member QPoint
      #      QWindowSystemInterfacePrivate::WheelEvent::pixelDelta
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent10pixelDel'
          'ta',
          self._valueOf(value),
      )

    @angleDelta.SET
    def _setAngleDelta(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint
      QWindowSystemInterfacePrivate::WheelEvent::angleDelta'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('angleDelta', value, QPoint)
      #  writes the data member QPoint
      #      QWindowSystemInterfacePrivate::WheelEvent::angleDelta
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent10angleDel'
          'ta',
          self._valueOf(value),
      )

    @qt4Delta.SET
    def _setQt4Delta(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QWindowSystemInterfacePrivate::WheelEvent::qt4Delta'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('qt4Delta', value, int)
      #  writes the data member int
      #      QWindowSystemInterfacePrivate::WheelEvent::qt4Delta
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent8qt4Delta',
          value,
      )

    @qt4Orientation.SET
    def _setQt4Orientation(self, value: Qt.Orientation) -> None:
      """
      Writes Qt's data member 'Qt::Orientation
      QWindowSystemInterfacePrivate::WheelEvent::qt4Orientation'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.Orientation):
        raise TypeException('qt4Orientation', value, Qt.Orientation)
      #  writes the data member Qt::Orientation
      #      QWindowSystemInterfacePrivate::WheelEvent::qt4Orientation
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent14qt4Orien'
          'tation',
          value.value,
      )

    @localPos.SET
    def _setLocalPos(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::WheelEvent::localPos'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('localPos', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::WheelEvent::localPos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent8localPos',
          self._valueOf(value, 'QPointF'),
      )

    @globalPos.SET
    def _setGlobalPos(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QWindowSystemInterfacePrivate::WheelEvent::globalPos'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('globalPos', value, QPointF)
      #  writes the data member QPointF
      #      QWindowSystemInterfacePrivate::WheelEvent::globalPos
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent9globalPos',
          self._valueOf(value, 'QPointF'),
      )

    @phase.SET
    def _setPhase(self, value: Qt.ScrollPhase) -> None:
      """
      Writes Qt's data member 'Qt::ScrollPhase
      QWindowSystemInterfacePrivate::WheelEvent::phase'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.ScrollPhase):
        raise TypeException('phase', value, Qt.ScrollPhase)
      #  writes the data member Qt::ScrollPhase
      #      QWindowSystemInterfacePrivate::WheelEvent::phase
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent5phase',
          value.value,
      )

    @source.SET
    def _setSource(self, value: Qt.MouseEventSource) -> None:
      """
      Writes Qt's data member 'Qt::MouseEventSource
      QWindowSystemInterfacePrivate::WheelEvent::source'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.MouseEventSource):
        raise TypeException('source', value, Qt.MouseEventSource)
      #  writes the data member Qt::MouseEventSource
      #      QWindowSystemInterfacePrivate::WheelEvent::source
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent6source',
          value.value,
      )

    @inverted.SET
    def _setInverted(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowSystemInterfacePrivate::WheelEvent::inverted'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('inverted', value, bool)
      #  writes the data member bool
      #      QWindowSystemInterfacePrivate::WheelEvent::inverted
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate10WheelEvent8inverted',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WheelEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::WheelEvent made by Qt's copy
      constructor: a C++ QWindowSystemInterfacePrivate::WheelEvent of its
      own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.WheelEvent(self)

    def __deepcopy__(self, memo: dict) -> WheelEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::WheelEvent whole."""
      return QWindowSystemInterfacePrivate.WheelEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(
        QWindow, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers,
    )
    @overload(
        QWindow, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase,
    )
    @overload(
        QWindow, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource,
    )
    @overload(
        QWindow, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
    )
    @overload(
        QWindow, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
        QPointingDevice,
    )
    @overload(
        QWindow, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
        NoneType,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
        QPointingDevice,
    )
    @overload(
        NoneType, int, QPointF, QPointF, QPoint, QPoint, int, Qt.Orientation,
        Qt.KeyboardModifiers, Qt.ScrollPhase, Qt.MouseEventSource, bool,
        NoneType,
    )
    def __init__(
        self,
        w: Optional[QWindow],
        time: int,
        local: QPointF,
        global_: QPointF,
        pixelD: QPoint,
        angleD: QPoint,
        qt4D: int,
        qt4O: Qt.Orientation,
        mods: Qt.KeyboardModifiers,
        phase: Qt.ScrollPhase = Qt.ScrollPhase.NoScrollPhase,
        src: Qt.MouseEventSource = (
            Qt.MouseEventSource.MouseEventNotSynthesized),
        inverted: bool = False,
        device: Optional[QPointingDevice] = ...,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WheelEvent::WheelEvent(QWindow *w,
      ulong time, const QPointF &local, const QPointF &global, QPoint pixelD,
      QPoint angleD, int qt4D, Qt::Orientation qt4O, Qt::KeyboardModifiers
      mods, Qt::ScrollPhase phase, Qt::MouseEventSource src, bool inverted,
      const QPointingDevice *device)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-wheelevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      time : int
        Passed on as it is.

      local : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      global_ : QPointF
        Passed on as a value: Qt reads the C++ QPointF, which stays Python's
        own.

      pixelD : QPoint
        Passed on as a value: Qt reads the C++ QPoint, which stays Python's
        own.

      angleD : QPoint
        Passed on as a value: Qt reads the C++ QPoint, which stays Python's
        own.

      qt4D : int
        Passed on as it is.

      qt4O : Qt.Orientation
        Passed on as its number.

      mods : Qt.KeyboardModifiers
        Passed on as its number.

      phase : Qt.ScrollPhase
        Passed on as its number. May be left out, as in Qt: it is then
        Qt.ScrollPhase.NoScrollPhase.

      src : Qt.MouseEventSource
        Passed on as its number. May be left out, as in Qt: it is then
        Qt.MouseEventSource.MouseEventNotSynthesized.

      inverted : bool
        Passed on as it is. May be left out, as in Qt: it is then False.

      device : Optional[QPointingDevice]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: what
        'QPointingDevice.primaryPointingDevice()' gives is then passed on.
      """
      #  QWindowSystemInterfacePrivate::WheelEvent::WheelEvent(QWindow *w,
      #      ulong time, const QPointF &local, const QPointF &global, QPoint
      #      pixelD, QPoint angleD, int qt4D, Qt::Orientation qt4O,
      #      Qt::KeyboardModifiers mods, Qt::ScrollPhase phase,
      #      Qt::MouseEventSource src, bool inverted, const QPointingDevice
      #      *device)
      if device is ...:
        from . import QPointingDevice
        device = QPointingDevice.primaryPointingDevice()
      self._noteCreation(
          QWindowSystemInterfacePrivate.WheelEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10WheelEventC1EP7QWi'
              'ndowmRK7QPointFS5_6QPointS6_iN2Qt11OrientationE6QFlagsINS7_1'
              '6KeyboardModifierEENS7_11ScrollPhaseENS7_16MouseEventSourceE'
              'bPK15QPointingDevice',
              self._addressOf(w), time, self._valueOf(local, 'QPointF'),
              self._valueOf(global_, 'QPointF'), self._valueOf(pixelD),
              self._valueOf(angleD), qt4D, qt4O.value, mods.value,
              phase.value, src.value, inverted, self._addressOf(device),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.WheelEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WheelEvent::WheelEvent(const
      QWindowSystemInterfacePrivate::WheelEvent &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-wheelevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.WheelEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::WheelEvent, which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::WheelEvent::WheelEvent(const
      #      QWindowSystemInterfacePrivate::WheelEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WheelEvent, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate10WheelEventC1ERKS0_',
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

  class WindowDevicePixelRatioChangedEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent.

    C++ hands a
    QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent around
    as a copy, so every C++
    QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent
    that Python can read are attributes, 1 in all: 'window'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent::
      ~WindowDevicePixelRatioChangedEvent()': the destructor: Python removes
      its C++
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent by
      it, and has no other use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent::
      window': a data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent(
      ...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent back
      gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent'

    #  What C++ makes a
    #  QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent of,
    #  unasked, where a
    #  QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent is
    #  taken: the one argument of each constructor Qt does not declare
    #  'explicit'. A call given one of these where a
    #  QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent is
    #  taken makes one of it; see 'CuteSpace'.
    __implicit_from__ = ('QWindow',)

    #  Qt's
    #  '~QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate34WindowDevicePixelRatioChangedEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    window = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::
      #      WindowDevicePixelRatioChangedEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate34WindowDevicePixelRat'
          'ioChangedEvent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WindowDevicePixelRatioChangedEvent:
      """
      Gives a new
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent made
      by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent of
      its own, which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.WindowDevicePixelRatioChangedEvent(self)

    def __deepcopy__(self, memo: dict) -> WindowDevicePixelRatioChangedEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent whole."""
      return QWindowSystemInterfacePrivate.WindowDevicePixelRatioChangedEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow)
    @overload(NoneType)
    def __init__(self, w: Optional[QWindow]) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent::
      WindowDevicePixelRatioChangedEvent(QWindow *w)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowdevicepixelratiochangedevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent::
      #      WindowDevicePixelRatioChangedEvent(QWindow *w)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowDevicePixelRatioChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate34WindowDevicePixelR'
              'atioChangedEventC1EP7QWindow',
              self._addressOf(w),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.WindowDevicePixelRatioChangedEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent::
      WindowDevicePixelRatioChangedEvent(const
      QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowdevicepixelratiochangedevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.WindowDevicePixelRatioChangedEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent,
        which stays Python's own.
      """
      #  QWindowSystemInterfacePrivate::WindowDevicePixelRatioChangedEvent::
      #      WindowDevicePixelRatioChangedEvent(const
      #      QWindowSystemInterfacePrivate::
      #      WindowDevicePixelRatioChangedEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowDevicePixelRatioChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate34WindowDevicePixelR'
              'atioChangedEventC1ERKS0_',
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

  class WindowScreenChangedEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent: a plain Python
    object standing in front of one C++
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent.

    C++ hands a QWindowSystemInterfacePrivate::WindowScreenChangedEvent
    around as a copy, so every C++
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent that Python can
    read are attributes, 2 in all: 'window', 'screen'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::WindowScreenChangedEvent::
      ~WindowScreenChangedEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent by it, and has
      no other use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::window': a
      data member of a type Python has no way to hand over yet.
    - Qt's 'writes the data member QPointer<QScreen>
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::screen': a
      data member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::WindowScreenChangedEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::WindowScreenChangedEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent back gives a
      copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QScreen = WAIT['QScreen']
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::WindowScreenChangedEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::WindowScreenChangedEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::WindowScreenChangedEvent behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate24WindowScreenChangedEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::WindowScreenChangedEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    window = Field()
    screen = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate24WindowScreenChangedE'
          'vent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @screen.GET
    def _getScreen(self) -> Optional[QScreen]:
      """
      Reads Qt's data member 'QPointer<QScreen>
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::screen'.
      """
      #  reads the data member QPointer<QScreen>
      #      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::screen
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate24WindowScreenChangedE'
          'vent6screen',
      )
      from . import QScreen
      return QScreen._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WindowScreenChangedEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::WindowScreenChangedEvent
      made by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.WindowScreenChangedEvent(self)

    def __deepcopy__(self, memo: dict) -> WindowScreenChangedEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::WindowScreenChangedEvent whole."""
      return QWindowSystemInterfacePrivate.WindowScreenChangedEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, QScreen)
    @overload(QWindow, NoneType)
    @overload(NoneType, QScreen)
    @overload(NoneType, NoneType)
    def __init__(self, w: Optional[QWindow], s: Optional[QScreen]) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WindowScreenChangedEvent::
      WindowScreenChangedEvent(QWindow *w, QScreen *s)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowscreenchangedevent.html

      Parameters
      ----------

      w : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      s : Optional[QScreen]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QWindowSystemInterfacePrivate::WindowScreenChangedEvent::
      #      WindowScreenChangedEvent(QWindow *w, QScreen *s)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowScreenChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate24WindowScreenChange'
              'dEventC1EP7QWindowP7QScreen',
              self._addressOf(w), self._addressOf(s),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.WindowScreenChangedEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WindowScreenChangedEvent::
      WindowScreenChangedEvent(const
      QWindowSystemInterfacePrivate::WindowScreenChangedEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowscreenchangedevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.WindowScreenChangedEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::WindowScreenChangedEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::WindowScreenChangedEvent::
      #      WindowScreenChangedEvent(const
      #      QWindowSystemInterfacePrivate::WindowScreenChangedEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowScreenChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate24WindowScreenChange'
              'dEventC1ERKS0_',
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

  class WindowStateChangedEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::WindowStateChangedEvent: a plain Python
    object standing in front of one C++
    QWindowSystemInterfacePrivate::WindowStateChangedEvent.

    C++ hands a QWindowSystemInterfacePrivate::WindowStateChangedEvent around
    as a copy, so every C++
    QWindowSystemInterfacePrivate::WindowStateChangedEvent behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    QWindowSystemInterfacePrivate::WindowStateChangedEvent yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::WindowStateChangedEvent that Python can
    read are attributes, 3 in all: 'window', 'newState', 'oldState'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::WindowStateChangedEvent::
      ~WindowStateChangedEvent()': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::WindowStateChangedEvent by it, and has
      no other use for it.
    - Qt's 'writes the data member QPointer<QWindow>
      QWindowSystemInterfacePrivate::WindowStateChangedEvent::window': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::WindowStateChangedEvent is
      created at the first use, not by
      'QWindowSystemInterfacePrivate::WindowStateChangedEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QWindowSystemInterfacePrivate::WindowStateChangedEvent back gives a
      copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::WindowStateChangedEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QWindow = WAIT['QWindow']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::WindowStateChangedEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::WindowStateChangedEvent()'.
    #  Naming it makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::WindowStateChangedEvent behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate23WindowStateChangedEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::WindowStateChangedEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    window = Field()
    newState = Field()
    oldState = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @window.GET
    def _getWindow(self) -> Optional[QWindow]:
      """
      Reads Qt's data member 'QPointer<QWindow>
      QWindowSystemInterfacePrivate::WindowStateChangedEvent::window'.
      """
      #  reads the data member QPointer<QWindow>
      #      QWindowSystemInterfacePrivate::WindowStateChangedEvent::window
      address = self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate23WindowStateChangedEv'
          'ent6window',
      )
      from . import QWindow
      return QWindow._cuteAt(address)

    @newState.GET
    def _getNewState(self) -> Qt.WindowStates:
      """
      Reads Qt's data member 'Qt::WindowStates
      QWindowSystemInterfacePrivate::WindowStateChangedEvent::newState'.
      """
      #  reads the data member Qt::WindowStates
      #      QWindowSystemInterfacePrivate::WindowStateChangedEvent::newState
      return Qt.WindowStates(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate23WindowStateChangedEv'
          'ent8newState',
      ))

    @oldState.GET
    def _getOldState(self) -> Qt.WindowStates:
      """
      Reads Qt's data member 'Qt::WindowStates
      QWindowSystemInterfacePrivate::WindowStateChangedEvent::oldState'.
      """
      #  reads the data member Qt::WindowStates
      #      QWindowSystemInterfacePrivate::WindowStateChangedEvent::oldState
      return Qt.WindowStates(self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate23WindowStateChangedEv'
          'ent8oldState',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @newState.SET
    def _setNewState(self, value: Qt.WindowStates) -> None:
      """
      Writes Qt's data member 'Qt::WindowStates
      QWindowSystemInterfacePrivate::WindowStateChangedEvent::newState'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.WindowStates):
        raise TypeException('newState', value, Qt.WindowStates)
      #  writes the data member Qt::WindowStates
      #      QWindowSystemInterfacePrivate::WindowStateChangedEvent::newState
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate23WindowStateChangedEv'
          'ent8newState',
          value.value,
      )

    @oldState.SET
    def _setOldState(self, value: Qt.WindowStates) -> None:
      """
      Writes Qt's data member 'Qt::WindowStates
      QWindowSystemInterfacePrivate::WindowStateChangedEvent::oldState'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.WindowStates):
        raise TypeException('oldState', value, Qt.WindowStates)
      #  writes the data member Qt::WindowStates
      #      QWindowSystemInterfacePrivate::WindowStateChangedEvent::oldState
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate23WindowStateChangedEv'
          'ent8oldState',
          value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WindowStateChangedEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::WindowStateChangedEvent made
      by Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::WindowStateChangedEvent of its own,
      which Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.WindowStateChangedEvent(self)

    def __deepcopy__(self, memo: dict) -> WindowStateChangedEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::WindowStateChangedEvent whole."""
      return QWindowSystemInterfacePrivate.WindowStateChangedEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QWindow, Qt.WindowStates, Qt.WindowStates)
    @overload(NoneType, Qt.WindowStates, Qt.WindowStates)
    def __init__(
        self,
        _window: Optional[QWindow],
        _newState: Qt.WindowStates,
        _oldState: Qt.WindowStates,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WindowStateChangedEvent::
      WindowStateChangedEvent(QWindow *_window, Qt::WindowStates _newState,
      Qt::WindowStates _oldState)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowstatechangedevent.html

      Parameters
      ----------

      _window : Optional[QWindow]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      _newState : Qt.WindowStates
        Passed on as its number.

      _oldState : Qt.WindowStates
        Passed on as its number.
      """
      #  QWindowSystemInterfacePrivate::WindowStateChangedEvent::
      #      WindowStateChangedEvent(QWindow *_window, Qt::WindowStates
      #      _newState, Qt::WindowStates _oldState)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowStateChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate23WindowStateChanged'
              'EventC1EP7QWindow6QFlagsIN2Qt11WindowStateEES6_',
              self._addressOf(_window), _newState.value, _oldState.value,
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.WindowStateChangedEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WindowStateChangedEvent::
      WindowStateChangedEvent(const
      QWindowSystemInterfacePrivate::WindowStateChangedEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowstatechangedevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.WindowStateChangedEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::WindowStateChangedEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::WindowStateChangedEvent::
      #      WindowStateChangedEvent(const
      #      QWindowSystemInterfacePrivate::WindowStateChangedEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowStateChangedEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate23WindowStateChanged'
              'EventC1ERKS0_',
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

  class WindowSystemEvent(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWindowSystemInterfacePrivate::WindowSystemEvent: a
    plain Python object standing in front of one C++
    QWindowSystemInterfacePrivate::WindowSystemEvent.

    C++ hands a QWindowSystemInterfacePrivate::WindowSystemEvent around as a
    copy, so every C++ QWindowSystemInterfacePrivate::WindowSystemEvent
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QWindowSystemInterfacePrivate::WindowSystemEvent
    that has a ritual and that Python can call so far, 2 names in all:
    'synthetic', 'nullWindow'. It can be made from Python, in 1 way; see
    '__init__'. The data members of Qt's
    QWindowSystemInterfacePrivate::WindowSystemEvent that Python can read are
    attributes, 2 in all: 'flags', 'eventAccepted'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QWindowSystemInterfacePrivate::WindowSystemEvent::WindowSystemEvent(
      EventType t)': names the enum
      'QWindowSystemInterfacePrivate::EventType', whose class cannot be named
      here.
    - Qt's
      'QWindowSystemInterfacePrivate::WindowSystemEvent::~WindowSystemEvent(
      )': the destructor: Python removes its C++
      QWindowSystemInterfacePrivate::WindowSystemEvent by it, and has no
      other use for it.
    - Qt's 'reads the data member EventType
      QWindowSystemInterfacePrivate::WindowSystemEvent::type': gives the enum
      'QWindowSystemInterfacePrivate::EventType', whose class cannot be named
      here.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::WindowSystemEvent is created at
      the first use, not by
      'QWindowSystemInterfacePrivate::WindowSystemEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWindowSystemInterfacePrivate::WindowSystemEvent
      back gives a copy the ritual made for Python, in a new cute
      QWindowSystemInterfacePrivate::WindowSystemEvent.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::WindowSystemEvent'

    #  Qt's '~QWindowSystemInterfacePrivate::WindowSystemEvent()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QWindowSystemInterfacePrivate::WindowSystemEvent behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN29QWindowSystemInterfacePrivate17WindowSystemEventD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QWindowSystemInterfacePrivate::WindowSystemEvent, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    flags = Field()
    eventAccepted = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.GET
    def _getFlags(self) -> int:
      """
      Reads Qt's data member 'int
      QWindowSystemInterfacePrivate::WindowSystemEvent::flags'.
      """
      #  reads the data member int
      #      QWindowSystemInterfacePrivate::WindowSystemEvent::flags
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate17WindowSystemEvent5fl'
          'ags',
      )

    @eventAccepted.GET
    def _getEventAccepted(self) -> bool:
      """
      Reads Qt's data member 'bool
      QWindowSystemInterfacePrivate::WindowSystemEvent::eventAccepted'.
      """
      #  reads the data member bool
      #      QWindowSystemInterfacePrivate::WindowSystemEvent::eventAccepted
      return self.uglySide.call(
          'ritual_get_29QWindowSystemInterfacePrivate17WindowSystemEvent13e'
          'ventAccepted',
      )

    def synthetic(self) -> bool:
      """
      Calls Qt's 'bool
      QWindowSystemInterfacePrivate::WindowSystemEvent::synthetic() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowsystemevent.html
      """
      #  bool QWindowSystemInterfacePrivate::WindowSystemEvent::synthetic()
      #      const
      return self.uglySide.call(
          'ritual_ZNK29QWindowSystemInterfacePrivate17WindowSystemEvent9syn'
          'theticEv',
      )

    def nullWindow(self) -> bool:
      """
      Calls Qt's 'bool
      QWindowSystemInterfacePrivate::WindowSystemEvent::nullWindow() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowsystemevent.html
      """
      #  bool QWindowSystemInterfacePrivate::WindowSystemEvent::nullWindow()
      #      const
      return self.uglySide.call(
          'ritual_ZNK29QWindowSystemInterfacePrivate17WindowSystemEvent10nu'
          'llWindowEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @flags.SET
    def _setFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QWindowSystemInterfacePrivate::WindowSystemEvent::flags'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flags', value, int)
      #  writes the data member int
      #      QWindowSystemInterfacePrivate::WindowSystemEvent::flags
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate17WindowSystemEvent5fl'
          'ags',
          value,
      )

    @eventAccepted.SET
    def _setEventAccepted(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QWindowSystemInterfacePrivate::WindowSystemEvent::eventAccepted'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('eventAccepted', value, bool)
      #  writes the data member bool
      #      QWindowSystemInterfacePrivate::WindowSystemEvent::eventAccepted
      self.uglySide.call(
          'ritual_set_29QWindowSystemInterfacePrivate17WindowSystemEvent13e'
          'ventAccepted',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WindowSystemEvent:
      """
      Gives a new QWindowSystemInterfacePrivate::WindowSystemEvent made by
      Qt's copy constructor: a C++
      QWindowSystemInterfacePrivate::WindowSystemEvent of its own, which
      Python owns, holding what this one holds.
      """
      return QWindowSystemInterfacePrivate.WindowSystemEvent(self)

    def __deepcopy__(self, memo: dict) -> WindowSystemEvent:
      """As '__copy__': C++ copies a QWindowSystemInterfacePrivate::WindowSystemEvent whole."""
      return QWindowSystemInterfacePrivate.WindowSystemEvent(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QWindowSystemInterfacePrivate.WindowSystemEvent,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QWindowSystemInterfacePrivate::WindowSystemEvent::WindowSystemEvent(
      const QWindowSystemInterfacePrivate::WindowSystemEvent &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowsystemevent.html

      Parameters
      ----------

      other : QWindowSystemInterfacePrivate.WindowSystemEvent
        Passed on as a value: Qt reads the C++
        QWindowSystemInterfacePrivate::WindowSystemEvent, which stays
        Python's own.
      """
      #  QWindowSystemInterfacePrivate::WindowSystemEvent::
      #      WindowSystemEvent(const
      #      QWindowSystemInterfacePrivate::WindowSystemEvent &other)
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowSystemEvent,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate17WindowSystemEventC'
              '1ERKS0_',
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

  #  Qt's 'QList<QWindowSystemInterfacePrivate::WindowSystemEvent *>': the
  #  list of QWindowSystemInterfacePrivate::WindowSystemEvent, which
  #  'QList[WindowSystemEvent]' gives. It is made here, so that there is one
  #  as soon as there can be a
  #  QWindowSystemInterfacePrivate::WindowSystemEvent.
  QList.createSpecialization(
      WindowSystemEvent, 'address',
      make='ritual_list_make_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr',
      add='ritual_list_add_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr',
      size='ritual_list_size_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr',
      at='ritual_list_at_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr',
      drop='ritual_list_drop_QWindowSystemInterfacePrivate__WindowSystemEvent_ptr',
  )

  class WindowSystemEventList(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QWindowSystemInterfacePrivate::WindowSystemEventList: a plain Python
    object standing in front of one C++
    QWindowSystemInterfacePrivate::WindowSystemEventList.

    What exists
    -----------

    Every function of Qt's
    QWindowSystemInterfacePrivate::WindowSystemEventList that has a ritual
    and that Python can call so far, 3 names in all: 'clear',
    'nonUserInputEventsQueued', 'count'. It can be made from Python, in 1
    way; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWindowSystemInterfacePrivate::WindowSystemEventList::
      ~WindowSystemEventList()': the destructor: Python never removes a C++
      QWindowSystemInterfacePrivate::WindowSystemEventList.
    - Qt's 'void
      QWindowSystemInterfacePrivate::WindowSystemEventList::prepend(
      WindowSystemEvent *e)': names
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
    - Qt's 'WindowSystemEvent
      *QWindowSystemInterfacePrivate::WindowSystemEventList::
      takeFirstOrReturnNull()': gives
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
    - Qt's 'WindowSystemEvent
      *QWindowSystemInterfacePrivate::WindowSystemEventList::
      takeFirstNonUserInputOrReturnNull()': gives
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
    - Qt's 'void
      QWindowSystemInterfacePrivate::WindowSystemEventList::append(
      WindowSystemEvent *e)': names
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
    - Qt's 'WindowSystemEvent
      *QWindowSystemInterfacePrivate::WindowSystemEventList::
      peekAtFirstOfType(EventType t) const': names the enum
      'QWindowSystemInterfacePrivate::EventType', whose class cannot be named
      here.
    - Qt's 'void
      QWindowSystemInterfacePrivate::WindowSystemEventList::remove(const
      WindowSystemEvent *e)': names
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
    - Qt's 'reads the data member QList<WindowSystemEvent *>
      QWindowSystemInterfacePrivate::WindowSystemEventList::impl': a list of
      'QWindowSystemInterfacePrivate::WindowSystemEvent': names
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.

    What has no ritual
    ------------------

    4 of the 15 functions Qt declares: 4 forbidden.

    What to expect
    --------------

    - The C++ QWindowSystemInterfacePrivate::WindowSystemEventList is created
      at the first use, not by
      'QWindowSystemInterfacePrivate::WindowSystemEventList(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++
      QWindowSystemInterfacePrivate::WindowSystemEventList.
    - Each name of Qt's QWindowSystemInterfacePrivate::WindowSystemEventList
      that has no cute function yet, 'append', 'peekAtFirstOfType',
      'prepend', 'remove', 'takeFirstNonUserInputOrReturnNull',
      'takeFirstOrReturnNull', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWindowSystemInterfacePrivate::WindowSystemEventList'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def count(self) -> int:
      """
      Calls Qt's 'qsizetype
      QWindowSystemInterfacePrivate::WindowSystemEventList::count() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowsystemeventlist.html
      """
      #  qsizetype
      #      QWindowSystemInterfacePrivate::WindowSystemEventList::count()
      #      const
      return self.uglySide.call(
          'ritual_ZNK29QWindowSystemInterfacePrivate21WindowSystemEventList'
          '5countEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
      'QWindowSystemInterfacePrivate::WindowSystemEventList::
      WindowSystemEventList()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowsystemeventlist.html
      """
      #  QWindowSystemInterfacePrivate::WindowSystemEventList::
      #      WindowSystemEventList()
      self._noteCreation(
          QWindowSystemInterfacePrivate.WindowSystemEventList,
          lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN29QWindowSystemInterfacePrivate21WindowSystemEventL'
              'istC1Ev',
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

    def clear(self) -> None:
      """
      Calls Qt's 'void
      QWindowSystemInterfacePrivate::WindowSystemEventList::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowsystemeventlist.html
      """
      #  void QWindowSystemInterfacePrivate::WindowSystemEventList::clear()
      self.uglySide.call(
          'ritual_ZN29QWindowSystemInterfacePrivate21WindowSystemEventList5'
          'clearEv',
      )

    def nonUserInputEventsQueued(self) -> bool:
      """
      Calls Qt's 'bool QWindowSystemInterfacePrivate::WindowSystemEventList::
      nonUserInputEventsQueued()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate-windowsystemeventlist.html
      """
      #  bool QWindowSystemInterfacePrivate::WindowSystemEventList::
      #      nonUserInputEventsQueued()
      return self.uglySide.call(
          'ritual_ZN29QWindowSystemInterfacePrivate21WindowSystemEventList2'
          '4nonUserInputEventsQueuedEv',
      )

    @staticmethod
    def append(*__, **_) -> Never:
      """
      Qt's 'void
      QWindowSystemInterfacePrivate::WindowSystemEventList::append(
      WindowSystemEvent *e)': names
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
      """
      raise NotImplementedError(
          "'QWindowSystemInterfacePrivate.WindowSystemEventList.append' has "
          "no cute function yet. Qt's 'void "
          "QWindowSystemInterfacePrivate::WindowSystemEventList::append(Wind"
          "owSystemEvent *e)': names "
          "'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands "
          "beside this class inside 'QWindowSystemInterfacePrivate' and "
          "cannot be named from here.")

    @staticmethod
    def peekAtFirstOfType(*__, **_) -> Never:
      """
      Qt's 'WindowSystemEvent
      *QWindowSystemInterfacePrivate::WindowSystemEventList::
      peekAtFirstOfType(EventType t) const': names the enum
      'QWindowSystemInterfacePrivate::EventType', whose class cannot be named
      here.
      """
      raise NotImplementedError(
          "'QWindowSystemInterfacePrivate.WindowSystemEventList.peekAtFirstO"
          "fType' has no cute function yet. Qt's 'WindowSystemEvent "
          "*QWindowSystemInterfacePrivate::WindowSystemEventList::peekAtFirs"
          "tOfType(EventType t) const': names the enum "
          "'QWindowSystemInterfacePrivate::EventType', whose class cannot "
          "be named here.")

    @staticmethod
    def prepend(*__, **_) -> Never:
      """
      Qt's 'void
      QWindowSystemInterfacePrivate::WindowSystemEventList::prepend(
      WindowSystemEvent *e)': names
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
      """
      raise NotImplementedError(
          "'QWindowSystemInterfacePrivate.WindowSystemEventList.prepend' "
          "has no cute function yet. Qt's 'void "
          "QWindowSystemInterfacePrivate::WindowSystemEventList::prepend(Win"
          "dowSystemEvent *e)': names "
          "'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands "
          "beside this class inside 'QWindowSystemInterfacePrivate' and "
          "cannot be named from here.")

    @staticmethod
    def remove(*__, **_) -> Never:
      """
      Qt's 'void
      QWindowSystemInterfacePrivate::WindowSystemEventList::remove(const
      WindowSystemEvent *e)': names
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
      """
      raise NotImplementedError(
          "'QWindowSystemInterfacePrivate.WindowSystemEventList.remove' has "
          "no cute function yet. Qt's 'void "
          "QWindowSystemInterfacePrivate::WindowSystemEventList::remove(cons"
          "t WindowSystemEvent *e)': names "
          "'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands "
          "beside this class inside 'QWindowSystemInterfacePrivate' and "
          "cannot be named from here.")

    @staticmethod
    def takeFirstNonUserInputOrReturnNull(*__, **_) -> Never:
      """
      Qt's 'WindowSystemEvent
      *QWindowSystemInterfacePrivate::WindowSystemEventList::
      takeFirstNonUserInputOrReturnNull()': gives
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
      """
      raise NotImplementedError(
          "'QWindowSystemInterfacePrivate.WindowSystemEventList.takeFirstNon"
          "UserInputOrReturnNull' has no cute function yet. Qt's "
          "'WindowSystemEvent "
          "*QWindowSystemInterfacePrivate::WindowSystemEventList::takeFirstN"
          "onUserInputOrReturnNull()': gives "
          "'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands "
          "beside this class inside 'QWindowSystemInterfacePrivate' and "
          "cannot be named from here.")

    @staticmethod
    def takeFirstOrReturnNull(*__, **_) -> Never:
      """
      Qt's 'WindowSystemEvent
      *QWindowSystemInterfacePrivate::WindowSystemEventList::
      takeFirstOrReturnNull()': gives
      'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands beside
      this class inside 'QWindowSystemInterfacePrivate' and cannot be named
      from here.
      """
      raise NotImplementedError(
          "'QWindowSystemInterfacePrivate.WindowSystemEventList.takeFirstOrR"
          "eturnNull' has no cute function yet. Qt's 'WindowSystemEvent "
          "*QWindowSystemInterfacePrivate::WindowSystemEventList::takeFirstO"
          "rReturnNull()': gives "
          "'QWindowSystemInterfacePrivate::WindowSystemEvent', which stands "
          "beside this class inside 'QWindowSystemInterfacePrivate' and "
          "cannot be named from here.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def windowSystemEventsQueued() -> int:
    """
    Calls Qt's 'qsizetype
    QWindowSystemInterfacePrivate::windowSystemEventsQueued()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html
    """
    #  qsizetype QWindowSystemInterfacePrivate::windowSystemEventsQueued()
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate24windowSystemEventsQueued'
        'Ev',
    )

  @staticmethod
  def nonUserInputEventsQueued() -> bool:
    """
    Calls Qt's 'bool
    QWindowSystemInterfacePrivate::nonUserInputEventsQueued()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html
    """
    #  bool QWindowSystemInterfacePrivate::nonUserInputEventsQueued()
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate24nonUserInputEventsQueued'
        'Ev',
    )

  @staticmethod
  def getWindowSystemEvent() -> Optional[WindowSystemEvent]:
    """
    Calls Qt's 'WindowSystemEvent
    *QWindowSystemInterfacePrivate::getWindowSystemEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Returns
    -------

    Optional[WindowSystemEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  WindowSystemEvent
    #      *QWindowSystemInterfacePrivate::getWindowSystemEvent()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate20getWindowSystemEventEv',
    )
    return QWindowSystemInterfacePrivate.WindowSystemEvent._cuteAt(address)

  @staticmethod
  def getNonUserInputWindowSystemEvent() -> Optional[WindowSystemEvent]:
    """
    Calls Qt's 'WindowSystemEvent
    *QWindowSystemInterfacePrivate::getNonUserInputWindowSystemEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Returns
    -------

    Optional[WindowSystemEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  WindowSystemEvent
    #      *QWindowSystemInterfacePrivate::getNonUserInputWindowSystemEvent()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate32getNonUserInputWindowSys'
        'temEventEv',
    )
    return QWindowSystemInterfacePrivate.WindowSystemEvent._cuteAt(address)

  @staticmethod
  @overload(EventType)
  def peekWindowSystemEvent(t: EventType) -> Optional[WindowSystemEvent]:
    """
    Calls Qt's 'WindowSystemEvent
    *QWindowSystemInterfacePrivate::peekWindowSystemEvent(EventType t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    t : EventType
      Passed on as its number.

    Returns
    -------

    Optional[WindowSystemEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  WindowSystemEvent
    #      *QWindowSystemInterfacePrivate::peekWindowSystemEvent(EventType t)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate21peekWindowSystemEventENS'
        '_9EventTypeE',
        t.value,
    )
    return QWindowSystemInterfacePrivate.WindowSystemEvent._cuteAt(address)

  @staticmethod
  @overload(WindowSystemEvent)
  @overload(NoneType)
  def removeWindowSystemEvent(event: Optional[WindowSystemEvent]) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterfacePrivate::removeWindowSystemEvent(WindowSystemEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    event : Optional[WindowSystemEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterfacePrivate::removeWindowSystemEvent(
    #      WindowSystemEvent *event)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate23removeWindowSystemEventE'
        'PNS_17WindowSystemEventE',
        CuteMixin._addressOf(event),
    )

  @staticmethod
  @overload(QList[QWindowSystemInterface.TouchPoint], QWindow)
  @overload(QList[QWindowSystemInterface.TouchPoint], NoneType)
  @overload(QList[QWindowSystemInterface.TouchPoint], QWindow, int)
  @overload(QList[QWindowSystemInterface.TouchPoint], QWindow, NoneType)
  @overload(QList[QWindowSystemInterface.TouchPoint], NoneType, int)
  @overload(QList[QWindowSystemInterface.TouchPoint], NoneType, NoneType)
  def fromNativeTouchPoints(
      points: QList[QWindowSystemInterface.TouchPoint],
      window: Optional[QWindow],
      type: Optional[int] = None,
  ) -> QList[QEventPoint]:
    """
    Calls Qt's 'QList<QEventPoint>
    QWindowSystemInterfacePrivate::fromNativeTouchPoints(const
    QList<QWindowSystemInterface::TouchPoint> &points, const QWindow *window,
    QEvent::Type *type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    points : QList[QWindowSystemInterface.TouchPoint]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : Optional[int]
      The address of a 'QEvent::Type', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    Returns
    -------

    QList[QEventPoint]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QEventPoint>
    #      QWindowSystemInterfacePrivate::fromNativeTouchPoints(const
    #      QList<QWindowSystemInterface::TouchPoint> &points, const QWindow
    #      *window, QEvent::Type *type)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate21fromNativeTouchPointsERK'
        '5QListIN22QWindowSystemInterface10TouchPointEEPK7QWindowPN6QEvent4'
        'TypeE',
        CuteMixin._valueOf(points), CuteMixin._addressOf(window), type,
    )
    from . import QEventPoint
    return QList[QEventPoint]._cuteOwning(address)

  @staticmethod
  @overload(QEventPoint, QWindow)
  @overload(QEventPoint, NoneType)
  def toNativeTouchPoint(
      point: QEventPoint,
      window: Optional[QWindow],
  ) -> QWindowSystemInterface.TouchPoint:
    """
    Calls Qt's 'QWindowSystemInterface::TouchPoint
    QWindowSystemInterfacePrivate::toNativeTouchPoint(const QEventPoint
    &point, const QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QWindowSystemInterface.TouchPoint
      A new cute QWindowSystemInterface::TouchPoint around the copy Qt gave
      back. Python owns it.
    """
    #  QWindowSystemInterface::TouchPoint
    #      QWindowSystemInterfacePrivate::toNativeTouchPoint(const
    #      QEventPoint &point, const QWindow *window)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate18toNativeTouchPointERK11Q'
        'EventPointPK7QWindow',
        CuteMixin._valueOf(point), CuteMixin._addressOf(window),
    )
    return QWindowSystemInterface.TouchPoint._cuteOwning(address)

  @staticmethod
  @overload(QWindowSystemEventHandler)
  @overload(NoneType)
  def installWindowSystemEventHandler(
      handler: Optional[QWindowSystemEventHandler],
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterfacePrivate::installWindowSystemEventHandler(
    QWindowSystemEventHandler *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    handler : Optional[QWindowSystemEventHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterfacePrivate::installWindowSystemEventHandler(
    #      QWindowSystemEventHandler *handler)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate31installWindowSystemEvent'
        'HandlerEP25QWindowSystemEventHandler',
        CuteMixin._addressOf(handler),
    )

  @staticmethod
  @overload(QWindowSystemEventHandler)
  @overload(NoneType)
  def removeWindowSystemEventhandler(
      handler: Optional[QWindowSystemEventHandler],
  ) -> None:
    """
    Calls Qt's 'void
    QWindowSystemInterfacePrivate::removeWindowSystemEventhandler(
    QWindowSystemEventHandler *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    handler : Optional[QWindowSystemEventHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowSystemInterfacePrivate::removeWindowSystemEventhandler(
    #      QWindowSystemEventHandler *handler)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN29QWindowSystemInterfacePrivate30removeWindowSystemEventh'
        'andlerEP25QWindowSystemEventHandler',
        CuteMixin._addressOf(handler),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowSystemInterfacePrivate'

  #  Qt's '~QWindowSystemInterfacePrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QWindowSystemInterfacePrivate behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QWindowSystemInterfacePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QWindowSystemInterfacePrivate:
    """
    Gives a new QWindowSystemInterfacePrivate made by Qt's copy constructor:
    a C++ QWindowSystemInterfacePrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QWindowSystemInterfacePrivate(self)

  def __deepcopy__(self, memo: dict) -> QWindowSystemInterfacePrivate:
    """As '__copy__': C++ copies a QWindowSystemInterfacePrivate whole."""
    return QWindowSystemInterfacePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWindowSystemInterfacePrivate::QWindowSystemInterfacePrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html
    """
    #  QWindowSystemInterfacePrivate::QWindowSystemInterfacePrivate()
    self._noteCreation(
        QWindowSystemInterfacePrivate, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QWindowSystemInterfacePrivateC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWindowSystemInterfacePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QWindowSystemInterfacePrivate::QWindowSystemInterfacePrivate(const
    QWindowSystemInterfacePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    other : QWindowSystemInterfacePrivate
      Passed on as a value: Qt reads the C++ QWindowSystemInterfacePrivate,
      which stays Python's own.
    """
    #  QWindowSystemInterfacePrivate::QWindowSystemInterfacePrivate(const
    #      QWindowSystemInterfacePrivate &other)
    self._noteCreation(
        QWindowSystemInterfacePrivate, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN29QWindowSystemInterfacePrivateC1ERKS_',
            self._valueOf(other),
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

  @staticmethod
  @overload(QList[QEventPoint], QWindow)
  @overload(QList[QEventPoint], NoneType)
  def toNativeTouchPoints(
      pointList: QList[QEventPoint],
      window: Optional[QWindow],
  ) -> QList[QWindowSystemInterface.TouchPoint]:
    """
    Gives the touch points of the window system for a list of points of
    events, as Qt's template 'QList<QWindowSystemInterface::TouchPoint>
    QWindowSystemInterfacePrivate::toNativeTouchPoints<EventPointList>(const
    EventPointList &pointList, const QWindow *window)' does. The type is
    that of the list given, as C++ takes it: a 'QList[QEventPoint]', which
    is what Qt itself hands it. Written by hand, as Qt's: each point goes
    through Qt's 'toNativeTouchPoint', in the order of the list.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowsysteminterfaceprivate.html

    Parameters
    ----------

    pointList : QList[QEventPoint]
      The points. A list or tuple of Python is made into a list of Qt
      first, and refused when an element does not fit.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QWindowSystemInterface.TouchPoint]
      A new cute list, one touch point for each point. Python owns it.
    """
    #  QList<QWindowSystemInterface::TouchPoint>
    #      QWindowSystemInterfacePrivate::toNativeTouchPoints(const
    #      EventPointList &pointList, const QWindow *window)
    newList = QList[QWindowSystemInterface.TouchPoint]()
    for point in pointList:
      newList.append(
          QWindowSystemInterfacePrivate.toNativeTouchPoint(point, window))
    return newList
