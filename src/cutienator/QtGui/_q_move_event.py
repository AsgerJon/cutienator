"""
QMoveEvent binding of the Qt C++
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
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']


class QMoveEvent(QEvent):
  """
  The cute side of Qt's QMoveEvent: a plain Python object standing in front
  of one C++ QMoveEvent.

  It is built on the cute 'QEvent', as Qt's QMoveEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QMoveEvent around as a copy, so every C++ QMoveEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMoveEvent that has a ritual and that Python can
  call so far, 3 names in all: 'clone', 'pos', 'oldPos'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QMoveEvent that
  Python can read are attributes, 2 in all: 'm_pos', 'm_oldPos'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMoveEvent &QMoveEvent::operator=(const QMoveEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QMoveEvent::~QMoveEvent()': the destructor: Python removes its C++
    QMoveEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 9 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QMoveEvent is created by 'QMoveEvent(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMoveEvent back gives a copy the ritual made for
    Python, in a new cute QMoveEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMoveEvent'

  #  A C++ QMoveEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMoveEvent'

  #  Qt's '~QMoveEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QMoveEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QMoveEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMoveEvent, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_pos = Field()
  m_oldPos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.GET
  def _getM_pos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QMoveEvent::m_pos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QMoveEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QMoveEvent::m_pos
    address = self.uglySide.call('ritual_get_10QMoveEvent5m_pos')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_oldPos.GET
  def _getM_oldPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QMoveEvent::m_oldPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QMoveEvent. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QMoveEvent::m_oldPos
    address = self.uglySide.call('ritual_get_10QMoveEvent8m_oldPos')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  def clone(self) -> Optional[QMoveEvent]:
    """
    Calls Qt's 'QMoveEvent *QMoveEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmoveevent.html#clone

    Returns
    -------

    Optional[QMoveEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QMoveEvent *QMoveEvent::clone() const
    ritual = 'ritual_ZNK10QMoveEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QMoveEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QMoveEvent._cuteOwning(address)

  def pos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint &QMoveEvent::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmoveevent.html#pos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint &QMoveEvent::pos() const
    address = self.uglySide.call('ritual_ZNK10QMoveEvent3posEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def oldPos(self) -> QPoint:
    """
    Calls Qt's 'const QPoint &QMoveEvent::oldPos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmoveevent.html#oldPos

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  const QPoint &QMoveEvent::oldPos() const
    address = self.uglySide.call('ritual_ZNK10QMoveEvent6oldPosEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_pos.SET
  def _setM_pos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QMoveEvent::m_pos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_pos', value, QPoint)
    #  writes the data member QPoint QMoveEvent::m_pos
    self.uglySide.call('ritual_set_10QMoveEvent5m_pos', self._valueOf(value))

  @m_oldPos.SET
  def _setM_oldPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QMoveEvent::m_oldPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_oldPos', value, QPoint)
    #  writes the data member QPoint QMoveEvent::m_oldPos
    self.uglySide.call(
        'ritual_set_10QMoveEvent8m_oldPos', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMoveEvent:
    """
    Gives a new QMoveEvent made by Qt's copy constructor: a C++ QMoveEvent of
    its own, which Python owns, holding what this one holds.
    """
    return QMoveEvent(self)

  def __deepcopy__(self, memo: dict) -> QMoveEvent:
    """As '__copy__': C++ copies a QMoveEvent whole."""
    return QMoveEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, a0: QMoveEvent) -> None:
    """
    Calls Qt's 'QMoveEvent::QMoveEvent(const QMoveEvent &a0)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmoveevent.html#QMoveEvent

    Parameters
    ----------

    a0 : QMoveEvent
      Passed on as a value: Qt reads the C++ QMoveEvent, which stays Python's
      own.
    """
    #  QMoveEvent::QMoveEvent(const QMoveEvent &a0)
    self._noteCreation(QMoveEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMoveEventC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(QPoint, QPoint)
  def __init__(self, pos: QPoint, oldPos: QPoint) -> None:
    """
    Calls Qt's 'QMoveEvent::QMoveEvent(const QPoint &pos, const QPoint
    &oldPos)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qmoveevent.html#QMoveEvent

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    oldPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  QMoveEvent::QMoveEvent(const QPoint &pos, const QPoint &oldPos)
    self._noteCreation(QMoveEvent, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QMoveEventC1ERK6QPointS2_',
        self._valueOf(pos), self._valueOf(oldPos),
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
