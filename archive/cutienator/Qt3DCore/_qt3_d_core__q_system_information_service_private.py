"""
Qt3DCore::QSystemInformationServicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qsysteminformationservice_p_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DCore::QSystemInformationServicePrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSystemInformationServicePrivate(Qt3DCore.QAbstractServiceProviderPrivate):
  """
  The cute side of Qt's Qt3DCore::QSystemInformationServicePrivate: a plain
  Python object standing in front of one C++
  Qt3DCore::QSystemInformationServicePrivate.

  It is built on the cute 'Qt3DCore::QAbstractServiceProviderPrivate', as
  Qt's Qt3DCore::QSystemInformationServicePrivate is built on Qt's
  Qt3DCore::QAbstractServiceProviderPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QSystemInformationServicePrivate that has
  a ritual and that Python can call so far, 6 names in all: 'get',
  'addJobLogStatsEntry', 'addSubmissionLogStatsEntry',
  'writeFrameJobLogStats', 'updateTracing', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QSystemInformationServicePrivate that Python can read are
  attributes, 7 in all: 'm_aspectEngine', 'm_traceEnabled',
  'm_graphicsTraceEnabled', 'm_jobsStatTimer', 'm_submissionStorage',
  'm_frameId', 'm_commandDebugger'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QSystemInformationServicePrivate::
    ~QSystemInformationServicePrivate()': the destructor: Python never
    removes a C++ Qt3DCore::QSystemInformationServicePrivate.
  - Qt's 'const QSystemInformationService
    *Qt3DCore::QSystemInformationServicePrivate::q_func() const': takes in
    Python what 'QSystemInformationService
    *Qt3DCore::QSystemInformationServicePrivate::q_func()' takes.
  - Qt's 'writes the data member QList<JobRunStats> *
    Qt3DCore::QSystemInformationServicePrivate::m_submissionStorage': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DCore::QSystemInformationServicePrivate is created at the
    first use, not by 'Qt3DCore::QSystemInformationServicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QSystemInformationServicePrivate.
  """

  #  The classes Qt writes inside Qt3DCore::QSystemInformationServicePrivate,
  #  each a class in here as in C++.

  class JobRunStats(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats: a plain Python
    object standing in front of one C++
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats.

    C++ hands a Qt3DCore::QSystemInformationServicePrivate::JobRunStats
    around as a copy, so every C++
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    Qt3DCore::QSystemInformationServicePrivate::JobRunStats that Python can
    read are attributes, 4 in all: 'startTime', 'endTime', 'jobId',
    'threadId'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'Qt3DCore::QSystemInformationServicePrivate::JobRunStats::~JobRunStats(
      )': the destructor: Python removes its C++
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats by it, and has
      no other use for it.

    What to expect
    --------------

    - The C++ Qt3DCore::QSystemInformationServicePrivate::JobRunStats is
      created at the first use, not by
      'Qt3DCore::QSystemInformationServicePrivate::JobRunStats(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats back gives a
      copy the ritual made for Python, in a new cute
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DCore::QSystemInformationServicePrivate::JobRunStats'

    #  Qt's '~Qt3DCore::QSystemInformationServicePrivate::JobRunStats()'.
    #  Naming it makes this a value class: Python owns every C++
    #  Qt3DCore::QSystemInformationServicePrivate::JobRunStats behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate11JobRunStatsD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  Qt3DCore::QSystemInformationServicePrivate::JobRunStats, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    startTime = Field()
    endTime = Field()
    jobId = Field()
    threadId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startTime.GET
    def _getStartTime(self) -> int:
      """
      Reads Qt's data member 'qint64
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::startTime'.
      """
      #  reads the data member qint64
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::
      #      startTime
      return self.uglySide.call(
          'ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats9startTime',
      )

    @endTime.GET
    def _getEndTime(self) -> int:
      """
      Reads Qt's data member 'qint64
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::endTime'.
      """
      #  reads the data member qint64
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::endTime
      return self.uglySide.call(
          'ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats7endTime',
      )

    @jobId.GET
    def _getJobId(self) -> Qt3DCore.JobId:
      """
      Reads Qt's data member 'Qt3DCore::JobId
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::jobId' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats. It keeps this
      object alive while it is held.
      """
      #  reads the data member JobId
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::jobId
      address = self.uglySide.call(
          'ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats5jobId',
      )
      return Qt3DCore.JobId._cuteInside(address, self)

    @threadId.GET
    def _getThreadId(self) -> int:
      """
      Reads Qt's data member 'quint64
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::threadId'.
      """
      #  reads the data member quint64
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::
      #      threadId
      return self.uglySide.call(
          'ritual_get_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats8threadId',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @startTime.SET
    def _setStartTime(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::startTime'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('startTime', value, int)
      #  writes the data member qint64
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::
      #      startTime
      self.uglySide.call(
          'ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats9startTime',
          value,
      )

    @endTime.SET
    def _setEndTime(self, value: int) -> None:
      """
      Writes Qt's data member 'qint64
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::endTime'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('endTime', value, int)
      #  writes the data member qint64
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::endTime
      self.uglySide.call(
          'ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats7endTime',
          value,
      )

    @jobId.SET
    def _setJobId(self, value: Qt3DCore.JobId) -> None:
      """
      Writes Qt's data member 'Qt3DCore::JobId
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::jobId'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt3DCore.JobId):
        raise TypeException('jobId', value, Qt3DCore.JobId)
      #  writes the data member JobId
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::jobId
      self.uglySide.call(
          'ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats5jobId',
          self._valueOf(value),
      )

    @threadId.SET
    def _setThreadId(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::threadId'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('threadId', value, int)
      #  writes the data member quint64
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats::
      #      threadId
      self.uglySide.call(
          'ritual_set_8Qt3DCore32QSystemInformationServicePrivate11JobRunSt'
          'ats8threadId',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> JobRunStats:
      """
      Gives a new Qt3DCore::QSystemInformationServicePrivate::JobRunStats
      made by Qt's copy constructor: a C++
      Qt3DCore::QSystemInformationServicePrivate::JobRunStats of its own,
      which Python owns, holding what this one holds.
      """
      return QSystemInformationServicePrivate.JobRunStats(self)

    def __deepcopy__(self, memo: dict) -> JobRunStats:
      """As '__copy__': C++ copies a Qt3DCore::QSystemInformationServicePrivate::JobRunStats whole."""
      return QSystemInformationServicePrivate.JobRunStats(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DCore::QSystemInformationServicePrivate::JobRunStats::JobRunStats(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate-jobrunstats.html
      """
      #  Qt3DCore::QSystemInformationServicePrivate::JobRunStats::
      #      JobRunStats()
      self._noteCreation(
          QSystemInformationServicePrivate.JobRunStats,
          lambda: Rituals.callFrom(
              'Qt3DCore',
              'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate11JobRun'
              'StatsC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSystemInformationServicePrivate.JobRunStats,
    ) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DCore::QSystemInformationServicePrivate::JobRunStats::JobRunStats(
      const Qt3DCore::QSystemInformationServicePrivate::JobRunStats &other)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate-jobrunstats.html

      Parameters
      ----------

      other : QSystemInformationServicePrivate.JobRunStats
        Passed on as a value: Qt reads the C++
        Qt3DCore::QSystemInformationServicePrivate::JobRunStats, which stays
        Python's own.
      """
      #  Qt3DCore::QSystemInformationServicePrivate::JobRunStats::
      #      JobRunStats(const
      #      Qt3DCore::QSystemInformationServicePrivate::JobRunStats &other)
      self._noteCreation(
          QSystemInformationServicePrivate.JobRunStats,
          lambda: Rituals.callFrom(
              'Qt3DCore',
              'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate11JobRun'
              'StatsC1ERKS1_',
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

  @staticmethod
  @overload(WAIT['Qt3DCore.QSystemInformationService'])
  @overload(NoneType)
  def get(
      q: Optional[Qt3DCore.QSystemInformationService],
  ) -> Optional[QSystemInformationServicePrivate]:
    """
    Calls Qt's 'QSystemInformationServicePrivate
    *Qt3DCore::QSystemInformationServicePrivate::get(
    QSystemInformationService *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DCore.QSystemInformationService]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSystemInformationServicePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSystemInformationServicePrivate
    #      *Qt3DCore::QSystemInformationServicePrivate::get(
    #      QSystemInformationService *q)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate3getEPNS_25QSy'
        'stemInformationServiceE',
        CuteMixin._addressOf(q),
    )
    return QSystemInformationServicePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QSystemInformationServicePrivate'

  #  A C++ Qt3DCore::QSystemInformationServicePrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QSystemInformationServicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QSystemInformationServicePrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_aspectEngine = Field()
  m_traceEnabled = Field()
  m_graphicsTraceEnabled = Field()
  m_jobsStatTimer = Field()
  m_submissionStorage = Field()
  m_frameId = Field()
  m_commandDebugger = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspectEngine.GET
  def _getM_aspectEngine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DCore::QSystemInformationServicePrivate::m_aspectEngine'.
    """
    #  reads the data member QAspectEngine *
    #      Qt3DCore::QSystemInformationServicePrivate::m_aspectEngine
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore32QSystemInformationServicePrivate14m_aspectEn'
        'gine',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_traceEnabled.GET
  def _getM_traceEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QSystemInformationServicePrivate::m_traceEnabled'.
    """
    #  reads the data member bool
    #      Qt3DCore::QSystemInformationServicePrivate::m_traceEnabled
    return self.uglySide.call(
        'ritual_get_8Qt3DCore32QSystemInformationServicePrivate14m_traceEna'
        'bled',
    )

  @m_graphicsTraceEnabled.GET
  def _getM_graphicsTraceEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QSystemInformationServicePrivate::m_graphicsTraceEnabled'.
    """
    #  reads the data member bool
    #      Qt3DCore::QSystemInformationServicePrivate::m_graphicsTraceEnabled
    return self.uglySide.call(
        'ritual_get_8Qt3DCore32QSystemInformationServicePrivate22m_graphics'
        'TraceEnabled',
    )

  @m_jobsStatTimer.GET
  def _getM_jobsStatTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    Qt3DCore::QSystemInformationServicePrivate::m_jobsStatTimer' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DCore::QSystemInformationServicePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QElapsedTimer
    #      Qt3DCore::QSystemInformationServicePrivate::m_jobsStatTimer
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore32QSystemInformationServicePrivate15m_jobsStat'
        'Timer',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @m_submissionStorage.GET
  def _getM_submissionStorage(self) -> Optional[int]:
    """
    Reads Qt's data member
    'QList<Qt3DCore::QSystemInformationServicePrivate::JobRunStats> *
    Qt3DCore::QSystemInformationServicePrivate::m_submissionStorage'.
    """
    #  reads the data member QList<JobRunStats> *
    #      Qt3DCore::QSystemInformationServicePrivate::m_submissionStorage
    return self.uglySide.call(
        'ritual_get_8Qt3DCore32QSystemInformationServicePrivate19m_submissi'
        'onStorage',
    )

  @m_frameId.GET
  def _getM_frameId(self) -> int:
    """
    Reads Qt's data member 'quint32
    Qt3DCore::QSystemInformationServicePrivate::m_frameId'.
    """
    #  reads the data member quint32
    #      Qt3DCore::QSystemInformationServicePrivate::m_frameId
    return self.uglySide.call(
        'ritual_get_8Qt3DCore32QSystemInformationServicePrivate9m_frameId',
    )

  @m_commandDebugger.GET
  def _getM_commandDebugger(
      self,
  ) -> Optional[Qt3DCore.Debug.AspectCommandDebugger]:
    """
    Reads Qt's data member 'Qt3DCore::Debug::AspectCommandDebugger *
    Qt3DCore::QSystemInformationServicePrivate::m_commandDebugger'.
    """
    #  reads the data member Debug::AspectCommandDebugger *
    #      Qt3DCore::QSystemInformationServicePrivate::m_commandDebugger
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore32QSystemInformationServicePrivate17m_commandD'
        'ebugger',
    )
    return Qt3DCore.Debug.AspectCommandDebugger._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspectEngine.SET
  def _setM_aspectEngine(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DCore::QSystemInformationServicePrivate::m_aspectEngine'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_aspectEngine', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member QAspectEngine *
    #      Qt3DCore::QSystemInformationServicePrivate::m_aspectEngine
    self.uglySide.call(
        'ritual_set_8Qt3DCore32QSystemInformationServicePrivate14m_aspectEn'
        'gine',
        self._addressOf(value),
    )

  @m_traceEnabled.SET
  def _setM_traceEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QSystemInformationServicePrivate::m_traceEnabled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_traceEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QSystemInformationServicePrivate::m_traceEnabled
    self.uglySide.call(
        'ritual_set_8Qt3DCore32QSystemInformationServicePrivate14m_traceEna'
        'bled',
        value,
    )

  @m_graphicsTraceEnabled.SET
  def _setM_graphicsTraceEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QSystemInformationServicePrivate::m_graphicsTraceEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_graphicsTraceEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QSystemInformationServicePrivate::m_graphicsTraceEnabled
    self.uglySide.call(
        'ritual_set_8Qt3DCore32QSystemInformationServicePrivate22m_graphics'
        'TraceEnabled',
        value,
    )

  @m_jobsStatTimer.SET
  def _setM_jobsStatTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    Qt3DCore::QSystemInformationServicePrivate::m_jobsStatTimer'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('m_jobsStatTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      Qt3DCore::QSystemInformationServicePrivate::m_jobsStatTimer
    self.uglySide.call(
        'ritual_set_8Qt3DCore32QSystemInformationServicePrivate15m_jobsStat'
        'Timer',
        self._valueOf(value),
    )

  @m_frameId.SET
  def _setM_frameId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    Qt3DCore::QSystemInformationServicePrivate::m_frameId'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_frameId', value, int)
    #  writes the data member quint32
    #      Qt3DCore::QSystemInformationServicePrivate::m_frameId
    self.uglySide.call(
        'ritual_set_8Qt3DCore32QSystemInformationServicePrivate9m_frameId',
        value,
    )

  @m_commandDebugger.SET
  def _setM_commandDebugger(
      self,
      value: Qt3DCore.Debug.AspectCommandDebugger,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::Debug::AspectCommandDebugger *
    Qt3DCore::QSystemInformationServicePrivate::m_commandDebugger'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.Debug.AspectCommandDebugger, NoneType)):
      raise TypeException(
          'm_commandDebugger', value, Qt3DCore.Debug.AspectCommandDebugger, NoneType)
    #  writes the data member Debug::AspectCommandDebugger *
    #      Qt3DCore::QSystemInformationServicePrivate::m_commandDebugger
    self.uglySide.call(
        'ritual_set_8Qt3DCore32QSystemInformationServicePrivate17m_commandD'
        'ebugger',
        self._addressOf(value),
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

  @overload(WAIT['Qt3DCore.QAspectEngine'], str)
  @overload(NoneType, str)
  def __init__(
      self,
      aspectEngine: Optional[Qt3DCore.QAspectEngine],
      description: str,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QSystemInformationServicePrivate::
    QSystemInformationServicePrivate(QAspectEngine *aspectEngine, const
    QString &description)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate.html

    Parameters
    ----------

    aspectEngine : Optional[Qt3DCore.QAspectEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  Qt3DCore::QSystemInformationServicePrivate::
    #      QSystemInformationServicePrivate(QAspectEngine *aspectEngine,
    #      const QString &description)
    self._noteCreation(
        QSystemInformationServicePrivate, lambda: Rituals.callFrom(
            'Qt3DCore',
            'ritual_ZN8Qt3DCore32QSystemInformationServicePrivateC1EPNS_13Q'
            'AspectEngineERK7QString',
            self._addressOf(aspectEngine), description,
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

  @overload(JobRunStats)
  def addJobLogStatsEntry(self, stats: JobRunStats) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QSystemInformationServicePrivate::addJobLogStatsEntry(
    JobRunStats &stats)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate.html

    Parameters
    ----------

    stats : JobRunStats
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Qt3DCore::QSystemInformationServicePrivate::addJobLogStatsEntry(
    #      JobRunStats &stats)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate19addJobLogSta'
        'tsEntryERNS0_11JobRunStatsE',
        self._addressOf(stats),
    )

  @overload(JobRunStats)
  def addSubmissionLogStatsEntry(self, stats: JobRunStats) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QSystemInformationServicePrivate::addSubmissionLogStatsEntry(
    JobRunStats &stats)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate.html

    Parameters
    ----------

    stats : JobRunStats
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Qt3DCore::QSystemInformationServicePrivate::
    #      addSubmissionLogStatsEntry(JobRunStats &stats)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate26addSubmissio'
        'nLogStatsEntryERNS0_11JobRunStatsE',
        self._addressOf(stats),
    )

  def writeFrameJobLogStats(self) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QSystemInformationServicePrivate::writeFrameJobLogStats()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate.html
    """
    #  void
    #      Qt3DCore::QSystemInformationServicePrivate::writeFrameJobLogStats(
    #      )
    self.uglySide.call(
        'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate21writeFrameJo'
        'bLogStatsEv',
    )

  def updateTracing(self) -> None:
    """
    Calls Qt's 'void
    Qt3DCore::QSystemInformationServicePrivate::updateTracing()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate.html
    """
    #  void Qt3DCore::QSystemInformationServicePrivate::updateTracing()
    self.uglySide.call(
        'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate13updateTracin'
        'gEv',
    )

  def q_func(self) -> Optional[Qt3DCore.QSystemInformationService]:
    """
    Calls Qt's 'QSystemInformationService
    *Qt3DCore::QSystemInformationServicePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qsysteminformationserviceprivate.html

    Returns
    -------

    Optional[Qt3DCore.QSystemInformationService]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSystemInformationService
    #      *Qt3DCore::QSystemInformationServicePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore32QSystemInformationServicePrivate6q_funcEv',
    )
    return Qt3DCore.QSystemInformationService._cuteAt(address)
