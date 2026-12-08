"""
QQuickRotationAnimatorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimator_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickRotationAnimatorPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQuickAnimatorPrivate, QQuickRotationAnimator


class QQuickRotationAnimatorPrivate(QQuickAnimatorPrivate):
  """
  The cute side of Qt's QQuickRotationAnimatorPrivate: a plain Python object
  standing in front of one C++ QQuickRotationAnimatorPrivate.

  It is built on the cute 'QQuickAnimatorPrivate', as Qt's
  QQuickRotationAnimatorPrivate is built on Qt's QQuickAnimatorPrivate, and
  has everything that class has.

  What exists
  -----------

  No function of Qt's QQuickRotationAnimatorPrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQuickRotationAnimatorPrivate that Python can read are attributes, 1 in
  all: 'direction'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickRotationAnimatorPrivate is created at the first use, not by
    'QQuickRotationAnimatorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickRotationAnimatorPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRotationAnimatorPrivate'

  #  A C++ QQuickRotationAnimatorPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRotationAnimatorPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickRotationAnimatorPrivate, each read and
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
  def _getDirection(self) -> QQuickRotationAnimator.RotationDirection:
    """
    Reads Qt's data member 'QQuickRotationAnimator::RotationDirection
    QQuickRotationAnimatorPrivate::direction'.
    """
    #  reads the data member QQuickRotationAnimator::RotationDirection
    #      QQuickRotationAnimatorPrivate::direction
    return QQuickRotationAnimator.RotationDirection(self.uglySide.call(
        'ritual_get_29QQuickRotationAnimatorPrivate9direction',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @direction.SET
  def _setDirection(
      self,
      value: QQuickRotationAnimator.RotationDirection,
  ) -> None:
    """
    Writes Qt's data member 'QQuickRotationAnimator::RotationDirection
    QQuickRotationAnimatorPrivate::direction'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickRotationAnimator.RotationDirection):
      raise TypeException(
          'direction', value, QQuickRotationAnimator.RotationDirection)
    #  writes the data member QQuickRotationAnimator::RotationDirection
    #      QQuickRotationAnimatorPrivate::direction
    self.uglySide.call(
        'ritual_set_29QQuickRotationAnimatorPrivate9direction', value.value,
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
    'QQuickRotationAnimatorPrivate::QQuickRotationAnimatorPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrotationanimatorprivate.html
    """
    #  QQuickRotationAnimatorPrivate::QQuickRotationAnimatorPrivate()
    self._noteCreation(
        QQuickRotationAnimatorPrivate, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN29QQuickRotationAnimatorPrivateC1Ev',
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
