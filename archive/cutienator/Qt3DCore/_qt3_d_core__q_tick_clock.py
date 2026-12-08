"""
Qt3DCore::QTickClock binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qtickclock_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QTickClock to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QTickClock(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QTickClock: a plain Python object standing
  in front of one C++ Qt3DCore::QTickClock.

  C++ hands a Qt3DCore::QTickClock around as a copy, so every C++
  Qt3DCore::QTickClock behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QTickClock that has a ritual and that
  Python can call so far, 2 names in all: 'setTickFrequency', 'reset'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::QTickClock that Python can read are attributes, 3 in all:
  'm_timer', 'm_tickInterval', 'm_time'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QTickClock::~QTickClock()': the destructor: Python
    removes its C++ Qt3DCore::QTickClock by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 2 leans on 'Qt3DCore.

  What to expect
  --------------

  - The C++ Qt3DCore::QTickClock is created at the first use, not by
    'Qt3DCore::QTickClock(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QTickClock back gives a copy the ritual
    made for Python, in a new cute Qt3DCore::QTickClock.
  - Each name of Qt's Qt3DCore::QTickClock that has no cute function yet,
    'start', 'waitForNextTick', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QTickClock'

  #  Qt's '~Qt3DCore::QTickClock()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::QTickClock behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore10QTickClockD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QTickClock, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_timer = Field()
  m_tickInterval = Field()
  m_time = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timer.GET
  def _getM_timer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer Qt3DCore::QTickClock::m_timer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QTickClock. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer Qt3DCore::QTickClock::m_timer
    address = self.uglySide.call('ritual_get_8Qt3DCore10QTickClock7m_timer')
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_tickInterval.GET
  def _getM_tickInterval(self) -> int:
    """
    Reads Qt's data member 'qint64 Qt3DCore::QTickClock::m_tickInterval'.
    """
    #  reads the data member qint64 Qt3DCore::QTickClock::m_tickInterval
    return self.uglySide.call(
        'ritual_get_8Qt3DCore10QTickClock14m_tickInterval',
    )

  @m_time.GET
  def _getM_time(self) -> int:
    """
    Reads Qt's data member 'qint64 Qt3DCore::QTickClock::m_time'.
    """
    #  reads the data member qint64 Qt3DCore::QTickClock::m_time
    return self.uglySide.call('ritual_get_8Qt3DCore10QTickClock6m_time')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_timer.SET
  def _setM_timer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer Qt3DCore::QTickClock::m_timer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_timer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer Qt3DCore::QTickClock::m_timer
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QTickClock7m_timer', self._valueOf(value),
    )

  @m_tickInterval.SET
  def _setM_tickInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 Qt3DCore::QTickClock::m_tickInterval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_tickInterval', value, int)
    #  writes the data member qint64 Qt3DCore::QTickClock::m_tickInterval
    self.uglySide.call(
        'ritual_set_8Qt3DCore10QTickClock14m_tickInterval', value,
    )

  @m_time.SET
  def _setM_time(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 Qt3DCore::QTickClock::m_time'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_time', value, int)
    #  writes the data member qint64 Qt3DCore::QTickClock::m_time
    self.uglySide.call('ritual_set_8Qt3DCore10QTickClock6m_time', value)

  @overload(float)
  def setTickFrequency(self, frequency: float) -> None:
    """
    Calls Qt's 'void Qt3DCore::QTickClock::setTickFrequency(float
    frequency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtickclock.html#setTickFrequency

    Parameters
    ----------

    frequency : float
      Passed on as it is.
    """
    #  void Qt3DCore::QTickClock::setTickFrequency(float frequency)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore10QTickClock16setTickFrequencyEf', frequency,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTickClock:
    """
    Gives a new Qt3DCore::QTickClock made by Qt's copy constructor: a C++
    Qt3DCore::QTickClock of its own, which Python owns, holding what this one
    holds.
    """
    return QTickClock(self)

  def __deepcopy__(self, memo: dict) -> QTickClock:
    """As '__copy__': C++ copies a Qt3DCore::QTickClock whole."""
    return QTickClock(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QTickClock::QTickClock()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtickclock.html#QTickClock
    """
    #  Qt3DCore::QTickClock::QTickClock()
    self._noteCreation(QTickClock, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore10QTickClockC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTickClock) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QTickClock::QTickClock(const
    Qt3DCore::QTickClock &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtickclock.html#QTickClock

    Parameters
    ----------

    other : QTickClock
      Passed on as a value: Qt reads the C++ Qt3DCore::QTickClock, which
      stays Python's own.
    """
    #  Qt3DCore::QTickClock::QTickClock(const Qt3DCore::QTickClock &other)
    self._noteCreation(QTickClock, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore10QTickClockC1ERKS0_',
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
    Calls Qt's 'void Qt3DCore::QTickClock::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qtickclock.html#reset
    """
    #  void Qt3DCore::QTickClock::reset()
    self.uglySide.call('ritual_ZN8Qt3DCore10QTickClock5resetEv')

  @staticmethod
  def start(*__, **_) -> Never:
    """
    Qt's 'void Qt3DCore::QTickClock::start()': leans on
    'Qt3DCore::ChangeArbiter()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DCore.QTickClock.start' has no cute function yet. Qt's 'void "
        "Qt3DCore::QTickClock::start()': leans on "
        "'Qt3DCore::ChangeArbiter()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def waitForNextTick(*__, **_) -> Never:
    """
    Qt's 'qint64 Qt3DCore::QTickClock::waitForNextTick()': leans on
    'Qt3DCore::ChangeArbiter()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DCore.QTickClock.waitForNextTick' has no cute function yet. "
        "Qt's 'qint64 Qt3DCore::QTickClock::waitForNextTick()': leans on "
        "'Qt3DCore::ChangeArbiter()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
