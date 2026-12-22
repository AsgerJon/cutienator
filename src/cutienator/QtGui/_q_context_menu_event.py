"""
QContextMenuEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qevent.h,
#  Qt 6.12.0. Changes made here are lost, save 'clone', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QInputEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']


class QContextMenuEvent(QInputEvent):
  """
  The cute side of Qt's QContextMenuEvent: a plain Python object standing in
  front of one C++ QContextMenuEvent.

  It is built on the cute 'QInputEvent', as Qt's QContextMenuEvent is built
  on Qt's QInputEvent, and has everything that class has.

  C++ hands a QContextMenuEvent around as a copy, so every C++
  QContextMenuEvent behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QContextMenuEvent that has a ritual and that Python
  can call so far, 8 names in all: 'clone', 'x', 'y', 'globalX', 'globalY',
  'pos', 'globalPos', 'reason'. It can be made from Python, in 3 ways; see
  '__init__'. The data members of Qt's QContextMenuEvent that Python can read
  are attributes, 3 in all: 'm_pos', 'm_globalPos', 'm_reason'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QContextMenuEvent &QContextMenuEvent::operator=(const
    QContextMenuEvent &other)': assignment: Python binds a name and has no
    operator for it.
  - Qt's 'QContextMenuEvent::~QContextMenuEvent()': the destructor: Python
    removes its C++ QContextMenuEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 15 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QContextMenuEvent is created by 'QContextMenuEvent(...)' at once,
    as C++ creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QContextMenuEvent back gives a copy the ritual made
    for Python, in a new cute QContextMenuEvent.
  """

  #  The enums Qt writes inside QContextMenuEvent, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class Reason(CuteNum):
    """
    The enum 'QContextMenuEvent::Reason' of Qt, with the 3 names Qt gives in
    it.
    """

    Mouse = Kee[int](0)
    Keyboard = Kee[int](1)
    Other = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QContextMenuEvent'

  #  A C++ QContextMenuEvent Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QContextMenuEvent'

  #  Qt's '~QContextMenuEvent()'. Naming it makes this a value class: Python
  #  owns every C++ QContextMenuEvent behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QContextMenuEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QContextMenuEvent, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_pos = Field()
  m_globalPos = Field()
  m_reason = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.GET
  def _getM_pos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QContextMenuEvent::m_pos' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QContextMenuEvent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QContextMenuEvent::m_pos
    address = self.uglySide.call('ritual_get_17QContextMenuEvent5m_pos')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_globalPos.GET
  def _getM_globalPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QContextMenuEvent::m_globalPos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QContextMenuEvent. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QContextMenuEvent::m_globalPos
    address = self.uglySide.call(
        'ritual_get_17QContextMenuEvent11m_globalPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_reason.GET
  def _getM_reason(self) -> int:
    """
    Reads Qt's data member 'uint QContextMenuEvent::m_reason'.
    """
    #  reads the data member uint QContextMenuEvent::m_reason
    return self.uglySide.call('ritual_get_17QContextMenuEvent8m_reason')

  def clone(self) -> Optional[QContextMenuEvent]:
    """
    Calls Qt's 'QContextMenuEvent *QContextMenuEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#clone

    Returns
    -------

    Optional[QContextMenuEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QContextMenuEvent *QContextMenuEvent::clone() const
    ritual = 'ritual_ZNK17QContextMenuEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QContextMenuEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QContextMenuEvent._cuteOwning(address)

  def x(self) -> int:
    """
    Calls Qt's 'int QContextMenuEvent::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#x
    """
    #  int QContextMenuEvent::x() const
    return self.uglySide.call('ritual_ZNK17QContextMenuEvent1xEv')

  def y(self) -> int:
    """
    Calls Qt's 'int QContextMenuEvent::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#y
    """
    #  int QContextMenuEvent::y() const
    return self.uglySide.call('ritual_ZNK17QContextMenuEvent1yEv')

  def globalX(self) -> int:
    """
    Calls Qt's 'int QContextMenuEvent::globalX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#globalX
    """
    #  int QContextMenuEvent::globalX() const
    return self.uglySide.call('ritual_ZNK17QContextMenuEvent7globalXEv')

  def globalY(self) -> int:
    """
    Calls Qt's 'int QContextMenuEvent::globalY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#globalY
    """
    #  int QContextMenuEvent::globalY() const
    return self.uglySide.call('ritual_ZNK17QContextMenuEvent7globalYEv')

  def pos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint &QContextMenuEvent::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#pos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint &QContextMenuEvent::pos() const
    address = self.uglySide.call('ritual_ZNK17QContextMenuEvent3posEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def globalPos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint &QContextMenuEvent::globalPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#globalPos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint &QContextMenuEvent::globalPos() const
    address = self.uglySide.call('ritual_ZNK17QContextMenuEvent9globalPosEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def reason(self) -> Reason:
    """
    Calls Qt's 'Reason QContextMenuEvent::reason() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcontextmenuevent.html#reason

    Returns
    -------

    Reason
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Reason(number)' gives.
    """
    #  Reason QContextMenuEvent::reason() const
    return QContextMenuEvent.Reason(self.uglySide.call(
        'ritual_ZNK17QContextMenuEvent6reasonEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.SET
  def _setM_pos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QContextMenuEvent::m_pos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_pos', value, QPoint)
    #  writes the data member QPoint QContextMenuEvent::m_pos
    self.uglySide.call(
        'ritual_set_17QContextMenuEvent5m_pos', self._valueOf(value),
    )

  @m_globalPos.SET
  def _setM_globalPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QContextMenuEvent::m_globalPos'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_globalPos', value, QPoint)
    #  writes the data member QPoint QContextMenuEvent::m_globalPos
    self.uglySide.call(
        'ritual_set_17QContextMenuEvent11m_globalPos', self._valueOf(value),
    )

  @m_reason.SET
  def _setM_reason(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QContextMenuEvent::m_reason'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reason', value, int)
    #  writes the data member uint QContextMenuEvent::m_reason
    self.uglySide.call('ritual_set_17QContextMenuEvent8m_reason', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QContextMenuEvent:
    """
    Gives a new QContextMenuEvent made by Qt's copy constructor: a C++
    QContextMenuEvent of its own, which Python owns, holding what this one
    holds.
    """
    return QContextMenuEvent(self)

  def __deepcopy__(self, memo: dict) -> QContextMenuEvent:
    """As '__copy__': C++ copies a QContextMenuEvent whole."""
    return QContextMenuEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QContextMenuEvent) -> None:
    """
    Calls Qt's 'QContextMenuEvent::QContextMenuEvent(const QContextMenuEvent
    &a0)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontextmenuevent.html#QContextMenuEvent

    Parameters
    ----------

    a0 : QContextMenuEvent
      Passed on as a value: Qt reads the C++ QContextMenuEvent, which stays
      Python's own.
    """
    #  QContextMenuEvent::QContextMenuEvent(const QContextMenuEvent &a0)
    self._noteCreation(QContextMenuEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QContextMenuEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(Reason, QPoint, QPoint)
  @overload(Reason, QPoint, QPoint, Qt.KeyboardModifiers)
  def __init__(
      self,
      reason: Reason,
      pos: QPoint,
      globalPos: QPoint,
      modifiers: Qt.KeyboardModifiers = Qt.KeyboardModifiers.NoModifier,
  ) -> None:
    """
    Calls Qt's 'QContextMenuEvent::QContextMenuEvent(Reason reason, const
    QPoint &pos, const QPoint &globalPos, Qt::KeyboardModifiers modifiers)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontextmenuevent.html#QContextMenuEvent

    Parameters
    ----------

    reason : Reason
      Passed on as its number.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    globalPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.KeyboardModifiers.NoModifier.
    """
    #  QContextMenuEvent::QContextMenuEvent(Reason reason, const QPoint &pos,
    #      const QPoint &globalPos, Qt::KeyboardModifiers modifiers)
    self._noteCreation(QContextMenuEvent, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN17QContextMenuEventC1ENS_6ReasonERK6QPointS3_6QFlagsIN2Qt'
        '16KeyboardModifierEE',
        reason.value, self._valueOf(pos), self._valueOf(globalPos),
        modifiers.value,
    ))
    self._getUglySide()

  @overload(Reason, QPoint)
  def __init__(self, reason: Reason, pos: QPoint) -> None:
    """
    Calls Qt's 'QContextMenuEvent::QContextMenuEvent(Reason reason, const
    QPoint &pos)' at once, as C++ does: Qt reads what it is handed as it is
    now.

    Qt's own words:
    https://doc.qt.io/qt-6/qcontextmenuevent.html#QContextMenuEvent

    Parameters
    ----------

    reason : Reason
      Passed on as its number.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  QContextMenuEvent::QContextMenuEvent(Reason reason, const QPoint &pos)
    self._noteCreation(QContextMenuEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QContextMenuEventC1ENS_6ReasonERK6QPoint',
        reason.value, self._valueOf(pos),
    ))
    self._getUglySide()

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
