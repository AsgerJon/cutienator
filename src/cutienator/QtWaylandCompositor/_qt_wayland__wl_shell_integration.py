"""
QtWayland::WlShellIntegration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandwlshellintegration_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtWayland::WlShellIntegration to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QObject
from . import QWaylandQuickShellIntegration, QWaylandWlShellSurface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject, QPoint, QPointF
  from ..QtGui import QMouseEvent
  from . import QWaylandOutput, QWaylandSeat, QWaylandSurface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QWaylandOutput = WAIT['QWaylandOutput']
  QWaylandSeat = WAIT['QWaylandSeat']
  QWaylandSurface = WAIT['QWaylandSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class WlShellIntegration(QWaylandQuickShellIntegration):
  """
  The cute side of Qt's QtWayland::WlShellIntegration: a plain Python object
  standing in front of one C++ QtWayland::WlShellIntegration.

  It is built on the cute 'QWaylandQuickShellIntegration', as Qt's
  QtWayland::WlShellIntegration is built on Qt's
  QWaylandQuickShellIntegration, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtWayland::WlShellIntegration that has a ritual and
  that Python can call so far, 20 names in all: 'metaObject', 'eventFilter',
  'handleStartMove', 'handleStartResize', 'handleSetDefaultTopLevel',
  'handleSetTransient', 'handleSetMaximized', 'handleSetFullScreen',
  'handleSetPopup', 'handleShellSurfaceDestroyed',
  'handleSurfaceHasContentChanged', 'handleRedraw',
  'adjustOffsetForNextFrame', 'handleFullScreenSizeChanged',
  'handleMaximizedSizeChanged', 'handlePopupClosed', 'handlePopupRemoved',
  'devicePixelRatio', 'filterMouseMoveEvent', 'filterMouseReleaseEvent'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QtWayland::WlShellIntegration that
  Python can read are attributes, 8 in all: 'm_item', 'm_shellSurface',
  'grabberState', 'isPopup', 'currentState', 'nextState', 'normalPosition',
  'finalPosition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtWayland::WlShellIntegration::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QtWayland::WlShellIntegration::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QtWayland::WlShellIntegration::~WlShellIntegration()': the
    destructor: Python never removes a C++ QtWayland::WlShellIntegration.
  - Qt's 'writes the data member QPointer<QWaylandWlShellSurface>
    QtWayland::WlShellIntegration::m_shellSurface': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 27 functions Qt declares: 2 not a gap; 2 leans on 'QtWayland.

  What to expect
  --------------

  - The C++ QtWayland::WlShellIntegration is created at the first use, not by
    'QtWayland::WlShellIntegration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtWayland::WlShellIntegration.
  - Qt tells when it has removed the C++ QtWayland::WlShellIntegration. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QtWayland::WlShellIntegration that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QtWayland::WlShellIntegration, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class GrabberState(CuteNum, scoped=True):
    """
    The enum 'QtWayland::WlShellIntegration::GrabberState' of Qt, with the 3
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Default = Kee[int](0)
    Resize = Kee[int](1)
    Move = Kee[int](2)

  class State(CuteNum, scoped=True):
    """
    The enum 'QtWayland::WlShellIntegration::State' of Qt, with the 3 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Windowed = Kee[int](0)
    Maximized = Kee[int](1)
    FullScreen = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtWayland::WlShellIntegration'

  #  A C++ QtWayland::WlShellIntegration Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtWayland_WlShellIntegration'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtWayland::WlShellIntegration, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_item = Field()
  m_shellSurface = Field()
  grabberState = Field()
  isPopup = Field()
  currentState = Field()
  nextState = Field()
  normalPosition = Field()
  finalPosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.GET
  def _getM_item(self) -> Optional[QWaylandQuickShellSurfaceItem]:
    """
    Reads Qt's data member 'QWaylandQuickShellSurfaceItem *
    QtWayland::WlShellIntegration::m_item'.
    """
    #  reads the data member QWaylandQuickShellSurfaceItem *
    #      QtWayland::WlShellIntegration::m_item
    address = self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration6m_item',
    )
    from . import QWaylandQuickShellSurfaceItem
    return QWaylandQuickShellSurfaceItem._cuteAt(address)

  @m_shellSurface.GET
  def _getM_shellSurface(self) -> Optional[QWaylandWlShellSurface]:
    """
    Reads Qt's data member 'QPointer<QWaylandWlShellSurface>
    QtWayland::WlShellIntegration::m_shellSurface'.
    """
    #  reads the data member QPointer<QWaylandWlShellSurface>
    #      QtWayland::WlShellIntegration::m_shellSurface
    address = self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration14m_shellSurface',
    )
    return QWaylandWlShellSurface._cuteAt(address)

  @grabberState.GET
  def _getGrabberState(self) -> GrabberState:
    """
    Reads Qt's data member 'QtWayland::WlShellIntegration::GrabberState
    QtWayland::WlShellIntegration::grabberState'.
    """
    #  reads the data member GrabberState
    #      QtWayland::WlShellIntegration::grabberState
    return WlShellIntegration.GrabberState(self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration12grabberState',
    ))

  @isPopup.GET
  def _getIsPopup(self) -> bool:
    """
    Reads Qt's data member 'bool QtWayland::WlShellIntegration::isPopup'.
    """
    #  reads the data member bool QtWayland::WlShellIntegration::isPopup
    return self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration7isPopup',
    )

  @currentState.GET
  def _getCurrentState(self) -> State:
    """
    Reads Qt's data member 'QtWayland::WlShellIntegration::State
    QtWayland::WlShellIntegration::currentState'.
    """
    #  reads the data member State
    #      QtWayland::WlShellIntegration::currentState
    return WlShellIntegration.State(self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration12currentState',
    ))

  @nextState.GET
  def _getNextState(self) -> State:
    """
    Reads Qt's data member 'QtWayland::WlShellIntegration::State
    QtWayland::WlShellIntegration::nextState'.
    """
    #  reads the data member State QtWayland::WlShellIntegration::nextState
    return WlShellIntegration.State(self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration9nextState',
    ))

  @normalPosition.GET
  def _getNormalPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QtWayland::WlShellIntegration::normalPosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtWayland::WlShellIntegration. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      QtWayland::WlShellIntegration::normalPosition
    address = self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration14normalPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @finalPosition.GET
  def _getFinalPosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QtWayland::WlShellIntegration::finalPosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QtWayland::WlShellIntegration. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF
    #      QtWayland::WlShellIntegration::finalPosition
    address = self.uglySide.call(
        'ritual_get_9QtWayland18WlShellIntegration13finalPosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QtWayland::WlShellIntegration::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtWayland::WlShellIntegration::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK9QtWayland18WlShellIntegration10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QtWayland::WlShellIntegration::devicePixelRatio()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html#devicePixelRatio
    """
    #  qreal QtWayland::WlShellIntegration::devicePixelRatio() const
    return self.uglySide.call(
        'ritual_ZNK9QtWayland18WlShellIntegration16devicePixelRatioEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_item.SET
  def _setM_item(self, value: QWaylandQuickShellSurfaceItem) -> None:
    """
    Writes Qt's data member 'QWaylandQuickShellSurfaceItem *
    QtWayland::WlShellIntegration::m_item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QWaylandQuickShellSurfaceItem
    if not isinstance(value, (QWaylandQuickShellSurfaceItem, NoneType)):
      raise TypeException(
          'm_item', value, QWaylandQuickShellSurfaceItem, NoneType)
    #  writes the data member QWaylandQuickShellSurfaceItem *
    #      QtWayland::WlShellIntegration::m_item
    self.uglySide.call(
        'ritual_set_9QtWayland18WlShellIntegration6m_item',
        self._addressOf(value),
    )

  @grabberState.SET
  def _setGrabberState(self, value: GrabberState) -> None:
    """
    Writes Qt's data member 'QtWayland::WlShellIntegration::GrabberState
    QtWayland::WlShellIntegration::grabberState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, WlShellIntegration.GrabberState):
      raise TypeException(
          'grabberState', value, WlShellIntegration.GrabberState)
    #  writes the data member GrabberState
    #      QtWayland::WlShellIntegration::grabberState
    self.uglySide.call(
        'ritual_set_9QtWayland18WlShellIntegration12grabberState',
        value.value,
    )

  @isPopup.SET
  def _setIsPopup(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QtWayland::WlShellIntegration::isPopup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isPopup', value, bool)
    #  writes the data member bool QtWayland::WlShellIntegration::isPopup
    self.uglySide.call(
        'ritual_set_9QtWayland18WlShellIntegration7isPopup', value,
    )

  @currentState.SET
  def _setCurrentState(self, value: State) -> None:
    """
    Writes Qt's data member 'QtWayland::WlShellIntegration::State
    QtWayland::WlShellIntegration::currentState'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, WlShellIntegration.State):
      raise TypeException('currentState', value, WlShellIntegration.State)
    #  writes the data member State
    #      QtWayland::WlShellIntegration::currentState
    self.uglySide.call(
        'ritual_set_9QtWayland18WlShellIntegration12currentState',
        value.value,
    )

  @nextState.SET
  def _setNextState(self, value: State) -> None:
    """
    Writes Qt's data member 'QtWayland::WlShellIntegration::State
    QtWayland::WlShellIntegration::nextState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, WlShellIntegration.State):
      raise TypeException('nextState', value, WlShellIntegration.State)
    #  writes the data member State QtWayland::WlShellIntegration::nextState
    self.uglySide.call(
        'ritual_set_9QtWayland18WlShellIntegration9nextState', value.value,
    )

  @normalPosition.SET
  def _setNormalPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QtWayland::WlShellIntegration::normalPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('normalPosition', value, QPointF)
    #  writes the data member QPointF
    #      QtWayland::WlShellIntegration::normalPosition
    self.uglySide.call(
        'ritual_set_9QtWayland18WlShellIntegration14normalPosition',
        self._valueOf(value, 'QPointF'),
    )

  @finalPosition.SET
  def _setFinalPosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QtWayland::WlShellIntegration::finalPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('finalPosition', value, QPointF)
    #  writes the data member QPointF
    #      QtWayland::WlShellIntegration::finalPosition
    self.uglySide.call(
        'ritual_set_9QtWayland18WlShellIntegration13finalPosition',
        self._valueOf(value, 'QPointF'),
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
    Qt's 'QtWayland::WlShellIntegration::WlShellIntegration(
    QWaylandQuickShellSurfaceItem *item)': leans on
    'QtWayland::WlShellIntegration::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QtWayland.WlShellIntegration.__init__' has no cute function yet. "
        "Qt's "
        "'QtWayland::WlShellIntegration::WlShellIntegration(QWaylandQuickShe"
        "llSurfaceItem *item)': leans on "
        "'QtWayland::WlShellIntegration::qt_metacall(QMetaObject::Call, "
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

  @overload(QObject, QEvent)
  @overload(QObject, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def eventFilter(
      self,
      object: Optional[QObject],
      event: Optional[QEvent],
  ) -> bool:
    """
    Calls Qt's 'bool QtWayland::WlShellIntegration::eventFilter(QObject
    *object, QEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html#eventFilter

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QtWayland::WlShellIntegration::eventFilter(QObject *object,
    #      QEvent *event)
    ritual = (
        'ritual_ZN9QtWayland18WlShellIntegration11eventFilterEP7QObjectP6QE'
        'vent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QtWayland18WlShellIntegration11eventFilterEP7QObje'
          'ctP6QEvent')
    return self.uglySide.call(
        ritual, self._addressOf(object, 'QObject'), self._addressOf(event),
    )

  @overload(QWaylandSeat)
  @overload(NoneType)
  def handleStartMove(self, seat: Optional[QWaylandSeat]) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleStartMove(QWaylandSeat *seat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html#handleStartMove

    Parameters
    ----------

    seat : Optional[QWaylandSeat]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtWayland::WlShellIntegration::handleStartMove(QWaylandSeat
    #      *seat)
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration15handleStartMoveEP12QWayla'
        'ndSeat',
        self._addressOf(seat),
    )

  @overload(QWaylandSeat, QWaylandWlShellSurface.ResizeEdge)
  @overload(NoneType, QWaylandWlShellSurface.ResizeEdge)
  def handleStartResize(
      self,
      seat: Optional[QWaylandSeat],
      edges: QWaylandWlShellSurface.ResizeEdge,
  ) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleStartResize(QWaylandSeat *seat,
    QWaylandWlShellSurface::ResizeEdge edges)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html

    Parameters
    ----------

    seat : Optional[QWaylandSeat]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    edges : QWaylandWlShellSurface.ResizeEdge
      Passed on as its number.
    """
    #  void QtWayland::WlShellIntegration::handleStartResize(QWaylandSeat
    #      *seat, QWaylandWlShellSurface::ResizeEdge edges)
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration17handleStartResizeEP12QWay'
        'landSeatN22QWaylandWlShellSurface10ResizeEdgeE',
        self._addressOf(seat), edges.value,
    )

  def handleSetDefaultTopLevel(self) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleSetDefaultTopLevel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html
    """
    #  void QtWayland::WlShellIntegration::handleSetDefaultTopLevel()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration24handleSetDefaultTopLevelE'
        'v',
    )

  @overload(QWaylandSurface, QPoint, bool)
  @overload(NoneType, QPoint, bool)
  def handleSetTransient(
      self,
      parentSurface: Optional[QWaylandSurface],
      relativeToParent: QPoint,
      inactive: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleSetTransient(QWaylandSurface
    *parentSurface, const QPoint &relativeToParent, bool inactive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html

    Parameters
    ----------

    parentSurface : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    relativeToParent : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    inactive : bool
      Passed on as it is.
    """
    #  void QtWayland::WlShellIntegration::handleSetTransient(QWaylandSurface
    #      *parentSurface, const QPoint &relativeToParent, bool inactive)
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration18handleSetTransientEP15QWa'
        'ylandSurfaceRK6QPointb',
        self._addressOf(parentSurface), self._valueOf(relativeToParent),
        inactive,
    )

  @overload(QWaylandOutput)
  @overload(NoneType)
  def handleSetMaximized(self, output: Optional[QWaylandOutput]) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleSetMaximized(QWaylandOutput
    *output)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html

    Parameters
    ----------

    output : Optional[QWaylandOutput]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtWayland::WlShellIntegration::handleSetMaximized(QWaylandOutput
    #      *output)
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration18handleSetMaximizedEP14QWa'
        'ylandOutput',
        self._addressOf(output),
    )

  @overload(QWaylandWlShellSurface.FullScreenMethod, int, QWaylandOutput)
  @overload(QWaylandWlShellSurface.FullScreenMethod, int, NoneType)
  def handleSetFullScreen(
      self,
      method: QWaylandWlShellSurface.FullScreenMethod,
      framerate: int,
      output: Optional[QWaylandOutput],
  ) -> None:
    """
    Calls Qt's 'void QtWayland::WlShellIntegration::handleSetFullScreen(
    QWaylandWlShellSurface::FullScreenMethod method, uint framerate,
    QWaylandOutput *output)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html

    Parameters
    ----------

    method : QWaylandWlShellSurface.FullScreenMethod
      Passed on as its number.

    framerate : int
      Passed on as it is.

    output : Optional[QWaylandOutput]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtWayland::WlShellIntegration::handleSetFullScreen(
    #      QWaylandWlShellSurface::FullScreenMethod method, uint framerate,
    #      QWaylandOutput *output)
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration19handleSetFullScreenEN22QW'
        'aylandWlShellSurface16FullScreenMethodEjP14QWaylandOutput',
        method.value, framerate, self._addressOf(output),
    )

  @overload(QWaylandSeat, QWaylandSurface, QPoint)
  @overload(QWaylandSeat, NoneType, QPoint)
  @overload(NoneType, QWaylandSurface, QPoint)
  @overload(NoneType, NoneType, QPoint)
  def handleSetPopup(
      self,
      seat: Optional[QWaylandSeat],
      parent: Optional[QWaylandSurface],
      relativeToParent: QPoint,
  ) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleSetPopup(QWaylandSeat *seat,
    QWaylandSurface *parent, const QPoint &relativeToParent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html#handleSetPopup

    Parameters
    ----------

    seat : Optional[QWaylandSeat]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QWaylandSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    relativeToParent : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QtWayland::WlShellIntegration::handleSetPopup(QWaylandSeat *seat,
    #      QWaylandSurface *parent, const QPoint &relativeToParent)
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration14handleSetPopupEP12QWaylan'
        'dSeatP15QWaylandSurfaceRK6QPoint',
        self._addressOf(seat), self._addressOf(parent),
        self._valueOf(relativeToParent),
    )

  def handleShellSurfaceDestroyed(self) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleShellSurfaceDestroyed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html
    """
    #  void QtWayland::WlShellIntegration::handleShellSurfaceDestroyed()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration27handleShellSurfaceDestroy'
        'edEv',
    )

  def handleSurfaceHasContentChanged(self) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleSurfaceHasContentChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html
    """
    #  void QtWayland::WlShellIntegration::handleSurfaceHasContentChanged()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration30handleSurfaceHasContentCh'
        'angedEv',
    )

  def handleRedraw(self) -> None:
    """
    Calls Qt's 'void QtWayland::WlShellIntegration::handleRedraw()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html#handleRedraw
    """
    #  void QtWayland::WlShellIntegration::handleRedraw()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration12handleRedrawEv',
    )

  @overload(QPointF)
  def adjustOffsetForNextFrame(self, offset: QPointF) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::adjustOffsetForNextFrame(const QPointF
    &offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html

    Parameters
    ----------

    offset : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QtWayland::WlShellIntegration::adjustOffsetForNextFrame(const
    #      QPointF &offset)
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration24adjustOffsetForNextFrameE'
        'RK7QPointF',
        self._valueOf(offset, 'QPointF'),
    )

  def handleFullScreenSizeChanged(self) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleFullScreenSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html
    """
    #  void QtWayland::WlShellIntegration::handleFullScreenSizeChanged()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration27handleFullScreenSizeChang'
        'edEv',
    )

  def handleMaximizedSizeChanged(self) -> None:
    """
    Calls Qt's 'void
    QtWayland::WlShellIntegration::handleMaximizedSizeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html
    """
    #  void QtWayland::WlShellIntegration::handleMaximizedSizeChanged()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration26handleMaximizedSizeChange'
        'dEv',
    )

  def handlePopupClosed(self) -> None:
    """
    Calls Qt's 'void QtWayland::WlShellIntegration::handlePopupClosed()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html
    """
    #  void QtWayland::WlShellIntegration::handlePopupClosed()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration17handlePopupClosedEv',
    )

  def handlePopupRemoved(self) -> None:
    """
    Calls Qt's 'void QtWayland::WlShellIntegration::handlePopupRemoved()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html
    """
    #  void QtWayland::WlShellIntegration::handlePopupRemoved()
    self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration18handlePopupRemovedEv',
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def filterMouseMoveEvent(self, event: Optional[QMouseEvent]) -> bool:
    """
    Calls Qt's 'bool
    QtWayland::WlShellIntegration::filterMouseMoveEvent(QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QtWayland::WlShellIntegration::filterMouseMoveEvent(QMouseEvent
    #      *event)
    return self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration20filterMouseMoveEventEP11Q'
        'MouseEvent',
        self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def filterMouseReleaseEvent(self, event: Optional[QMouseEvent]) -> bool:
    """
    Calls Qt's 'bool
    QtWayland::WlShellIntegration::filterMouseReleaseEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtwayland-wlshellintegration.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool
    #      QtWayland::WlShellIntegration::filterMouseReleaseEvent(QMouseEvent
    #      *event)
    return self.uglySide.call(
        'ritual_ZN9QtWayland18WlShellIntegration23filterMouseReleaseEventEP'
        '11QMouseEvent',
        self._addressOf(event),
    )
