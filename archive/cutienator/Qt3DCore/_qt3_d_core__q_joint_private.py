"""
Qt3DCore::QJointPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qjoint_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means Qt3DCore::QJointPrivate to be private: it declares the class in a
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
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QJointPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DCore::QJointPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QJointPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DCore::QJointPrivate is built on Qt's Qt3DCore::QNodePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QJointPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QJointPrivate that Python can read are attributes, 7 in all:
  'm_inverseBindMatrix', 'm_childJoints', 'm_rotation', 'm_translation',
  'm_scale', 'm_name', 'm_eulerRotationAngles'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QJoint *Qt3DCore::QJointPrivate::q_func() const': takes in
    Python what 'QJoint *Qt3DCore::QJointPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QJointPrivate is created at the first use, not by
    'Qt3DCore::QJointPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QJointPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QJointPrivate'

  #  A C++ Qt3DCore::QJointPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QJointPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QJointPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_inverseBindMatrix = Field()
  m_childJoints = Field()
  m_rotation = Field()
  m_translation = Field()
  m_scale = Field()
  m_name = Field()
  m_eulerRotationAngles = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inverseBindMatrix.GET
  def _getM_inverseBindMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DCore::QJointPrivate::m_inverseBindMatrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QJointPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DCore::QJointPrivate::m_inverseBindMatrix
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore13QJointPrivate19m_inverseBindMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_childJoints.GET
  def _getM_childJoints(self) -> QList[Qt3DCore.QJoint]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QJoint *>
    Qt3DCore::QJointPrivate::m_childJoints' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QJointPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QJoint *>
    #      Qt3DCore::QJointPrivate::m_childJoints
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore13QJointPrivate13m_childJoints',
    )
    return QList[Qt3DCore.QJoint]._cuteInside(address, self)

  @m_rotation.GET
  def _getM_rotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion Qt3DCore::QJointPrivate::m_rotation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QJointPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QQuaternion Qt3DCore::QJointPrivate::m_rotation
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore13QJointPrivate10m_rotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_translation.GET
  def _getM_translation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::QJointPrivate::m_translation'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QJointPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::QJointPrivate::m_translation
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore13QJointPrivate13m_translation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_scale.GET
  def _getM_scale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::QJointPrivate::m_scale' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QJointPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::QJointPrivate::m_scale
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore13QJointPrivate7m_scale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DCore::QJointPrivate::m_name'.
    """
    #  reads the data member QString Qt3DCore::QJointPrivate::m_name
    return self.uglySide.call('ritual_get_8Qt3DCore13QJointPrivate6m_name')

  @m_eulerRotationAngles.GET
  def _getM_eulerRotationAngles(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QJointPrivate::m_eulerRotationAngles' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QJointPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QJointPrivate::m_eulerRotationAngles
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore13QJointPrivate21m_eulerRotationAngles',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inverseBindMatrix.SET
  def _setM_inverseBindMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DCore::QJointPrivate::m_inverseBindMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_inverseBindMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DCore::QJointPrivate::m_inverseBindMatrix
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QJointPrivate19m_inverseBindMatrix',
        self._valueOf(value),
    )

  @m_childJoints.SET
  def _setM_childJoints(self, value: QList[Qt3DCore.QJoint]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QJoint *>
    Qt3DCore::QJointPrivate::m_childJoints'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QJoint](value)
    if not isinstance(value, QList[Qt3DCore.QJoint]):
      raise TypeException('m_childJoints', value, QList[Qt3DCore.QJoint])
    #  writes the data member QList<QJoint *>
    #      Qt3DCore::QJointPrivate::m_childJoints
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QJointPrivate13m_childJoints',
        self._valueOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Qt3DCore::QJointPrivate::m_rotation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_rotation', value, QQuaternion)
    #  writes the data member QQuaternion Qt3DCore::QJointPrivate::m_rotation
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QJointPrivate10m_rotation',
        self._valueOf(value),
    )

  @m_translation.SET
  def _setM_translation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QJointPrivate::m_translation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_translation', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QJointPrivate::m_translation
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QJointPrivate13m_translation',
        self._valueOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Qt3DCore::QJointPrivate::m_scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scale', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::QJointPrivate::m_scale
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QJointPrivate7m_scale', self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DCore::QJointPrivate::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString Qt3DCore::QJointPrivate::m_name
    self.uglySide.call('ritual_set_8Qt3DCore13QJointPrivate6m_name', value)

  @m_eulerRotationAngles.SET
  def _setM_eulerRotationAngles(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QJointPrivate::m_eulerRotationAngles'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_eulerRotationAngles', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QJointPrivate::m_eulerRotationAngles
    self.uglySide.call(
        'ritual_set_8Qt3DCore13QJointPrivate21m_eulerRotationAngles',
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
    'Qt3DCore::QJointPrivate::QJointPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qjointprivate.html#QJointPrivate
    """
    #  Qt3DCore::QJointPrivate::QJointPrivate()
    self._noteCreation(QJointPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore13QJointPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QJoint]:
    """
    Calls Qt's 'QJoint *Qt3DCore::QJointPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qt3dcore-qjointprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QJoint]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QJoint *Qt3DCore::QJointPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore13QJointPrivate6q_funcEv',
    )
    return Qt3DCore.QJoint._cuteAt(address)
