"""
Qt3DAnimation::QAnimationGroupPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationgroup_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAnimationGroupPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAnimationGroupPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationGroupPrivate: a plain Python
  object standing in front of one C++ Qt3DAnimation::QAnimationGroupPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DAnimation::QAnimationGroupPrivate is built on Qt's QObjectPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAnimationGroupPrivate that has a
  ritual and that Python can call so far, 2 names in all: 'updatePosition',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DAnimation::QAnimationGroupPrivate that Python can read
  are attributes, 4 in all: 'm_name', 'm_animations', 'm_position',
  'm_duration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAnimationGroup
    *Qt3DAnimation::QAnimationGroupPrivate::q_func() const': takes in Python
    what 'QAnimationGroup *Qt3DAnimation::QAnimationGroupPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationGroupPrivate is created at the first
    use, not by 'Qt3DAnimation::QAnimationGroupPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAnimationGroupPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAnimationGroupPrivate'

  #  A C++ Qt3DAnimation::QAnimationGroupPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAnimationGroupPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAnimationGroupPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_name = Field()
  m_animations = Field()
  m_position = Field()
  m_duration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QAnimationGroupPrivate::m_name'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QAnimationGroupPrivate::m_name
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QAnimationGroupPrivate6m_name',
    )

  @m_animations.GET
  def _getM_animations(self) -> QList[Qt3DAnimation.QAbstractAnimation]:
    """
    Reads Qt's data member 'QList<Qt3DAnimation::QAbstractAnimation *>
    Qt3DAnimation::QAnimationGroupPrivate::m_animations' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DAnimation::QAnimationGroupPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<Qt3DAnimation::QAbstractAnimation *>
    #      Qt3DAnimation::QAnimationGroupPrivate::m_animations
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QAnimationGroupPrivate12m_animations',
    )
    return QList[Qt3DAnimation.QAbstractAnimation]._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAnimationGroupPrivate::m_position'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAnimationGroupPrivate::m_position
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QAnimationGroupPrivate10m_position',
    )

  @m_duration.GET
  def _getM_duration(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAnimationGroupPrivate::m_duration'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAnimationGroupPrivate::m_duration
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation22QAnimationGroupPrivate10m_duration',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QAnimationGroupPrivate::m_name'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QAnimationGroupPrivate::m_name
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QAnimationGroupPrivate6m_name', value,
    )

  @m_animations.SET
  def _setM_animations(
      self,
      value: QList[Qt3DAnimation.QAbstractAnimation],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DAnimation::QAbstractAnimation *>
    Qt3DAnimation::QAnimationGroupPrivate::m_animations'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.QAbstractAnimation](value)
    if not isinstance(value, QList[Qt3DAnimation.QAbstractAnimation]):
      raise TypeException(
          'm_animations', value, QList[Qt3DAnimation.QAbstractAnimation])
    #  writes the data member QList<Qt3DAnimation::QAbstractAnimation *>
    #      Qt3DAnimation::QAnimationGroupPrivate::m_animations
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QAnimationGroupPrivate12m_animations',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAnimationGroupPrivate::m_position'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_position', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAnimationGroupPrivate::m_position
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QAnimationGroupPrivate10m_position',
        value,
    )

  @m_duration.SET
  def _setM_duration(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAnimationGroupPrivate::m_duration'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_duration', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAnimationGroupPrivate::m_duration
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation22QAnimationGroupPrivate10m_duration',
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::QAnimationGroupPrivate::QAnimationGroupPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationgroupprivate.html
    """
    #  Qt3DAnimation::QAnimationGroupPrivate::QAnimationGroupPrivate()
    self._noteCreation(QAnimationGroupPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation22QAnimationGroupPrivateC1Ev',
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

  @overload(float)
  def updatePosition(self, position: float) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QAnimationGroupPrivate::updatePosition(float position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationgroupprivate.html

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  void Qt3DAnimation::QAnimationGroupPrivate::updatePosition(float
    #      position)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation22QAnimationGroupPrivate14updatePositionEf',
        position,
    )

  def q_func(self) -> Optional[Qt3DAnimation.QAnimationGroup]:
    """
    Calls Qt's 'QAnimationGroup
    *Qt3DAnimation::QAnimationGroupPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationgroupprivate.html#q_func

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationGroup *Qt3DAnimation::QAnimationGroupPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation22QAnimationGroupPrivate6q_funcEv',
    )
    return Qt3DAnimation.QAnimationGroup._cuteAt(address)
