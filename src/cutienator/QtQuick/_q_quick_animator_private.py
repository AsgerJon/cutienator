"""
QQuickAnimatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimator_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickAnimatorPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickAbstractAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QObject
  from ..QtQml import QQmlProperty
  from . import QQuickAnimator, QQuickAnimatorJob, QQuickStateAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlProperty = WAIT['QQmlProperty']
  QQuickAnimatorJob = WAIT['QQuickAnimatorJob']
  QQuickStateAction = WAIT['QQuickStateAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAnimatorPrivate(QQuickAbstractAnimationPrivate):
  """
  The cute side of Qt's QQuickAnimatorPrivate: a plain Python object standing
  in front of one C++ QQuickAnimatorPrivate.

  It is built on the cute 'QQuickAbstractAnimationPrivate', as Qt's
  QQuickAnimatorPrivate is built on Qt's QQuickAbstractAnimationPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAnimatorPrivate that has a ritual and that
  Python can call so far, 2 names in all: 'q_func', 'apply'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickAnimatorPrivate that Python can read are attributes, 7 in all:
  'target', 'duration', 'easing', 'from_', 'to', 'fromIsDefined',
  'toIsDefined'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickAnimator *QQuickAnimatorPrivate::q_func() const': takes
    in Python what 'QQuickAnimator *QQuickAnimatorPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickAnimatorPrivate::target': a data member of a type Python has no way
    to hand over yet.

  What to expect
  --------------

  - The C++ QQuickAnimatorPrivate is created at the first use, not by
    'QQuickAnimatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAnimatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnimatorPrivate'

  #  A C++ QQuickAnimatorPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnimatorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnimatorPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  target = Field()
  duration = Field()
  easing = Field()
  from_ = Field()
  to = Field()
  fromIsDefined = Field()
  toIsDefined = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickAnimatorPrivate::target'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickAnimatorPrivate::target
    address = self.uglySide.call('ritual_get_21QQuickAnimatorPrivate6target')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @duration.GET
  def _getDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnimatorPrivate::duration'.
    """
    #  reads the data member int QQuickAnimatorPrivate::duration
    return self.uglySide.call('ritual_get_21QQuickAnimatorPrivate8duration')

  @easing.GET
  def _getEasing(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve QQuickAnimatorPrivate::easing' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickAnimatorPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QEasingCurve QQuickAnimatorPrivate::easing
    address = self.uglySide.call('ritual_get_21QQuickAnimatorPrivate6easing')
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @from_.GET
  def _getFrom_(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnimatorPrivate::from'.
    """
    #  reads the data member qreal QQuickAnimatorPrivate::from
    return self.uglySide.call('ritual_get_21QQuickAnimatorPrivate4from')

  @to.GET
  def _getTo(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickAnimatorPrivate::to'.
    """
    #  reads the data member qreal QQuickAnimatorPrivate::to
    return self.uglySide.call('ritual_get_21QQuickAnimatorPrivate2to')

  @fromIsDefined.GET
  def _getFromIsDefined(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnimatorPrivate::fromIsDefined'.
    """
    #  reads the data member uint QQuickAnimatorPrivate::fromIsDefined
    return self.uglySide.call(
        'ritual_get_21QQuickAnimatorPrivate13fromIsDefined',
    )

  @toIsDefined.GET
  def _getToIsDefined(self) -> int:
    """
    Reads Qt's data member 'uint QQuickAnimatorPrivate::toIsDefined'.
    """
    #  reads the data member uint QQuickAnimatorPrivate::toIsDefined
    return self.uglySide.call(
        'ritual_get_21QQuickAnimatorPrivate11toIsDefined',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @duration.SET
  def _setDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnimatorPrivate::duration'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('duration', value, int)
    #  writes the data member int QQuickAnimatorPrivate::duration
    self.uglySide.call('ritual_set_21QQuickAnimatorPrivate8duration', value)

  @easing.SET
  def _setEasing(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve QQuickAnimatorPrivate::easing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('easing', value, QEasingCurve)
    #  writes the data member QEasingCurve QQuickAnimatorPrivate::easing
    self.uglySide.call(
        'ritual_set_21QQuickAnimatorPrivate6easing', self._valueOf(value),
    )

  @from_.SET
  def _setFrom_(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnimatorPrivate::from'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('from_', value, int, float)
    #  writes the data member qreal QQuickAnimatorPrivate::from
    self.uglySide.call('ritual_set_21QQuickAnimatorPrivate4from', value)

  @to.SET
  def _setTo(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickAnimatorPrivate::to'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('to', value, int, float)
    #  writes the data member qreal QQuickAnimatorPrivate::to
    self.uglySide.call('ritual_set_21QQuickAnimatorPrivate2to', value)

  @fromIsDefined.SET
  def _setFromIsDefined(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnimatorPrivate::fromIsDefined'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fromIsDefined', value, int)
    #  writes the data member uint QQuickAnimatorPrivate::fromIsDefined
    self.uglySide.call(
        'ritual_set_21QQuickAnimatorPrivate13fromIsDefined', value,
    )

  @toIsDefined.SET
  def _setToIsDefined(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QQuickAnimatorPrivate::toIsDefined'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('toIsDefined', value, int)
    #  writes the data member uint QQuickAnimatorPrivate::toIsDefined
    self.uglySide.call(
        'ritual_set_21QQuickAnimatorPrivate11toIsDefined', value,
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
    'QQuickAnimatorPrivate::QQuickAnimatorPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimatorprivate.html#QQuickAnimatorPrivate
    """
    #  QQuickAnimatorPrivate::QQuickAnimatorPrivate()
    self._noteCreation(QQuickAnimatorPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickAnimatorPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickAnimator]:
    """
    Calls Qt's 'QQuickAnimator *QQuickAnimatorPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanimatorprivate.html#q_func

    Returns
    -------

    Optional[QQuickAnimator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnimator *QQuickAnimatorPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQuickAnimatorPrivate6q_funcEv')
    from . import QQuickAnimator
    return QQuickAnimator._cuteAt(address)

  @overload(
      QQuickAnimatorJob, str, QList[QQuickStateAction], QList[QQmlProperty],
      QObject,
  )
  @overload(
      QQuickAnimatorJob, str, QList[QQuickStateAction], QList[QQmlProperty],
      NoneType,
  )
  @overload(
      NoneType, str, QList[QQuickStateAction], QList[QQmlProperty], QObject,
  )
  @overload(
      NoneType, str, QList[QQuickStateAction], QList[QQmlProperty], NoneType,
  )
  def apply(
      self,
      job: Optional[QQuickAnimatorJob],
      propertyName: str,
      actions: QList[QQuickStateAction],
      modified: QList[QQmlProperty],
      defaultTarget: Optional[QObject],
  ) -> Tuple[QList[QQuickStateAction], QList[QQmlProperty]]:
    """
    Calls Qt's 'void QQuickAnimatorPrivate::apply(QQuickAnimatorJob *job,
    const QString &propertyName, QQuickStateActions &actions, QQmlProperties
    &modified, QObject *defaultTarget)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickanimatorprivate.html#apply

    Parameters
    ----------

    job : Optional[QQuickAnimatorJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    propertyName : str
      Passed on as it is: a QString is made of it for the call.

    actions : QList[QQuickStateAction]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    modified : QList[QQmlProperty]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    defaultTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[QList[QQuickStateAction], QList[QQmlProperty]]
      What Qt left in 'actions' and 'modified', in that order.
    """
    #  void QQuickAnimatorPrivate::apply(QQuickAnimatorJob *job, const
    #      QString &propertyName, QQuickStateActions &actions, QQmlProperties
    #      &modified, QObject *defaultTarget)
    self.uglySide.call(
        'ritual_ZN21QQuickAnimatorPrivate5applyEP17QQuickAnimatorJobRK7QStr'
        'ingR5QListI17QQuickStateActionERS5_I12QQmlPropertyEP7QObject',
        self._addressOf(job), propertyName, self._valueOf(actions),
        self._valueOf(modified), self._addressOf(defaultTarget, 'QObject'),
    )
    return actions, modified
