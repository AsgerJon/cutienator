"""
QMenuSloppyState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmenu_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QMenuSloppyState to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF, QRect
  from ..QtGui import QAction
  from . import QMenu
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']
  QMenu = WAIT['QMenu']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMenuSloppyState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMenuSloppyState: a plain Python object standing in
  front of one C++ QMenuSloppyState.

  What exists
  -----------

  Every function of Qt's QMenuSloppyState that has a ritual and that Python
  can call so far, 19 names in all: 'initialize', 'reset', 'enabled',
  'startTimer', 'startTimerIfNotRunning', 'stopTimer', 'enter', 'childEnter',
  'leave', 'childLeave', 'slope', 'checkSlope', 'processMouseEvent',
  'setSubMenuPopup', 'hasParentActiveDelayTimer', 'timeout',
  'timeForTimeout', 'isTimerId', 'subMenu'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QMenuSloppyState that Python
  can read are attributes, 18 in all: 'm_menu', 'm_reset_action',
  'm_origin_action', 'm_action_rect', 'm_previous_point', 'm_sub_menu',
  'm_parent', 'm_uni_dir_discarded_count', 'm_uni_dir_fail_at_count',
  'm_timeout', 'm_init_guard', 'm_first_mouse', 'm_enabled',
  'm_uni_directional', 'm_select_other_actions',
  'm_discard_state_when_entering_parent', 'm_dont_start_time_on_leave',
  'm_use_reset_action'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMenuSloppyState::~QMenuSloppyState()': the destructor: Python
    never removes a C++ QMenuSloppyState.
  - Qt's 'writes the data member QPointer<QMenu>
    QMenuSloppyState::m_sub_menu': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  4 of the 25 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QMenuSloppyState is created at the first use, not by
    'QMenuSloppyState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMenuSloppyState.
  """

  #  The enums Qt writes inside QMenuSloppyState, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class MouseEventResult(CuteNum):
    """
    The enum 'QMenuSloppyState::MouseEventResult' of Qt, with the 3 names Qt
    gives in it.
    """

    EventIsProcessed = Kee[int](0)
    EventShouldBePropagated = Kee[int](1)
    EventDiscardsSloppyState = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QPointF, QPointF)
  def slope(p1: QPointF, p2: QPointF) -> float:
    """
    Calls Qt's 'qreal QMenuSloppyState::slope(const QPointF &p1, const
    QPointF &p2)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#slope

    Parameters
    ----------

    p1 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    p2 : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  qreal QMenuSloppyState::slope(const QPointF &p1, const QPointF &p2)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QMenuSloppyState5slopeERK7QPointFS2_',
        CuteMixin._valueOf(p1, 'QPointF'), CuteMixin._valueOf(p2, 'QPointF'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMenuSloppyState'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMenuSloppyState, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_menu = Field()
  m_reset_action = Field()
  m_origin_action = Field()
  m_action_rect = Field()
  m_previous_point = Field()
  m_sub_menu = Field()
  m_parent = Field()
  m_uni_dir_discarded_count = Field()
  m_uni_dir_fail_at_count = Field()
  m_timeout = Field()
  m_init_guard = Field()
  m_first_mouse = Field()
  m_enabled = Field()
  m_uni_directional = Field()
  m_select_other_actions = Field()
  m_discard_state_when_entering_parent = Field()
  m_dont_start_time_on_leave = Field()
  m_use_reset_action = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_menu.GET
  def _getM_menu(self) -> Optional[QMenu]:
    """
    Reads Qt's data member 'QMenu * QMenuSloppyState::m_menu'.
    """
    #  reads the data member QMenu * QMenuSloppyState::m_menu
    address = self.uglySide.call('ritual_get_16QMenuSloppyState6m_menu')
    from . import QMenu
    return QMenu._cuteAt(address)

  @m_reset_action.GET
  def _getM_reset_action(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QMenuSloppyState::m_reset_action'.
    """
    #  reads the data member QAction * QMenuSloppyState::m_reset_action
    address = self.uglySide.call(
        'ritual_get_16QMenuSloppyState14m_reset_action',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_origin_action.GET
  def _getM_origin_action(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QMenuSloppyState::m_origin_action'.
    """
    #  reads the data member QAction * QMenuSloppyState::m_origin_action
    address = self.uglySide.call(
        'ritual_get_16QMenuSloppyState15m_origin_action',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @m_action_rect.GET
  def _getM_action_rect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QMenuSloppyState::m_action_rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMenuSloppyState. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRectF QMenuSloppyState::m_action_rect
    address = self.uglySide.call(
        'ritual_get_16QMenuSloppyState13m_action_rect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @m_previous_point.GET
  def _getM_previous_point(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QMenuSloppyState::m_previous_point' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMenuSloppyState. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QMenuSloppyState::m_previous_point
    address = self.uglySide.call(
        'ritual_get_16QMenuSloppyState16m_previous_point',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_sub_menu.GET
  def _getM_sub_menu(self) -> Optional[QMenu]:
    """
    Reads Qt's data member 'QPointer<QMenu> QMenuSloppyState::m_sub_menu'.
    """
    #  reads the data member QPointer<QMenu> QMenuSloppyState::m_sub_menu
    address = self.uglySide.call('ritual_get_16QMenuSloppyState10m_sub_menu')
    from . import QMenu
    return QMenu._cuteAt(address)

  @m_parent.GET
  def _getM_parent(self) -> Optional[QMenuSloppyState]:
    """
    Reads Qt's data member 'QMenuSloppyState * QMenuSloppyState::m_parent'.
    """
    #  reads the data member QMenuSloppyState * QMenuSloppyState::m_parent
    address = self.uglySide.call('ritual_get_16QMenuSloppyState8m_parent')
    return QMenuSloppyState._cuteAt(address)

  @m_uni_dir_discarded_count.GET
  def _getM_uni_dir_discarded_count(self) -> int:
    """
    Reads Qt's data member 'short
    QMenuSloppyState::m_uni_dir_discarded_count'.
    """
    #  reads the data member short
    #      QMenuSloppyState::m_uni_dir_discarded_count
    return self.uglySide.call(
        'ritual_get_16QMenuSloppyState25m_uni_dir_discarded_count',
    )

  @m_uni_dir_fail_at_count.GET
  def _getM_uni_dir_fail_at_count(self) -> int:
    """
    Reads Qt's data member 'short QMenuSloppyState::m_uni_dir_fail_at_count'.
    """
    #  reads the data member short QMenuSloppyState::m_uni_dir_fail_at_count
    return self.uglySide.call(
        'ritual_get_16QMenuSloppyState23m_uni_dir_fail_at_count',
    )

  @m_timeout.GET
  def _getM_timeout(self) -> int:
    """
    Reads Qt's data member 'short QMenuSloppyState::m_timeout'.
    """
    #  reads the data member short QMenuSloppyState::m_timeout
    return self.uglySide.call('ritual_get_16QMenuSloppyState9m_timeout')

  @m_init_guard.GET
  def _getM_init_guard(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuSloppyState::m_init_guard'.
    """
    #  reads the data member bool QMenuSloppyState::m_init_guard
    return self.uglySide.call('ritual_get_16QMenuSloppyState12m_init_guard')

  @m_first_mouse.GET
  def _getM_first_mouse(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuSloppyState::m_first_mouse'.
    """
    #  reads the data member bool QMenuSloppyState::m_first_mouse
    return self.uglySide.call('ritual_get_16QMenuSloppyState13m_first_mouse')

  @m_enabled.GET
  def _getM_enabled(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuSloppyState::m_enabled'.
    """
    #  reads the data member bool QMenuSloppyState::m_enabled
    return self.uglySide.call('ritual_get_16QMenuSloppyState9m_enabled')

  @m_uni_directional.GET
  def _getM_uni_directional(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuSloppyState::m_uni_directional'.
    """
    #  reads the data member bool QMenuSloppyState::m_uni_directional
    return self.uglySide.call(
        'ritual_get_16QMenuSloppyState17m_uni_directional',
    )

  @m_select_other_actions.GET
  def _getM_select_other_actions(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuSloppyState::m_select_other_actions'.
    """
    #  reads the data member bool QMenuSloppyState::m_select_other_actions
    return self.uglySide.call(
        'ritual_get_16QMenuSloppyState22m_select_other_actions',
    )

  @m_discard_state_when_entering_parent.GET
  def _getM_discard_state_when_entering_parent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMenuSloppyState::m_discard_state_when_entering_parent'.
    """
    #  reads the data member bool
    #      QMenuSloppyState::m_discard_state_when_entering_parent
    return self.uglySide.call(
        'ritual_get_16QMenuSloppyState36m_discard_state_when_entering_paren'
        't',
    )

  @m_dont_start_time_on_leave.GET
  def _getM_dont_start_time_on_leave(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMenuSloppyState::m_dont_start_time_on_leave'.
    """
    #  reads the data member bool
    #      QMenuSloppyState::m_dont_start_time_on_leave
    return self.uglySide.call(
        'ritual_get_16QMenuSloppyState26m_dont_start_time_on_leave',
    )

  @m_use_reset_action.GET
  def _getM_use_reset_action(self) -> bool:
    """
    Reads Qt's data member 'bool QMenuSloppyState::m_use_reset_action'.
    """
    #  reads the data member bool QMenuSloppyState::m_use_reset_action
    return self.uglySide.call(
        'ritual_get_16QMenuSloppyState18m_use_reset_action',
    )

  def enabled(self) -> bool:
    """
    Calls Qt's 'bool QMenuSloppyState::enabled() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#enabled
    """
    #  bool QMenuSloppyState::enabled() const
    return self.uglySide.call('ritual_ZNK16QMenuSloppyState7enabledEv')

  def hasParentActiveDelayTimer(self) -> bool:
    """
    Calls Qt's 'bool QMenuSloppyState::hasParentActiveDelayTimer() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenusloppystate.html#hasParentActiveDelayTimer
    """
    #  bool QMenuSloppyState::hasParentActiveDelayTimer() const
    return self.uglySide.call(
        'ritual_ZNK16QMenuSloppyState25hasParentActiveDelayTimerEv',
    )

  def timeForTimeout(self) -> int:
    """
    Calls Qt's 'int QMenuSloppyState::timeForTimeout() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenusloppystate.html#timeForTimeout
    """
    #  int QMenuSloppyState::timeForTimeout() const
    return self.uglySide.call(
        'ritual_ZNK16QMenuSloppyState14timeForTimeoutEv',
    )

  @overload(int)
  def isTimerId(self, timerId: int) -> bool:
    """
    Calls Qt's 'bool QMenuSloppyState::isTimerId(int timerId) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#isTimerId

    Parameters
    ----------

    timerId : int
      Passed on as it is.
    """
    #  bool QMenuSloppyState::isTimerId(int timerId) const
    return self.uglySide.call(
        'ritual_ZNK16QMenuSloppyState9isTimerIdEi', timerId,
    )

  def subMenu(self) -> Optional[QMenu]:
    """
    Calls Qt's 'QMenu *QMenuSloppyState::subMenu() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#subMenu

    Returns
    -------

    Optional[QMenu]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenu *QMenuSloppyState::subMenu() const
    address = self.uglySide.call('ritual_ZNK16QMenuSloppyState7subMenuEv')
    from . import QMenu
    return QMenu._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_menu.SET
  def _setM_menu(self, value: QMenu) -> None:
    """
    Writes Qt's data member 'QMenu * QMenuSloppyState::m_menu'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QMenu
    if not isinstance(value, (QMenu, NoneType)):
      raise TypeException('m_menu', value, QMenu, NoneType)
    #  writes the data member QMenu * QMenuSloppyState::m_menu
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState6m_menu', self._addressOf(value),
    )

  @m_reset_action.SET
  def _setM_reset_action(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QMenuSloppyState::m_reset_action'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_reset_action', value, QAction, NoneType)
    #  writes the data member QAction * QMenuSloppyState::m_reset_action
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState14m_reset_action',
        self._addressOf(value),
    )

  @m_origin_action.SET
  def _setM_origin_action(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QMenuSloppyState::m_origin_action'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('m_origin_action', value, QAction, NoneType)
    #  writes the data member QAction * QMenuSloppyState::m_origin_action
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState15m_origin_action',
        self._addressOf(value),
    )

  @m_action_rect.SET
  def _setM_action_rect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QMenuSloppyState::m_action_rect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('m_action_rect', value, QRectF)
    #  writes the data member QRectF QMenuSloppyState::m_action_rect
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState13m_action_rect', self._valueOf(value),
    )

  @m_previous_point.SET
  def _setM_previous_point(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QMenuSloppyState::m_previous_point'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_previous_point', value, QPointF)
    #  writes the data member QPointF QMenuSloppyState::m_previous_point
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState16m_previous_point',
        self._valueOf(value, 'QPointF'),
    )

  @m_parent.SET
  def _setM_parent(self, value: QMenuSloppyState) -> None:
    """
    Writes Qt's data member 'QMenuSloppyState * QMenuSloppyState::m_parent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QMenuSloppyState, NoneType)):
      raise TypeException('m_parent', value, QMenuSloppyState, NoneType)
    #  writes the data member QMenuSloppyState * QMenuSloppyState::m_parent
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState8m_parent', self._addressOf(value),
    )

  @m_uni_dir_discarded_count.SET
  def _setM_uni_dir_discarded_count(self, value: int) -> None:
    """
    Writes Qt's data member 'short
    QMenuSloppyState::m_uni_dir_discarded_count'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uni_dir_discarded_count', value, int)
    #  writes the data member short
    #      QMenuSloppyState::m_uni_dir_discarded_count
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState25m_uni_dir_discarded_count', value,
    )

  @m_uni_dir_fail_at_count.SET
  def _setM_uni_dir_fail_at_count(self, value: int) -> None:
    """
    Writes Qt's data member 'short
    QMenuSloppyState::m_uni_dir_fail_at_count'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uni_dir_fail_at_count', value, int)
    #  writes the data member short QMenuSloppyState::m_uni_dir_fail_at_count
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState23m_uni_dir_fail_at_count', value,
    )

  @m_timeout.SET
  def _setM_timeout(self, value: int) -> None:
    """
    Writes Qt's data member 'short QMenuSloppyState::m_timeout'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_timeout', value, int)
    #  writes the data member short QMenuSloppyState::m_timeout
    self.uglySide.call('ritual_set_16QMenuSloppyState9m_timeout', value)

  @m_init_guard.SET
  def _setM_init_guard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuSloppyState::m_init_guard'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_init_guard', value, bool)
    #  writes the data member bool QMenuSloppyState::m_init_guard
    self.uglySide.call('ritual_set_16QMenuSloppyState12m_init_guard', value)

  @m_first_mouse.SET
  def _setM_first_mouse(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuSloppyState::m_first_mouse'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_first_mouse', value, bool)
    #  writes the data member bool QMenuSloppyState::m_first_mouse
    self.uglySide.call('ritual_set_16QMenuSloppyState13m_first_mouse', value)

  @m_enabled.SET
  def _setM_enabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuSloppyState::m_enabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_enabled', value, bool)
    #  writes the data member bool QMenuSloppyState::m_enabled
    self.uglySide.call('ritual_set_16QMenuSloppyState9m_enabled', value)

  @m_uni_directional.SET
  def _setM_uni_directional(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuSloppyState::m_uni_directional'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_uni_directional', value, bool)
    #  writes the data member bool QMenuSloppyState::m_uni_directional
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState17m_uni_directional', value,
    )

  @m_select_other_actions.SET
  def _setM_select_other_actions(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuSloppyState::m_select_other_actions'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_select_other_actions', value, bool)
    #  writes the data member bool QMenuSloppyState::m_select_other_actions
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState22m_select_other_actions', value,
    )

  @m_discard_state_when_entering_parent.SET
  def _setM_discard_state_when_entering_parent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMenuSloppyState::m_discard_state_when_entering_parent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'm_discard_state_when_entering_parent', value, bool)
    #  writes the data member bool
    #      QMenuSloppyState::m_discard_state_when_entering_parent
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState36m_discard_state_when_entering_paren'
        't',
        value,
    )

  @m_dont_start_time_on_leave.SET
  def _setM_dont_start_time_on_leave(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMenuSloppyState::m_dont_start_time_on_leave'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dont_start_time_on_leave', value, bool)
    #  writes the data member bool
    #      QMenuSloppyState::m_dont_start_time_on_leave
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState26m_dont_start_time_on_leave', value,
    )

  @m_use_reset_action.SET
  def _setM_use_reset_action(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMenuSloppyState::m_use_reset_action'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_use_reset_action', value, bool)
    #  writes the data member bool QMenuSloppyState::m_use_reset_action
    self.uglySide.call(
        'ritual_set_16QMenuSloppyState18m_use_reset_action', value,
    )

  @overload(QRect, QAction, QMenu)
  @overload(QRect, QAction, NoneType)
  @overload(QRect, NoneType, QMenu)
  @overload(QRect, NoneType, NoneType)
  def setSubMenuPopup(
      self,
      actionRect: QRect,
      resetAction: Optional[QAction],
      subMenu: Optional[QMenu],
  ) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::setSubMenuPopup(const QRect
    &actionRect, QAction *resetAction, QMenu *subMenu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenusloppystate.html#setSubMenuPopup

    Parameters
    ----------

    actionRect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    resetAction : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    subMenu : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMenuSloppyState::setSubMenuPopup(const QRect &actionRect,
    #      QAction *resetAction, QMenu *subMenu)
    self.uglySide.call(
        'ritual_ZN16QMenuSloppyState15setSubMenuPopupERK5QRectP7QActionP5QM'
        'enu',
        self._valueOf(actionRect), self._addressOf(resetAction),
        self._addressOf(subMenu),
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
    Notes what was given, for Qt's 'QMenuSloppyState::QMenuSloppyState()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenusloppystate.html#QMenuSloppyState
    """
    #  QMenuSloppyState::QMenuSloppyState()
    self._noteCreation(QMenuSloppyState, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QMenuSloppyStateC1Ev',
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

  @overload(QMenu)
  @overload(NoneType)
  def initialize(self, menu: Optional[QMenu]) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::initialize(QMenu *menu)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#initialize

    Parameters
    ----------

    menu : Optional[QMenu]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMenuSloppyState::initialize(QMenu *menu)
    self.uglySide.call(
        'ritual_ZN16QMenuSloppyState10initializeEP5QMenu',
        self._addressOf(menu),
    )

  def reset(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#reset
    """
    #  void QMenuSloppyState::reset()
    self.uglySide.call('ritual_ZN16QMenuSloppyState5resetEv')

  def startTimer(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::startTimer()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#startTimer
    """
    #  void QMenuSloppyState::startTimer()
    self.uglySide.call('ritual_ZN16QMenuSloppyState10startTimerEv')

  def startTimerIfNotRunning(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::startTimerIfNotRunning()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenusloppystate.html#startTimerIfNotRunning
    """
    #  void QMenuSloppyState::startTimerIfNotRunning()
    self.uglySide.call(
        'ritual_ZN16QMenuSloppyState22startTimerIfNotRunningEv',
    )

  def stopTimer(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::stopTimer()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#stopTimer
    """
    #  void QMenuSloppyState::stopTimer()
    self.uglySide.call('ritual_ZN16QMenuSloppyState9stopTimerEv')

  def enter(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::enter()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#enter
    """
    #  void QMenuSloppyState::enter()
    self.uglySide.call('ritual_ZN16QMenuSloppyState5enterEv')

  def childEnter(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::childEnter()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#childEnter
    """
    #  void QMenuSloppyState::childEnter()
    self.uglySide.call('ritual_ZN16QMenuSloppyState10childEnterEv')

  def leave(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::leave()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#leave
    """
    #  void QMenuSloppyState::leave()
    self.uglySide.call('ritual_ZN16QMenuSloppyState5leaveEv')

  def childLeave(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::childLeave()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#childLeave
    """
    #  void QMenuSloppyState::childLeave()
    self.uglySide.call('ritual_ZN16QMenuSloppyState10childLeaveEv')

  @overload(float, float, bool)
  def checkSlope(self, oldS: float, newS: float, wantSteeper: bool) -> bool:
    """
    Calls Qt's 'bool QMenuSloppyState::checkSlope(qreal oldS, qreal newS,
    bool wantSteeper)'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#checkSlope

    Parameters
    ----------

    oldS : float
      Passed on as it is.

    newS : float
      Passed on as it is.

    wantSteeper : bool
      Passed on as it is.
    """
    #  bool QMenuSloppyState::checkSlope(qreal oldS, qreal newS, bool
    #      wantSteeper)
    return self.uglySide.call(
        'ritual_ZN16QMenuSloppyState10checkSlopeEddb',
        oldS, newS, wantSteeper,
    )

  @overload(QPointF, QAction, QAction)
  @overload(QPointF, QAction, NoneType)
  @overload(QPointF, NoneType, QAction)
  @overload(QPointF, NoneType, NoneType)
  def processMouseEvent(
      self,
      mousePos: QPointF,
      resetAction: Optional[QAction],
      currentAction: Optional[QAction],
  ) -> MouseEventResult:
    """
    Calls Qt's 'MouseEventResult QMenuSloppyState::processMouseEvent(const
    QPointF &mousePos, QAction *resetAction, QAction *currentAction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmenusloppystate.html#processMouseEvent

    Parameters
    ----------

    mousePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    resetAction : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    currentAction : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    MouseEventResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MouseEventResult(number)'
      gives.
    """
    #  MouseEventResult QMenuSloppyState::processMouseEvent(const QPointF
    #      &mousePos, QAction *resetAction, QAction *currentAction)
    return QMenuSloppyState.MouseEventResult(self.uglySide.call(
        'ritual_ZN16QMenuSloppyState17processMouseEventERK7QPointFP7QAction'
        'S4_',
        self._valueOf(mousePos, 'QPointF'), self._addressOf(resetAction),
        self._addressOf(currentAction),
    ))

  def timeout(self) -> None:
    """
    Calls Qt's 'void QMenuSloppyState::timeout()'.

    Qt's own words: https://doc.qt.io/qt-6/qmenusloppystate.html#timeout
    """
    #  void QMenuSloppyState::timeout()
    self.uglySide.call('ritual_ZN16QMenuSloppyState7timeoutEv')
