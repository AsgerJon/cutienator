"""
Qt3DAnimation::QAnimationControllerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationcontroller_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::QAnimationControllerPrivate to be private: it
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
from ..QtCore import QList, QObjectPrivate
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAnimationControllerPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DAnimation::QAnimationControllerPrivate: a plain
  Python object standing in front of one C++
  Qt3DAnimation::QAnimationControllerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DAnimation::QAnimationControllerPrivate is built on Qt's QObjectPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DAnimation::QAnimationControllerPrivate that has
  a ritual and that Python can call so far, 6 names in all: 'updatePosition',
  'extractAnimations', 'clearAnimations', 'findGroup', 'scaledPosition',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DAnimation::QAnimationControllerPrivate that Python can
  read are attributes, 9 in all: 'm_name', 'm_activeAnimationGroup',
  'm_animationGroups', 'm_position', 'm_scaledPosition', 'm_positionScale',
  'm_positionOffset', 'm_entity', 'm_recursive'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAnimationController
    *Qt3DAnimation::QAnimationControllerPrivate::q_func() const': takes in
    Python what 'QAnimationController
    *Qt3DAnimation::QAnimationControllerPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DAnimation::QAnimationControllerPrivate is created at the
    first use, not by 'Qt3DAnimation::QAnimationControllerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DAnimation::QAnimationControllerPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::QAnimationControllerPrivate'

  #  A C++ Qt3DAnimation::QAnimationControllerPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DAnimation_QAnimationControllerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::QAnimationControllerPrivate,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_name = Field()
  m_activeAnimationGroup = Field()
  m_animationGroups = Field()
  m_position = Field()
  m_scaledPosition = Field()
  m_positionScale = Field()
  m_positionOffset = Field()
  m_entity = Field()
  m_recursive = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DAnimation::QAnimationControllerPrivate::m_name'.
    """
    #  reads the data member QString
    #      Qt3DAnimation::QAnimationControllerPrivate::m_name
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate6m_name',
    )

  @m_activeAnimationGroup.GET
  def _getM_activeAnimationGroup(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DAnimation::QAnimationControllerPrivate::m_activeAnimationGroup'.
    """
    #  reads the data member int
    #      Qt3DAnimation::QAnimationControllerPrivate::m_activeAnimationGroup
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate22m_activeA'
        'nimationGroup',
    )

  @m_animationGroups.GET
  def _getM_animationGroups(self) -> QList[Qt3DAnimation.QAnimationGroup]:
    """
    Reads Qt's data member 'QList<Qt3DAnimation::QAnimationGroup *>
    Qt3DAnimation::QAnimationControllerPrivate::m_animationGroups' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Qt3DAnimation::QAnimationControllerPrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QList<QAnimationGroup *>
    #      Qt3DAnimation::QAnimationControllerPrivate::m_animationGroups
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate17m_animati'
        'onGroups',
    )
    return QList[Qt3DAnimation.QAnimationGroup]._cuteInside(address, self)

  @m_position.GET
  def _getM_position(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_position'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_position
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate10m_positio'
        'n',
    )

  @m_scaledPosition.GET
  def _getM_scaledPosition(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_scaledPosition'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_scaledPosition
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate16m_scaledP'
        'osition',
    )

  @m_positionScale.GET
  def _getM_positionScale(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_positionScale'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_positionScale
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate15m_positio'
        'nScale',
    )

  @m_positionOffset.GET
  def _getM_positionOffset(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_positionOffset'.
    """
    #  reads the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_positionOffset
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate16m_positio'
        'nOffset',
    )

  @m_entity.GET
  def _getM_entity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DAnimation::QAnimationControllerPrivate::m_entity'.
    """
    #  reads the data member Qt3DCore::QEntity *
    #      Qt3DAnimation::QAnimationControllerPrivate::m_entity
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate8m_entity',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_recursive.GET
  def _getM_recursive(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DAnimation::QAnimationControllerPrivate::m_recursive'.
    """
    #  reads the data member bool
    #      Qt3DAnimation::QAnimationControllerPrivate::m_recursive
    return self.uglySide.call(
        'ritual_get_13Qt3DAnimation27QAnimationControllerPrivate11m_recursi'
        've',
    )

  @overload(float)
  def scaledPosition(self, position: float) -> float:
    """
    Calls Qt's 'float
    Qt3DAnimation::QAnimationControllerPrivate::scaledPosition(float
    position) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcontrollerprivate.html

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  float Qt3DAnimation::QAnimationControllerPrivate::scaledPosition(float
    #      position) const
    return self.uglySide.call(
        'ritual_ZNK13Qt3DAnimation27QAnimationControllerPrivate14scaledPosi'
        'tionEf',
        position,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DAnimation::QAnimationControllerPrivate::m_name'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString
    #      Qt3DAnimation::QAnimationControllerPrivate::m_name
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate6m_name',
        value,
    )

  @m_activeAnimationGroup.SET
  def _setM_activeAnimationGroup(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DAnimation::QAnimationControllerPrivate::m_activeAnimationGroup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_activeAnimationGroup', value, int)
    #  writes the data member int
    #      Qt3DAnimation::QAnimationControllerPrivate::m_activeAnimationGroup
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate22m_activeA'
        'nimationGroup',
        value,
    )

  @m_animationGroups.SET
  def _setM_animationGroups(
      self,
      value: QList[Qt3DAnimation.QAnimationGroup],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DAnimation::QAnimationGroup *>
    Qt3DAnimation::QAnimationControllerPrivate::m_animationGroups'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DAnimation.QAnimationGroup](value)
    if not isinstance(value, QList[Qt3DAnimation.QAnimationGroup]):
      raise TypeException(
          'm_animationGroups', value, QList[Qt3DAnimation.QAnimationGroup])
    #  writes the data member QList<QAnimationGroup *>
    #      Qt3DAnimation::QAnimationControllerPrivate::m_animationGroups
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate17m_animati'
        'onGroups',
        self._valueOf(value),
    )

  @m_position.SET
  def _setM_position(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_position'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_position', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_position
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate10m_positio'
        'n',
        value,
    )

  @m_scaledPosition.SET
  def _setM_scaledPosition(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_scaledPosition'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_scaledPosition', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_scaledPosition
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate16m_scaledP'
        'osition',
        value,
    )

  @m_positionScale.SET
  def _setM_positionScale(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_positionScale'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_positionScale', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_positionScale
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate15m_positio'
        'nScale',
        value,
    )

  @m_positionOffset.SET
  def _setM_positionOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DAnimation::QAnimationControllerPrivate::m_positionOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_positionOffset', value, int, float)
    #  writes the data member float
    #      Qt3DAnimation::QAnimationControllerPrivate::m_positionOffset
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate16m_positio'
        'nOffset',
        value,
    )

  @m_entity.SET
  def _setM_entity(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DAnimation::QAnimationControllerPrivate::m_entity'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_entity', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member Qt3DCore::QEntity *
    #      Qt3DAnimation::QAnimationControllerPrivate::m_entity
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate8m_entity',
        self._addressOf(value),
    )

  @m_recursive.SET
  def _setM_recursive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DAnimation::QAnimationControllerPrivate::m_recursive'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_recursive', value, bool)
    #  writes the data member bool
    #      Qt3DAnimation::QAnimationControllerPrivate::m_recursive
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation27QAnimationControllerPrivate11m_recursi'
        've',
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
    'Qt3DAnimation::QAnimationControllerPrivate::QAnimationControllerPrivate(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcontrollerprivate.html
    """
    #  Qt3DAnimation::QAnimationControllerPrivate::
    #      QAnimationControllerPrivate()
    self._noteCreation(QAnimationControllerPrivate, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation27QAnimationControllerPrivateC1Ev',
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
    Qt3DAnimation::QAnimationControllerPrivate::updatePosition(float
    position)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcontrollerprivate.html

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  void Qt3DAnimation::QAnimationControllerPrivate::updatePosition(float
    #      position)
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate14updatePosit'
        'ionEf',
        position,
    )

  def extractAnimations(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QAnimationControllerPrivate::extractAnimations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcontrollerprivate.html
    """
    #  void Qt3DAnimation::QAnimationControllerPrivate::extractAnimations()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate17extractAnim'
        'ationsEv',
    )

  def clearAnimations(self) -> None:
    """
    Calls Qt's 'void
    Qt3DAnimation::QAnimationControllerPrivate::clearAnimations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcontrollerprivate.html
    """
    #  void Qt3DAnimation::QAnimationControllerPrivate::clearAnimations()
    self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate15clearAnimat'
        'ionsEv',
    )

  @overload(str)
  def findGroup(self, name: str) -> Optional[Qt3DAnimation.QAnimationGroup]:
    """
    Calls Qt's 'QAnimationGroup
    *Qt3DAnimation::QAnimationControllerPrivate::findGroup(const QString
    &name)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcontrollerprivate.html

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationGroup
    #      *Qt3DAnimation::QAnimationControllerPrivate::findGroup(const
    #      QString &name)
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate9findGroupERK'
        '7QString',
        name,
    )
    return Qt3DAnimation.QAnimationGroup._cuteAt(address)

  def q_func(self) -> Optional[Qt3DAnimation.QAnimationController]:
    """
    Calls Qt's 'QAnimationController
    *Qt3DAnimation::QAnimationControllerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-qanimationcontrollerprivate.html

    Returns
    -------

    Optional[Qt3DAnimation.QAnimationController]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAnimationController
    #      *Qt3DAnimation::QAnimationControllerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate6q_funcEv',
    )
    return Qt3DAnimation.QAnimationController._cuteAt(address)
