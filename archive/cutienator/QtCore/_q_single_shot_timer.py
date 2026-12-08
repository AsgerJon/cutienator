"""
QSingleShotTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qsingleshottimer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QSingleShotTimer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt, QObject, QTimerEvent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QDeadlineTimer, QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSingleShotTimer(QObject):
  """
  The cute side of Qt's QSingleShotTimer: a plain Python object standing in
  front of one C++ QSingleShotTimer.

  It is built on the cute 'QObject', as Qt's QSingleShotTimer is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSingleShotTimer that has a ritual and that Python
  can call so far, 4 names in all: 'metaObject', 'startTimerForReceiver',
  'timeout', 'timerEvent'. None can be made from Python: one comes out of a
  function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSingleShotTimer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QSingleShotTimer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QSingleShotTimer::~QSingleShotTimer()': the destructor: Python
    never removes a C++ QSingleShotTimer.

  What has no ritual
  ------------------

  6 of the 13 functions Qt declares: 4 leans on 'QSingleShotTimer; 2 not a
  gap.

  What to expect
  --------------

  - The C++ QSingleShotTimer is created at the first use, not by
    'QSingleShotTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSingleShotTimer.
  - Qt tells when it has removed the C++ QSingleShotTimer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSingleShotTimer that has no cute function yet,
    '__init__', 'timerFinished', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSingleShotTimer, each a class in here as
  #  in C++.

  class StartTimerEvent(QTimerEvent):
    """
    The cute side of Qt's QSingleShotTimer::StartTimerEvent: a plain Python
    object standing in front of one C++ QSingleShotTimer::StartTimerEvent.

    It is built on the cute 'QTimerEvent', as Qt's
    QSingleShotTimer::StartTimerEvent is built on Qt's QTimerEvent, and has
    everything that class has.

    What exists
    -----------

    No function of Qt's QSingleShotTimer::StartTimerEvent yet. It can be made
    from Python, in 1 way; see '__init__'. The data members of Qt's
    QSingleShotTimer::StartTimerEvent that Python can read are attributes, 1
    in all: 'deadline'; see the section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QSingleShotTimer::StartTimerEvent is created at the first use,
      not by 'QSingleShotTimer::StartTimerEvent(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QSingleShotTimer::StartTimerEvent.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QDeadlineTimer = WAIT['QDeadlineTimer']
      QSingleShotTimer = WAIT['QSingleShotTimer']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSingleShotTimer::StartTimerEvent'

    #  A C++ QSingleShotTimer::StartTimerEvent Python makes is of a Cute++
    #  class, in which Python can take functions over. This ritual hands one
    #  over; see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QSingleShotTimer_StartTimerEvent'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QSingleShotTimer::StartTimerEvent, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    deadline = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @deadline.GET
    def _getDeadline(self) -> QDeadlineTimer:
      """
      Reads Qt's data member 'QDeadlineTimer
      QSingleShotTimer::StartTimerEvent::deadline' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QSingleShotTimer::StartTimerEvent. It keeps this object alive while it
      is held.
      """
      #  reads the data member QDeadlineTimer
      #      QSingleShotTimer::StartTimerEvent::deadline
      address = self.uglySide.call(
          'ritual_get_16QSingleShotTimer15StartTimerEvent8deadline',
      )
      from . import QDeadlineTimer
      return QDeadlineTimer._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @deadline.SET
    def _setDeadline(self, value: QDeadlineTimer) -> None:
      """
      Writes Qt's data member 'QDeadlineTimer
      QSingleShotTimer::StartTimerEvent::deadline'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QDeadlineTimer
      if not isinstance(value, QDeadlineTimer):
        raise TypeException('deadline', value, QDeadlineTimer)
      #  writes the data member QDeadlineTimer
      #      QSingleShotTimer::StartTimerEvent::deadline
      self.uglySide.call(
          'ritual_set_16QSingleShotTimer15StartTimerEvent8deadline',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QSingleShotTimer, QDeadlineTimer)
    @overload(NoneType, QDeadlineTimer)
    def __init__(
        self,
        timer: Optional[QSingleShotTimer],
        deadline: QDeadlineTimer,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSingleShotTimer::StartTimerEvent::StartTimerEvent(QSingleShotTimer
      *timer, const QDeadlineTimer &deadline)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qsingleshottimer-starttimerevent.html

      Parameters
      ----------

      timer : Optional[QSingleShotTimer]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      deadline : QDeadlineTimer
        Passed on as a value: Qt reads the C++ QDeadlineTimer, which stays
        Python's own.
      """
      #  QSingleShotTimer::StartTimerEvent::StartTimerEvent(QSingleShotTimer
      #      *timer, const QDeadlineTimer &deadline)
      self._noteCreation(
          QSingleShotTimer.StartTimerEvent, lambda: Rituals.callFrom(
              'QtCore',
              'ritual_ZN16QSingleShotTimer15StartTimerEventC1EPS_RK14QDeadl'
              'ineTimer',
              self._addressOf(timer), self._valueOf(deadline),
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
  __qt_class__ = 'QSingleShotTimer'
  #  The signals Qt declares in QSingleShotTimer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('timeout',)

  #  A C++ QSingleShotTimer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSingleShotTimer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSingleShotTimer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsingleshottimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSingleShotTimer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QSingleShotTimer10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    - Qt's 'QSingleShotTimer::QSingleShotTimer(Duration interval,
      Qt::TimerType timerType, const QObject *r, const char *member)': leans
      on 'QSingleShotTimer::qt_metacall(QMetaObject::Call, int, void**)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QSingleShotTimer::QSingleShotTimer(Duration interval,
      Qt::TimerType timerType, const QObject *r, QtPrivate::QSlotObjectBase
      *slotObj)': leans on 'QSingleShotTimer::qt_metacall(QMetaObject::Call,
      int, void**)', which Qt's source does not mark for use from outside Qt
      and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSingleShotTimer.__init__' has no cute function yet. Qt's "
        "'QSingleShotTimer::QSingleShotTimer(Duration interval, "
        "Qt::TimerType timerType, const QObject *r, const char *member)': "
        "leans on 'QSingleShotTimer::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken. Qt's "
        "'QSingleShotTimer::QSingleShotTimer(Duration interval, "
        "Qt::TimerType timerType, const QObject *r, "
        "QtPrivate::QSlotObjectBase *slotObj)': leans on "
        "'QSingleShotTimer::qt_metacall(QMetaObject::Call, int, void**)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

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

  @overload(int, Qt.TimerType, QObject)
  @overload(int, Qt.TimerType, NoneType)
  def startTimerForReceiver(
      self,
      interval: int,
      timerType: Qt.TimerType,
      receiver: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void QSingleShotTimer::startTimerForReceiver(Duration
    interval, Qt::TimerType timerType, const QObject *receiver)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsingleshottimer.html#startTimerForReceiver

    Parameters
    ----------

    interval : int
      A span of time, as the number of its steps, each step as long as Qt's
      'QSingleShotTimer::Duration' says. Passed on as it is.

    timerType : Qt.TimerType
      Passed on as its number.

    receiver : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSingleShotTimer::startTimerForReceiver(Duration interval,
    #      Qt::TimerType timerType, const QObject *receiver)
    self.uglySide.call(
        'ritual_ZN16QSingleShotTimer21startTimerForReceiverENSt6chrono8dura'
        'tionIlSt5ratioILl1ELl1000000000EEEEN2Qt9TimerTypeEPK7QObject',
        interval, timerType.value, self._addressOf(receiver, 'QObject'),
    )

  def timeout(self) -> None:
    """
    Calls Qt's 'void QSingleShotTimer::timeout()'.

    Qt's own words: https://doc.qt.io/qt-6/qsingleshottimer.html#timeout
    """
    #  void QSingleShotTimer::timeout()
    self.uglySide.call('ritual_ZN16QSingleShotTimer7timeoutEv')

  @overload(QTimerEvent)
  @overload(NoneType)
  def timerEvent(self, event: Optional[QTimerEvent]) -> None:
    """
    Calls Qt's 'void QSingleShotTimer::timerEvent(QTimerEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsingleshottimer.html#timerEvent

    Parameters
    ----------

    event : Optional[QTimerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSingleShotTimer::timerEvent(QTimerEvent *a0)
    self.uglySide.call(
        'ritual_ZN16QSingleShotTimer10timerEventEP11QTimerEvent',
        self._addressOf(event),
    )

  @staticmethod
  def timerFinished(*__, **_) -> Never:
    """
    Qt's 'void QSingleShotTimer::timerFinished()': leans on
    'QSingleShotTimer::timeout()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QSingleShotTimer.timerFinished' has no cute function yet. Qt's "
        "'void QSingleShotTimer::timerFinished()': leans on "
        "'QSingleShotTimer::timeout()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
