"""
Qt3DAnimation::QAbstractAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractanimation_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAbstractAnimationPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAbstractAnimationPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAbstractAnimationPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAbstractAnimationPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DAnimation::QAbstractAnimationPrivate is built on Qt's QObjectPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAbstractAnimationPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DAnimation::QAbstractAnimationPrivate that Python can read are
  attributes, 4 in all: 'm_animationName', 'm_animationType', 'm_position',
  'm_duration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractAnimation
    *Qt3DAnimation::QAbstractAnimationPrivate::q_func() const': takes in
    Python what 'QAbstractAnimation
    *Qt3DAnimation::QAbstractAnimationPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAbstractAnimationPrivate is created at the first
    use, not by 'Qt3DAnimation::QAbstractAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAbstractAnimationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAbstractAnimationPrivate'

  #  What C++ makes a Qt3DAnimation::QAbstractAnimationPrivate of, unasked,
  #  where a Qt3DAnimation::QAbstractAnimationPrivate is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a Qt3DAnimation::QAbstractAnimationPrivate is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DAnimation.QAbstractAnimation.AnimationType',)

  #  A C++ Qt3DAnimation::QAbstractAnimationPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAbstractAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAbstractAnimationPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_animationName = Field()
  m_animationType = Field()
  m_position = Field()
  m_duration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animationName.GET
  def _getM_animationName(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QAbstractAnimationPrivate::m_animationName'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_animationName
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractAnimationPrivate15m_animation'
        'Name',
    )

  @m_animationType.GET
  def _getM_animationType(
      self,
  ) -> Qt3DAnimation.QAbstractAnimation.AnimationType:
    """
    Reads Qt's data member 'Qt3DAnimation::QAbstractAnimation::AnimationType
    Qt3DAnimation::QAbstractAnimationPrivate::m_animationType'.
    """
    #  reads the data member QAbstractAnimation::AnimationType
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_animationType
    return Qt3DAnimation.QAbstractAnimation.AnimationType(self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractAnimationPrivate15m_animation'
        'Type',
    ))

  @m_position.GET
  def _getM_position(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAbstractAnimationPrivate::m_position'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_position
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractAnimationPrivate10m_position',
    )

  @m_duration.GET
  def _getM_duration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAbstractAnimationPrivate::m_duration'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_duration
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation25QAbstractAnimationPrivate10m_duration',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animationName.SET
  def _setM_animationName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QAbstractAnimationPrivate::m_animationName'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_animationName', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_animationName
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractAnimationPrivate15m_animation'
        'Name',
        value,
    )

  @m_animationType.SET
  def _setM_animationType(
      self,
      value: Qt3DAnimation.QAbstractAnimation.AnimationType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::QAbstractAnimation::AnimationType
    Qt3DAnimation::QAbstractAnimationPrivate::m_animationType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DAnimation.QAbstractAnimation.AnimationType):
      raise TypeException(
          'm_animationType', value, Qt3DAnimation.QAbstractAnimation.AnimationType)
    #  writes the data member QAbstractAnimation::AnimationType
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_animationType
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractAnimationPrivate15m_animation'
        'Type',
        value.value,
    )

  @m_position.SET
  def _setM_position(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAbstractAnimationPrivate::m_position'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_position', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_position
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractAnimationPrivate10m_position',
        value,
    )

  @m_duration.SET
  def _setM_duration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAbstractAnimationPrivate::m_duration'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_duration', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAbstractAnimationPrivate::m_duration
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation25QAbstractAnimationPrivate10m_duration',
        value,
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

  @overload(Qt3DAnimation.QAbstractAnimation.AnimationType)
  def __init__(
      self,
      type: Qt3DAnimation.QAbstractAnimation.AnimationType,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAbstractAnimationPrivate::QAbstractAnimationPrivate(
    QAbstractAnimation::AnimationType type)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractanimationprivate.html

    Parameters
    ----------

    type : Qt3DAnimation.QAbstractAnimation.AnimationType
      Passed on as its number.
    """
    #  Qt3DAnimation::QAbstractAnimationPrivate::
    #      QAbstractAnimationPrivate(QAbstractAnimation::AnimationType type)
    self._noteCreation(QAbstractAnimationPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation25QAbstractAnimationPrivateC1ENS_18QAbstra'
        'ctAnimation13AnimationTypeE',
        type.value,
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

  def q_func(self) -> Optional[Qt3DAnimation.QAbstractAnimation]:
    """
    Calls Qt's 'QAbstractAnimation
    *Qt3DAnimation::QAbstractAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qabstractanimationprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QAbstractAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractAnimation *Qt3DAnimation::QAbstractAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation25QAbstractAnimationPrivate6q_funcEv',
    )
    return Qt3DAnimation.QAbstractAnimation._cuteAt(address)
