"""
QSmoothedAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicksmoothedanimation_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSmoothedAnimation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QHash
from ..QtQml import QAbstractAnimationJob
from . import QQuickSmoothedAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QDebug
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDebug = WAIT['QDebug']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSmoothedAnimation(QAbstractAnimationJob):
  """
  The cute side of Qt's QSmoothedAnimation: a plain Python object standing in
  front of one C++ QSmoothedAnimation.

  It is built on the cute 'QAbstractAnimationJob', as Qt's QSmoothedAnimation
  is built on Qt's QAbstractAnimationJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSmoothedAnimation that has a ritual and that Python
  can call so far, 11 names in all: 'duration', 'restart', 'init',
  'prepareForRestart', 'clearTemplate', 'updateCurrentTime', 'updateState',
  'debugAnimation', 'easeFollow', 'recalc', 'delayedStop'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QSmoothedAnimation that Python can read are
  attributes, 25 in all: 'to', 'velocity', 'userDuration',
  'maximumEasingTime', 'reversingMode', 'initialVelocity', 'trackVelocity',
  'target', 'initialValue', 'invert', 'finalDuration', 'a', 'd', 'tf', 'tp',
  'td', 'vp', 'sp', 'sd', 'vi', 's', 'lastTime', 'skipUpdate',
  'delayedStopTimer', 'animationTemplate'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSmoothedAnimation::~QSmoothedAnimation()': the destructor: Python
    never removes a C++ QSmoothedAnimation.

  What has no ritual
  ------------------

  3 of the 15 functions Qt declares: 2 forbidden; 1 leans on 'vtable for
  QSmoothedAnimationTimer', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QSmoothedAnimation is created at the first use, not by
    'QSmoothedAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSmoothedAnimation.
  - Each name of Qt's QSmoothedAnimation that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSmoothedAnimation'

  #  A C++ QSmoothedAnimation Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSmoothedAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSmoothedAnimation, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  to = Field()
  velocity = Field()
  userDuration = Field()
  maximumEasingTime = Field()
  reversingMode = Field()
  initialVelocity = Field()
  trackVelocity = Field()
  target = Field()
  initialValue = Field()
  invert = Field()
  finalDuration = Field()
  a = Field()
  d = Field()
  tf = Field()
  tp = Field()
  td = Field()
  vp = Field()
  sp = Field()
  sd = Field()
  vi = Field()
  s = Field()
  lastTime = Field()
  skipUpdate = Field()
  delayedStopTimer = Field()
  animationTemplate = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @to.GET
  def _getTo(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::to'.
    """
    #  reads the data member qreal QSmoothedAnimation::to
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2to')

  @velocity.GET
  def _getVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::velocity'.
    """
    #  reads the data member qreal QSmoothedAnimation::velocity
    return self.uglySide.call('ritual_get_18QSmoothedAnimation8velocity')

  @userDuration.GET
  def _getUserDuration(self) -> int:
    """
    Reads Qt's data member 'int QSmoothedAnimation::userDuration'.
    """
    #  reads the data member int QSmoothedAnimation::userDuration
    return self.uglySide.call(
        'ritual_get_18QSmoothedAnimation12userDuration',
    )

  @maximumEasingTime.GET
  def _getMaximumEasingTime(self) -> int:
    """
    Reads Qt's data member 'int QSmoothedAnimation::maximumEasingTime'.
    """
    #  reads the data member int QSmoothedAnimation::maximumEasingTime
    return self.uglySide.call(
        'ritual_get_18QSmoothedAnimation17maximumEasingTime',
    )

  @reversingMode.GET
  def _getReversingMode(self) -> QQuickSmoothedAnimation.ReversingMode:
    """
    Reads Qt's data member 'QQuickSmoothedAnimation::ReversingMode
    QSmoothedAnimation::reversingMode'.
    """
    #  reads the data member QQuickSmoothedAnimation::ReversingMode
    #      QSmoothedAnimation::reversingMode
    return QQuickSmoothedAnimation.ReversingMode(self.uglySide.call(
        'ritual_get_18QSmoothedAnimation13reversingMode',
    ))

  @initialVelocity.GET
  def _getInitialVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::initialVelocity'.
    """
    #  reads the data member qreal QSmoothedAnimation::initialVelocity
    return self.uglySide.call(
        'ritual_get_18QSmoothedAnimation15initialVelocity',
    )

  @trackVelocity.GET
  def _getTrackVelocity(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::trackVelocity'.
    """
    #  reads the data member qreal QSmoothedAnimation::trackVelocity
    return self.uglySide.call(
        'ritual_get_18QSmoothedAnimation13trackVelocity',
    )

  @target.GET
  def _getTarget(self) -> QQmlProperty:
    """
    Reads Qt's data member 'QQmlProperty QSmoothedAnimation::target' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QSmoothedAnimation. It keeps this object alive
    while it is held.
    """
    #  reads the data member QQmlProperty QSmoothedAnimation::target
    address = self.uglySide.call('ritual_get_18QSmoothedAnimation6target')
    from ..QtQml import QQmlProperty
    return QQmlProperty._cuteInside(address, self)

  @initialValue.GET
  def _getInitialValue(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::initialValue'.
    """
    #  reads the data member qreal QSmoothedAnimation::initialValue
    return self.uglySide.call(
        'ritual_get_18QSmoothedAnimation12initialValue',
    )

  @invert.GET
  def _getInvert(self) -> bool:
    """
    Reads Qt's data member 'bool QSmoothedAnimation::invert'.
    """
    #  reads the data member bool QSmoothedAnimation::invert
    return self.uglySide.call('ritual_get_18QSmoothedAnimation6invert')

  @finalDuration.GET
  def _getFinalDuration(self) -> int:
    """
    Reads Qt's data member 'int QSmoothedAnimation::finalDuration'.
    """
    #  reads the data member int QSmoothedAnimation::finalDuration
    return self.uglySide.call(
        'ritual_get_18QSmoothedAnimation13finalDuration',
    )

  @a.GET
  def _getA(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::a'.
    """
    #  reads the data member qreal QSmoothedAnimation::a
    return self.uglySide.call('ritual_get_18QSmoothedAnimation1a')

  @d.GET
  def _getD(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::d'.
    """
    #  reads the data member qreal QSmoothedAnimation::d
    return self.uglySide.call('ritual_get_18QSmoothedAnimation1d')

  @tf.GET
  def _getTf(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::tf'.
    """
    #  reads the data member qreal QSmoothedAnimation::tf
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2tf')

  @tp.GET
  def _getTp(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::tp'.
    """
    #  reads the data member qreal QSmoothedAnimation::tp
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2tp')

  @td.GET
  def _getTd(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::td'.
    """
    #  reads the data member qreal QSmoothedAnimation::td
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2td')

  @vp.GET
  def _getVp(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::vp'.
    """
    #  reads the data member qreal QSmoothedAnimation::vp
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2vp')

  @sp.GET
  def _getSp(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::sp'.
    """
    #  reads the data member qreal QSmoothedAnimation::sp
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2sp')

  @sd.GET
  def _getSd(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::sd'.
    """
    #  reads the data member qreal QSmoothedAnimation::sd
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2sd')

  @vi.GET
  def _getVi(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::vi'.
    """
    #  reads the data member qreal QSmoothedAnimation::vi
    return self.uglySide.call('ritual_get_18QSmoothedAnimation2vi')

  @s.GET
  def _getS(self) -> float:
    """
    Reads Qt's data member 'qreal QSmoothedAnimation::s'.
    """
    #  reads the data member qreal QSmoothedAnimation::s
    return self.uglySide.call('ritual_get_18QSmoothedAnimation1s')

  @lastTime.GET
  def _getLastTime(self) -> int:
    """
    Reads Qt's data member 'int QSmoothedAnimation::lastTime'.
    """
    #  reads the data member int QSmoothedAnimation::lastTime
    return self.uglySide.call('ritual_get_18QSmoothedAnimation8lastTime')

  @skipUpdate.GET
  def _getSkipUpdate(self) -> bool:
    """
    Reads Qt's data member 'bool QSmoothedAnimation::skipUpdate'.
    """
    #  reads the data member bool QSmoothedAnimation::skipUpdate
    return self.uglySide.call('ritual_get_18QSmoothedAnimation10skipUpdate')

  @delayedStopTimer.GET
  def _getDelayedStopTimer(self) -> Optional[QSmoothedAnimationTimer]:
    """
    Reads Qt's data member 'QSmoothedAnimationTimer *
    QSmoothedAnimation::delayedStopTimer'.
    """
    #  reads the data member QSmoothedAnimationTimer *
    #      QSmoothedAnimation::delayedStopTimer
    address = self.uglySide.call(
        'ritual_get_18QSmoothedAnimation16delayedStopTimer',
    )
    from . import QSmoothedAnimationTimer
    return QSmoothedAnimationTimer._cuteAt(address)

  @animationTemplate.GET
  def _getAnimationTemplate(
      self,
  ) -> Optional[QQuickSmoothedAnimationPrivate]:
    """
    Reads Qt's data member 'QQuickSmoothedAnimationPrivate *
    QSmoothedAnimation::animationTemplate'.
    """
    #  reads the data member QQuickSmoothedAnimationPrivate *
    #      QSmoothedAnimation::animationTemplate
    address = self.uglySide.call(
        'ritual_get_18QSmoothedAnimation17animationTemplate',
    )
    from . import QQuickSmoothedAnimationPrivate
    return QQuickSmoothedAnimationPrivate._cuteAt(address)

  def duration(self) -> int:
    """
    Calls Qt's 'int QSmoothedAnimation::duration() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsmoothedanimation.html#duration
    """
    #  int QSmoothedAnimation::duration() const
    ritual = 'ritual_ZNK18QSmoothedAnimation8durationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QSmoothedAnimation8durationEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @to.SET
  def _setTo(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::to'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('to', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::to
    self.uglySide.call('ritual_set_18QSmoothedAnimation2to', value)

  @velocity.SET
  def _setVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::velocity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('velocity', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::velocity
    self.uglySide.call('ritual_set_18QSmoothedAnimation8velocity', value)

  @userDuration.SET
  def _setUserDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSmoothedAnimation::userDuration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('userDuration', value, int)
    #  writes the data member int QSmoothedAnimation::userDuration
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation12userDuration', value,
    )

  @maximumEasingTime.SET
  def _setMaximumEasingTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSmoothedAnimation::maximumEasingTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumEasingTime', value, int)
    #  writes the data member int QSmoothedAnimation::maximumEasingTime
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation17maximumEasingTime', value,
    )

  @reversingMode.SET
  def _setReversingMode(
      self,
      value: QQuickSmoothedAnimation.ReversingMode,
  ) -> None:
    """
    Writes Qt's data member 'QQuickSmoothedAnimation::ReversingMode
    QSmoothedAnimation::reversingMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickSmoothedAnimation.ReversingMode):
      raise TypeException(
          'reversingMode', value, QQuickSmoothedAnimation.ReversingMode)
    #  writes the data member QQuickSmoothedAnimation::ReversingMode
    #      QSmoothedAnimation::reversingMode
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation13reversingMode', value.value,
    )

  @initialVelocity.SET
  def _setInitialVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::initialVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('initialVelocity', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::initialVelocity
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation15initialVelocity', value,
    )

  @trackVelocity.SET
  def _setTrackVelocity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::trackVelocity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('trackVelocity', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::trackVelocity
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation13trackVelocity', value,
    )

  @target.SET
  def _setTarget(self, value: QQmlProperty) -> None:
    """
    Writes Qt's data member 'QQmlProperty QSmoothedAnimation::target'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtQml import QQmlProperty
    if not isinstance(value, QQmlProperty):
      raise TypeException('target', value, QQmlProperty)
    #  writes the data member QQmlProperty QSmoothedAnimation::target
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation6target', self._valueOf(value),
    )

  @initialValue.SET
  def _setInitialValue(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::initialValue'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('initialValue', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::initialValue
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation12initialValue', value,
    )

  @invert.SET
  def _setInvert(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSmoothedAnimation::invert'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('invert', value, bool)
    #  writes the data member bool QSmoothedAnimation::invert
    self.uglySide.call('ritual_set_18QSmoothedAnimation6invert', value)

  @finalDuration.SET
  def _setFinalDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSmoothedAnimation::finalDuration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('finalDuration', value, int)
    #  writes the data member int QSmoothedAnimation::finalDuration
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation13finalDuration', value,
    )

  @a.SET
  def _setA(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::a'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('a', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::a
    self.uglySide.call('ritual_set_18QSmoothedAnimation1a', value)

  @d.SET
  def _setD(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::d'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('d', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::d
    self.uglySide.call('ritual_set_18QSmoothedAnimation1d', value)

  @tf.SET
  def _setTf(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::tf'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('tf', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::tf
    self.uglySide.call('ritual_set_18QSmoothedAnimation2tf', value)

  @tp.SET
  def _setTp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::tp'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('tp', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::tp
    self.uglySide.call('ritual_set_18QSmoothedAnimation2tp', value)

  @td.SET
  def _setTd(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::td'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('td', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::td
    self.uglySide.call('ritual_set_18QSmoothedAnimation2td', value)

  @vp.SET
  def _setVp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::vp'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vp', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::vp
    self.uglySide.call('ritual_set_18QSmoothedAnimation2vp', value)

  @sp.SET
  def _setSp(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::sp'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sp', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::sp
    self.uglySide.call('ritual_set_18QSmoothedAnimation2sp', value)

  @sd.SET
  def _setSd(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::sd'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('sd', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::sd
    self.uglySide.call('ritual_set_18QSmoothedAnimation2sd', value)

  @vi.SET
  def _setVi(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::vi'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('vi', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::vi
    self.uglySide.call('ritual_set_18QSmoothedAnimation2vi', value)

  @s.SET
  def _setS(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSmoothedAnimation::s'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('s', value, int, float)
    #  writes the data member qreal QSmoothedAnimation::s
    self.uglySide.call('ritual_set_18QSmoothedAnimation1s', value)

  @lastTime.SET
  def _setLastTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSmoothedAnimation::lastTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTime', value, int)
    #  writes the data member int QSmoothedAnimation::lastTime
    self.uglySide.call('ritual_set_18QSmoothedAnimation8lastTime', value)

  @skipUpdate.SET
  def _setSkipUpdate(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QSmoothedAnimation::skipUpdate'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('skipUpdate', value, bool)
    #  writes the data member bool QSmoothedAnimation::skipUpdate
    self.uglySide.call('ritual_set_18QSmoothedAnimation10skipUpdate', value)

  @delayedStopTimer.SET
  def _setDelayedStopTimer(self, value: QSmoothedAnimationTimer) -> None:
    """
    Writes Qt's data member 'QSmoothedAnimationTimer *
    QSmoothedAnimation::delayedStopTimer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSmoothedAnimationTimer
    if not isinstance(value, (QSmoothedAnimationTimer, NoneType)):
      raise TypeException(
          'delayedStopTimer', value, QSmoothedAnimationTimer, NoneType)
    #  writes the data member QSmoothedAnimationTimer *
    #      QSmoothedAnimation::delayedStopTimer
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation16delayedStopTimer',
        self._addressOf(value),
    )

  @animationTemplate.SET
  def _setAnimationTemplate(
      self,
      value: QQuickSmoothedAnimationPrivate,
  ) -> None:
    """
    Writes Qt's data member 'QQuickSmoothedAnimationPrivate *
    QSmoothedAnimation::animationTemplate'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickSmoothedAnimationPrivate
    if not isinstance(value, (QQuickSmoothedAnimationPrivate, NoneType)):
      raise TypeException(
          'animationTemplate', value, QQuickSmoothedAnimationPrivate, NoneType)
    #  writes the data member QQuickSmoothedAnimationPrivate *
    #      QSmoothedAnimation::animationTemplate
    self.uglySide.call(
        'ritual_set_18QSmoothedAnimation17animationTemplate',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's
    'QSmoothedAnimation::QSmoothedAnimation(QQuickSmoothedAnimationPrivate
    *a0)': leans on 'vtable for QSmoothedAnimationTimer', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QSmoothedAnimation.__init__' has no cute function yet. Qt's "
        "'QSmoothedAnimation::QSmoothedAnimation(QQuickSmoothedAnimationPriv"
        "ate *a0)': leans on 'vtable for QSmoothedAnimationTimer', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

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

  def restart(self) -> None:
    """
    Calls Qt's 'void QSmoothedAnimation::restart()'.

    Qt's own words: https://doc.qt.io/qt-6/qsmoothedanimation.html#restart
    """
    #  void QSmoothedAnimation::restart()
    self.uglySide.call('ritual_ZN18QSmoothedAnimation7restartEv')

  def init(self) -> None:
    """
    Calls Qt's 'void QSmoothedAnimation::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qsmoothedanimation.html#init
    """
    #  void QSmoothedAnimation::init()
    self.uglySide.call('ritual_ZN18QSmoothedAnimation4initEv')

  def prepareForRestart(self) -> None:
    """
    Calls Qt's 'void QSmoothedAnimation::prepareForRestart()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimation.html#prepareForRestart
    """
    #  void QSmoothedAnimation::prepareForRestart()
    self.uglySide.call('ritual_ZN18QSmoothedAnimation17prepareForRestartEv')

  def clearTemplate(self) -> None:
    """
    Calls Qt's 'void QSmoothedAnimation::clearTemplate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimation.html#clearTemplate
    """
    #  void QSmoothedAnimation::clearTemplate()
    self.uglySide.call('ritual_ZN18QSmoothedAnimation13clearTemplateEv')

  @overload(int)
  def updateCurrentTime(self, t: int) -> None:
    """
    Calls Qt's 'void QSmoothedAnimation::updateCurrentTime(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimation.html#updateCurrentTime

    Parameters
    ----------

    t : int
      Passed on as it is.
    """
    #  void QSmoothedAnimation::updateCurrentTime(int a0)
    ritual = 'ritual_ZN18QSmoothedAnimation17updateCurrentTimeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN18QSmoothedAnimation17updateCurrentTimeEi'
    self.uglySide.call(ritual, t)

  @overload(QAbstractAnimationJob.State, QAbstractAnimationJob.State)
  def updateState(
      self,
      newState: QAbstractAnimationJob.State,
      a1: QAbstractAnimationJob.State,
  ) -> None:
    """
    Calls Qt's 'void
    QSmoothedAnimation::updateState(QAbstractAnimationJob::State a0,
    QAbstractAnimationJob::State a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimation.html#updateState

    Parameters
    ----------

    newState : QAbstractAnimationJob.State
      Passed on as its number.

    a1 : QAbstractAnimationJob.State
      Passed on as its number.
    """
    #  void QSmoothedAnimation::updateState(QAbstractAnimationJob::State a0,
    #      QAbstractAnimationJob::State a1)
    ritual = (
        'ritual_ZN18QSmoothedAnimation11updateStateEN21QAbstractAnimationJo'
        'b5StateES1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QSmoothedAnimation11updateStateEN21QAbstractAnima'
          'tionJob5StateES1_')
    self.uglySide.call(ritual, newState.value, a1.value)

  @overload(QDebug)
  def debugAnimation(self, d: QDebug) -> None:
    """
    Calls Qt's 'void QSmoothedAnimation::debugAnimation(QDebug d) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimation.html#debugAnimation

    Parameters
    ----------

    d : QDebug
      Passed on as a value: Qt reads the C++ QDebug, which stays Python's
      own.
    """
    #  void QSmoothedAnimation::debugAnimation(QDebug d) const
    ritual = 'ritual_ZNK18QSmoothedAnimation14debugAnimationE6QDebug'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QSmoothedAnimation14debugAnimationE6QDebug'
    self.uglySide.call(ritual, self._valueOf(d))

  @overload(float)
  def easeFollow(self, time_seconds: float) -> float:
    """
    Calls Qt's 'qreal QSmoothedAnimation::easeFollow(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qsmoothedanimation.html#easeFollow

    Parameters
    ----------

    time_seconds : float
      Passed on as it is.
    """
    #  qreal QSmoothedAnimation::easeFollow(qreal a0)
    return self.uglySide.call(
        'ritual_ZN18QSmoothedAnimation10easeFollowEd', time_seconds,
    )

  def recalc(self) -> bool:
    """
    Calls Qt's 'bool QSmoothedAnimation::recalc()'.

    Qt's own words: https://doc.qt.io/qt-6/qsmoothedanimation.html#recalc
    """
    #  bool QSmoothedAnimation::recalc()
    return self.uglySide.call('ritual_ZN18QSmoothedAnimation6recalcEv')

  def delayedStop(self) -> None:
    """
    Calls Qt's 'void QSmoothedAnimation::delayedStop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimation.html#delayedStop
    """
    #  void QSmoothedAnimation::delayedStop()
    self.uglySide.call('ritual_ZN18QSmoothedAnimation11delayedStopEv')


#  Qt's 'QHash<QQmlProperty, QSmoothedAnimation *>', which
#  'QHash[QQmlProperty, QSmoothedAnimation]' gives. It is completed here, in
#  the file of the class whose rituals it has.
from ..QtQml import QQmlProperty
QHash.createSpecialization(
    QQmlProperty, QSmoothedAnimation, 'address',
    keyCrossing='value',
    make='ritual_map_make_QHash_QQmlProperty_QSmoothedAnimation_ptr',
    put='ritual_map_put_QHash_QQmlProperty_QSmoothedAnimation_ptr',
    size='ritual_map_size_QHash_QQmlProperty_QSmoothedAnimation_ptr',
    key='ritual_map_key_QHash_QQmlProperty_QSmoothedAnimation_ptr',
    value='ritual_map_value_QHash_QQmlProperty_QSmoothedAnimation_ptr',
    has='ritual_map_has_QHash_QQmlProperty_QSmoothedAnimation_ptr',
    get='ritual_map_get_QHash_QQmlProperty_QSmoothedAnimation_ptr',
    drop='ritual_map_drop_QHash_QQmlProperty_QSmoothedAnimation_ptr',
)
