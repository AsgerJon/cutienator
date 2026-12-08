"""
QQuickSmoothedAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicksmoothedanimation_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickSmoothedAnimation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuickAbstractAnimation, QQuickNumberAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject
  from ..QtQml import QAbstractAnimationJob, QQmlProperty
  from . import QQuickSmoothedAnimationPrivate, QQuickStateAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlProperty = WAIT['QQmlProperty']
  QQuickStateAction = WAIT['QQuickStateAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSmoothedAnimation(QQuickNumberAnimation):
  """
  The cute side of Qt's QQuickSmoothedAnimation: a plain Python object
  standing in front of one C++ QQuickSmoothedAnimation.

  It is built on the cute 'QQuickNumberAnimation', as Qt's
  QQuickSmoothedAnimation is built on Qt's QQuickNumberAnimation, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickSmoothedAnimation that has a ritual and that
  Python can call so far, 15 names in all: 'metaObject', 'tr', 'd_func',
  'reversingMode', 'setReversingMode', 'duration', 'setDuration', 'velocity',
  'setVelocity', 'maximumEasingTime', 'setMaximumEasingTime', 'transition',
  'velocityChanged', 'reversingModeChanged', 'maximumEasingTimeChanged'. It
  can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickSmoothedAnimation::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickSmoothedAnimation::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuickSmoothedAnimationPrivate
    *QQuickSmoothedAnimation::d_func() const': takes in Python what
    'QQuickSmoothedAnimationPrivate *QQuickSmoothedAnimation::d_func()'
    takes.

  What has no ritual
  ------------------

  2 of the 21 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickSmoothedAnimation is created at the first use, not by
    'QQuickSmoothedAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSmoothedAnimation.
  - Qt tells when it has removed the C++ QQuickSmoothedAnimation. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  #  The enums Qt writes inside QQuickSmoothedAnimation, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class ReversingMode(CuteNum):
    """
    The enum 'QQuickSmoothedAnimation::ReversingMode' of Qt, with the 3 names
    Qt gives in it.
    """

    Eased = Kee[int](0)
    Immediate = Kee[int](1)
    Sync = Kee[int](2)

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
    Calls Qt's 'QString QQuickSmoothedAnimation::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicksmoothedanimation.html#tr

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
    #  QString QQuickSmoothedAnimation::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QQuickSmoothedAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSmoothedAnimation'
  #  The signals Qt declares in QQuickSmoothedAnimation, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'velocityChanged', 'reversingModeChanged', 'maximumEasingTimeChanged',
  )

  #  What C++ makes a QQuickSmoothedAnimation of, unasked, where a
  #  QQuickSmoothedAnimation is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuickSmoothedAnimation is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuickSmoothedAnimation Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickSmoothedAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickSmoothedAnimation::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickSmoothedAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QQuickSmoothedAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def reversingMode(self) -> ReversingMode:
    """
    Calls Qt's 'ReversingMode QQuickSmoothedAnimation::reversingMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#reversingMode

    Returns
    -------

    ReversingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ReversingMode(number)'
      gives.
    """
    #  ReversingMode QQuickSmoothedAnimation::reversingMode() const
    return QQuickSmoothedAnimation.ReversingMode(self.uglySide.call(
        'ritual_ZNK23QQuickSmoothedAnimation13reversingModeEv',
    ))

  def duration(self) -> int:
    """
    Calls Qt's 'int QQuickSmoothedAnimation::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#duration
    """
    #  int QQuickSmoothedAnimation::duration() const
    ritual = 'ritual_ZNK23QQuickSmoothedAnimation8durationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QQuickSmoothedAnimation8durationEv'
    return self.uglySide.call(ritual)

  def velocity(self) -> float:
    """
    Calls Qt's 'qreal QQuickSmoothedAnimation::velocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#velocity
    """
    #  qreal QQuickSmoothedAnimation::velocity() const
    return self.uglySide.call(
        'ritual_ZNK23QQuickSmoothedAnimation8velocityEv',
    )

  def maximumEasingTime(self) -> int:
    """
    Calls Qt's 'int QQuickSmoothedAnimation::maximumEasingTime() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#maximumEasingTime
    """
    #  int QQuickSmoothedAnimation::maximumEasingTime() const
    return self.uglySide.call(
        'ritual_ZNK23QQuickSmoothedAnimation17maximumEasingTimeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(ReversingMode)
  def setReversingMode(self, m: ReversingMode) -> None:
    """
    Calls Qt's 'void QQuickSmoothedAnimation::setReversingMode(ReversingMode
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#setReversingMode

    Parameters
    ----------

    m : ReversingMode
      Passed on as its number.
    """
    #  void QQuickSmoothedAnimation::setReversingMode(ReversingMode a0)
    self.uglySide.call(
        'ritual_ZN23QQuickSmoothedAnimation16setReversingModeENS_13Reversin'
        'gModeE',
        m.value,
    )

  @overload(int)
  def setDuration(self, duration: int) -> None:
    """
    Calls Qt's 'void QQuickSmoothedAnimation::setDuration(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#setDuration

    Parameters
    ----------

    duration : int
      Passed on as it is.
    """
    #  void QQuickSmoothedAnimation::setDuration(int a0)
    ritual = 'ritual_ZN23QQuickSmoothedAnimation11setDurationEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQuickSmoothedAnimation11setDurationEi'
    self.uglySide.call(ritual, duration)

  @overload(float)
  def setVelocity(self, v: float) -> None:
    """
    Calls Qt's 'void QQuickSmoothedAnimation::setVelocity(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#setVelocity

    Parameters
    ----------

    v : float
      Passed on as it is.
    """
    #  void QQuickSmoothedAnimation::setVelocity(qreal a0)
    self.uglySide.call(
        'ritual_ZN23QQuickSmoothedAnimation11setVelocityEd', v,
    )

  @overload(int)
  def setMaximumEasingTime(self, v: int) -> None:
    """
    Calls Qt's 'void QQuickSmoothedAnimation::setMaximumEasingTime(int a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#setMaximumEasingTime

    Parameters
    ----------

    v : int
      Passed on as it is.
    """
    #  void QQuickSmoothedAnimation::setMaximumEasingTime(int a0)
    self.uglySide.call(
        'ritual_ZN23QQuickSmoothedAnimation20setMaximumEasingTimeEi', v,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickSmoothedAnimation::QQuickSmoothedAnimation(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickSmoothedAnimation::QQuickSmoothedAnimation(QObject *parent)
    self._noteCreation(QQuickSmoothedAnimation, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QQuickSmoothedAnimationC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QQuickSmoothedAnimationPrivate]:
    """
    Calls Qt's 'QQuickSmoothedAnimationPrivate
    *QQuickSmoothedAnimation::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#d_func

    Returns
    -------

    Optional[QQuickSmoothedAnimationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSmoothedAnimationPrivate *QQuickSmoothedAnimation::d_func()
    address = self.uglySide.call(
        'ritual_ZN23QQuickSmoothedAnimation6d_funcEv',
    )
    from . import QQuickSmoothedAnimationPrivate
    return QQuickSmoothedAnimationPrivate._cuteAt(address)

  @overload(
      QList[QQuickStateAction], QList[QQmlProperty],
      QQuickAbstractAnimation.TransitionDirection,
  )
  @overload(
      QList[QQuickStateAction], QList[QQmlProperty],
      QQuickAbstractAnimation.TransitionDirection, QObject,
  )
  @overload(
      QList[QQuickStateAction], QList[QQmlProperty],
      QQuickAbstractAnimation.TransitionDirection, NoneType,
  )
  def transition(
      self,
      actions: QList[QQuickStateAction],
      modified: QList[QQmlProperty],
      direction: QQuickAbstractAnimation.TransitionDirection,
      defaultTarget: Optional[QObject] = None,
  ) -> Tuple[Optional[QAbstractAnimationJob], QList[QQuickStateAction], QList[QQmlProperty]]:
    """
    Calls Qt's 'QAbstractAnimationJob
    *QQuickSmoothedAnimation::transition(QQuickStateActions &actions,
    QQmlProperties &modified, TransitionDirection direction, QObject
    *defaultTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#transition

    Parameters
    ----------

    actions : QList[QQuickStateAction]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    modified : QList[QQmlProperty]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    direction : QQuickAbstractAnimation.TransitionDirection
      Passed on as its number.

    defaultTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Tuple[Optional[QAbstractAnimationJob], QList[QQuickStateAction], QList[QQmlProperty]]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'actions' and 'modified'.
    """
    #  QAbstractAnimationJob
    #      *QQuickSmoothedAnimation::transition(QQuickStateActions &actions,
    #      QQmlProperties &modified, TransitionDirection direction, QObject
    #      *defaultTarget)
    ritual = (
        'ritual_ZN23QQuickSmoothedAnimation10transitionER5QListI17QQuickSta'
        'teActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19Transitio'
        'nDirectionEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QQuickSmoothedAnimation10transitionER5QListI17QQu'
          'ickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19T'
          'ransitionDirectionEP7QObject')
    address = self.uglySide.call(
        ritual,
        self._valueOf(actions), self._valueOf(modified), direction.value,
        self._addressOf(defaultTarget, 'QObject'),
    )
    from ..QtQml import QAbstractAnimationJob
    given = QAbstractAnimationJob._cuteAt(address)
    return given, actions, modified

  def velocityChanged(self) -> None:
    """
    Calls Qt's 'void QQuickSmoothedAnimation::velocityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#velocityChanged
    """
    #  void QQuickSmoothedAnimation::velocityChanged()
    self.uglySide.call(
        'ritual_ZN23QQuickSmoothedAnimation15velocityChangedEv',
    )

  def reversingModeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickSmoothedAnimation::reversingModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html#reversingModeChanged
    """
    #  void QQuickSmoothedAnimation::reversingModeChanged()
    self.uglySide.call(
        'ritual_ZN23QQuickSmoothedAnimation20reversingModeChangedEv',
    )

  def maximumEasingTimeChanged(self) -> None:
    """
    Calls Qt's 'void QQuickSmoothedAnimation::maximumEasingTimeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimation.html
    """
    #  void QQuickSmoothedAnimation::maximumEasingTimeChanged()
    self.uglySide.call(
        'ritual_ZN23QQuickSmoothedAnimation24maximumEasingTimeChangedEv',
    )
