"""
QTest::QTouchEventSequence binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtestsupport_gui.h, Qt 6.12.0. Changes made here are lost, save
#  'stationary', '__virtual_functions__', '__doc__', written by hand on
#  2026-12-12, and '__init__', written by hand on 2026-12-19, and kept by
#  hand; see bin/dev_tooling/by_hand.txt. Taken out by hand on 2026-12-12:
#  '__virtual_left_out__', which held the function stationary alone, now
#  among the virtual functions.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ...cute import CuteMixin, MetaCute, WAIT
from ...occult import Rituals
from ...QtCore import QMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ...QtCore import QPoint, QPointF
  from .. import QEventPoint, QPointingDevice, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QPointingDevice = WAIT['QPointingDevice']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTouchEventSequence(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTest::QTouchEventSequence: a plain Python object
  standing in front of one C++ QTest::QTouchEventSequence.

  C++ hands a QTest::QTouchEventSequence around as a copy, so every C++
  QTest::QTouchEventSequence behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QTest::QTouchEventSequence that has a ritual and
  that Python can call so far, 9 names in all: 'press', 'move', 'release',
  'stationary', 'commit', 'cancel', 'mapToScreen', 'point',
  'pointOrPreviousPoint'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QTest::QTouchEventSequence that Python
  can read are attributes, 5 in all: 'previousPoints', 'points',
  'targetWindow', 'device', 'commitWhenDestroyed'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTest::QTouchEventSequence::~QTouchEventSequence()': the
    destructor: Python removes its C++ QTest::QTouchEventSequence by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QTest::QTouchEventSequence is created at the first use, not by
    'QTest::QTouchEventSequence(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTest::QTouchEventSequence back gives a copy the
    ritual made for Python, in a new cute QTest::QTouchEventSequence.
  - A class built on QTest::QTouchEventSequence may write 'commit' and
    'stationary' anew, and Qt calls what it wrote; see
    '__virtual_functions__'. 'stationary' gives the sequence Qt takes back
    a reference to, as Qt's own gives the sequence itself; it was written
    by hand, with the Cute++ class taking it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTest::QTouchEventSequence'

  #  A C++ QTest::QTouchEventSequence Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTest_QTouchEventSequence'

  #  The functions Qt calls itself that QTest::QTouchEventSequence is the
  #  first to declare. A class of a program built on it can write one anew,
  #  and Qt then calls that. For each name: the key C++ knows the function
  #  by, what it gives, and what it takes.
  __virtual_functions__ = {
      'commit': (
          ('_ZN5QTest19QTouchEventSequence6commitEb',
           ('bool', 'number', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'stationary': (
          ('_ZN5QTest19QTouchEventSequence10stationaryEi',
           ('address', 'value', 'QtGui:QTest.QTouchEventSequence'),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Qt's '~QTest::QTouchEventSequence()'. Naming it makes this a value
  #  class: Python owns every C++ QTest::QTouchEventSequence behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QTest19QTouchEventSequenceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTest::QTouchEventSequence, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  previousPoints = Field()
  points = Field()
  targetWindow = Field()
  device = Field()
  commitWhenDestroyed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @previousPoints.GET
  def _getPreviousPoints(self) -> QMap[int, QEventPoint]:
    """
    Reads Qt's data member 'QMap<int, QEventPoint>
    QTest::QTouchEventSequence::previousPoints' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QTest::QTouchEventSequence. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QEventPoint>
    #      QTest::QTouchEventSequence::previousPoints
    address = self.uglySide.call(
        'ritual_get_5QTest19QTouchEventSequence14previousPoints',
    )
    from .. import QEventPoint
    return QMap[int, QEventPoint]._cuteInside(address, self)

  @points.GET
  def _getPoints(self) -> QMap[int, QEventPoint]:
    """
    Reads Qt's data member 'QMap<int, QEventPoint>
    QTest::QTouchEventSequence::points' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QTest::QTouchEventSequence. It keeps this object alive while it is held.
    """
    #  reads the data member QMap<int, QEventPoint>
    #      QTest::QTouchEventSequence::points
    address = self.uglySide.call(
        'ritual_get_5QTest19QTouchEventSequence6points',
    )
    from .. import QEventPoint
    return QMap[int, QEventPoint]._cuteInside(address, self)

  @targetWindow.GET
  def _getTargetWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow *
    QTest::QTouchEventSequence::targetWindow'.
    """
    #  reads the data member QWindow *
    #      QTest::QTouchEventSequence::targetWindow
    address = self.uglySide.call(
        'ritual_get_5QTest19QTouchEventSequence12targetWindow',
    )
    from .. import QWindow
    return QWindow._cuteAt(address)

  @device.GET
  def _getDevice(self) -> Optional[QPointingDevice]:
    """
    Reads Qt's data member 'QPointingDevice *
    QTest::QTouchEventSequence::device'.
    """
    #  reads the data member QPointingDevice *
    #      QTest::QTouchEventSequence::device
    address = self.uglySide.call(
        'ritual_get_5QTest19QTouchEventSequence6device',
    )
    from .. import QPointingDevice
    return QPointingDevice._cuteAt(address)

  @commitWhenDestroyed.GET
  def _getCommitWhenDestroyed(self) -> bool:
    """
    Reads Qt's data member 'bool
    QTest::QTouchEventSequence::commitWhenDestroyed'.
    """
    #  reads the data member bool
    #      QTest::QTouchEventSequence::commitWhenDestroyed
    return self.uglySide.call(
        'ritual_get_5QTest19QTouchEventSequence19commitWhenDestroyed',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @previousPoints.SET
  def _setPreviousPoints(self, value: QMap[int, QEventPoint]) -> None:
    """
    Writes Qt's data member 'QMap<int, QEventPoint>
    QTest::QTouchEventSequence::previousPoints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from .. import QEventPoint
    if isinstance(value, (list, tuple)):
      value = QMap[int, QEventPoint](value)
    if not isinstance(value, QMap[int, QEventPoint]):
      raise TypeException('previousPoints', value, QMap[int, QEventPoint])
    #  writes the data member QMap<int, QEventPoint>
    #      QTest::QTouchEventSequence::previousPoints
    self.uglySide.call(
        'ritual_set_5QTest19QTouchEventSequence14previousPoints',
        self._valueOf(value),
    )

  @points.SET
  def _setPoints(self, value: QMap[int, QEventPoint]) -> None:
    """
    Writes Qt's data member 'QMap<int, QEventPoint>
    QTest::QTouchEventSequence::points'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from .. import QEventPoint
    if isinstance(value, (list, tuple)):
      value = QMap[int, QEventPoint](value)
    if not isinstance(value, QMap[int, QEventPoint]):
      raise TypeException('points', value, QMap[int, QEventPoint])
    #  writes the data member QMap<int, QEventPoint>
    #      QTest::QTouchEventSequence::points
    self.uglySide.call(
        'ritual_set_5QTest19QTouchEventSequence6points',
        self._valueOf(value),
    )

  @targetWindow.SET
  def _setTargetWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow *
    QTest::QTouchEventSequence::targetWindow'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from .. import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('targetWindow', value, QWindow, NoneType)
    #  writes the data member QWindow *
    #      QTest::QTouchEventSequence::targetWindow
    self.uglySide.call(
        'ritual_set_5QTest19QTouchEventSequence12targetWindow',
        self._addressOf(value),
    )

  @device.SET
  def _setDevice(self, value: QPointingDevice) -> None:
    """
    Writes Qt's data member 'QPointingDevice *
    QTest::QTouchEventSequence::device'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from .. import QPointingDevice
    if not isinstance(value, (QPointingDevice, NoneType)):
      raise TypeException('device', value, QPointingDevice, NoneType)
    #  writes the data member QPointingDevice *
    #      QTest::QTouchEventSequence::device
    self.uglySide.call(
        'ritual_set_5QTest19QTouchEventSequence6device',
        self._addressOf(value),
    )

  @commitWhenDestroyed.SET
  def _setCommitWhenDestroyed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QTest::QTouchEventSequence::commitWhenDestroyed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('commitWhenDestroyed', value, bool)
    #  writes the data member bool
    #      QTest::QTouchEventSequence::commitWhenDestroyed
    self.uglySide.call(
        'ritual_set_5QTest19QTouchEventSequence19commitWhenDestroyed', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTouchEventSequence:
    """
    Gives a new QTest::QTouchEventSequence made by Qt's copy constructor: a
    C++ QTest::QTouchEventSequence of its own, which Python owns, holding
    what this one holds.
    """
    return QTouchEventSequence(self)

  def __deepcopy__(self, memo: dict) -> QTouchEventSequence:
    """As '__copy__': C++ copies a QTest::QTouchEventSequence whole."""
    return QTouchEventSequence(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QWindow, QPointingDevice, bool)
  @overload(QWindow, NoneType, bool)
  @overload(NoneType, QPointingDevice, bool)
  @overload(NoneType, NoneType, bool)
  def __init__(
      self,
      window: Optional[QWindow],
      aDevice: Optional[QPointingDevice],
      autoCommit: bool,
  ) -> None:
    """
    Calls Qt's 'QTest::QTouchEventSequence::QTouchEventSequence(QWindow
    *window, QPointingDevice *aDevice, bool autoCommit)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#QTouchEventSequence

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.

    aDevice : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.

    autoCommit : bool
      Passed on as it is.
    """
    #  QTest::QTouchEventSequence::QTouchEventSequence(QWindow *window,
    #      QPointingDevice *aDevice, bool autoCommit)
    self._noteCreation(QTouchEventSequence, lambda: Rituals.callFrom(
        'QtGui',
        'ritual_ZN5QTest19QTouchEventSequenceC1EP7QWindowP15QPointingDevice'
        'b',
        self._madeOnAddress(window),
        self._madeOnAddress(aDevice),
        autoCommit,
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QTouchEventSequence) -> None:
    """
    Calls Qt's 'QTest::QTouchEventSequence::QTouchEventSequence(const
    QTest::QTouchEventSequence &other)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#QTouchEventSequence

    Parameters
    ----------

    other : QTouchEventSequence
      Passed on as a value: Qt reads the C++ QTest::QTouchEventSequence,
      which stays Python's own.
    """
    #  QTest::QTouchEventSequence::QTouchEventSequence(const
    #      QTest::QTouchEventSequence &other)
    self._noteCreation(QTouchEventSequence, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN5QTest19QTouchEventSequenceC1ERKS0_',
        self._valueOf(other),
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

  @overload(int, QPoint)
  @overload(int, QPoint, QWindow)
  @overload(int, QPoint, NoneType)
  def press(
      self,
      touchId: int,
      pt: QPoint,
      window: Optional[QWindow] = None,
  ) -> Optional[QTouchEventSequence]:
    """
    Calls Qt's 'QTouchEventSequence &QTest::QTouchEventSequence::press(int
    touchId, const QPoint &pt, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#press

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QTouchEventSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventSequence &QTest::QTouchEventSequence::press(int touchId,
    #      const QPoint &pt, QWindow *window)
    address = self.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence5pressEiRK6QPointP7QWindow',
        touchId, self._valueOf(pt), self._addressOf(window),
    )
    return QTouchEventSequence._cuteAt(address)

  @overload(int, QPoint)
  @overload(int, QPoint, QWindow)
  @overload(int, QPoint, NoneType)
  def move(
      self,
      touchId: int,
      pt: QPoint,
      window: Optional[QWindow] = None,
  ) -> Optional[QTouchEventSequence]:
    """
    Calls Qt's 'QTouchEventSequence &QTest::QTouchEventSequence::move(int
    touchId, const QPoint &pt, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#move

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QTouchEventSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventSequence &QTest::QTouchEventSequence::move(int touchId,
    #      const QPoint &pt, QWindow *window)
    address = self.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence4moveEiRK6QPointP7QWindow',
        touchId, self._valueOf(pt), self._addressOf(window),
    )
    return QTouchEventSequence._cuteAt(address)

  @overload(int, QPoint)
  @overload(int, QPoint, QWindow)
  @overload(int, QPoint, NoneType)
  def release(
      self,
      touchId: int,
      pt: QPoint,
      window: Optional[QWindow] = None,
  ) -> Optional[QTouchEventSequence]:
    """
    Calls Qt's 'QTouchEventSequence &QTest::QTouchEventSequence::release(int
    touchId, const QPoint &pt, QWindow *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#release

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QTouchEventSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventSequence &QTest::QTouchEventSequence::release(int touchId,
    #      const QPoint &pt, QWindow *window)
    address = self.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence7releaseEiRK6QPointP7QWindow',
        touchId, self._valueOf(pt), self._addressOf(window),
    )
    return QTouchEventSequence._cuteAt(address)

  @overload(int)
  def stationary(self, touchId: int) -> Optional[QTouchEventSequence]:
    """
    Calls Qt's 'QTouchEventSequence
    &QTest::QTouchEventSequence::stationary(int touchId)'. Written by hand:
    a class built on QTest::QTouchEventSequence may write it anew, and Qt
    then calls what it wrote, which gives the sequence Qt takes back a
    reference to, as Qt's own gives the sequence itself: 'return self', or
    what 'super().stationary(touchId)' gives. None is refused there, with
    'TypeError': C++ has no reference to no object. On a sequence of a class
    of a program that writes it anew, this calls Qt's own function, as
    'super()' reaches it, on the hand ritual
    'ritual_cute_touch_sequence_stationary_own'; on every other, Qt's
    virtual call, which runs Qt's own there.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#stationary

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    Returns
    -------

    Optional[QTouchEventSequence]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QTouchEventSequence &QTest::QTouchEventSequence::stationary(int
    #      touchId)
    ritual = 'ritual_ZN5QTest19QTouchEventSequence10stationaryEi'
    if self.uglySide.isOurs() and any(
        CuteMixin._wroteItself(one, 'stationary')
        for one in self._findWritten()[0]):
      ritual = 'ritual_cute_touch_sequence_stationary_own'
    address = self.uglySide.call(ritual, touchId)
    return QTouchEventSequence._cuteAt(address)

  @overload()
  @overload(bool)
  def commit(self, processEvents: bool = True) -> bool:
    """
    Calls Qt's 'bool QTest::QTouchEventSequence::commit(bool processEvents)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#commit

    Parameters
    ----------

    processEvents : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QTest::QTouchEventSequence::commit(bool processEvents)
    ritual = 'ritual_ZN5QTest19QTouchEventSequence6commitEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QTest19QTouchEventSequence6commitEb'
    return self.uglySide.call(ritual, processEvents)

  @overload()
  @overload(bool)
  def cancel(self, processEvents: bool = True) -> bool:
    """
    Calls Qt's 'bool QTest::QTouchEventSequence::cancel(bool processEvents)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#cancel

    Parameters
    ----------

    processEvents : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  bool QTest::QTouchEventSequence::cancel(bool processEvents)
    return self.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence6cancelEb', processEvents,
    )

  @overload(QWindow, QPoint)
  @overload(NoneType, QPoint)
  def mapToScreen(self, window: Optional[QWindow], pt: QPoint) -> QPointF:
    """
    Calls Qt's 'QPointF QTest::QTouchEventSequence::mapToScreen(QWindow
    *window, const QPoint &pt)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#mapToScreen

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QTest::QTouchEventSequence::mapToScreen(QWindow *window, const
    #      QPoint &pt)
    address = self.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence11mapToScreenEP7QWindowRK6QPoi'
        'nt',
        self._addressOf(window), self._valueOf(pt),
    )
    from ...QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(int)
  def point(self, touchId: int) -> Optional[QEventPoint]:
    """
    Calls Qt's 'QEventPoint &QTest::QTouchEventSequence::point(int touchId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html#point

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    Returns
    -------

    Optional[QEventPoint]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QEventPoint &QTest::QTouchEventSequence::point(int touchId)
    address = self.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence5pointEi', touchId,
    )
    from .. import QEventPoint
    return QEventPoint._cuteAt(address)

  @overload(int)
  def pointOrPreviousPoint(self, touchId: int) -> Optional[QEventPoint]:
    """
    Calls Qt's 'QEventPoint
    &QTest::QTouchEventSequence::pointOrPreviousPoint(int touchId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtest-qtoucheventsequence.html

    Parameters
    ----------

    touchId : int
      Passed on as it is.

    Returns
    -------

    Optional[QEventPoint]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QEventPoint &QTest::QTouchEventSequence::pointOrPreviousPoint(int
    #      touchId)
    address = self.uglySide.call(
        'ritual_ZN5QTest19QTouchEventSequence20pointOrPreviousPointEi',
        touchId,
    )
    from .. import QEventPoint
    return QEventPoint._cuteAt(address)
