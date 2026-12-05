"""
LegendMoveResizeHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCharts/6.12.0/QtCharts/private/legendmoveresizehandler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means LegendMoveResizeHandler to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtWidgets import QGraphicsSceneHoverEvent, QGraphicsSceneMouseEvent
  from . import QLegend
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QGraphicsSceneHoverEvent = WAIT['QGraphicsSceneHoverEvent']
  QGraphicsSceneMouseEvent = WAIT['QGraphicsSceneMouseEvent']
  QLegend = WAIT['QLegend']
  QPointF = WAIT['QPointF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class LegendMoveResizeHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's LegendMoveResizeHandler: a plain Python object
  standing in front of one C++ LegendMoveResizeHandler.

  C++ hands a LegendMoveResizeHandler around as a copy, so every C++
  LegendMoveResizeHandler behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's LegendMoveResizeHandler that has a ritual and that
  Python can call so far, 10 names in all: 'shouldShowMoveHint', 'reset',
  'handleMousePressEvent', 'handleMouseMoveEvent', 'handleMouseReleaseEvent',
  'handleHoverEnterEvent', 'handleHoverMoveEvent', 'handleHoverLeaveEvent',
  'setMouseCursor', 'determineMousePosition'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's LegendMoveResizeHandler
  that Python can read are attributes, 5 in all: 'm_legend', 'm_moveOffset',
  'm_action', 'm_mode', 'm_reattachThreshold'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'LegendMoveResizeHandler::~LegendMoveResizeHandler()': the
    destructor: Python removes its C++ LegendMoveResizeHandler by it, and has
    no other use for it.

  What to expect
  --------------

  - The C++ LegendMoveResizeHandler is created at the first use, not by
    'LegendMoveResizeHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a LegendMoveResizeHandler back gives a copy the ritual
    made for Python, in a new cute LegendMoveResizeHandler.
  """

  #  The enums Qt writes inside LegendMoveResizeHandler, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class Action(CuteNum, scoped=True):
    """
    The enum 'LegendMoveResizeHandler::Action' of Qt, with the 5 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Idle = Kee[int](0)
    Hovered = Kee[int](1)
    Pressed = Kee[int](2)
    Moving = Kee[int](4)
    Resizing = Kee[int](8)

  class MousePosition(CuteNum, scoped=True):
    """
    The enum 'LegendMoveResizeHandler::MousePosition' of Qt, with the 9 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Nowhere = Kee[int](0)
    TopLeft = Kee[int](1)
    BottomRight = Kee[int](2)
    BottomLeft = Kee[int](3)
    TopRight = Kee[int](4)
    Top = Kee[int](5)
    Bottom = Kee[int](6)
    Left = Kee[int](7)
    Right = Kee[int](8)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'LegendMoveResizeHandler'

  #  What C++ makes a LegendMoveResizeHandler of, unasked, where a
  #  LegendMoveResizeHandler is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  LegendMoveResizeHandler is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QLegend',)

  #  Qt's '~LegendMoveResizeHandler()'. Naming it makes this a value class:
  #  Python owns every C++ LegendMoveResizeHandler behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN23LegendMoveResizeHandlerD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's LegendMoveResizeHandler, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_legend = Field()
  m_moveOffset = Field()
  m_action = Field()
  m_mode = Field()
  m_reattachThreshold = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_legend.GET
  def _getM_legend(self) -> Optional[QLegend]:
    """
    Reads Qt's data member 'QLegend * LegendMoveResizeHandler::m_legend'.
    """
    #  reads the data member QLegend * LegendMoveResizeHandler::m_legend
    address = self.uglySide.call(
        'ritual_get_23LegendMoveResizeHandler8m_legend',
    )
    from . import QLegend
    return QLegend._cuteAt(address)

  @m_moveOffset.GET
  def _getM_moveOffset(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF LegendMoveResizeHandler::m_moveOffset' in
    place: what it gives stands for the member itself, and a change made
    through it changes this LegendMoveResizeHandler. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF LegendMoveResizeHandler::m_moveOffset
    address = self.uglySide.call(
        'ritual_get_23LegendMoveResizeHandler12m_moveOffset',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_action.GET
  def _getM_action(self) -> Action:
    """
    Reads Qt's data member 'LegendMoveResizeHandler::Action
    LegendMoveResizeHandler::m_action'.
    """
    #  reads the data member Action LegendMoveResizeHandler::m_action
    return LegendMoveResizeHandler.Action(self.uglySide.call(
        'ritual_get_23LegendMoveResizeHandler8m_action',
    ))

  @m_mode.GET
  def _getM_mode(self) -> MousePosition:
    """
    Reads Qt's data member 'LegendMoveResizeHandler::MousePosition
    LegendMoveResizeHandler::m_mode'.
    """
    #  reads the data member MousePosition LegendMoveResizeHandler::m_mode
    return LegendMoveResizeHandler.MousePosition(self.uglySide.call(
        'ritual_get_23LegendMoveResizeHandler6m_mode',
    ))

  @m_reattachThreshold.GET
  def _getM_reattachThreshold(self) -> float:
    """
    Reads Qt's data member 'qreal
    LegendMoveResizeHandler::m_reattachThreshold'.
    """
    #  reads the data member qreal
    #      LegendMoveResizeHandler::m_reattachThreshold
    return self.uglySide.call(
        'ritual_get_23LegendMoveResizeHandler19m_reattachThreshold',
    )

  def shouldShowMoveHint(self) -> bool:
    """
    Calls Qt's 'bool LegendMoveResizeHandler::shouldShowMoveHint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#shouldShowMoveHint
    """
    #  bool LegendMoveResizeHandler::shouldShowMoveHint() const
    return self.uglySide.call(
        'ritual_ZNK23LegendMoveResizeHandler18shouldShowMoveHintEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_legend.SET
  def _setM_legend(self, value: QLegend) -> None:
    """
    Writes Qt's data member 'QLegend * LegendMoveResizeHandler::m_legend'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QLegend
    if not isinstance(value, (QLegend, NoneType)):
      raise TypeException('m_legend', value, QLegend, NoneType)
    #  writes the data member QLegend * LegendMoveResizeHandler::m_legend
    self.uglySide.call(
        'ritual_set_23LegendMoveResizeHandler8m_legend',
        self._addressOf(value),
    )

  @m_moveOffset.SET
  def _setM_moveOffset(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF LegendMoveResizeHandler::m_moveOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_moveOffset', value, QPointF)
    #  writes the data member QPointF LegendMoveResizeHandler::m_moveOffset
    self.uglySide.call(
        'ritual_set_23LegendMoveResizeHandler12m_moveOffset',
        self._valueOf(value, 'QPointF'),
    )

  @m_action.SET
  def _setM_action(self, value: Action) -> None:
    """
    Writes Qt's data member 'LegendMoveResizeHandler::Action
    LegendMoveResizeHandler::m_action'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, LegendMoveResizeHandler.Action):
      raise TypeException('m_action', value, LegendMoveResizeHandler.Action)
    #  writes the data member Action LegendMoveResizeHandler::m_action
    self.uglySide.call(
        'ritual_set_23LegendMoveResizeHandler8m_action', value.value,
    )

  @m_mode.SET
  def _setM_mode(self, value: MousePosition) -> None:
    """
    Writes Qt's data member 'LegendMoveResizeHandler::MousePosition
    LegendMoveResizeHandler::m_mode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, LegendMoveResizeHandler.MousePosition):
      raise TypeException(
          'm_mode', value, LegendMoveResizeHandler.MousePosition)
    #  writes the data member MousePosition LegendMoveResizeHandler::m_mode
    self.uglySide.call(
        'ritual_set_23LegendMoveResizeHandler6m_mode', value.value,
    )

  @m_reattachThreshold.SET
  def _setM_reattachThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    LegendMoveResizeHandler::m_reattachThreshold'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_reattachThreshold', value, int, float)
    #  writes the data member qreal
    #      LegendMoveResizeHandler::m_reattachThreshold
    self.uglySide.call(
        'ritual_set_23LegendMoveResizeHandler19m_reattachThreshold', value,
    )

  @overload()
  def setMouseCursor(self) -> None:
    """
    Calls Qt's 'void LegendMoveResizeHandler::setMouseCursor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#setMouseCursor
    """
    #  void LegendMoveResizeHandler::setMouseCursor()
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler14setMouseCursorEv',
    )

  @overload(MousePosition)
  def setMouseCursor(self, mpos: MousePosition) -> None:
    """
    Calls Qt's 'void LegendMoveResizeHandler::setMouseCursor(MousePosition
    mpos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#setMouseCursor

    Parameters
    ----------

    mpos : MousePosition
      Passed on as its number.
    """
    #  void LegendMoveResizeHandler::setMouseCursor(MousePosition mpos)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler14setMouseCursorENS_13MousePosit'
        'ionE',
        mpos.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> LegendMoveResizeHandler:
    """
    Gives a new LegendMoveResizeHandler made by Qt's copy constructor: a C++
    LegendMoveResizeHandler of its own, which Python owns, holding what this
    one holds.
    """
    return LegendMoveResizeHandler(self)

  def __deepcopy__(self, memo: dict) -> LegendMoveResizeHandler:
    """As '__copy__': C++ copies a LegendMoveResizeHandler whole."""
    return LegendMoveResizeHandler(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QLegend)
  @overload(NoneType)
  def __init__(self, legend: Optional[QLegend]) -> None:
    """
    Notes what was given, for Qt's
    'LegendMoveResizeHandler::LegendMoveResizeHandler(QLegend *legend)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html

    Parameters
    ----------

    legend : Optional[QLegend]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  LegendMoveResizeHandler::LegendMoveResizeHandler(QLegend *legend)
    self._noteCreation(LegendMoveResizeHandler, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN23LegendMoveResizeHandlerC1EP7QLegend',
        self._addressOf(legend),
    ))

  @overload(THIS)
  def __init__(self, other: LegendMoveResizeHandler) -> None:
    """
    Notes what was given, for Qt's
    'LegendMoveResizeHandler::LegendMoveResizeHandler(const
    LegendMoveResizeHandler &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html

    Parameters
    ----------

    other : LegendMoveResizeHandler
      Passed on as a value: Qt reads the C++ LegendMoveResizeHandler, which
      stays Python's own.
    """
    #  LegendMoveResizeHandler::LegendMoveResizeHandler(const
    #      LegendMoveResizeHandler &other)
    self._noteCreation(LegendMoveResizeHandler, lambda: Rituals.callFrom(
        'QtCharts', 'ritual_ZN23LegendMoveResizeHandlerC1ERKS_',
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

  def reset(self) -> None:
    """
    Calls Qt's 'void LegendMoveResizeHandler::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/legendmoveresizehandler.html#reset
    """
    #  void LegendMoveResizeHandler::reset()
    self.uglySide.call('ritual_ZN23LegendMoveResizeHandler5resetEv')

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def handleMousePressEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LegendMoveResizeHandler::handleMousePressEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#handleMousePressEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LegendMoveResizeHandler::handleMousePressEvent(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler21handleMousePressEventEP24QGrap'
        'hicsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def handleMouseMoveEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LegendMoveResizeHandler::handleMouseMoveEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#handleMouseMoveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LegendMoveResizeHandler::handleMouseMoveEvent(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler20handleMouseMoveEventEP24QGraph'
        'icsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneMouseEvent)
  @overload(NoneType)
  def handleMouseReleaseEvent(
      self,
      event: Optional[QGraphicsSceneMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LegendMoveResizeHandler::handleMouseReleaseEvent(QGraphicsSceneMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html

    Parameters
    ----------

    event : Optional[QGraphicsSceneMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LegendMoveResizeHandler::handleMouseReleaseEvent(
    #      QGraphicsSceneMouseEvent *event)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler23handleMouseReleaseEventEP24QGr'
        'aphicsSceneMouseEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def handleHoverEnterEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LegendMoveResizeHandler::handleHoverEnterEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#handleHoverEnterEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LegendMoveResizeHandler::handleHoverEnterEvent(
    #      QGraphicsSceneHoverEvent *event)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler21handleHoverEnterEventEP24QGrap'
        'hicsSceneHoverEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def handleHoverMoveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LegendMoveResizeHandler::handleHoverMoveEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#handleHoverMoveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LegendMoveResizeHandler::handleHoverMoveEvent(
    #      QGraphicsSceneHoverEvent *event)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler20handleHoverMoveEventEP24QGraph'
        'icsSceneHoverEvent',
        self._addressOf(event),
    )

  @overload(QGraphicsSceneHoverEvent)
  @overload(NoneType)
  def handleHoverLeaveEvent(
      self,
      event: Optional[QGraphicsSceneHoverEvent],
  ) -> None:
    """
    Calls Qt's 'void
    LegendMoveResizeHandler::handleHoverLeaveEvent(QGraphicsSceneHoverEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html#handleHoverLeaveEvent

    Parameters
    ----------

    event : Optional[QGraphicsSceneHoverEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void LegendMoveResizeHandler::handleHoverLeaveEvent(
    #      QGraphicsSceneHoverEvent *event)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler21handleHoverLeaveEventEP24QGrap'
        'hicsSceneHoverEvent',
        self._addressOf(event),
    )

  @overload(QPointF)
  def determineMousePosition(self, fromPoint: QPointF) -> None:
    """
    Calls Qt's 'void LegendMoveResizeHandler::determineMousePosition(QPointF
    fromPoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/legendmoveresizehandler.html

    Parameters
    ----------

    fromPoint : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void LegendMoveResizeHandler::determineMousePosition(QPointF
    #      fromPoint)
    self.uglySide.call(
        'ritual_ZN23LegendMoveResizeHandler22determineMousePositionE7QPoint'
        'F',
        self._valueOf(fromPoint, 'QPointF'),
    )
