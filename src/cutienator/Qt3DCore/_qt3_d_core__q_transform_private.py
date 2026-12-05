"""
Qt3DCore::QTransformPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qtransform_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QTransformPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QMatrix4x4
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMatrix4x4 = WAIT['QMatrix4x4']


class QTransformPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DCore::QTransformPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QTransformPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DCore::QTransformPrivate is built on Qt's Qt3DCore::QComponentPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QTransformPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'q_func', 'setWorldMatrix',
  'update'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DCore::QTransformPrivate that Python can read are
  attributes, 8 in all: 'm_rotation', 'm_scale', 'm_translation',
  'm_eulerRotationAngles', 'm_matrix', 'm_matrixDirty', 'm_worldMatrix',
  'm_dirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTransform *Qt3DCore::QTransformPrivate::q_func() const':
    takes in Python what 'QTransform *Qt3DCore::QTransformPrivate::q_func()'
    takes.
  - Qt's 'Qt3DCore::QTransformPrivate::~QTransformPrivate()': the destructor:
    Python never removes a C++ Qt3DCore::QTransformPrivate.

  What to expect
  --------------

  - The C++ Qt3DCore::QTransformPrivate is created at the first use, not by
    'Qt3DCore::QTransformPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QTransformPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QTransformPrivate'

  #  A C++ Qt3DCore::QTransformPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QTransformPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QTransformPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rotation = Field()
  m_scale = Field()
  m_translation = Field()
  m_eulerRotationAngles = Field()
  m_matrix = Field()
  m_matrixDirty = Field()
  m_worldMatrix = Field()
  m_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rotation.GET
  def _getM_rotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Qt3DCore::QTransformPrivate::m_rotation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DCore::QTransformPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QQuaternion
    #      Qt3DCore::QTransformPrivate::m_rotation
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate10m_rotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_scale.GET
  def _getM_scale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DCore::QTransformPrivate::m_scale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QTransformPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QVector3D Qt3DCore::QTransformPrivate::m_scale
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate7m_scale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_translation.GET
  def _getM_translation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QTransformPrivate::m_translation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QTransformPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QTransformPrivate::m_translation
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate13m_translation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_eulerRotationAngles.GET
  def _getM_eulerRotationAngles(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DCore::QTransformPrivate::m_eulerRotationAngles' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DCore::QTransformPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DCore::QTransformPrivate::m_eulerRotationAngles
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate21m_eulerRotationAngles',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_matrix.GET
  def _getM_matrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 Qt3DCore::QTransformPrivate::m_matrix'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::QTransformPrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QMatrix4x4 Qt3DCore::QTransformPrivate::m_matrix
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate8m_matrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_matrixDirty.GET
  def _getM_matrixDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::QTransformPrivate::m_matrixDirty'.
    """
    #  reads the data member bool Qt3DCore::QTransformPrivate::m_matrixDirty
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate13m_matrixDirty',
    )

  @m_worldMatrix.GET
  def _getM_worldMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4
    Qt3DCore::QTransformPrivate::m_worldMatrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DCore::QTransformPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QMatrix4x4
    #      Qt3DCore::QTransformPrivate::m_worldMatrix
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate13m_worldMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::QTransformPrivate::m_dirty'.
    """
    #  reads the data member bool Qt3DCore::QTransformPrivate::m_dirty
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QTransformPrivate7m_dirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rotation.SET
  def _setM_rotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Qt3DCore::QTransformPrivate::m_rotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_rotation', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Qt3DCore::QTransformPrivate::m_rotation
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate10m_rotation',
        self._valueOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D Qt3DCore::QTransformPrivate::m_scale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scale', value, QVector3D)
    #  writes the data member QVector3D Qt3DCore::QTransformPrivate::m_scale
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate7m_scale',
        self._valueOf(value),
    )

  @m_translation.SET
  def _setM_translation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QTransformPrivate::m_translation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_translation', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QTransformPrivate::m_translation
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate13m_translation',
        self._valueOf(value),
    )

  @m_eulerRotationAngles.SET
  def _setM_eulerRotationAngles(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DCore::QTransformPrivate::m_eulerRotationAngles'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_eulerRotationAngles', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DCore::QTransformPrivate::m_eulerRotationAngles
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate21m_eulerRotationAngles',
        self._valueOf(value),
    )

  @m_matrix.SET
  def _setM_matrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DCore::QTransformPrivate::m_matrix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_matrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DCore::QTransformPrivate::m_matrix
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate8m_matrix',
        self._valueOf(value),
    )

  @m_matrixDirty.SET
  def _setM_matrixDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QTransformPrivate::m_matrixDirty'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_matrixDirty', value, bool)
    #  writes the data member bool Qt3DCore::QTransformPrivate::m_matrixDirty
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate13m_matrixDirty', value,
    )

  @m_worldMatrix.SET
  def _setM_worldMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4
    Qt3DCore::QTransformPrivate::m_worldMatrix'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_worldMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4
    #      Qt3DCore::QTransformPrivate::m_worldMatrix
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate13m_worldMatrix',
        self._valueOf(value),
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::QTransformPrivate::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool Qt3DCore::QTransformPrivate::m_dirty
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QTransformPrivate7m_dirty', value,
    )

  @overload(QMatrix4x4)
  def setWorldMatrix(self, worldMatrix: QMatrix4x4) -> None:
    """
    Calls Qt's 'void Qt3DCore::QTransformPrivate::setWorldMatrix(const
    QMatrix4x4 &worldMatrix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtransformprivate.html#setWorldMatrix

    Parameters
    ----------

    worldMatrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.
    """
    #  void Qt3DCore::QTransformPrivate::setWorldMatrix(const QMatrix4x4
    #      &worldMatrix)
    self.uglySide.call(
        'ritual_ZN8Qt3DCore17QTransformPrivate14setWorldMatrixERK10QMatrix4'
        'x4',
        self._valueOf(worldMatrix),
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
    'Qt3DCore::QTransformPrivate::QTransformPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtransformprivate.html#QTransformPrivate
    """
    #  Qt3DCore::QTransformPrivate::QTransformPrivate()
    self._noteCreation(QTransformPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore17QTransformPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QTransform]:
    """
    Calls Qt's 'QTransform *Qt3DCore::QTransformPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtransformprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QTransform]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTransform *Qt3DCore::QTransformPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore17QTransformPrivate6q_funcEv',
    )
    return Qt3DCore.QTransform._cuteAt(address)

  def update(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QTransformPrivate::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qtransformprivate.html#update
    """
    #  void Qt3DCore::QTransformPrivate::update()
    ritual = 'ritual_ZN8Qt3DCore17QTransformPrivate6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore17QTransformPrivate6updateEv'
    self.uglySide.call(ritual)
