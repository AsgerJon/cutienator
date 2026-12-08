"""
QQuickAnchorAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickAnchorAnimationPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QQuickAbstractAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickAnchorAnimation


class QQuickAnchorAnimationPrivate(QQuickAbstractAnimationPrivate):
  """
  The cute side of Qt's QQuickAnchorAnimationPrivate: a plain Python object
  standing in front of one C++ QQuickAnchorAnimationPrivate.

  It is built on the cute 'QQuickAbstractAnimationPrivate', as Qt's
  QQuickAnchorAnimationPrivate is built on Qt's
  QQuickAbstractAnimationPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAnchorAnimationPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickAnchorAnimationPrivate that Python can read are attributes, 4 in all:
  'interpolator', 'duration', 'easing', 'targets'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickAnchorAnimation *QQuickAnchorAnimationPrivate::q_func()
    const': takes in Python what 'QQuickAnchorAnimation
    *QQuickAnchorAnimationPrivate::q_func()' takes.
  - Qt's 'writes the data member QVariantAnimation::Interpolator
    QQuickAnchorAnimationPrivate::interpolator': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQuickAnchorAnimationPrivate is created at the first use, not by
    'QQuickAnchorAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAnchorAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnchorAnimationPrivate'

  #  A C++ QQuickAnchorAnimationPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnchorAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnchorAnimationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  interpolator = Field()
  duration = Field()
  easing = Field()
  targets = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @interpolator.GET
  def _getInterpolator(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVariantAnimation::Interpolator
    QQuickAnchorAnimationPrivate::interpolator'.
    """
    #  reads the data member QVariantAnimation::Interpolator
    #      QQuickAnchorAnimationPrivate::interpolator
    return self.uglySide.call(
        'ritual_get_28QQuickAnchorAnimationPrivate12interpolator',
    )

  @duration.GET
  def _getDuration(self) -> int:
    """
    Reads Qt's data member 'int QQuickAnchorAnimationPrivate::duration'.
    """
    #  reads the data member int QQuickAnchorAnimationPrivate::duration
    return self.uglySide.call(
        'ritual_get_28QQuickAnchorAnimationPrivate8duration',
    )

  @easing.GET
  def _getEasing(self) -> QEasingCurve:
    """
    Reads Qt's data member 'QEasingCurve
    QQuickAnchorAnimationPrivate::easing' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickAnchorAnimationPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QEasingCurve
    #      QQuickAnchorAnimationPrivate::easing
    address = self.uglySide.call(
        'ritual_get_28QQuickAnchorAnimationPrivate6easing',
    )
    from ..QtCore import QEasingCurve
    return QEasingCurve._cuteInside(address, self)

  @targets.GET
  def _getTargets(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickAnchorAnimationPrivate::targets' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickAnchorAnimationPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickAnchorAnimationPrivate::targets
    address = self.uglySide.call(
        'ritual_get_28QQuickAnchorAnimationPrivate7targets',
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @duration.SET
  def _setDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickAnchorAnimationPrivate::duration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('duration', value, int)
    #  writes the data member int QQuickAnchorAnimationPrivate::duration
    self.uglySide.call(
        'ritual_set_28QQuickAnchorAnimationPrivate8duration', value,
    )

  @easing.SET
  def _setEasing(self, value: QEasingCurve) -> None:
    """
    Writes Qt's data member 'QEasingCurve
    QQuickAnchorAnimationPrivate::easing'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtCore import QEasingCurve
    if not isinstance(value, QEasingCurve):
      raise TypeException('easing', value, QEasingCurve)
    #  writes the data member QEasingCurve
    #      QQuickAnchorAnimationPrivate::easing
    self.uglySide.call(
        'ritual_set_28QQuickAnchorAnimationPrivate6easing',
        self._valueOf(value),
    )

  @targets.SET
  def _setTargets(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickAnchorAnimationPrivate::targets'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('targets', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickAnchorAnimationPrivate::targets
    self.uglySide.call(
        'ritual_set_28QQuickAnchorAnimationPrivate7targets',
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
    'QQuickAnchorAnimationPrivate::QQuickAnchorAnimationPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchoranimationprivate.html
    """
    #  QQuickAnchorAnimationPrivate::QQuickAnchorAnimationPrivate()
    self._noteCreation(
        QQuickAnchorAnimationPrivate, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN28QQuickAnchorAnimationPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickAnchorAnimation]:
    """
    Calls Qt's 'QQuickAnchorAnimation
    *QQuickAnchorAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanchoranimationprivate.html#q_func

    Returns
    -------

    Optional[QQuickAnchorAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnchorAnimation *QQuickAnchorAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN28QQuickAnchorAnimationPrivate6q_funcEv',
    )
    from . import QQuickAnchorAnimation
    return QQuickAnchorAnimation._cuteAt(address)
