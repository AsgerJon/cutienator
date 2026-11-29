"""
QAnimationTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAnimationTimer to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import QAbstractAnimationTimer, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QAbstractAnimation, QMetaObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimation = WAIT['QAbstractAnimation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAnimationTimer(QAbstractAnimationTimer):
  """
  The cute side of Qt's QAnimationTimer: a plain Python object standing in
  front of one C++ QAnimationTimer.

  It is built on the cute 'QAbstractAnimationTimer', as Qt's QAnimationTimer
  is built on Qt's QAbstractAnimationTimer, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QAnimationTimer that has a ritual and that Python
  can call so far, 9 names in all: 'metaObject', 'restartAnimationTimer',
  'updateAnimationsTime', 'runningAnimationCount', 'startAnimations',
  'stopTimer', 'registerRunningAnimation', 'unregisterRunningAnimation',
  'closestPauseAnimationTimeToFinish'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QAnimationTimer that Python can read are attributes, 9 in
  all: 'lastTick', 'currentAnimationIdx', 'insideTick',
  'startAnimationPending', 'stopTimerPending', 'animations',
  'animationsToStart', 'runningLeafAnimations', 'runningPauseAnimations'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAnimationTimer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QAnimationTimer::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QAnimationTimer::~QAnimationTimer()': the destructor: Python never
    removes a C++ QAnimationTimer.

  What has no ritual
  ------------------

  10 of the 22 functions Qt declares: 6 leans on 'vtable for
  QAnimationTimer', which Qt's source does not mark for use from outside Qt
  and has no code for that could be taken; 2 not a gap; 2 leans on
  'QAnimationTimer.

  What to expect
  --------------

  - The C++ QAnimationTimer is created at the first use, not by
    'QAnimationTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAnimationTimer.
  - Qt tells when it has removed the C++ QAnimationTimer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QAnimationTimer that has no cute function yet,
    '__init__', 'ensureTimerUpdate', 'instance', 'registerAnimation',
    'unregisterAnimation', 'updateAnimationTimer', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAnimationTimer'

  #  A C++ QAnimationTimer Python makes is of a C++ class of ours, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAnimationTimer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAnimationTimer, each read and written by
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
    Reads Qt's data member 'qint64 QAnimationTimer::lastTick'.
    """
    #  reads the data member qint64 QAnimationTimer::lastTick
    return self.uglySide.call('ritual_get_15QAnimationTimer8lastTick')

  @currentAnimationIdx.GET
  def _getCurrentAnimationIdx(self) -> int:
    """
    Reads Qt's data member 'int QAnimationTimer::currentAnimationIdx'.
    """
    #  reads the data member int QAnimationTimer::currentAnimationIdx
    return self.uglySide.call(
        'ritual_get_15QAnimationTimer19currentAnimationIdx',
    )

  @insideTick.GET
  def _getInsideTick(self) -> bool:
    """
    Reads Qt's data member 'bool QAnimationTimer::insideTick'.
    """
    #  reads the data member bool QAnimationTimer::insideTick
    return self.uglySide.call('ritual_get_15QAnimationTimer10insideTick')

  @startAnimationPending.GET
  def _getStartAnimationPending(self) -> bool:
    """
    Reads Qt's data member 'bool QAnimationTimer::startAnimationPending'.
    """
    #  reads the data member bool QAnimationTimer::startAnimationPending
    return self.uglySide.call(
        'ritual_get_15QAnimationTimer21startAnimationPending',
    )

  @stopTimerPending.GET
  def _getStopTimerPending(self) -> bool:
    """
    Reads Qt's data member 'bool QAnimationTimer::stopTimerPending'.
    """
    #  reads the data member bool QAnimationTimer::stopTimerPending
    return self.uglySide.call(
        'ritual_get_15QAnimationTimer16stopTimerPending',
    )

  @animations.GET
  def _getAnimations(self) -> QList[QAbstractAnimation]:
    """
    Reads Qt's data member 'QList<QAbstractAnimation *>
    QAnimationTimer::animations' in place: what it gives stands for the
    member itself, and a change made through it changes this QAnimationTimer.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimation *>
    #      QAnimationTimer::animations
    address = self.uglySide.call('ritual_get_15QAnimationTimer10animations')
    from . import QAbstractAnimation
    return QList[QAbstractAnimation]._cuteInside(address, self)

  @animationsToStart.GET
  def _getAnimationsToStart(self) -> QList[QAbstractAnimation]:
    """
    Reads Qt's data member 'QList<QAbstractAnimation *>
    QAnimationTimer::animationsToStart' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QAnimationTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimation *>
    #      QAnimationTimer::animationsToStart
    address = self.uglySide.call(
        'ritual_get_15QAnimationTimer17animationsToStart',
    )
    from . import QAbstractAnimation
    return QList[QAbstractAnimation]._cuteInside(address, self)

  @runningLeafAnimations.GET
  def _getRunningLeafAnimations(self) -> int:
    """
    Reads Qt's data member 'int QAnimationTimer::runningLeafAnimations'.
    """
    #  reads the data member int QAnimationTimer::runningLeafAnimations
    return self.uglySide.call(
        'ritual_get_15QAnimationTimer21runningLeafAnimations',
    )

  @runningPauseAnimations.GET
  def _getRunningPauseAnimations(self) -> QList[QAbstractAnimation]:
    """
    Reads Qt's data member 'QList<QAbstractAnimation *>
    QAnimationTimer::runningPauseAnimations' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QAnimationTimer. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QAbstractAnimation *>
    #      QAnimationTimer::runningPauseAnimations
    address = self.uglySide.call(
        'ritual_get_15QAnimationTimer22runningPauseAnimations',
    )
    from . import QAbstractAnimation
    return QList[QAbstractAnimation]._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAnimationTimer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qanimationtimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAnimationTimer::metaObject() const
    address = self.uglySide.call('ritual_ZNK15QAnimationTimer10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def runningAnimationCount(self) -> int:
    """
    Calls Qt's 'qsizetype QAnimationTimer::runningAnimationCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationtimer.html#runningAnimationCount
    """
    #  qsizetype QAnimationTimer::runningAnimationCount() const
    ritual = 'ritual_ZNK15QAnimationTimer21runningAnimationCountEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QAnimationTimer21runningAnimationCountEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lastTick.SET
  def _setLastTick(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QAnimationTimer::lastTick'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTick', value, int)
    #  writes the data member qint64 QAnimationTimer::lastTick
    self.uglySide.call('ritual_set_15QAnimationTimer8lastTick', value)

  @currentAnimationIdx.SET
  def _setCurrentAnimationIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAnimationTimer::currentAnimationIdx'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentAnimationIdx', value, int)
    #  writes the data member int QAnimationTimer::currentAnimationIdx
    self.uglySide.call(
        'ritual_set_15QAnimationTimer19currentAnimationIdx', value,
    )

  @insideTick.SET
  def _setInsideTick(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAnimationTimer::insideTick'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('insideTick', value, bool)
    #  writes the data member bool QAnimationTimer::insideTick
    self.uglySide.call('ritual_set_15QAnimationTimer10insideTick', value)

  @startAnimationPending.SET
  def _setStartAnimationPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAnimationTimer::startAnimationPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('startAnimationPending', value, bool)
    #  writes the data member bool QAnimationTimer::startAnimationPending
    self.uglySide.call(
        'ritual_set_15QAnimationTimer21startAnimationPending', value,
    )

  @stopTimerPending.SET
  def _setStopTimerPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAnimationTimer::stopTimerPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('stopTimerPending', value, bool)
    #  writes the data member bool QAnimationTimer::stopTimerPending
    self.uglySide.call(
        'ritual_set_15QAnimationTimer16stopTimerPending', value,
    )

  @animations.SET
  def _setAnimations(self, value: QList[QAbstractAnimation]) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimation *>
    QAnimationTimer::animations'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractAnimation
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimation](value)
    if not isinstance(value, QList[QAbstractAnimation]):
      raise TypeException('animations', value, QList[QAbstractAnimation])
    #  writes the data member QList<QAbstractAnimation *>
    #      QAnimationTimer::animations
    self.uglySide.call(
        'ritual_set_15QAnimationTimer10animations', self._valueOf(value),
    )

  @animationsToStart.SET
  def _setAnimationsToStart(self, value: QList[QAbstractAnimation]) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimation *>
    QAnimationTimer::animationsToStart'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QAbstractAnimation
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimation](value)
    if not isinstance(value, QList[QAbstractAnimation]):
      raise TypeException(
          'animationsToStart', value, QList[QAbstractAnimation])
    #  writes the data member QList<QAbstractAnimation *>
    #      QAnimationTimer::animationsToStart
    self.uglySide.call(
        'ritual_set_15QAnimationTimer17animationsToStart',
        self._valueOf(value),
    )

  @runningLeafAnimations.SET
  def _setRunningLeafAnimations(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAnimationTimer::runningLeafAnimations'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('runningLeafAnimations', value, int)
    #  writes the data member int QAnimationTimer::runningLeafAnimations
    self.uglySide.call(
        'ritual_set_15QAnimationTimer21runningLeafAnimations', value,
    )

  @runningPauseAnimations.SET
  def _setRunningPauseAnimations(
      self,
      value: QList[QAbstractAnimation],
  ) -> None:
    """
    Writes Qt's data member 'QList<QAbstractAnimation *>
    QAnimationTimer::runningPauseAnimations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QAbstractAnimation
    if isinstance(value, (list, tuple)):
      value = QList[QAbstractAnimation](value)
    if not isinstance(value, QList[QAbstractAnimation]):
      raise TypeException(
          'runningPauseAnimations', value, QList[QAbstractAnimation])
    #  writes the data member QList<QAbstractAnimation *>
    #      QAnimationTimer::runningPauseAnimations
    self.uglySide.call(
        'ritual_set_15QAnimationTimer22runningPauseAnimations',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QAnimationTimer::QAnimationTimer()': leans on
    'QAnimationTimer::qt_metacall(QMetaObject::Call, int, void**)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QAnimationTimer.__init__' has no cute function yet. Qt's "
        "'QAnimationTimer::QAnimationTimer()': leans on "
        "'QAnimationTimer::qt_metacall(QMetaObject::Call, int, void**)', "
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

  def restartAnimationTimer(self) -> None:
    """
    Calls Qt's 'void QAnimationTimer::restartAnimationTimer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationtimer.html#restartAnimationTimer
    """
    #  void QAnimationTimer::restartAnimationTimer()
    ritual = 'ritual_ZN15QAnimationTimer21restartAnimationTimerEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QAnimationTimer21restartAnimationTimerEv'
    self.uglySide.call(ritual)

  @overload(int)
  def updateAnimationsTime(self, delta: int) -> None:
    """
    Calls Qt's 'void QAnimationTimer::updateAnimationsTime(qint64 delta)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationtimer.html#updateAnimationsTime

    Parameters
    ----------

    delta : int
      Passed on as it is.
    """
    #  void QAnimationTimer::updateAnimationsTime(qint64 delta)
    ritual = 'ritual_ZN15QAnimationTimer20updateAnimationsTimeEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QAnimationTimer20updateAnimationsTimeEx'
    self.uglySide.call(ritual, delta)

  def startAnimations(self) -> None:
    """
    Calls Qt's 'void QAnimationTimer::startAnimations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationtimer.html#startAnimations
    """
    #  void QAnimationTimer::startAnimations()
    self.uglySide.call('ritual_ZN15QAnimationTimer15startAnimationsEv')

  def stopTimer(self) -> None:
    """
    Calls Qt's 'void QAnimationTimer::stopTimer()'.

    Qt's own words: https://doc.qt.io/qt-6/qanimationtimer.html#stopTimer
    """
    #  void QAnimationTimer::stopTimer()
    self.uglySide.call('ritual_ZN15QAnimationTimer9stopTimerEv')

  @overload(QAbstractAnimation)
  @overload(NoneType)
  def registerRunningAnimation(
      self,
      animation: Optional[QAbstractAnimation],
  ) -> None:
    """
    Calls Qt's 'void
    QAnimationTimer::registerRunningAnimation(QAbstractAnimation
    *animation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationtimer.html#registerRunningAnimation

    Parameters
    ----------

    animation : Optional[QAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAnimationTimer::registerRunningAnimation(QAbstractAnimation
    #      *animation)
    self.uglySide.call(
        'ritual_ZN15QAnimationTimer24registerRunningAnimationEP18QAbstractA'
        'nimation',
        self._addressOf(animation),
    )

  @overload(QAbstractAnimation)
  @overload(NoneType)
  def unregisterRunningAnimation(
      self,
      animation: Optional[QAbstractAnimation],
  ) -> None:
    """
    Calls Qt's 'void
    QAnimationTimer::unregisterRunningAnimation(QAbstractAnimation
    *animation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationtimer.html#unregisterRunningAnimation

    Parameters
    ----------

    animation : Optional[QAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAnimationTimer::unregisterRunningAnimation(QAbstractAnimation
    #      *animation)
    self.uglySide.call(
        'ritual_ZN15QAnimationTimer26unregisterRunningAnimationEP18QAbstrac'
        'tAnimation',
        self._addressOf(animation),
    )

  def closestPauseAnimationTimeToFinish(self) -> int:
    """
    Calls Qt's 'int QAnimationTimer::closestPauseAnimationTimeToFinish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qanimationtimer.html
    """
    #  int QAnimationTimer::closestPauseAnimationTimeToFinish()
    return self.uglySide.call(
        'ritual_ZN15QAnimationTimer33closestPauseAnimationTimeToFinishEv',
    )

  @staticmethod
  def ensureTimerUpdate(*__, **_) -> Never:
    """
    Qt's 'void QAnimationTimer::ensureTimerUpdate()': leans on 'vtable for
    QAnimationTimer', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAnimationTimer.ensureTimerUpdate' has no cute function yet. Qt's "
        "'void QAnimationTimer::ensureTimerUpdate()': leans on 'vtable for "
        "QAnimationTimer', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def instance(*__, **_) -> Never:
    """
    - Qt's 'QAnimationTimer *QAnimationTimer::instance()': leans on 'vtable
      for QAnimationTimer', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    - Qt's 'QAnimationTimer *QAnimationTimer::instance(bool create)': leans
      on 'vtable for QAnimationTimer', which Qt's source does not mark for
      use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAnimationTimer.instance' has no cute function yet. Qt's "
        "'QAnimationTimer *QAnimationTimer::instance()': leans on 'vtable "
        "for QAnimationTimer', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken. Qt's "
        "'QAnimationTimer *QAnimationTimer::instance(bool create)': leans "
        "on 'vtable for QAnimationTimer', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def registerAnimation(*__, **_) -> Never:
    """
    Qt's 'void QAnimationTimer::registerAnimation(QAbstractAnimation
    *animation, bool isTopLevel)': leans on 'vtable for QAnimationTimer',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QAnimationTimer.registerAnimation' has no cute function yet. Qt's "
        "'void QAnimationTimer::registerAnimation(QAbstractAnimation "
        "*animation, bool isTopLevel)': leans on 'vtable for "
        "QAnimationTimer', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def unregisterAnimation(*__, **_) -> Never:
    """
    Qt's 'void QAnimationTimer::unregisterAnimation(QAbstractAnimation
    *animation)': leans on 'vtable for QAnimationTimer', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QAnimationTimer.unregisterAnimation' has no cute function yet. "
        "Qt's 'void QAnimationTimer::unregisterAnimation(QAbstractAnimation "
        "*animation)': leans on 'vtable for QAnimationTimer', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def updateAnimationTimer(*__, **_) -> Never:
    """
    Qt's 'void QAnimationTimer::updateAnimationTimer()': leans on 'vtable for
    QAnimationTimer', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QAnimationTimer.updateAnimationTimer' has no cute function yet. "
        "Qt's 'void QAnimationTimer::updateAnimationTimer()': leans on "
        "'vtable for QAnimationTimer', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")
