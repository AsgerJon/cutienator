"""
QQuickPathAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickPathAnimationPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QHash
from . import QQuickAbstractAnimationPrivate, QQuickPathAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickPathAnimationPrivate(QQuickAbstractAnimationPrivate):
  """
  The cute side of Qt's QQuickPathAnimationPrivate: a plain Python object
  standing in front of one C++ QQuickPathAnimationPrivate.

  It is built on the cute 'QQuickAbstractAnimationPrivate', as Qt's
  QQuickPathAnimationPrivate is built on Qt's QQuickAbstractAnimationPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickPathAnimationPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickPathAnimationPrivate that Python can read are attributes, 9 in all:
  'path', 'target', 'orientation', 'anchorPoint', 'entryDuration',
  'exitDuration', 'duration', 'easingCurve', 'activeAnimations'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickPathAnimation *QQuickPathAnimationPrivate::q_func()
    const': takes in Python what 'QQuickPathAnimation
    *QQuickPathAnimationPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickPathAnimationPrivate is created at the first use, not by
    'QQuickPathAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickPathAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickPathAnimationPrivate'

  #  A C++ QQuickPathAnimationPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickPathAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickPathAnimationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  path = Field()
  target = Field()
  orientation = Field()
  anchorPoint = Field()
  entryDuration = Field()
  exitDuration = Field()
  duration = Field()
  easingCurve = Field()
  activeAnimations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.GET
  def _getPath(self) -> Optional[QQuickPath]:
    """
    Reads Qt's data member 'QQuickPath * QQuickPathAnimationPrivate::path'.
    """
    #  reads the data member QQuickPath * QQuickPathAnimationPrivate::path
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate4path',
    )
    from . import QQuickPath
    return QQuickPath._cuteAt(address)

  @target.GET
  def _getTarget(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickPathAnimationPrivate::target'.
    """
    #  reads the data member QQuickItem * QQuickPathAnimationPrivate::target
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate6target',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @orientation.GET
  def _getOrientation(self) -> QQuickPathAnimation.Orientation:
    """
    Reads Qt's data member 'QQuickPathAnimation::Orientation
    QQuickPathAnimationPrivate::orientation'.
    """
    #  reads the data member QQuickPathAnimation::Orientation
    #      QQuickPathAnimationPrivate::orientation
    return QQuickPathAnimation.Orientation(self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate11orientation',
    ))

  @anchorPoint.GET
  def _getAnchorPoint(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QQuickPathAnimationPrivate::anchorPoint'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickPathAnimationPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QPointF QQuickPathAnimationPrivate::anchorPoint
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate11anchorPoint',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @entryDuration.GET
  def _getEntryDuration(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationPrivate::entryDuration'.
    """
    #  reads the data member qreal QQuickPathAnimationPrivate::entryDuration
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate13entryDuration',
    )

  @exitDuration.GET
  def _getExitDuration(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickPathAnimationPrivate::exitDuration'.
    """
    #  reads the data member qreal QQuickPathAnimationPrivate::exitDuration
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate12exitDuration',
    )

  @duration.GET
  def _getDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickPathAnimationPrivate::duration'.
    """
    #  reads the data member int QQuickPathAnimationPrivate::duration
    return self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate8duration',
    )

  @easingCurve.GET
  def _getEasingCurve(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    QQuickPathAnimationPrivate::easingCurve' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickPathAnimationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QEasingCurve
    #      QQuickPathAnimationPrivate::easingCurve
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate11easingCurve',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @activeAnimations.GET
  def _getActiveAnimations(
      self,
  ) -> QHash[QQuickItem, QQuickPathAnimationAnimator]:
    """
    Reads Qt's data member 'QHash<QQuickItem *, QQuickPathAnimationAnimator
    *> QQuickPathAnimationPrivate::activeAnimations' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickPathAnimationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QQuickItem *, QQuickPathAnimationAnimator
    #      *> QQuickPathAnimationPrivate::activeAnimations
    address = self.uglySide.call(
        'ritual_get_26QQuickPathAnimationPrivate16activeAnimations',
    )
    from . import QQuickPathAnimationAnimator
    return QHash[QQuickItem, QQuickPathAnimationAnimator]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @path.SET
  def _setPath(self, value: QQuickPath) -> None:
    """
    Writes Qt's data member 'QQuickPath * QQuickPathAnimationPrivate::path'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickPath
    if not isinstance(value, (QQuickPath, NoneType)):
      raise TypeException('path', value, QQuickPath, NoneType)
    #  writes the data member QQuickPath * QQuickPathAnimationPrivate::path
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate4path',
        self._addressOf(value),
    )

  @target.SET
  def _setTarget(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickPathAnimationPrivate::target'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('target', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickPathAnimationPrivate::target
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate6target',
        self._addressOf(value),
    )

  @orientation.SET
  def _setOrientation(self, value: QQuickPathAnimation.Orientation) -> None:
    """
    Writes Qt's data member 'QQuickPathAnimation::Orientation
    QQuickPathAnimationPrivate::orientation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickPathAnimation.Orientation):
      raise TypeException(
          'orientation', value, QQuickPathAnimation.Orientation)
    #  writes the data member QQuickPathAnimation::Orientation
    #      QQuickPathAnimationPrivate::orientation
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate11orientation', value.value,
    )

  @anchorPoint.SET
  def _setAnchorPoint(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickPathAnimationPrivate::anchorPoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('anchorPoint', value, QPointF)
    #  writes the data member QPointF QQuickPathAnimationPrivate::anchorPoint
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate11anchorPoint',
        self._valueOf(value, 'QPointF'),
    )

  @entryDuration.SET
  def _setEntryDuration(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal
    QQuickPathAnimationPrivate::entryDuration'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('entryDuration', value, int, float)
    #  writes the data member qreal QQuickPathAnimationPrivate::entryDuration
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate13entryDuration', value,
    )

  @exitDuration.SET
  def _setExitDuration(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickPathAnimationPrivate::exitDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('exitDuration', value, int, float)
    #  writes the data member qreal QQuickPathAnimationPrivate::exitDuration
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate12exitDuration', value,
    )

  @duration.SET
  def _setDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickPathAnimationPrivate::duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('duration', value, int)
    #  writes the data member int QQuickPathAnimationPrivate::duration
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate8duration', value,
    )

  @easingCurve.SET
  def _setEasingCurve(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    QQuickPathAnimationPrivate::easingCurve'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('easingCurve', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      QQuickPathAnimationPrivate::easingCurve
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate11easingCurve',
        self._valueOf(value),
    )

  @activeAnimations.SET
  def _setActiveAnimations(
      self,
      value: QHash[QQuickItem, QQuickPathAnimationAnimator],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QQuickItem *, QQuickPathAnimationAnimator
    *> QQuickPathAnimationPrivate::activeAnimations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickPathAnimationAnimator
    if isinstance(value, (list, tuple)):
      value = QHash[QQuickItem, QQuickPathAnimationAnimator](value)
    if not isinstance(value, QHash[QQuickItem, QQuickPathAnimationAnimator]):
      raise TypeException(
          'activeAnimations', value, QHash[QQuickItem, QQuickPathAnimationAnimator])
    #  writes the data member QHash<QQuickItem *, QQuickPathAnimationAnimator
    #      *> QQuickPathAnimationPrivate::activeAnimations
    self.uglySide.call(
        'ritual_set_26QQuickPathAnimationPrivate16activeAnimations',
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
    'QQuickPathAnimationPrivate::QQuickPathAnimationPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanimationprivate.html
    """
    #  QQuickPathAnimationPrivate::QQuickPathAnimationPrivate()
    self._noteCreation(QQuickPathAnimationPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickPathAnimationPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickPathAnimation]:
    """
    Calls Qt's 'QQuickPathAnimation *QQuickPathAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickpathanimationprivate.html#q_func

    Returns
    -------

    Optional[QQuickPathAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPathAnimation *QQuickPathAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QQuickPathAnimationPrivate6q_funcEv',
    )
    return QQuickPathAnimation._cuteAt(address)
