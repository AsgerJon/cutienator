"""
QQuickSpringAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickspringanimation_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickSpringAnimation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuickAbstractAnimation, QQuickNumberAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject
  from ..QtQml import QAbstractAnimationJob, QQmlProperty
  from . import QQuickStateAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlProperty = WAIT['QQmlProperty']
  QQuickStateAction = WAIT['QQuickStateAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSpringAnimation(QQuickNumberAnimation):
  """
  The cute side of Qt's QQuickSpringAnimation: a plain Python object standing
  in front of one C++ QQuickSpringAnimation.

  It is built on the cute 'QQuickNumberAnimation', as Qt's
  QQuickSpringAnimation is built on Qt's QQuickNumberAnimation, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickSpringAnimation that has a ritual and that
  Python can call so far, 19 names in all: 'metaObject', 'tr', 'd_func',
  'velocity', 'setVelocity', 'spring', 'setSpring', 'damping', 'setDamping',
  'epsilon', 'setEpsilon', 'mass', 'setMass', 'modulus', 'setModulus',
  'transition', 'modulusChanged', 'massChanged', 'syncChanged'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickSpringAnimation::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickSpringAnimation::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuickSpringAnimationPrivate *QQuickSpringAnimation::d_func()
    const': takes in Python what 'QQuickSpringAnimationPrivate
    *QQuickSpringAnimation::d_func()' takes.
  - Qt's 'QQuickSpringAnimation::~QQuickSpringAnimation()': the destructor:
    Python never removes a C++ QQuickSpringAnimation.

  What has no ritual
  ------------------

  6 of the 30 functions Qt declares: 4 forbidden; 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickSpringAnimation is created at the first use, not by
    'QQuickSpringAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSpringAnimation.
  - Qt tells when it has removed the C++ QQuickSpringAnimation. Every call on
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
    Calls Qt's 'QString QQuickSpringAnimation::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#tr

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
    #  QString QQuickSpringAnimation::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickSpringAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSpringAnimation'
  #  The signals Qt declares in QQuickSpringAnimation, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('modulusChanged', 'massChanged', 'syncChanged')

  #  What C++ makes a QQuickSpringAnimation of, unasked, where a
  #  QQuickSpringAnimation is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickSpringAnimation is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuickSpringAnimation Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickSpringAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickSpringAnimation::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickSpringAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickSpringAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def velocity(self) -> float:
    """
    Calls Qt's 'qreal QQuickSpringAnimation::velocity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#velocity
    """
    #  qreal QQuickSpringAnimation::velocity() const
    return self.uglySide.call('ritual_ZNK21QQuickSpringAnimation8velocityEv')

  def spring(self) -> float:
    """
    Calls Qt's 'qreal QQuickSpringAnimation::spring() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#spring
    """
    #  qreal QQuickSpringAnimation::spring() const
    return self.uglySide.call('ritual_ZNK21QQuickSpringAnimation6springEv')

  def damping(self) -> float:
    """
    Calls Qt's 'qreal QQuickSpringAnimation::damping() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#damping
    """
    #  qreal QQuickSpringAnimation::damping() const
    return self.uglySide.call('ritual_ZNK21QQuickSpringAnimation7dampingEv')

  def epsilon(self) -> float:
    """
    Calls Qt's 'qreal QQuickSpringAnimation::epsilon() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#epsilon
    """
    #  qreal QQuickSpringAnimation::epsilon() const
    return self.uglySide.call('ritual_ZNK21QQuickSpringAnimation7epsilonEv')

  def mass(self) -> float:
    """
    Calls Qt's 'qreal QQuickSpringAnimation::mass() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#mass
    """
    #  qreal QQuickSpringAnimation::mass() const
    return self.uglySide.call('ritual_ZNK21QQuickSpringAnimation4massEv')

  def modulus(self) -> float:
    """
    Calls Qt's 'qreal QQuickSpringAnimation::modulus() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#modulus
    """
    #  qreal QQuickSpringAnimation::modulus() const
    return self.uglySide.call('ritual_ZNK21QQuickSpringAnimation7modulusEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setVelocity(self, velocity: float) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::setVelocity(qreal velocity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#setVelocity

    Parameters
    ----------

    velocity : float
      Passed on as it is.
    """
    #  void QQuickSpringAnimation::setVelocity(qreal velocity)
    self.uglySide.call(
        'ritual_ZN21QQuickSpringAnimation11setVelocityEd', velocity,
    )

  @overload(float)
  def setSpring(self, spring: float) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::setSpring(qreal spring)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#setSpring

    Parameters
    ----------

    spring : float
      Passed on as it is.
    """
    #  void QQuickSpringAnimation::setSpring(qreal spring)
    self.uglySide.call(
        'ritual_ZN21QQuickSpringAnimation9setSpringEd', spring,
    )

  @overload(float)
  def setDamping(self, damping: float) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::setDamping(qreal damping)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#setDamping

    Parameters
    ----------

    damping : float
      Passed on as it is.
    """
    #  void QQuickSpringAnimation::setDamping(qreal damping)
    self.uglySide.call(
        'ritual_ZN21QQuickSpringAnimation10setDampingEd', damping,
    )

  @overload(float)
  def setEpsilon(self, epsilon: float) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::setEpsilon(qreal epsilon)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#setEpsilon

    Parameters
    ----------

    epsilon : float
      Passed on as it is.
    """
    #  void QQuickSpringAnimation::setEpsilon(qreal epsilon)
    self.uglySide.call(
        'ritual_ZN21QQuickSpringAnimation10setEpsilonEd', epsilon,
    )

  @overload(float)
  def setMass(self, modulus: float) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::setMass(qreal modulus)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#setMass

    Parameters
    ----------

    modulus : float
      Passed on as it is.
    """
    #  void QQuickSpringAnimation::setMass(qreal modulus)
    self.uglySide.call('ritual_ZN21QQuickSpringAnimation7setMassEd', modulus)

  @overload(float)
  def setModulus(self, modulus: float) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::setModulus(qreal modulus)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#setModulus

    Parameters
    ----------

    modulus : float
      Passed on as it is.
    """
    #  void QQuickSpringAnimation::setModulus(qreal modulus)
    self.uglySide.call(
        'ritual_ZN21QQuickSpringAnimation10setModulusEd', modulus,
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
    'QQuickSpringAnimation::QQuickSpringAnimation(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#QQuickSpringAnimation

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickSpringAnimation::QQuickSpringAnimation(QObject *parent)
    self._noteCreation(QQuickSpringAnimation, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickSpringAnimationC1EP7QObject',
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

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QQuickSpringAnimationPrivate
    *QQuickSpringAnimation::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickspringanimation.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QQuickSpringAnimationPrivate *', as a
      number; None when Qt gave back no address.
    """
    #  QQuickSpringAnimationPrivate *QQuickSpringAnimation::d_func()
    return self.uglySide.call('ritual_ZN21QQuickSpringAnimation6d_funcEv')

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
    *QQuickSpringAnimation::transition(QQuickStateActions &actions,
    QQmlProperties &modified, TransitionDirection direction, QObject
    *defaultTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#transition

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
    #      *QQuickSpringAnimation::transition(QQuickStateActions &actions,
    #      QQmlProperties &modified, TransitionDirection direction, QObject
    #      *defaultTarget)
    ritual = (
        'ritual_ZN21QQuickSpringAnimation10transitionER5QListI17QQuickState'
        'ActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionD'
        'irectionEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickSpringAnimation10transitionER5QListI17QQuic'
          'kStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19Tra'
          'nsitionDirectionEP7QObject')
    address = self.uglySide.call(
        ritual,
        self._valueOf(actions), self._valueOf(modified), direction.value,
        self._addressOf(defaultTarget, 'QObject'),
    )
    from ..QtQml import QAbstractAnimationJob
    given = QAbstractAnimationJob._cuteAt(address)
    return given, actions, modified

  def modulusChanged(self) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::modulusChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#modulusChanged
    """
    #  void QQuickSpringAnimation::modulusChanged()
    self.uglySide.call('ritual_ZN21QQuickSpringAnimation14modulusChangedEv')

  def massChanged(self) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::massChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#massChanged
    """
    #  void QQuickSpringAnimation::massChanged()
    self.uglySide.call('ritual_ZN21QQuickSpringAnimation11massChangedEv')

  def syncChanged(self) -> None:
    """
    Calls Qt's 'void QQuickSpringAnimation::syncChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickspringanimation.html#syncChanged
    """
    #  void QQuickSpringAnimation::syncChanged()
    self.uglySide.call('ritual_ZN21QQuickSpringAnimation11syncChangedEv')
