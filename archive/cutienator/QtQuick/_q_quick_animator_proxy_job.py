"""
QQuickAnimatorProxyJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimatorjob_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickAnimatorProxyJob to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQml import QAbstractAnimationJob

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QDebug, QMetaObject
  from . import QQuickAbstractAnimation, QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']
  QQuickAbstractAnimation = WAIT['QQuickAbstractAnimation']
  QQuickWindow = WAIT['QQuickWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAnimatorProxyJob(QObject, QAbstractAnimationJob):
  """
  The cute side of Qt's QQuickAnimatorProxyJob: a plain Python object
  standing in front of one C++ QQuickAnimatorProxyJob.

  It is built on the cute 'QObject', as Qt's QQuickAnimatorProxyJob is built
  on Qt's QObject, and has everything that class has. It is built on the cute
  'QAbstractAnimationJob' as well, as Qt's QQuickAnimatorProxyJob is built on
  Qt's QAbstractAnimationJob too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAnimatorProxyJob that has a ritual and that
  Python can call so far, 14 names in all: 'metaObject', 'tr', 'duration',
  'job', 'updateCurrentTime', 'updateLoopCount', 'updateState',
  'debugAnimation', 'windowChanged', 'sceneGraphInitialized',
  'syncBackCurrentValues', 'readyToAnimate', 'setWindow',
  'findAnimationContext'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickAnimatorProxyJob that Python can
  read are attributes, 4 in all: 'm_controller', 'm_job', 'm_duration',
  'm_internalState'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickAnimatorProxyJob::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickAnimatorProxyJob::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickAnimatorProxyJob::~QQuickAnimatorProxyJob()': the destructor:
    Python never removes a C++ QQuickAnimatorProxyJob.
  - Qt's 'writes the data member QPointer<QQuickAnimatorController>
    QQuickAnimatorProxyJob::m_controller': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QSharedPointer<QAbstractAnimationJob>
    QQuickAnimatorProxyJob::m_job': a data member of a type Python has no way
    to hand over yet.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickAnimatorProxyJob is created at the first use, not by
    'QQuickAnimatorProxyJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAnimatorProxyJob.
  - Qt tells when it has removed the C++ QQuickAnimatorProxyJob. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickAnimatorProxyJob, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class InternalState(CuteNum):
    """
    The enum 'QQuickAnimatorProxyJob::InternalState' of Qt, with the 4 names
    Qt gives in it.
    """

    State_Starting = Kee[int](0)
    State_Running = Kee[int](1)
    State_Paused = Kee[int](2)
    State_Stopped = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuickAnimatorProxyJob::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickAnimatorProxyJob::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN22QQuickAnimatorProxyJob2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QQuickAbstractAnimation)
  @overload(NoneType)
  def findAnimationContext(
      a: Optional[QQuickAbstractAnimation],
  ) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuickAnimatorProxyJob::findAnimationContext(QQuickAbstractAnimation
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#findAnimationContext

    Parameters
    ----------

    a : Optional[QQuickAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickAnimatorProxyJob::findAnimationContext(
    #      QQuickAbstractAnimation *a0)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickAnimatorProxyJob20findAnimationContextEP23QQuickA'
        'bstractAnimation',
        CuteMixin._addressOf(a),
    )
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnimatorProxyJob'

  #  Qt's QQuickAnimatorProxyJob is built on more than one class. The part of
  #  a C++ QQuickAnimatorProxyJob that belongs to a class after the first
  #  begins somewhere inside the object, and the ritual named for that class
  #  gives where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QAbstractAnimationJob':
          'ritual_cast_QQuickAnimatorProxyJob_QAbstractAnimationJob',
  }

  #  A C++ QQuickAnimatorProxyJob Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnimatorProxyJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnimatorProxyJob, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_controller = Field()
  m_job = Field()
  m_duration = Field()
  m_internalState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_controller.GET
  def _getM_controller(self) -> Optional[QQuickAnimatorController]:
    """
    Reads Qt's data member 'QPointer<QQuickAnimatorController>
    QQuickAnimatorProxyJob::m_controller'.
    """
    #  reads the data member QPointer<QQuickAnimatorController>
    #      QQuickAnimatorProxyJob::m_controller
    address = self.uglySide.call(
        'ritual_get_22QQuickAnimatorProxyJob12m_controller',
    )
    from . import QQuickAnimatorController
    return QQuickAnimatorController._cuteAt(address)

  @m_job.GET
  def _getM_job(self) -> Optional[QAbstractAnimationJob]:
    """
    Reads Qt's data member 'QSharedPointer<QAbstractAnimationJob>
    QQuickAnimatorProxyJob::m_job'.
    """
    #  reads the data member QSharedPointer<QAbstractAnimationJob>
    #      QQuickAnimatorProxyJob::m_job
    address = self.uglySide.call('ritual_get_22QQuickAnimatorProxyJob5m_job')
    return QAbstractAnimationJob._cuteShared(
        address,
        'QtQuick',
        'QQuickAnimatorProxyJob__qsp_QAbstractAnimationJob')

  @m_duration.GET
  def _getM_duration(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatorProxyJob::m_duration'.
    """
    #  reads the data member int QQuickAnimatorProxyJob::m_duration
    return self.uglySide.call(
        'ritual_get_22QQuickAnimatorProxyJob10m_duration',
    )

  @m_internalState.GET
  def _getM_internalState(self) -> InternalState:
    """
    Reads Qt's data member 'QQuickAnimatorProxyJob::InternalState
    QQuickAnimatorProxyJob::m_internalState'.
    """
    #  reads the data member InternalState
    #      QQuickAnimatorProxyJob::m_internalState
    return QQuickAnimatorProxyJob.InternalState(self.uglySide.call(
        'ritual_get_22QQuickAnimatorProxyJob15m_internalState',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickAnimatorProxyJob::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickAnimatorProxyJob::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickAnimatorProxyJob10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def duration(self) -> int:
    """
    Calls Qt's 'int QQuickAnimatorProxyJob::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#duration
    """
    #  int QQuickAnimatorProxyJob::duration() const
    ritual = 'ritual_ZNK22QQuickAnimatorProxyJob8durationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK22QQuickAnimatorProxyJob8durationEv'
    return self.uglySide.call(ritual)

  def job(self) -> Optional[QAbstractAnimationJob]:
    """
    Calls Qt's 'const QSharedPointer<QAbstractAnimationJob>
    &QQuickAnimatorProxyJob::job() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#job

    Returns
    -------

    Optional[QAbstractAnimationJob]
      The cute object the QSharedPointer<QAbstractAnimationJob> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  const QSharedPointer<QAbstractAnimationJob>
    #      &QQuickAnimatorProxyJob::job() const
    address = self.uglySide.call('ritual_ZNK22QQuickAnimatorProxyJob3jobEv')
    return QAbstractAnimationJob._cuteShared(
        address,
        'QtQuick',
        'QQuickAnimatorProxyJob__qsp_QAbstractAnimationJob')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_duration.SET
  def _setM_duration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatorProxyJob::m_duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_duration', value, int)
    #  writes the data member int QQuickAnimatorProxyJob::m_duration
    self.uglySide.call(
        'ritual_set_22QQuickAnimatorProxyJob10m_duration', value,
    )

  @m_internalState.SET
  def _setM_internalState(self, value: InternalState) -> None:
    """
    Writes Qt's data member 'QQuickAnimatorProxyJob::InternalState
    QQuickAnimatorProxyJob::m_internalState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickAnimatorProxyJob.InternalState):
      raise TypeException(
          'm_internalState', value, QQuickAnimatorProxyJob.InternalState)
    #  writes the data member InternalState
    #      QQuickAnimatorProxyJob::m_internalState
    self.uglySide.call(
        'ritual_set_22QQuickAnimatorProxyJob15m_internalState', value.value,
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def setWindow(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::setWindow(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#setWindow

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnimatorProxyJob::setWindow(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN22QQuickAnimatorProxyJob9setWindowEP12QQuickWindow',
        self._addressOf(window),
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

  @overload(QAbstractAnimationJob, QQuickAbstractAnimation)
  @overload(QAbstractAnimationJob, NoneType)
  @overload(NoneType, QQuickAbstractAnimation)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      job: Optional[QAbstractAnimationJob],
      animation: Optional[QQuickAbstractAnimation],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickAnimatorProxyJob::QQuickAnimatorProxyJob(QAbstractAnimationJob
    *job, QQuickAbstractAnimation *animation)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#QQuickAnimatorProxyJob

    Parameters
    ----------

    job : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    animation : Optional[QQuickAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickAnimatorProxyJob::QQuickAnimatorProxyJob(QAbstractAnimationJob
    #      *job, QQuickAbstractAnimation *animation)
    self._noteCreation(QQuickAnimatorProxyJob, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN22QQuickAnimatorProxyJobC1EP21QAbstractAnimationJobP23QQu'
        'ickAbstractAnimation',
        self._addressOf(job, 'QAbstractAnimationJob'),
        self._addressOf(animation),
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

  @overload(int)
  def updateCurrentTime(self, a0: int) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::updateCurrentTime(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#updateCurrentTime

    Parameters
    ----------

    a0 : int
      Passed on as it is.
    """
    #  void QQuickAnimatorProxyJob::updateCurrentTime(int a0)
    ritual = 'ritual_ZN22QQuickAnimatorProxyJob17updateCurrentTimeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickAnimatorProxyJob17updateCurrentTimeEi'
    self.uglySide.call(ritual, a0)

  @overload(int)
  def updateLoopCount(self, loopCount: int) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::updateLoopCount(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#updateLoopCount

    Parameters
    ----------

    loopCount : int
      Passed on as it is.
    """
    #  void QQuickAnimatorProxyJob::updateLoopCount(int a0)
    ritual = 'ritual_ZN22QQuickAnimatorProxyJob15updateLoopCountEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickAnimatorProxyJob15updateLoopCountEi'
    self.uglySide.call(ritual, loopCount)

  @overload(QAbstractAnimationJob.State, QAbstractAnimationJob.State)
  def updateState(
      self,
      newState: QAbstractAnimationJob.State,
      oldState: QAbstractAnimationJob.State,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickAnimatorProxyJob::updateState(QAbstractAnimationJob::State
    newState, QAbstractAnimationJob::State oldState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#updateState

    Parameters
    ----------

    newState : QAbstractAnimationJob.State
      Passed on as its number.

    oldState : QAbstractAnimationJob.State
      Passed on as its number.
    """
    #  void QQuickAnimatorProxyJob::updateState(QAbstractAnimationJob::State
    #      newState, QAbstractAnimationJob::State oldState)
    ritual = (
        'ritual_ZN22QQuickAnimatorProxyJob11updateStateEN21QAbstractAnimati'
        'onJob5StateES1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickAnimatorProxyJob11updateStateEN21QAbstractA'
          'nimationJob5StateES1_')
    self.uglySide.call(ritual, newState.value, oldState.value)

  @overload(QDebug)
  def debugAnimation(self, d: QDebug) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::debugAnimation(QDebug d) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#debugAnimation

    Parameters
    ----------

    d : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.
    """
    #  void QQuickAnimatorProxyJob::debugAnimation(QDebug d) const
    ritual = 'ritual_ZNK22QQuickAnimatorProxyJob14debugAnimationE6QDebug'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK22QQuickAnimatorProxyJob14debugAnimationE6QDebug')
    self.uglySide.call(ritual, self._valueOf(d))

  @overload(QQuickWindow)
  @overload(NoneType)
  def windowChanged(self, window: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::windowChanged(QQuickWindow
    *window)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#windowChanged

    Parameters
    ----------

    window : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnimatorProxyJob::windowChanged(QQuickWindow *window)
    self.uglySide.call(
        'ritual_ZN22QQuickAnimatorProxyJob13windowChangedEP12QQuickWindow',
        self._addressOf(window),
    )

  def sceneGraphInitialized(self) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::sceneGraphInitialized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#sceneGraphInitialized
    """
    #  void QQuickAnimatorProxyJob::sceneGraphInitialized()
    self.uglySide.call(
        'ritual_ZN22QQuickAnimatorProxyJob21sceneGraphInitializedEv',
    )

  def syncBackCurrentValues(self) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::syncBackCurrentValues()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#syncBackCurrentValues
    """
    #  void QQuickAnimatorProxyJob::syncBackCurrentValues()
    self.uglySide.call(
        'ritual_ZN22QQuickAnimatorProxyJob21syncBackCurrentValuesEv',
    )

  def readyToAnimate(self) -> None:
    """
    Calls Qt's 'void QQuickAnimatorProxyJob::readyToAnimate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorproxyjob.html#readyToAnimate
    """
    #  void QQuickAnimatorProxyJob::readyToAnimate()
    self.uglySide.call('ritual_ZN22QQuickAnimatorProxyJob14readyToAnimateEv')
