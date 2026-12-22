"""
QTimerEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost, save 'clone',
#  written by hand on 2026-12-22, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt, QEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QBasicTimer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBasicTimer = WAIT['QBasicTimer']


class QTimerEvent(QEvent):
  """
  The cute side of Qt's QTimerEvent: a plain Python object standing in front
  of one C++ QTimerEvent.

  It is built on the cute 'QEvent', as Qt's QTimerEvent is built on Qt's
  QEvent, and has everything that class has.

  C++ hands a QTimerEvent around as a copy, so every C++ QTimerEvent behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTimerEvent that has a ritual and that Python can
  call so far, 4 names in all: 'clone', 'timerId', 'id', 'matches'. It can be
  made from Python, in 3 ways; see '__init__'. The data members of Qt's
  QTimerEvent that Python can read are attributes, 1 in all: 'm_id'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTimerEvent &QTimerEvent::operator=(const QTimerEvent &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTimerEvent::~QTimerEvent()': the destructor: Python removes its
    C++ QTimerEvent by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QTimerEvent is created by 'QTimerEvent(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTimerEvent back gives a copy the ritual made for
    Python, in a new cute QTimerEvent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTimerEvent'

  #  A C++ QTimerEvent Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTimerEvent'

  #  Qt's '~QTimerEvent()'. Naming it makes this a value class: Python owns
  #  every C++ QTimerEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QTimerEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTimerEvent, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.GET
  def _getM_id(self) -> Qt.TimerId:
    """
    Reads Qt's data member 'Qt::TimerId QTimerEvent::m_id'.
    """
    #  reads the data member Qt::TimerId QTimerEvent::m_id
    return Qt.TimerId(self.uglySide.call('ritual_get_11QTimerEvent4m_id'))

  def clone(self) -> Optional[QTimerEvent]:
    """
    Calls Qt's 'QTimerEvent *QTimerEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerevent.html#clone

    Returns
    -------

    Optional[QTimerEvent]
      A new cute object around the copy Qt made, which Python owns.
    """
    #  QTimerEvent *QTimerEvent::clone() const
    ritual = 'ritual_ZNK11QTimerEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK11QTimerEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QTimerEvent._cuteOwning(address)

  def timerId(self) -> int:
    """
    Calls Qt's 'int QTimerEvent::timerId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerevent.html#timerId
    """
    #  int QTimerEvent::timerId() const
    return self.uglySide.call('ritual_ZNK11QTimerEvent7timerIdEv')

  def id(self) -> Qt.TimerId:
    """
    Calls Qt's 'Qt::TimerId QTimerEvent::id() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerevent.html#id

    Returns
    -------

    Qt.TimerId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.TimerId(number)'
      gives.
    """
    #  Qt::TimerId QTimerEvent::id() const
    return Qt.TimerId(self.uglySide.call('ritual_ZNK11QTimerEvent2idEv'))

  @overload(QBasicTimer)
  def matches(self, timer: QBasicTimer) -> bool:
    """
    Calls Qt's 'bool QTimerEvent::matches(const QBasicTimer &timer) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtimerevent.html#matches

    Parameters
    ----------

    timer : QBasicTimer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QTimerEvent::matches(const QBasicTimer &timer) const
    return self.uglySide.call(
        'ritual_ZNK11QTimerEvent7matchesERK11QBasicTimer',
        self._addressOf(timer),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_id.SET
  def _setM_id(self, value: Qt.TimerId) -> None:
    """
    Writes Qt's data member 'Qt::TimerId QTimerEvent::m_id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.TimerId):
      raise TypeException('m_id', value, Qt.TimerId)
    #  writes the data member Qt::TimerId QTimerEvent::m_id
    self.uglySide.call('ritual_set_11QTimerEvent4m_id', value.value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTimerEvent:
    """
    Gives a new QTimerEvent made by Qt's copy constructor: a C++ QTimerEvent
    of its own, which Python owns, holding what this one holds.
    """
    return QTimerEvent(self)

  def __deepcopy__(self, memo: dict) -> QTimerEvent:
    """As '__copy__': C++ copies a QTimerEvent whole."""
    return QTimerEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, timerId: QTimerEvent) -> None:
    """
    Calls Qt's 'QTimerEvent::QTimerEvent(const QTimerEvent &a0)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtimerevent.html#QTimerEvent

    Parameters
    ----------

    timerId : QTimerEvent
      Passed on as a value: Qt reads the C++ QTimerEvent, which stays
      Python's own.
    """
    #  QTimerEvent::QTimerEvent(const QTimerEvent &a0)
    self._noteCreation(QTimerEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QTimerEventC1ERKS_', self._valueOf(timerId),
    ))
    self._getUglySide()

  @overload(int)
  def __init__(self, timerId: int) -> None:
    """
    Notes what was given, for Qt's 'QTimerEvent::QTimerEvent(int timerId)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerevent.html#QTimerEvent

    Parameters
    ----------

    timerId : int
      Passed on as it is.
    """
    #  QTimerEvent::QTimerEvent(int timerId)
    self._noteCreation(QTimerEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QTimerEventC1Ei', timerId,
    ))

  @overload(Qt.TimerId)
  def __init__(self, timerId: Qt.TimerId) -> None:
    """
    Notes what was given, for Qt's 'QTimerEvent::QTimerEvent(Qt::TimerId
    timerId)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtimerevent.html#QTimerEvent

    Parameters
    ----------

    timerId : Qt.TimerId
      Passed on as its number.
    """
    #  QTimerEvent::QTimerEvent(Qt::TimerId timerId)
    self._noteCreation(QTimerEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN11QTimerEventC1EN2Qt7TimerIdE', timerId.value,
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
