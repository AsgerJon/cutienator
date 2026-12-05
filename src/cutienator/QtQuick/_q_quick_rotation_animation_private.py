"""
QQuickRotationAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickRotationAnimationPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickPropertyAnimationPrivate, QQuickRotationAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QQuickRotationAnimationPrivate(QQuickPropertyAnimationPrivate):
  """
  The cute side of Qt's QQuickRotationAnimationPrivate: a plain Python object
  standing in front of one C++ QQuickRotationAnimationPrivate.

  It is built on the cute 'QQuickPropertyAnimationPrivate', as Qt's
  QQuickRotationAnimationPrivate is built on Qt's
  QQuickPropertyAnimationPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickRotationAnimationPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickRotationAnimationPrivate that Python can read are attributes, 1 in
  all: 'direction'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickRotationAnimation
    *QQuickRotationAnimationPrivate::q_func() const': takes in Python what
    'QQuickRotationAnimation *QQuickRotationAnimationPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQuickRotationAnimationPrivate is created at the first use, not
    by 'QQuickRotationAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRotationAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRotationAnimationPrivate'

  #  A C++ QQuickRotationAnimationPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRotationAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRotationAnimationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  direction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @direction.GET
  def _getDirection(self) -> QQuickRotationAnimation.RotationDirection:
    """
    Reads Qt's data member 'QQuickRotationAnimation::RotationDirection
    QQuickRotationAnimationPrivate::direction'.
    """
    #  reads the data member QQuickRotationAnimation::RotationDirection
    #      QQuickRotationAnimationPrivate::direction
    return QQuickRotationAnimation.RotationDirection(self.uglySide.call(
        'ritual_get_30QQuickRotationAnimationPrivate9direction',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @direction.SET
  def _setDirection(
      self,
      value: QQuickRotationAnimation.RotationDirection,
  ) -> None:
    """
    Writes Qt's data member 'QQuickRotationAnimation::RotationDirection
    QQuickRotationAnimationPrivate::direction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickRotationAnimation.RotationDirection):
      raise TypeException(
          'direction', value, QQuickRotationAnimation.RotationDirection)
    #  writes the data member QQuickRotationAnimation::RotationDirection
    #      QQuickRotationAnimationPrivate::direction
    self.uglySide.call(
        'ritual_set_30QQuickRotationAnimationPrivate9direction', value.value,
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
    'QQuickRotationAnimationPrivate::QQuickRotationAnimationPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrotationanimationprivate.html
    """
    #  QQuickRotationAnimationPrivate::QQuickRotationAnimationPrivate()
    self._noteCreation(
        QQuickRotationAnimationPrivate, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN30QQuickRotationAnimationPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickRotationAnimation]:
    """
    Calls Qt's 'QQuickRotationAnimation
    *QQuickRotationAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrotationanimationprivate.html#q_func

    Returns
    -------

    Optional[QQuickRotationAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickRotationAnimation *QQuickRotationAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QQuickRotationAnimationPrivate6q_funcEv',
    )
    return QQuickRotationAnimation._cuteAt(address)
