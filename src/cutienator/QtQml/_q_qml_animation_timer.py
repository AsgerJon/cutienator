"""
QQmlAnimationTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qabstractanimationjob_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlAnimationTimer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QAbstractAnimationTimer, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QAbstractAnimationJob
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimationJob = WAIT['QAbstractAnimationJob']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlAnimationTimer(QAbstractAnimationTimer):
  """
  The cute side of Qt's QQmlAnimationTimer: a plain Python object standing in
  front of one C++ QQmlAnimationTimer.

  It is built on the cute 'QAbstractAnimationTimer', as Qt's
  QQmlAnimationTimer is built on Qt's QAbstractAnimationTimer, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlAnimationTimer that has a ritual and that Python
  can call so far, 17 names in all: 'metaObject', 'tr', 'instance',
  'registerAnimation', 'unregisterAnimation', 'ensureTimerUpdate',
  'updateAnimationTimer', 'restartAnimationTimer', 'updateAnimationsTime',
  'runningAnimationCount', 'hasStartAnimationPending', 'startAnimations',
  'stopTimer', 'registerRunningAnimation', 'unregisterRunningAnimation',
  'unsetJobTimer', 'closestPauseAnimationTimeToFinish'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlAnimationTimer that Python can read are attributes, 9 in all:
  'lastTick', 'currentAnimationIdx', 'insideTick', 'startAnimationPending',
  'stopTimerPending', 'animations', 'animationsToStart',
  'runningLeafAnimations', 'runningPauseAnimations'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQmlAnimationTimer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QQmlAnimationTimer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQmlAnimationTimer::~QQmlAnimationTimer()': the destructor: Python
    never removes a C++ QQmlAnimationTimer.

  What has no ritual
  ------------------

  2 of the 24 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQmlAnimationTimer is created at the first use, not by
    'QQmlAnimationTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlAnimationTimer.
  - Qt tells when it has removed the C++ QQmlAnimationTimer. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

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
    Calls Qt's 'QString QQmlAnimationTimer::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlanimationtimer.html#tr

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
    #  QString QQmlAnimationTimer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlAnimationTimer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload()
  def instance() -> Optional[QQmlAnimationTimer]:
    """
    Calls Qt's 'QQmlAnimationTimer *QQmlAnimationTimer::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlanimationtimer.html#instance

    Returns
    -------

    Optional[QQmlAnimationTimer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlAnimationTimer *QQmlAnimationTimer::instance()
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlAnimationTimer8instanceEv',
    )
    return QQmlAnimationTimer._cuteAt(address)

  @staticmethod
  @overload(bool)
  def instance(create: bool) -> Optional[QQmlAnimationTimer]:
    """
    Calls Qt's 'QQmlAnimationTimer *QQmlAnimationTimer::instance(bool
    create)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlanimationtimer.html#instance

    Parameters
    ----------

    create : bool
      Passed on as it is.

    Returns
    -------

    Optional[QQmlAnimationTimer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlAnimationTimer *QQmlAnimationTimer::instance(bool create)
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlAnimationTimer8instanceEb', create,
    )
    return QQmlAnimationTimer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlAnimationTimer'

  #  A C++ QQmlAnimationTimer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlAnimationTimer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlAnimationTimer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lastTick = Field()
  currentAnimationIdx = Field()
  insideTick = Field()
  startAnimationPending = Field()
  stopTimerPending = Field()
  animations = Field()
  animationsToStart = Field()
  runningLeafAnimations = Field()
  runningPauseAnimations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastTick.GET
  def _getLastTick(self) -> int:
    """
    Reads Qt's data member 'qint64 QQmlAnimationTimer::lastTick'.
    """
    #  reads the data member qint64 QQmlAnimationTimer::lastTick
    return self.uglySide.call('ritual_get_18QQmlAnimationTimer8lastTick')

  @currentAnimationIdx.GET
  def _getCurrentAnimationIdx(self) -> int:
    """
    Reads Qt's data member 'int QQmlAnimationTimer::currentAnimationIdx'.
    """
    #  reads the data member int QQmlAnimationTimer::currentAnimationIdx
    return self.uglySide.call(
        'ritual_get_18QQmlAnimationTimer19currentAnimationIdx',
    )

  @insideTick.GET
  def _getInsideTick(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlAnimationTimer::insideTick'.
    """
    #  reads the data member bool QQmlAnimationTimer::insideTick
    return self.uglySide.call('ritual_get_18QQmlAnimationTimer10insideTick')

  @startAnimationPending.GET
  def _getStartAnimationPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlAnimationTimer::startAnimationPending'.
    """
    #  reads the data member bool QQmlAnimationTimer::startAnimationPending
    return self.uglySide.call(
        'ritual_get_18QQmlAnimationTimer21startAnimationPending',
    )

  @stopTimerPending.GET
  def _getStopTimerPending(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlAnimationTimer::stopTimerPending'.
    """
    #  reads the data member bool QQmlAnimationTimer::stopTimerPending
    return self.uglySide.call(
        'ritual_get_18QQmlAnimationTimer16stopTimerPending',
    )

  @animations.GET
  def _getAnimations(self) -> QList[QAbstractAnimationJob]:
    """
    Reads Qt's data member 'QList<QAbstractAnimationJob *>
    QQmlAnimationTimer::animations' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQmlAnimationTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimationJob *>
    #      QQmlAnimationTimer::animations
    address = self.uglySide.call(
        'ritual_get_18QQmlAnimationTimer10animations',
    )
    from . import QAbstractAnimationJob
    return QList[QAbstractAnimationJob]._cuteInside(address, self)

  @animationsToStart.GET
  def _getAnimationsToStart(self) -> QList[QAbstractAnimationJob]:
    """
    Reads Qt's data member 'QList<QAbstractAnimationJob *>
    QQmlAnimationTimer::animationsToStart' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlAnimationTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimationJob *>
    #      QQmlAnimationTimer::animationsToStart
    address = self.uglySide.call(
        'ritual_get_18QQmlAnimationTimer17animationsToStart',
    )
    from . import QAbstractAnimationJob
    return QList[QAbstractAnimationJob]._cuteInside(address, self)

  @runningLeafAnimations.GET
  def _getRunningLeafAnimations(self) -> int:
    """
    Reads Qt's data member 'int QQmlAnimationTimer::runningLeafAnimations'.
    """
    #  reads the data member int QQmlAnimationTimer::runningLeafAnimations
    return self.uglySide.call(
        'ritual_get_18QQmlAnimationTimer21runningLeafAnimations',
    )

  @runningPauseAnimations.GET
  def _getRunningPauseAnimations(self) -> QList[QAbstractAnimationJob]:
    """
    Reads Qt's data member 'QList<QAbstractAnimationJob *>
    QQmlAnimationTimer::runningPauseAnimations' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlAnimationTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimationJob *>
    #      QQmlAnimationTimer::runningPauseAnimations
    address = self.uglySide.call(
        'ritual_get_18QQmlAnimationTimer22runningPauseAnimations',
    )
    from . import QAbstractAnimationJob
    return QList[QAbstractAnimationJob]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQmlAnimationTimer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlanimationtimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQmlAnimationTimer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK18QQmlAnimationTimer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def runningAnimationCount(self) -> int:
    """
    Calls Qt's 'qsizetype QQmlAnimationTimer::runningAnimationCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#runningAnimationCount
    """
    #  qsizetype QQmlAnimationTimer::runningAnimationCount() const
    ritual = 'ritual_ZNK18QQmlAnimationTimer21runningAnimationCountEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QQmlAnimationTimer21runningAnimationCountEv'
    return self.uglySide.call(ritual)

  def hasStartAnimationPending(self) -> bool:
    """
    Calls Qt's 'bool QQmlAnimationTimer::hasStartAnimationPending() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#hasStartAnimationPending
    """
    #  bool QQmlAnimationTimer::hasStartAnimationPending() const
    return self.uglySide.call(
        'ritual_ZNK18QQmlAnimationTimer24hasStartAnimationPendingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastTick.SET
  def _setLastTick(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QQmlAnimationTimer::lastTick'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTick', value, int)
    #  writes the data member qint64 QQmlAnimationTimer::lastTick
    self.uglySide.call('ritual_set_18QQmlAnimationTimer8lastTick', value)

  @currentAnimationIdx.SET
  def _setCurrentAnimationIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlAnimationTimer::currentAnimationIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentAnimationIdx', value, int)
    #  writes the data member int QQmlAnimationTimer::currentAnimationIdx
    self.uglySide.call(
        'ritual_set_18QQmlAnimationTimer19currentAnimationIdx', value,
    )

  @insideTick.SET
  def _setInsideTick(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlAnimationTimer::insideTick'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('insideTick', value, bool)
    #  writes the data member bool QQmlAnimationTimer::insideTick
    self.uglySide.call('ritual_set_18QQmlAnimationTimer10insideTick', value)

  @startAnimationPending.SET
  def _setStartAnimationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlAnimationTimer::startAnimationPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('startAnimationPending', value, bool)
    #  writes the data member bool QQmlAnimationTimer::startAnimationPending
    self.uglySide.call(
        'ritual_set_18QQmlAnimationTimer21startAnimationPending', value,
    )

  @stopTimerPending.SET
  def _setStopTimerPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlAnimationTimer::stopTimerPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stopTimerPending', value, bool)
    #  writes the data member bool QQmlAnimationTimer::stopTimerPending
    self.uglySide.call(
        'ritual_set_18QQmlAnimationTimer16stopTimerPending', value,
    )

  @animations.SET
  def _setAnimations(self, value: QList[QAbstractAnimationJob]) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimationJob *>
    QQmlAnimationTimer::animations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractAnimationJob
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimationJob](value)
    if not isinstance(value, QList[QAbstractAnimationJob]):
      raise TypeException('animations', value, QList[QAbstractAnimationJob])
    #  writes the data member QList<QAbstractAnimationJob *>
    #      QQmlAnimationTimer::animations
    self.uglySide.call(
        'ritual_set_18QQmlAnimationTimer10animations', self._valueOf(value),
    )

  @animationsToStart.SET
  def _setAnimationsToStart(
      self,
      value: QList[QAbstractAnimationJob],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimationJob *>
    QQmlAnimationTimer::animationsToStart'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractAnimationJob
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimationJob](value)
    if not isinstance(value, QList[QAbstractAnimationJob]):
      raise TypeException(
          'animationsToStart', value, QList[QAbstractAnimationJob])
    #  writes the data member QList<QAbstractAnimationJob *>
    #      QQmlAnimationTimer::animationsToStart
    self.uglySide.call(
        'ritual_set_18QQmlAnimationTimer17animationsToStart',
        self._valueOf(value),
    )

  @runningLeafAnimations.SET
  def _setRunningLeafAnimations(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQmlAnimationTimer::runningLeafAnimations'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('runningLeafAnimations', value, int)
    #  writes the data member int QQmlAnimationTimer::runningLeafAnimations
    self.uglySide.call(
        'ritual_set_18QQmlAnimationTimer21runningLeafAnimations', value,
    )

  @runningPauseAnimations.SET
  def _setRunningPauseAnimations(
      self,
      value: QList[QAbstractAnimationJob],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimationJob *>
    QQmlAnimationTimer::runningPauseAnimations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractAnimationJob
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimationJob](value)
    if not isinstance(value, QList[QAbstractAnimationJob]):
      raise TypeException(
          'runningPauseAnimations', value, QList[QAbstractAnimationJob])
    #  writes the data member QList<QAbstractAnimationJob *>
    #      QQmlAnimationTimer::runningPauseAnimations
    self.uglySide.call(
        'ritual_set_18QQmlAnimationTimer22runningPauseAnimations',
        self._valueOf(value),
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
    'QQmlAnimationTimer::QQmlAnimationTimer()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#QQmlAnimationTimer
    """
    #  QQmlAnimationTimer::QQmlAnimationTimer()
    self._noteCreation(QQmlAnimationTimer, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN18QQmlAnimationTimerC1Ev',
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

  @overload(QAbstractAnimationJob, bool)
  @overload(NoneType, bool)
  def registerAnimation(
      self,
      animation: Optional[QAbstractAnimationJob],
      isTopLevel: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QQmlAnimationTimer::registerAnimation(QAbstractAnimationJob *animation,
    bool isTopLevel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#registerAnimation

    Parameters
    ----------

    animation : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isTopLevel : bool
      Passed on as it is.
    """
    #  void QQmlAnimationTimer::registerAnimation(QAbstractAnimationJob
    #      *animation, bool isTopLevel)
    self.uglySide.call(
        'ritual_ZN18QQmlAnimationTimer17registerAnimationEP21QAbstractAnima'
        'tionJobb',
        self._addressOf(animation, 'QAbstractAnimationJob'), isTopLevel,
    )

  @overload(QAbstractAnimationJob)
  @overload(NoneType)
  def unregisterAnimation(
      self,
      animation: Optional[QAbstractAnimationJob],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlAnimationTimer::unregisterAnimation(QAbstractAnimationJob
    *animation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#unregisterAnimation

    Parameters
    ----------

    animation : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlAnimationTimer::unregisterAnimation(QAbstractAnimationJob
    #      *animation)
    self.uglySide.call(
        'ritual_ZN18QQmlAnimationTimer19unregisterAnimationEP21QAbstractAni'
        'mationJob',
        self._addressOf(animation, 'QAbstractAnimationJob'),
    )

  def ensureTimerUpdate(self) -> None:
    """
    Calls Qt's 'void QQmlAnimationTimer::ensureTimerUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#ensureTimerUpdate
    """
    #  void QQmlAnimationTimer::ensureTimerUpdate()
    self.uglySide.call('ritual_ZN18QQmlAnimationTimer17ensureTimerUpdateEv')

  def updateAnimationTimer(self) -> None:
    """
    Calls Qt's 'void QQmlAnimationTimer::updateAnimationTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#updateAnimationTimer
    """
    #  void QQmlAnimationTimer::updateAnimationTimer()
    self.uglySide.call(
        'ritual_ZN18QQmlAnimationTimer20updateAnimationTimerEv',
    )

  def restartAnimationTimer(self) -> None:
    """
    Calls Qt's 'void QQmlAnimationTimer::restartAnimationTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#restartAnimationTimer
    """
    #  void QQmlAnimationTimer::restartAnimationTimer()
    ritual = 'ritual_ZN18QQmlAnimationTimer21restartAnimationTimerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQmlAnimationTimer21restartAnimationTimerEv'
    self.uglySide.call(ritual)

  @overload(int)
  def updateAnimationsTime(self, timeStep: int) -> None:
    """
    Calls Qt's 'void QQmlAnimationTimer::updateAnimationsTime(qint64
    timeStep)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#updateAnimationsTime

    Parameters
    ----------

    timeStep : int
      Passed on as it is.
    """
    #  void QQmlAnimationTimer::updateAnimationsTime(qint64 timeStep)
    ritual = 'ritual_ZN18QQmlAnimationTimer20updateAnimationsTimeEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QQmlAnimationTimer20updateAnimationsTimeEx'
    self.uglySide.call(ritual, timeStep)

  def startAnimations(self) -> None:
    """
    Calls Qt's 'void QQmlAnimationTimer::startAnimations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#startAnimations
    """
    #  void QQmlAnimationTimer::startAnimations()
    self.uglySide.call('ritual_ZN18QQmlAnimationTimer15startAnimationsEv')

  def stopTimer(self) -> None:
    """
    Calls Qt's 'void QQmlAnimationTimer::stopTimer()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlanimationtimer.html#stopTimer
    """
    #  void QQmlAnimationTimer::stopTimer()
    self.uglySide.call('ritual_ZN18QQmlAnimationTimer9stopTimerEv')

  @overload(QAbstractAnimationJob)
  @overload(NoneType)
  def registerRunningAnimation(
      self,
      animation: Optional[QAbstractAnimationJob],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlAnimationTimer::registerRunningAnimation(QAbstractAnimationJob
    *animation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#registerRunningAnimation

    Parameters
    ----------

    animation : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQmlAnimationTimer::registerRunningAnimation(QAbstractAnimationJob
    #      *animation)
    self.uglySide.call(
        'ritual_ZN18QQmlAnimationTimer24registerRunningAnimationEP21QAbstra'
        'ctAnimationJob',
        self._addressOf(animation, 'QAbstractAnimationJob'),
    )

  @overload(QAbstractAnimationJob)
  @overload(NoneType)
  def unregisterRunningAnimation(
      self,
      animation: Optional[QAbstractAnimationJob],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlAnimationTimer::unregisterRunningAnimation(QAbstractAnimationJob
    *animation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#unregisterRunningAnimation

    Parameters
    ----------

    animation : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlAnimationTimer::unregisterRunningAnimation(
    #      QAbstractAnimationJob *animation)
    self.uglySide.call(
        'ritual_ZN18QQmlAnimationTimer26unregisterRunningAnimationEP21QAbst'
        'ractAnimationJob',
        self._addressOf(animation, 'QAbstractAnimationJob'),
    )

  @overload(QAbstractAnimationJob)
  @overload(NoneType)
  def unsetJobTimer(
      self,
      animation: Optional[QAbstractAnimationJob],
  ) -> None:
    """
    Calls Qt's 'void QQmlAnimationTimer::unsetJobTimer(QAbstractAnimationJob
    *animation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html#unsetJobTimer

    Parameters
    ----------

    animation : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlAnimationTimer::unsetJobTimer(QAbstractAnimationJob
    #      *animation)
    self.uglySide.call(
        'ritual_ZN18QQmlAnimationTimer13unsetJobTimerEP21QAbstractAnimation'
        'Job',
        self._addressOf(animation, 'QAbstractAnimationJob'),
    )

  def closestPauseAnimationTimeToFinish(self) -> int:
    """
    Calls Qt's 'int QQmlAnimationTimer::closestPauseAnimationTimeToFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlanimationtimer.html
    """
    #  int QQmlAnimationTimer::closestPauseAnimationTimeToFinish()
    return self.uglySide.call(
        'ritual_ZN18QQmlAnimationTimer33closestPauseAnimationTimeToFinishEv',
    )
