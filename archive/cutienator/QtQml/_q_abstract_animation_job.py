"""
QAbstractAnimationJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qabstractanimationjob_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractAnimationJob to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QInheritedListNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDebug
  from . import QAnimationGroupJob, QAnimationJobChangeListener
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAnimationJobChangeListener = WAIT['QAnimationJobChangeListener']
  QDebug = WAIT['QDebug']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractAnimationJob(QInheritedListNode):
  """
  The cute side of Qt's QAbstractAnimationJob: a plain Python object standing
  in front of one C++ QAbstractAnimationJob.

  It is built on the cute 'QInheritedListNode', as Qt's QAbstractAnimationJob
  is built on Qt's QInheritedListNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractAnimationJob that has a ritual and that
  Python can call so far, 40 names in all: 'group', 'loopCount',
  'setLoopCount', 'totalDuration', 'duration', 'direction', 'setDirection',
  'currentTime', 'currentLoopTime', 'currentLoop', 'state', 'isRunning',
  'isStopped', 'isPaused', 'setDisableUserControl', 'setEnableUserControl',
  'userControlDisabled', 'setCurrentTime', 'start', 'pause', 'resume',
  'stop', 'complete', 'addAnimationChangeListener',
  'removeAnimationChangeListener', 'isGroup', 'isRenderThreadJob',
  'isRenderThreadProxy', 'updateCurrentTime', 'updateLoopCount',
  'updateState', 'updateDirection', 'topLevelAnimationLoopChanged',
  'debugAnimation', 'fireTopLevelAnimationLoopChanged', 'setState',
  'finished', 'stateChanged', 'currentLoopChanged', 'currentTimeChanged'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QAbstractAnimationJob that Python can read are attributes, 18 in all:
  'm_selfDeletable', 'm_loopCount', 'm_group', 'm_direction', 'm_state',
  'm_totalCurrentTime', 'm_currentTime', 'm_currentLoop',
  'm_uncontrolledFinishTime', 'm_currentLoopStartTime', 'm_timer',
  'm_hasRegisteredTimer', 'm_isPause', 'm_isGroup', 'm_disableUserControl',
  'm_hasCurrentTimeChangeListeners', 'm_isRenderThreadJob',
  'm_isRenderThreadProxy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractAnimationJob::~QAbstractAnimationJob()': the destructor:
    Python never removes a C++ QAbstractAnimationJob.
  - Qt's 'QDebug operator<<(QDebug a0, const QAbstractAnimationJob *job)': an
    operator between other classes, written inside this one.

  What has no ritual
  ------------------

  3 of the 46 functions Qt declares: 2 forbidden; 1 cannot be called and
  cannot be called through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QAbstractAnimationJob is created at the first use, not by
    'QAbstractAnimationJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractAnimationJob.
  - Each name of Qt's QAbstractAnimationJob that has no cute function yet,
    'directionChanged', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QAbstractAnimationJob, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ChangeType(CuteFlags):
    """
    The flags enum 'QAbstractAnimationJob::ChangeType' of Qt, with the 4
    names Qt gives in it. Qt names the type of its combinations
    'QAbstractAnimationJob::ChangeTypes'.
    """

    Completion = 0x1
    StateChange = 0x2
    CurrentLoop = 0x4
    CurrentTime = 0x8

  ChangeTypes = ChangeType

  class Direction(CuteNum):
    """
    The enum 'QAbstractAnimationJob::Direction' of Qt, with the 2 names Qt
    gives in it.
    """

    Forward = Kee[int](0)
    Backward = Kee[int](1)

  class State(CuteNum):
    """
    The enum 'QAbstractAnimationJob::State' of Qt, with the 3 names Qt gives
    in it.
    """

    Stopped = Kee[int](0)
    Paused = Kee[int](1)
    Running = Kee[int](2)

  #  The classes Qt writes inside QAbstractAnimationJob, each a class in here
  #  as in C++.

  class ChangeListener(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractAnimationJob::ChangeListener: a plain
    Python object standing in front of one C++
    QAbstractAnimationJob::ChangeListener.

    C++ hands a QAbstractAnimationJob::ChangeListener around as a copy, so
    every C++ QAbstractAnimationJob::ChangeListener behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QAbstractAnimationJob::ChangeListener that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 1 way; see '__init__'. The data members of Qt's
    QAbstractAnimationJob::ChangeListener that Python can read are
    attributes, 1 in all: 'listener'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAbstractAnimationJob::ChangeListener::ChangeListener(
      QAnimationJobChangeListener *l, QAbstractAnimationJob::ChangeTypes t)':
      names the enum 'QAbstractAnimationJob::ChangeType', whose class cannot
      be named here.
    - Qt's 'QAbstractAnimationJob::ChangeListener::~ChangeListener()': the
      destructor: Python removes its C++
      QAbstractAnimationJob::ChangeListener by it, and has no other use for
      it.
    - Qt's 'reads the data member QAbstractAnimationJob::ChangeTypes
      QAbstractAnimationJob::ChangeListener::types': gives the enum
      'QAbstractAnimationJob::ChangeType', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QAbstractAnimationJob::ChangeListener is created at the first
      use, not by 'QAbstractAnimationJob::ChangeListener(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAbstractAnimationJob::ChangeListener back gives a
      copy the ritual made for Python, in a new cute
      QAbstractAnimationJob::ChangeListener.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractAnimationJob::ChangeListener'

    #  Qt's '~QAbstractAnimationJob::ChangeListener()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QAbstractAnimationJob::ChangeListener behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN21QAbstractAnimationJob14ChangeListenerD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAbstractAnimationJob::ChangeListener, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    listener = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @listener.GET
    def _getListener(self) -> Optional[QAnimationJobChangeListener]:
      """
      Reads Qt's data member 'QAnimationJobChangeListener *
      QAbstractAnimationJob::ChangeListener::listener'.
      """
      #  reads the data member QAnimationJobChangeListener *
      #      QAbstractAnimationJob::ChangeListener::listener
      address = self.uglySide.call(
          'ritual_get_21QAbstractAnimationJob14ChangeListener8listener',
      )
      from . import QAnimationJobChangeListener
      return QAnimationJobChangeListener._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @listener.SET
    def _setListener(self, value: QAnimationJobChangeListener) -> None:
      """
      Writes Qt's data member 'QAnimationJobChangeListener *
      QAbstractAnimationJob::ChangeListener::listener'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QAnimationJobChangeListener
      if not isinstance(value, (QAnimationJobChangeListener, NoneType)):
        raise TypeException(
            'listener', value, QAnimationJobChangeListener, NoneType)
      #  writes the data member QAnimationJobChangeListener *
      #      QAbstractAnimationJob::ChangeListener::listener
      self.uglySide.call(
          'ritual_set_21QAbstractAnimationJob14ChangeListener8listener',
          self._addressOf(value, 'QAnimationJobChangeListener'),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeListener:
      """
      Gives a new QAbstractAnimationJob::ChangeListener made by Qt's copy
      constructor: a C++ QAbstractAnimationJob::ChangeListener of its own,
      which Python owns, holding what this one holds.
      """
      return QAbstractAnimationJob.ChangeListener(self)

    def __deepcopy__(self, memo: dict) -> ChangeListener:
      """As '__copy__': C++ copies a QAbstractAnimationJob::ChangeListener whole."""
      return QAbstractAnimationJob.ChangeListener(self)

    @overload(THIS)
    def __eq__(self, other: QAbstractAnimationJob.ChangeListener) -> bool:
      """
      Calls Qt's 'bool
      QAbstractAnimationJob::ChangeListener::operator==(const ChangeListener
      &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstractanimationjob-changelistener.html

      Parameters
      ----------

      other : QAbstractAnimationJob.ChangeListener
        Passed on as a value: Qt reads the C++
        QAbstractAnimationJob::ChangeListener, which stays Python's own.
      """
      #  bool QAbstractAnimationJob::ChangeListener::operator==(const
      #      ChangeListener &other) const
      return self.uglySide.call(
          'ritual_ZNK21QAbstractAnimationJob14ChangeListenereqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: QAbstractAnimationJob.ChangeListener) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractAnimationJob::ChangeListener::ChangeListener(const
      QAbstractAnimationJob::ChangeListener &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstractanimationjob-changelistener.html

      Parameters
      ----------

      other : QAbstractAnimationJob.ChangeListener
        Passed on as a value: Qt reads the C++
        QAbstractAnimationJob::ChangeListener, which stays Python's own.
      """
      #  QAbstractAnimationJob::ChangeListener::ChangeListener(const
      #      QAbstractAnimationJob::ChangeListener &other)
      self._noteCreation(
          QAbstractAnimationJob.ChangeListener, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN21QAbstractAnimationJob14ChangeListenerC1ERKS0_',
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
  __qt_class__ = 'QAbstractAnimationJob'

  #  A C++ QAbstractAnimationJob Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractAnimationJob'

  #  The functions Qt calls itself that QAbstractAnimationJob is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'duration': (
          ('_ZNK21QAbstractAnimationJob8durationEv',
           ('int', 'number', ''),
           ()),
      ),
      'updateCurrentTime': (
          ('_ZN21QAbstractAnimationJob17updateCurrentTimeEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'updateLoopCount': (
          ('_ZN21QAbstractAnimationJob15updateLoopCountEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
      'updateState': (
          ('_ZN21QAbstractAnimationJob11updateStateENS_5StateES0_',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtQml:QAbstractAnimationJob.State'),
               ('int', 'enum', 'QtQml:QAbstractAnimationJob.State'),
           )),
      ),
      'updateDirection': (
          ('_ZN21QAbstractAnimationJob15updateDirectionENS_9DirectionE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtQml:QAbstractAnimationJob.Direction'),
           )),
      ),
      'topLevelAnimationLoopChanged': (
          ('_ZN21QAbstractAnimationJob28topLevelAnimationLoopChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'debugAnimation': (
          ('_ZNK21QAbstractAnimationJob14debugAnimationE6QDebug',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QDebug'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractAnimationJob, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_selfDeletable = Field()
  m_loopCount = Field()
  m_group = Field()
  m_direction = Field()
  m_state = Field()
  m_totalCurrentTime = Field()
  m_currentTime = Field()
  m_currentLoop = Field()
  m_uncontrolledFinishTime = Field()
  m_currentLoopStartTime = Field()
  m_timer = Field()
  m_hasRegisteredTimer = Field()
  m_isPause = Field()
  m_isGroup = Field()
  m_disableUserControl = Field()
  m_hasCurrentTimeChangeListeners = Field()
  m_isRenderThreadJob = Field()
  m_isRenderThreadProxy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.GET
  def _getM_selfDeletable(self) -> SelfDeletable:
    """
    Reads Qt's data member 'SelfDeletable
    QAbstractAnimationJob::m_selfDeletable' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAbstractAnimationJob. It keeps this object alive while it is held.
    """
    #  reads the data member SelfDeletable
    #      QAbstractAnimationJob::m_selfDeletable
    address = self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob15m_selfDeletable',
    )
    from . import SelfDeletable
    return SelfDeletable._cuteInside(address, self)

  @m_loopCount.GET
  def _getM_loopCount(self) -> int:
    """
    Reads Qt's data member 'int QAbstractAnimationJob::m_loopCount'.
    """
    #  reads the data member int QAbstractAnimationJob::m_loopCount
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob11m_loopCount',
    )

  @m_group.GET
  def _getM_group(self) -> Optional[QAnimationGroupJob]:
    """
    Reads Qt's data member 'QAnimationGroupJob *
    QAbstractAnimationJob::m_group'.
    """
    #  reads the data member QAnimationGroupJob *
    #      QAbstractAnimationJob::m_group
    address = self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob7m_group',
    )
    from . import QAnimationGroupJob
    return QAnimationGroupJob._cuteAt(address)

  @m_direction.GET
  def _getM_direction(self) -> Direction:
    """
    Reads Qt's data member 'QAbstractAnimationJob::Direction
    QAbstractAnimationJob::m_direction'.
    """
    #  reads the data member QAbstractAnimationJob::Direction
    #      QAbstractAnimationJob::m_direction
    return QAbstractAnimationJob.Direction(self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob11m_direction',
    ))

  @m_state.GET
  def _getM_state(self) -> State:
    """
    Reads Qt's data member 'QAbstractAnimationJob::State
    QAbstractAnimationJob::m_state'.
    """
    #  reads the data member QAbstractAnimationJob::State
    #      QAbstractAnimationJob::m_state
    return QAbstractAnimationJob.State(self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob7m_state',
    ))

  @m_totalCurrentTime.GET
  def _getM_totalCurrentTime(self) -> int:
    """
    Reads Qt's data member 'int QAbstractAnimationJob::m_totalCurrentTime'.
    """
    #  reads the data member int QAbstractAnimationJob::m_totalCurrentTime
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob18m_totalCurrentTime',
    )

  @m_currentTime.GET
  def _getM_currentTime(self) -> int:
    """
    Reads Qt's data member 'int QAbstractAnimationJob::m_currentTime'.
    """
    #  reads the data member int QAbstractAnimationJob::m_currentTime
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob13m_currentTime',
    )

  @m_currentLoop.GET
  def _getM_currentLoop(self) -> int:
    """
    Reads Qt's data member 'int QAbstractAnimationJob::m_currentLoop'.
    """
    #  reads the data member int QAbstractAnimationJob::m_currentLoop
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob13m_currentLoop',
    )

  @m_uncontrolledFinishTime.GET
  def _getM_uncontrolledFinishTime(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractAnimationJob::m_uncontrolledFinishTime'.
    """
    #  reads the data member int
    #      QAbstractAnimationJob::m_uncontrolledFinishTime
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob24m_uncontrolledFinishTime',
    )

  @m_currentLoopStartTime.GET
  def _getM_currentLoopStartTime(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstractAnimationJob::m_currentLoopStartTime'.
    """
    #  reads the data member int
    #      QAbstractAnimationJob::m_currentLoopStartTime
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob22m_currentLoopStartTime',
    )

  @m_timer.GET
  def _getM_timer(self) -> Optional[QQmlAnimationTimer]:
    """
    Reads Qt's data member 'QQmlAnimationTimer *
    QAbstractAnimationJob::m_timer'.
    """
    #  reads the data member QQmlAnimationTimer *
    #      QAbstractAnimationJob::m_timer
    address = self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob7m_timer',
    )
    from . import QQmlAnimationTimer
    return QQmlAnimationTimer._cuteAt(address)

  @m_hasRegisteredTimer.GET
  def _getM_hasRegisteredTimer(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractAnimationJob::m_hasRegisteredTimer'.
    """
    #  reads the data member bool QAbstractAnimationJob::m_hasRegisteredTimer
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob20m_hasRegisteredTimer',
    )

  @m_isPause.GET
  def _getM_isPause(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAnimationJob::m_isPause'.
    """
    #  reads the data member bool QAbstractAnimationJob::m_isPause
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob9m_isPause',
    )

  @m_isGroup.GET
  def _getM_isGroup(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAnimationJob::m_isGroup'.
    """
    #  reads the data member bool QAbstractAnimationJob::m_isGroup
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob9m_isGroup',
    )

  @m_disableUserControl.GET
  def _getM_disableUserControl(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractAnimationJob::m_disableUserControl'.
    """
    #  reads the data member bool QAbstractAnimationJob::m_disableUserControl
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob20m_disableUserControl',
    )

  @m_hasCurrentTimeChangeListeners.GET
  def _getM_hasCurrentTimeChangeListeners(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractAnimationJob::m_hasCurrentTimeChangeListeners'.
    """
    #  reads the data member bool
    #      QAbstractAnimationJob::m_hasCurrentTimeChangeListeners
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob31m_hasCurrentTimeChangeListener'
        's',
    )

  @m_isRenderThreadJob.GET
  def _getM_isRenderThreadJob(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAnimationJob::m_isRenderThreadJob'.
    """
    #  reads the data member bool QAbstractAnimationJob::m_isRenderThreadJob
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob19m_isRenderThreadJob',
    )

  @m_isRenderThreadProxy.GET
  def _getM_isRenderThreadProxy(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstractAnimationJob::m_isRenderThreadProxy'.
    """
    #  reads the data member bool
    #      QAbstractAnimationJob::m_isRenderThreadProxy
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_get_21QAbstractAnimationJob21m_isRenderThreadProxy',
    )

  def group(self) -> Optional[QAnimationGroupJob]:
    """
    Calls Qt's 'QAnimationGroupJob *QAbstractAnimationJob::group() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationjob.html#group

    Returns
    -------

    Optional[QAnimationGroupJob]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationGroupJob *QAbstractAnimationJob::group() const
    address = self._callAs(
        'QAbstractAnimationJob', 'ritual_ZNK21QAbstractAnimationJob5groupEv',
    )
    from . import QAnimationGroupJob
    return QAnimationGroupJob._cuteAt(address)

  def loopCount(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimationJob::loopCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#loopCount
    """
    #  int QAbstractAnimationJob::loopCount() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob9loopCountEv',
    )

  def totalDuration(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimationJob::totalDuration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#totalDuration
    """
    #  int QAbstractAnimationJob::totalDuration() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob13totalDurationEv',
    )

  def duration(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimationJob::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#duration
    """
    #  int QAbstractAnimationJob::duration() const
    ritual = 'ritual_ZNK21QAbstractAnimationJob8durationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK21QAbstractAnimationJob8durationEv'
    return self._callAs('QAbstractAnimationJob', ritual)

  def direction(self) -> Direction:
    """
    Calls Qt's 'QAbstractAnimationJob::Direction
    QAbstractAnimationJob::direction() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#direction

    Returns
    -------

    Direction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Direction(number)' gives.
    """
    #  QAbstractAnimationJob::Direction QAbstractAnimationJob::direction()
    #      const
    return QAbstractAnimationJob.Direction(self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob9directionEv',
    ))

  def currentTime(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimationJob::currentTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#currentTime
    """
    #  int QAbstractAnimationJob::currentTime() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob11currentTimeEv',
    )

  def currentLoopTime(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimationJob::currentLoopTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#currentLoopTime
    """
    #  int QAbstractAnimationJob::currentLoopTime() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob15currentLoopTimeEv',
    )

  def currentLoop(self) -> int:
    """
    Calls Qt's 'int QAbstractAnimationJob::currentLoop() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#currentLoop
    """
    #  int QAbstractAnimationJob::currentLoop() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob11currentLoopEv',
    )

  def state(self) -> State:
    """
    Calls Qt's 'QAbstractAnimationJob::State QAbstractAnimationJob::state()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationjob.html#state

    Returns
    -------

    State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'State(number)' gives.
    """
    #  QAbstractAnimationJob::State QAbstractAnimationJob::state() const
    return QAbstractAnimationJob.State(self._callAs(
        'QAbstractAnimationJob', 'ritual_ZNK21QAbstractAnimationJob5stateEv',
    ))

  def userControlDisabled(self) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimationJob::userControlDisabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#userControlDisabled
    """
    #  bool QAbstractAnimationJob::userControlDisabled() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob19userControlDisabledEv',
    )

  def isGroup(self) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimationJob::isGroup() const'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationjob.html#isGroup
    """
    #  bool QAbstractAnimationJob::isGroup() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob7isGroupEv',
    )

  def isRenderThreadJob(self) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimationJob::isRenderThreadJob() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#isRenderThreadJob
    """
    #  bool QAbstractAnimationJob::isRenderThreadJob() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob17isRenderThreadJobEv',
    )

  def isRenderThreadProxy(self) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimationJob::isRenderThreadProxy() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#isRenderThreadProxy
    """
    #  bool QAbstractAnimationJob::isRenderThreadProxy() const
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZNK21QAbstractAnimationJob19isRenderThreadProxyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.SET
  def _setM_selfDeletable(self, value: SelfDeletable) -> None:
    """
    Writes Qt's data member 'SelfDeletable
    QAbstractAnimationJob::m_selfDeletable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import SelfDeletable
    if not isinstance(value, SelfDeletable):
      raise TypeException('m_selfDeletable', value, SelfDeletable)
    #  writes the data member SelfDeletable
    #      QAbstractAnimationJob::m_selfDeletable
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob15m_selfDeletable',
        self._valueOf(value),
    )

  @m_loopCount.SET
  def _setM_loopCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractAnimationJob::m_loopCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_loopCount', value, int)
    #  writes the data member int QAbstractAnimationJob::m_loopCount
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob11m_loopCount',
        value,
    )

  @m_group.SET
  def _setM_group(self, value: QAnimationGroupJob) -> None:
    """
    Writes Qt's data member 'QAnimationGroupJob *
    QAbstractAnimationJob::m_group'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAnimationGroupJob
    if not isinstance(value, (QAnimationGroupJob, NoneType)):
      raise TypeException('m_group', value, QAnimationGroupJob, NoneType)
    #  writes the data member QAnimationGroupJob *
    #      QAbstractAnimationJob::m_group
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob7m_group',
        self._addressOf(value),
    )

  @m_direction.SET
  def _setM_direction(self, value: Direction) -> None:
    """
    Writes Qt's data member 'QAbstractAnimationJob::Direction
    QAbstractAnimationJob::m_direction'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractAnimationJob.Direction):
      raise TypeException(
          'm_direction', value, QAbstractAnimationJob.Direction)
    #  writes the data member QAbstractAnimationJob::Direction
    #      QAbstractAnimationJob::m_direction
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob11m_direction',
        value.value,
    )

  @m_state.SET
  def _setM_state(self, value: State) -> None:
    """
    Writes Qt's data member 'QAbstractAnimationJob::State
    QAbstractAnimationJob::m_state'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractAnimationJob.State):
      raise TypeException('m_state', value, QAbstractAnimationJob.State)
    #  writes the data member QAbstractAnimationJob::State
    #      QAbstractAnimationJob::m_state
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob7m_state',
        value.value,
    )

  @m_totalCurrentTime.SET
  def _setM_totalCurrentTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractAnimationJob::m_totalCurrentTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_totalCurrentTime', value, int)
    #  writes the data member int QAbstractAnimationJob::m_totalCurrentTime
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob18m_totalCurrentTime',
        value,
    )

  @m_currentTime.SET
  def _setM_currentTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractAnimationJob::m_currentTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentTime', value, int)
    #  writes the data member int QAbstractAnimationJob::m_currentTime
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob13m_currentTime',
        value,
    )

  @m_currentLoop.SET
  def _setM_currentLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractAnimationJob::m_currentLoop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentLoop', value, int)
    #  writes the data member int QAbstractAnimationJob::m_currentLoop
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob13m_currentLoop',
        value,
    )

  @m_uncontrolledFinishTime.SET
  def _setM_uncontrolledFinishTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractAnimationJob::m_uncontrolledFinishTime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_uncontrolledFinishTime', value, int)
    #  writes the data member int
    #      QAbstractAnimationJob::m_uncontrolledFinishTime
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob24m_uncontrolledFinishTime',
        value,
    )

  @m_currentLoopStartTime.SET
  def _setM_currentLoopStartTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstractAnimationJob::m_currentLoopStartTime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_currentLoopStartTime', value, int)
    #  writes the data member int
    #      QAbstractAnimationJob::m_currentLoopStartTime
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob22m_currentLoopStartTime',
        value,
    )

  @m_timer.SET
  def _setM_timer(self, value: QQmlAnimationTimer) -> None:
    """
    Writes Qt's data member 'QQmlAnimationTimer *
    QAbstractAnimationJob::m_timer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlAnimationTimer
    if not isinstance(value, (QQmlAnimationTimer, NoneType)):
      raise TypeException('m_timer', value, QQmlAnimationTimer, NoneType)
    #  writes the data member QQmlAnimationTimer *
    #      QAbstractAnimationJob::m_timer
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob7m_timer',
        self._addressOf(value),
    )

  @m_hasRegisteredTimer.SET
  def _setM_hasRegisteredTimer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractAnimationJob::m_hasRegisteredTimer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasRegisteredTimer', value, bool)
    #  writes the data member bool
    #      QAbstractAnimationJob::m_hasRegisteredTimer
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob20m_hasRegisteredTimer',
        value,
    )

  @m_isPause.SET
  def _setM_isPause(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAnimationJob::m_isPause'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isPause', value, bool)
    #  writes the data member bool QAbstractAnimationJob::m_isPause
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob9m_isPause',
        value,
    )

  @m_isGroup.SET
  def _setM_isGroup(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAnimationJob::m_isGroup'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isGroup', value, bool)
    #  writes the data member bool QAbstractAnimationJob::m_isGroup
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob9m_isGroup',
        value,
    )

  @m_disableUserControl.SET
  def _setM_disableUserControl(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractAnimationJob::m_disableUserControl'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_disableUserControl', value, bool)
    #  writes the data member bool
    #      QAbstractAnimationJob::m_disableUserControl
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob20m_disableUserControl',
        value,
    )

  @m_hasCurrentTimeChangeListeners.SET
  def _setM_hasCurrentTimeChangeListeners(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractAnimationJob::m_hasCurrentTimeChangeListeners'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasCurrentTimeChangeListeners', value, bool)
    #  writes the data member bool
    #      QAbstractAnimationJob::m_hasCurrentTimeChangeListeners
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob31m_hasCurrentTimeChangeListener'
        's',
        value,
    )

  @m_isRenderThreadJob.SET
  def _setM_isRenderThreadJob(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractAnimationJob::m_isRenderThreadJob'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isRenderThreadJob', value, bool)
    #  writes the data member bool QAbstractAnimationJob::m_isRenderThreadJob
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob19m_isRenderThreadJob',
        value,
    )

  @m_isRenderThreadProxy.SET
  def _setM_isRenderThreadProxy(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstractAnimationJob::m_isRenderThreadProxy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isRenderThreadProxy', value, bool)
    #  writes the data member bool
    #      QAbstractAnimationJob::m_isRenderThreadProxy
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_set_21QAbstractAnimationJob21m_isRenderThreadProxy',
        value,
    )

  @overload(int)
  def setLoopCount(self, loopCount: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::setLoopCount(int loopCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#setLoopCount

    Parameters
    ----------

    loopCount : int
      Passed on as it is.
    """
    #  void QAbstractAnimationJob::setLoopCount(int loopCount)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob12setLoopCountEi',
        loopCount,
    )

  @overload(Direction)
  def setDirection(self, direction: Direction) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimationJob::setDirection(QAbstractAnimationJob::Direction
    direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#setDirection

    Parameters
    ----------

    direction : Direction
      Passed on as its number.
    """
    #  void QAbstractAnimationJob::setDirection(QAbstractAnimationJob::
    #      Direction direction)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob12setDirectionENS_9DirectionE',
        direction.value,
    )

  def setDisableUserControl(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::setDisableUserControl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#setDisableUserControl
    """
    #  void QAbstractAnimationJob::setDisableUserControl()
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob21setDisableUserControlEv',
    )

  def setEnableUserControl(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::setEnableUserControl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#setEnableUserControl
    """
    #  void QAbstractAnimationJob::setEnableUserControl()
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob20setEnableUserControlEv',
    )

  @overload(int)
  def setCurrentTime(self, msecs: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::setCurrentTime(int msecs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#setCurrentTime

    Parameters
    ----------

    msecs : int
      Passed on as it is.
    """
    #  void QAbstractAnimationJob::setCurrentTime(int msecs)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob14setCurrentTimeEi',
        msecs,
    )

  @overload(State)
  def setState(self, state: State) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimationJob::setState(QAbstractAnimationJob::State state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#setState

    Parameters
    ----------

    state : State
      Passed on as its number.
    """
    #  void QAbstractAnimationJob::setState(QAbstractAnimationJob::State
    #      state)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob8setStateENS_5StateE',
        state.value,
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
    Notes what was given, for Qt's
    'QAbstractAnimationJob::QAbstractAnimationJob()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#QAbstractAnimationJob
    """
    #  QAbstractAnimationJob::QAbstractAnimationJob()
    self._noteCreation(QAbstractAnimationJob, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN21QAbstractAnimationJobC1Ev',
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

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimationJob::isRunning()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#isRunning
    """
    #  bool QAbstractAnimationJob::isRunning()
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob9isRunningEv',
    )

  def isStopped(self) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimationJob::isStopped()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#isStopped
    """
    #  bool QAbstractAnimationJob::isStopped()
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob9isStoppedEv',
    )

  def isPaused(self) -> bool:
    """
    Calls Qt's 'bool QAbstractAnimationJob::isPaused()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#isPaused
    """
    #  bool QAbstractAnimationJob::isPaused()
    return self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob8isPausedEv',
    )

  def start(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::start()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationjob.html#start
    """
    #  void QAbstractAnimationJob::start()
    self._callAs(
        'QAbstractAnimationJob', 'ritual_ZN21QAbstractAnimationJob5startEv',
    )

  def pause(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::pause()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationjob.html#pause
    """
    #  void QAbstractAnimationJob::pause()
    self._callAs(
        'QAbstractAnimationJob', 'ritual_ZN21QAbstractAnimationJob5pauseEv',
    )

  def resume(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::resume()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationjob.html#resume
    """
    #  void QAbstractAnimationJob::resume()
    self._callAs(
        'QAbstractAnimationJob', 'ritual_ZN21QAbstractAnimationJob6resumeEv',
    )

  def stop(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationjob.html#stop
    """
    #  void QAbstractAnimationJob::stop()
    self._callAs(
        'QAbstractAnimationJob', 'ritual_ZN21QAbstractAnimationJob4stopEv',
    )

  def complete(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::complete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#complete
    """
    #  void QAbstractAnimationJob::complete()
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob8completeEv',
    )

  @overload(QAnimationJobChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def addAnimationChangeListener(
      self,
      listener: Optional[QAnimationJobChangeListener],
      changes: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::addAnimationChangeListener(
    QAnimationJobChangeListener *listener, QAbstractAnimationJob::ChangeTypes
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html

    Parameters
    ----------

    listener : Optional[QAnimationJobChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    changes : ChangeTypes
      Passed on as its number.
    """
    #  void QAbstractAnimationJob::addAnimationChangeListener(
    #      QAnimationJobChangeListener *listener,
    #      QAbstractAnimationJob::ChangeTypes a1)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob26addAnimationChangeListenerEP27QA'
        'nimationJobChangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener, 'QAnimationJobChangeListener'),
        changes.value,
    )

  @overload(QAnimationJobChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def removeAnimationChangeListener(
      self,
      listener: Optional[QAnimationJobChangeListener],
      changes: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::removeAnimationChangeListener(
    QAnimationJobChangeListener *listener, QAbstractAnimationJob::ChangeTypes
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html

    Parameters
    ----------

    listener : Optional[QAnimationJobChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    changes : ChangeTypes
      Passed on as its number.
    """
    #  void QAbstractAnimationJob::removeAnimationChangeListener(
    #      QAnimationJobChangeListener *listener,
    #      QAbstractAnimationJob::ChangeTypes a1)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob29removeAnimationChangeListenerEP2'
        '7QAnimationJobChangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener, 'QAnimationJobChangeListener'),
        changes.value,
    )

  @overload(int)
  def updateCurrentTime(self, currentTime: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::updateCurrentTime(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#updateCurrentTime

    Parameters
    ----------

    currentTime : int
      Passed on as it is.
    """
    #  void QAbstractAnimationJob::updateCurrentTime(int a0)
    ritual = 'ritual_ZN21QAbstractAnimationJob17updateCurrentTimeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QAbstractAnimationJob17updateCurrentTimeEi'
    self._callAs('QAbstractAnimationJob', ritual, currentTime)

  @overload(int)
  def updateLoopCount(self, a0: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::updateLoopCount(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#updateLoopCount

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QAbstractAnimationJob::updateLoopCount(int a0)
    ritual = 'ritual_ZN21QAbstractAnimationJob15updateLoopCountEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN21QAbstractAnimationJob15updateLoopCountEi'
    self._callAs('QAbstractAnimationJob', ritual, a0)

  @overload(State, State)
  def updateState(self, newState: State, oldState: State) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimationJob::updateState(QAbstractAnimationJob::State newState,
    QAbstractAnimationJob::State oldState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#updateState

    Parameters
    ----------

    newState : State
      Passed on as its number.

    oldState : State
      Passed on as its number.
    """
    #  void QAbstractAnimationJob::updateState(QAbstractAnimationJob::State
    #      newState, QAbstractAnimationJob::State oldState)
    ritual = 'ritual_ZN21QAbstractAnimationJob11updateStateENS_5StateES0_'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QAbstractAnimationJob11updateStateENS_5StateES0_')
    self._callAs(
        'QAbstractAnimationJob', ritual, newState.value, oldState.value,
    )

  @overload(Direction)
  def updateDirection(self, direction: Direction) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimationJob::updateDirection(QAbstractAnimationJob::Direction
    direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#updateDirection

    Parameters
    ----------

    direction : Direction
      Passed on as its number.
    """
    #  void QAbstractAnimationJob::updateDirection(QAbstractAnimationJob::
    #      Direction direction)
    ritual = (
        'ritual_ZN21QAbstractAnimationJob15updateDirectionENS_9DirectionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QAbstractAnimationJob15updateDirectionENS_9Direct'
          'ionE')
    self._callAs('QAbstractAnimationJob', ritual, direction.value)

  def topLevelAnimationLoopChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::topLevelAnimationLoopChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html
    """
    #  void QAbstractAnimationJob::topLevelAnimationLoopChanged()
    ritual = (
        'ritual_ZN21QAbstractAnimationJob28topLevelAnimationLoopChangedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QAbstractAnimationJob28topLevelAnimationLoopChang'
          'edEv')
    self._callAs('QAbstractAnimationJob', ritual)

  @overload(QDebug)
  def debugAnimation(self, d: QDebug) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::debugAnimation(QDebug d) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#debugAnimation

    Parameters
    ----------

    d : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.
    """
    #  void QAbstractAnimationJob::debugAnimation(QDebug d) const
    ritual = 'ritual_ZNK21QAbstractAnimationJob14debugAnimationE6QDebug'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK21QAbstractAnimationJob14debugAnimationE6QDebug')
    self._callAs('QAbstractAnimationJob', ritual, self._valueOf(d))

  def fireTopLevelAnimationLoopChanged(self) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimationJob::fireTopLevelAnimationLoopChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html
    """
    #  void QAbstractAnimationJob::fireTopLevelAnimationLoopChanged()
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob32fireTopLevelAnimationLoopChanged'
        'Ev',
    )

  def finished(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#finished
    """
    #  void QAbstractAnimationJob::finished()
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob8finishedEv',
    )

  @overload(State, State)
  def stateChanged(self, newState: State, oldState: State) -> None:
    """
    Calls Qt's 'void
    QAbstractAnimationJob::stateChanged(QAbstractAnimationJob::State
    newState, QAbstractAnimationJob::State oldState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#stateChanged

    Parameters
    ----------

    newState : State
      Passed on as its number.

    oldState : State
      Passed on as its number.
    """
    #  void QAbstractAnimationJob::stateChanged(QAbstractAnimationJob::State
    #      newState, QAbstractAnimationJob::State oldState)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob12stateChangedENS_5StateES0_',
        newState.value, oldState.value,
    )

  def currentLoopChanged(self) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::currentLoopChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#currentLoopChanged
    """
    #  void QAbstractAnimationJob::currentLoopChanged()
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob18currentLoopChangedEv',
    )

  @overload(int)
  def currentTimeChanged(self, currentTime: int) -> None:
    """
    Calls Qt's 'void QAbstractAnimationJob::currentTimeChanged(int
    currentTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationjob.html#currentTimeChanged

    Parameters
    ----------

    currentTime : int
      Passed on as it is.
    """
    #  void QAbstractAnimationJob::currentTimeChanged(int currentTime)
    self._callAs(
        'QAbstractAnimationJob',
        'ritual_ZN21QAbstractAnimationJob18currentTimeChangedEi',
        currentTime,
    )

  @staticmethod
  def directionChanged(*__, **_) -> Never:
    """
    Qt's 'void
    QAbstractAnimationJob::directionChanged(QAbstractAnimationJob::Direction
    a0)': cannot be called and cannot be called through the meta-object and
    cannot be copied: no header file has its code, Qt's source does not mark
    it or its class for use from outside Qt or writes it 'inline' or nowhere,
    and it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QAbstractAnimationJob.directionChanged' has no cute function yet. "
        "Qt's 'void "
        "QAbstractAnimationJob::directionChanged(QAbstractAnimationJob::Dire"
        "ction a0)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")


#  Qt's 'QList<QAbstractAnimationJob *>': the list of QAbstractAnimationJob,
#  which 'QList[QAbstractAnimationJob]' gives. It is made here, so that there
#  is one as soon as there can be a QAbstractAnimationJob.
QList.createSpecialization(
    QAbstractAnimationJob, 'address',
    make='ritual_list_make_QAbstractAnimationJob_ptr',
    add='ritual_list_add_QAbstractAnimationJob_ptr',
    size='ritual_list_size_QAbstractAnimationJob_ptr',
    at='ritual_list_at_QAbstractAnimationJob_ptr',
    drop='ritual_list_drop_QAbstractAnimationJob_ptr',
)
