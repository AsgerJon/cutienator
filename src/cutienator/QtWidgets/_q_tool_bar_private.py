"""
QToolBarPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtoolbar_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QToolBarPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QRect, QSize
  from . import QToolBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QToolBarPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QToolBarPrivate: a plain Python object standing in
  front of one C++ QToolBarPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QToolBarPrivate is built
  on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QToolBarPrivate that has a ritual and that Python
  can call so far, 7 names in all: 'q_func', '_q_toggleView',
  '_q_updateIconSize', '_q_updateToolButtonStyle', 'updateWindowFlags',
  'setWindowState', 'plug'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QToolBarPrivate that Python can read
  are attributes, 11 in all: 'explicitIconSize', 'explicitToolButtonStyle',
  'movable', 'floatable', 'allowedAreas', 'orientation', 'toolButtonStyle',
  'iconSize', 'toggleViewAction', 'layout', 'state'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QToolBar *QToolBarPrivate::q_func() const': takes in Python
    what 'QToolBar *QToolBarPrivate::q_func()' takes.

  What has no ritual
  ------------------

  9 of the 18 functions Qt declares: 4 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 leans on
  'QToolBarPrivate; 1 cannot be called and cannot be called through the
  meta-object and cannot be copied; 1 leans on 'vtable for QToolBarLayout',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken; 1 leans on 'QToolBarLayout.

  What to expect
  --------------

  - The C++ QToolBarPrivate is created at the first use, not by
    'QToolBarPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QToolBarPrivate.
  - Each name of Qt's QToolBarPrivate that has no cute function yet,
    'actionTriggered', 'endDrag', 'initDrag', 'mouseMoveEvent',
    'mousePressEvent', 'mouseReleaseEvent', 'startDrag', 'unplug', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QToolBarPrivate, each a class in here as in
  #  C++.

  class DragState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QToolBarPrivate::DragState: a plain Python object
    standing in front of one C++ QToolBarPrivate::DragState.

    C++ hands a QToolBarPrivate::DragState around as a copy, so every C++
    QToolBarPrivate::DragState behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QToolBarPrivate::DragState yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QToolBarPrivate::DragState that Python can read are attributes, 4 in all:
    'pressPos', 'dragging', 'moving', 'widgetItem'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QToolBarPrivate::DragState::~DragState()': the destructor: Python
      removes its C++ QToolBarPrivate::DragState by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QToolBarPrivate::DragState is created at the first use, not by
      'QToolBarPrivate::DragState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QToolBarPrivate::DragState back gives a copy the
      ritual made for Python, in a new cute QToolBarPrivate::DragState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QToolBarPrivate::DragState'

    #  Qt's '~QToolBarPrivate::DragState()'. Naming it makes this a value
    #  class: Python owns every C++ QToolBarPrivate::DragState behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN15QToolBarPrivate9DragStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QToolBarPrivate::DragState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pressPos = Field()
    dragging = Field()
    moving = Field()
    widgetItem = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pressPos.GET
    def _getPressPos(self) -> QPoint:
      """
      Reads Qt's data member 'QPoint QToolBarPrivate::DragState::pressPos' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QToolBarPrivate::DragState. It keeps this
      object alive while it is held.
      """
      #  reads the data member QPoint QToolBarPrivate::DragState::pressPos
      address = self.uglySide.call(
          'ritual_get_15QToolBarPrivate9DragState8pressPos',
      )
      from ..QtCore import QPoint
      return QPoint._cuteInside(address, self)

    @dragging.GET
    def _getDragging(self) -> bool:
      """
      Reads Qt's data member 'bool QToolBarPrivate::DragState::dragging'.
      """
      #  reads the data member bool QToolBarPrivate::DragState::dragging
      return self.uglySide.call(
          'ritual_get_15QToolBarPrivate9DragState8dragging',
      )

    @moving.GET
    def _getMoving(self) -> bool:
      """
      Reads Qt's data member 'bool QToolBarPrivate::DragState::moving'.
      """
      #  reads the data member bool QToolBarPrivate::DragState::moving
      return self.uglySide.call(
          'ritual_get_15QToolBarPrivate9DragState6moving',
      )

    @widgetItem.GET
    def _getWidgetItem(self) -> Optional[QLayoutItem]:
      """
      Reads Qt's data member 'QLayoutItem *
      QToolBarPrivate::DragState::widgetItem'.
      """
      #  reads the data member QLayoutItem *
      #      QToolBarPrivate::DragState::widgetItem
      address = self.uglySide.call(
          'ritual_get_15QToolBarPrivate9DragState10widgetItem',
      )
      from . import QLayoutItem
      return QLayoutItem._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pressPos.SET
    def _setPressPos(self, value: QPoint) -> None:
      """
      Writes Qt's data member 'QPoint QToolBarPrivate::DragState::pressPos'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPoint
      if not isinstance(value, QPoint):
        raise TypeException('pressPos', value, QPoint)
      #  writes the data member QPoint QToolBarPrivate::DragState::pressPos
      self.uglySide.call(
          'ritual_set_15QToolBarPrivate9DragState8pressPos',
          self._valueOf(value),
      )

    @dragging.SET
    def _setDragging(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QToolBarPrivate::DragState::dragging'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('dragging', value, bool)
      #  writes the data member bool QToolBarPrivate::DragState::dragging
      self.uglySide.call(
          'ritual_set_15QToolBarPrivate9DragState8dragging', value,
      )

    @moving.SET
    def _setMoving(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QToolBarPrivate::DragState::moving'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('moving', value, bool)
      #  writes the data member bool QToolBarPrivate::DragState::moving
      self.uglySide.call(
          'ritual_set_15QToolBarPrivate9DragState6moving', value,
      )

    @widgetItem.SET
    def _setWidgetItem(self, value: QLayoutItem) -> None:
      """
      Writes Qt's data member 'QLayoutItem *
      QToolBarPrivate::DragState::widgetItem'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QLayoutItem
      if not isinstance(value, (QLayoutItem, NoneType)):
        raise TypeException('widgetItem', value, QLayoutItem, NoneType)
      #  writes the data member QLayoutItem *
      #      QToolBarPrivate::DragState::widgetItem
      self.uglySide.call(
          'ritual_set_15QToolBarPrivate9DragState10widgetItem',
          self._addressOf(value, 'QLayoutItem'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DragState:
      """
      Gives a new QToolBarPrivate::DragState made by Qt's copy constructor: a
      C++ QToolBarPrivate::DragState of its own, which Python owns, holding
      what this one holds.
      """
      return QToolBarPrivate.DragState(self)

    def __deepcopy__(self, memo: dict) -> DragState:
      """As '__copy__': C++ copies a QToolBarPrivate::DragState whole."""
      return QToolBarPrivate.DragState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QToolBarPrivate::DragState::DragState()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtoolbarprivate-dragstate.html#DragState
      """
      #  QToolBarPrivate::DragState::DragState()
      self._noteCreation(QToolBarPrivate.DragState, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN15QToolBarPrivate9DragStateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QToolBarPrivate.DragState) -> None:
      """
      Notes what was given, for Qt's
      'QToolBarPrivate::DragState::DragState(const QToolBarPrivate::DragState
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qtoolbarprivate-dragstate.html#DragState

      Parameters
      ----------

      other : QToolBarPrivate.DragState
        Passed on as a value: Qt reads the C++ QToolBarPrivate::DragState,
        which stays Python's own.
      """
      #  QToolBarPrivate::DragState::DragState(const
      #      QToolBarPrivate::DragState &other)
      self._noteCreation(QToolBarPrivate.DragState, lambda: Rituals.callFrom(
          'QtWidgets', 'ritual_ZN15QToolBarPrivate9DragStateC1ERKS0_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QToolBarPrivate'

  #  A C++ QToolBarPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QToolBarPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QToolBarPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  explicitIconSize = Field()
  explicitToolButtonStyle = Field()
  movable = Field()
  floatable = Field()
  allowedAreas = Field()
  orientation = Field()
  toolButtonStyle = Field()
  iconSize = Field()
  toggleViewAction = Field()
  layout = Field()
  state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @explicitIconSize.GET
  def _getExplicitIconSize(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarPrivate::explicitIconSize'.
    """
    #  reads the data member bool QToolBarPrivate::explicitIconSize
    return self.uglySide.call(
        'ritual_get_15QToolBarPrivate16explicitIconSize',
    )

  @explicitToolButtonStyle.GET
  def _getExplicitToolButtonStyle(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarPrivate::explicitToolButtonStyle'.
    """
    #  reads the data member bool QToolBarPrivate::explicitToolButtonStyle
    return self.uglySide.call(
        'ritual_get_15QToolBarPrivate23explicitToolButtonStyle',
    )

  @movable.GET
  def _getMovable(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarPrivate::movable'.
    """
    #  reads the data member bool QToolBarPrivate::movable
    return self.uglySide.call('ritual_get_15QToolBarPrivate7movable')

  @floatable.GET
  def _getFloatable(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarPrivate::floatable'.
    """
    #  reads the data member bool QToolBarPrivate::floatable
    return self.uglySide.call('ritual_get_15QToolBarPrivate9floatable')

  @allowedAreas.GET
  def _getAllowedAreas(self) -> Qt.ToolBarAreas:
    """
    Reads Qt's data member 'Qt::ToolBarAreas QToolBarPrivate::allowedAreas'.
    """
    #  reads the data member Qt::ToolBarAreas QToolBarPrivate::allowedAreas
    return Qt.ToolBarAreas(self.uglySide.call(
        'ritual_get_15QToolBarPrivate12allowedAreas',
    ))

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QToolBarPrivate::orientation'.
    """
    #  reads the data member Qt::Orientation QToolBarPrivate::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_15QToolBarPrivate11orientation',
    ))

  @toolButtonStyle.GET
  def _getToolButtonStyle(self) -> Qt.ToolButtonStyle:
    """
    Reads Qt's data member 'Qt::ToolButtonStyle
    QToolBarPrivate::toolButtonStyle'.
    """
    #  reads the data member Qt::ToolButtonStyle
    #      QToolBarPrivate::toolButtonStyle
    return Qt.ToolButtonStyle(self.uglySide.call(
        'ritual_get_15QToolBarPrivate15toolButtonStyle',
    ))

  @iconSize.GET
  def _getIconSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QToolBarPrivate::iconSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QToolBarPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize QToolBarPrivate::iconSize
    address = self.uglySide.call('ritual_get_15QToolBarPrivate8iconSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @toggleViewAction.GET
  def _getToggleViewAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QToolBarPrivate::toggleViewAction'.
    """
    #  reads the data member QAction * QToolBarPrivate::toggleViewAction
    address = self.uglySide.call(
        'ritual_get_15QToolBarPrivate16toggleViewAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @layout.GET
  def _getLayout(self) -> Optional[QToolBarLayout]:
    """
    Reads Qt's data member 'QToolBarLayout * QToolBarPrivate::layout'.
    """
    #  reads the data member QToolBarLayout * QToolBarPrivate::layout
    address = self.uglySide.call('ritual_get_15QToolBarPrivate6layout')
    from . import QToolBarLayout
    return QToolBarLayout._cuteAt(address)

  @state.GET
  def _getState(self) -> Optional[DragState]:
    """
    Reads Qt's data member 'QToolBarPrivate::DragState *
    QToolBarPrivate::state'.
    """
    #  reads the data member DragState * QToolBarPrivate::state
    address = self.uglySide.call('ritual_get_15QToolBarPrivate5state')
    return QToolBarPrivate.DragState._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @explicitIconSize.SET
  def _setExplicitIconSize(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarPrivate::explicitIconSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitIconSize', value, bool)
    #  writes the data member bool QToolBarPrivate::explicitIconSize
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate16explicitIconSize', value,
    )

  @explicitToolButtonStyle.SET
  def _setExplicitToolButtonStyle(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarPrivate::explicitToolButtonStyle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitToolButtonStyle', value, bool)
    #  writes the data member bool QToolBarPrivate::explicitToolButtonStyle
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate23explicitToolButtonStyle', value,
    )

  @movable.SET
  def _setMovable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarPrivate::movable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('movable', value, bool)
    #  writes the data member bool QToolBarPrivate::movable
    self.uglySide.call('ritual_set_15QToolBarPrivate7movable', value)

  @floatable.SET
  def _setFloatable(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarPrivate::floatable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('floatable', value, bool)
    #  writes the data member bool QToolBarPrivate::floatable
    self.uglySide.call('ritual_set_15QToolBarPrivate9floatable', value)

  @allowedAreas.SET
  def _setAllowedAreas(self, value: Qt.ToolBarAreas) -> None:
    """
    Writes Qt's data member 'Qt::ToolBarAreas QToolBarPrivate::allowedAreas'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ToolBarAreas):
      raise TypeException('allowedAreas', value, Qt.ToolBarAreas)
    #  writes the data member Qt::ToolBarAreas QToolBarPrivate::allowedAreas
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate12allowedAreas', value.value,
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation QToolBarPrivate::orientation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QToolBarPrivate::orientation
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate11orientation', value.value,
    )

  @toolButtonStyle.SET
  def _setToolButtonStyle(self, value: Qt.ToolButtonStyle) -> None:
    """
    Writes Qt's data member 'Qt::ToolButtonStyle
    QToolBarPrivate::toolButtonStyle'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ToolButtonStyle):
      raise TypeException('toolButtonStyle', value, Qt.ToolButtonStyle)
    #  writes the data member Qt::ToolButtonStyle
    #      QToolBarPrivate::toolButtonStyle
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate15toolButtonStyle', value.value,
    )

  @iconSize.SET
  def _setIconSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QToolBarPrivate::iconSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('iconSize', value, QSize)
    #  writes the data member QSize QToolBarPrivate::iconSize
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate8iconSize', self._valueOf(value),
    )

  @toggleViewAction.SET
  def _setToggleViewAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QToolBarPrivate::toggleViewAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('toggleViewAction', value, QAction, NoneType)
    #  writes the data member QAction * QToolBarPrivate::toggleViewAction
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate16toggleViewAction',
        self._addressOf(value),
    )

  @layout.SET
  def _setLayout(self, value: QToolBarLayout) -> None:
    """
    Writes Qt's data member 'QToolBarLayout * QToolBarPrivate::layout'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QToolBarLayout
    if not isinstance(value, (QToolBarLayout, NoneType)):
      raise TypeException('layout', value, QToolBarLayout, NoneType)
    #  writes the data member QToolBarLayout * QToolBarPrivate::layout
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate6layout', self._addressOf(value),
    )

  @state.SET
  def _setState(self, value: DragState) -> None:
    """
    Writes Qt's data member 'QToolBarPrivate::DragState *
    QToolBarPrivate::state'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QToolBarPrivate.DragState, NoneType)):
      raise TypeException(
          'state', value, QToolBarPrivate.DragState, NoneType)
    #  writes the data member DragState * QToolBarPrivate::state
    self.uglySide.call(
        'ritual_set_15QToolBarPrivate5state', self._addressOf(value),
    )

  @overload(bool)
  @overload(bool, bool)
  @overload(bool, bool, QRect)
  def setWindowState(
      self,
      floating: bool,
      unplug: bool = False,
      rect: Optional[QRect] = None,
  ) -> None:
    """
    Calls Qt's 'void QToolBarPrivate::setWindowState(bool floating, bool
    unplug, const QRect &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarprivate.html#setWindowState

    Parameters
    ----------

    floating : bool
      Passed on as it is.

    unplug : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    rect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.
    """
    #  void QToolBarPrivate::setWindowState(bool floating, bool unplug, const
    #      QRect &rect)
    if rect is None:
      from ..QtCore import QRect
      rect = QRect()
    self.uglySide.call(
        'ritual_ZN15QToolBarPrivate14setWindowStateEbbRK5QRect',
        floating, unplug, self._valueOf(rect),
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
    Notes what was given, for Qt's 'QToolBarPrivate::QToolBarPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarprivate.html#QToolBarPrivate
    """
    #  QToolBarPrivate::QToolBarPrivate()
    self._noteCreation(QToolBarPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QToolBarPrivateC1Ev',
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

  def q_func(self) -> Optional[QToolBar]:
    """
    Calls Qt's 'QToolBar *QToolBarPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarprivate.html#q_func

    Returns
    -------

    Optional[QToolBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QToolBar *QToolBarPrivate::q_func()
    address = self.uglySide.call('ritual_ZN15QToolBarPrivate6q_funcEv')
    from . import QToolBar
    return QToolBar._cuteAt(address)

  @overload(bool)
  def _q_toggleView(self, b: bool) -> None:
    """
    Calls Qt's 'void QToolBarPrivate::_q_toggleView(bool b)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarprivate.html#_q_toggleView

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QToolBarPrivate::_q_toggleView(bool b)
    self.uglySide.call('ritual_ZN15QToolBarPrivate13_q_toggleViewEb', b)

  @overload(QSize)
  def _q_updateIconSize(self, sz: QSize) -> None:
    """
    Calls Qt's 'void QToolBarPrivate::_q_updateIconSize(const QSize &sz)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarprivate.html#_q_updateIconSize

    Parameters
    ----------

    sz : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QToolBarPrivate::_q_updateIconSize(const QSize &sz)
    self.uglySide.call(
        'ritual_ZN15QToolBarPrivate17_q_updateIconSizeERK5QSize',
        self._valueOf(sz),
    )

  @overload(Qt.ToolButtonStyle)
  def _q_updateToolButtonStyle(self, style: Qt.ToolButtonStyle) -> None:
    """
    Calls Qt's 'void
    QToolBarPrivate::_q_updateToolButtonStyle(Qt::ToolButtonStyle style)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarprivate.html#_q_updateToolButtonStyle

    Parameters
    ----------

    style : Qt.ToolButtonStyle
      Passed on as its number.
    """
    #  void QToolBarPrivate::_q_updateToolButtonStyle(Qt::ToolButtonStyle
    #      style)
    self.uglySide.call(
        'ritual_ZN15QToolBarPrivate24_q_updateToolButtonStyleEN2Qt15ToolBut'
        'tonStyleE',
        style.value,
    )

  @overload(bool)
  @overload(bool, bool)
  def updateWindowFlags(self, floating: bool, unplug: bool = False) -> None:
    """
    Calls Qt's 'void QToolBarPrivate::updateWindowFlags(bool floating, bool
    unplug)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbarprivate.html#updateWindowFlags

    Parameters
    ----------

    floating : bool
      Passed on as it is.

    unplug : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QToolBarPrivate::updateWindowFlags(bool floating, bool unplug)
    self.uglySide.call(
        'ritual_ZN15QToolBarPrivate17updateWindowFlagsEbb', floating, unplug,
    )

  @overload(QRect)
  def plug(self, r: QRect) -> None:
    """
    Calls Qt's 'void QToolBarPrivate::plug(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbarprivate.html#plug

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QToolBarPrivate::plug(const QRect &r)
    self.uglySide.call(
        'ritual_ZN15QToolBarPrivate4plugERK5QRect', self._valueOf(r),
    )

  @staticmethod
  def actionTriggered(*__, **_) -> Never:
    """
    Qt's 'void QToolBarPrivate::actionTriggered()': cannot be called and
    cannot be called through the meta-object and cannot be copied: no header
    file has its code, Qt's source does not mark it or its class for use from
    outside Qt or writes it 'inline' or nowhere, and it is no signal, slot or
    invokable function giving back nothing, of a class built on QObject, and
    Qt's source has no code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.actionTriggered' has no cute function yet. Qt's "
        "'void QToolBarPrivate::actionTriggered()': cannot be called and "
        "cannot be called through the meta-object and cannot be copied: no "
        "header file has its code, Qt's source does not mark it or its "
        "class for use from outside Qt or writes it 'inline' or nowhere, "
        "and it is no signal, slot or invokable function giving back "
        "nothing, of a class built on QObject, and Qt's source has no code "
        "for it that could be told from the rest.")

  @staticmethod
  def endDrag(*__, **_) -> Never:
    """
    Qt's 'void QToolBarPrivate::endDrag()': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.endDrag' has no cute function yet. Qt's 'void "
        "QToolBarPrivate::endDrag()': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'qt_mainwindow_layout'.")

  @staticmethod
  def initDrag(*__, **_) -> Never:
    """
    Qt's 'void QToolBarPrivate::initDrag(const QPoint &pos)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.initDrag' has no cute function yet. Qt's 'void "
        "QToolBarPrivate::initDrag(const QPoint &pos)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'qt_mainwindow_layout'."
    )

  @staticmethod
  def mouseMoveEvent(*__, **_) -> Never:
    """
    Qt's 'bool QToolBarPrivate::mouseMoveEvent(QMouseEvent *e)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.mouseMoveEvent' has no cute function yet. Qt's "
        "'bool QToolBarPrivate::mouseMoveEvent(QMouseEvent *e)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout'.")

  @staticmethod
  def mousePressEvent(*__, **_) -> Never:
    """
    Qt's 'bool QToolBarPrivate::mousePressEvent(QMouseEvent *e)': leans on
    'QToolBarPrivate::initDrag(QPoint const&)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.mousePressEvent' has no cute function yet. Qt's "
        "'bool QToolBarPrivate::mousePressEvent(QMouseEvent *e)': leans on "
        "'QToolBarPrivate::initDrag(QPoint const&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def mouseReleaseEvent(*__, **_) -> Never:
    """
    Qt's 'bool QToolBarPrivate::mouseReleaseEvent(QMouseEvent *e)': leans on
    'QToolBarPrivate::endDrag()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.mouseReleaseEvent' has no cute function yet. Qt's "
        "'bool QToolBarPrivate::mouseReleaseEvent(QMouseEvent *e)': leans "
        "on 'QToolBarPrivate::endDrag()', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def startDrag(*__, **_) -> Never:
    """
    Qt's 'void QToolBarPrivate::startDrag(bool moving)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.startDrag' has no cute function yet. Qt's 'void "
        "QToolBarPrivate::startDrag(bool moving)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier 'qt_mainwindow_layout'.")

  @staticmethod
  def unplug(*__, **_) -> Never:
    """
    Qt's 'void QToolBarPrivate::unplug(const QRect &r)': leans on
    'QToolBarLayout::setExpanded(bool)', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarPrivate.unplug' has no cute function yet. Qt's 'void "
        "QToolBarPrivate::unplug(const QRect &r)': leans on "
        "'QToolBarLayout::setExpanded(bool)', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")
