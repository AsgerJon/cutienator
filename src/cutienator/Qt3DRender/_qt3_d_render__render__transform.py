"""
Qt3DRender::Render::Transform binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/transform_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::Transform to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtGui import QMatrix4x4, QQuaternion, QVector3D

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Transform(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::Transform: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Transform.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::Transform is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::Transform that has a ritual and
  that Python can call so far, 9 names in all: 'cleanup', 'transformMatrix',
  'hasViewMatrix', 'viewMatrix', 'scale', 'rotation', 'translation',
  'syncFromFrontEnd', 'updateMatrix'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's Qt3DRender::Render::Transform that
  Python can read are attributes, 6 in all: 'm_hasViewMatrix',
  'm_viewMatrix', 'm_transformMatrix', 'm_rotation', 'm_scale',
  'm_translation'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Transform is created at the first use, not by
    'Qt3DRender::Render::Transform(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::Transform.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Transform'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Transform, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_hasViewMatrix = Field()
  m_viewMatrix = Field()
  m_transformMatrix = Field()
  m_rotation = Field()
  m_scale = Field()
  m_translation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasViewMatrix.GET
  def _getM_hasViewMatrix(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Transform::m_hasViewMatrix'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Transform::m_hasViewMatrix
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Transform15m_hasViewMatrix',
    )

  @m_viewMatrix.GET
  def _getM_viewMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'Matrix4x4
    Qt3DRender::Render::Transform::m_viewMatrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Transform. It keeps this object alive while it is
    held.
    """
    #  reads the data member Matrix4x4
    #      Qt3DRender::Render::Transform::m_viewMatrix
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Transform12m_viewMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_transformMatrix.GET
  def _getM_transformMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'Matrix4x4
    Qt3DRender::Render::Transform::m_transformMatrix' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Transform. It keeps this object alive while it is
    held.
    """
    #  reads the data member Matrix4x4
    #      Qt3DRender::Render::Transform::m_transformMatrix
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Transform17m_transformMatrix',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @m_rotation.GET
  def _getM_rotation(self) -> QQuaternion:
    """
    Reads Qt's data member 'QQuaternion
    Qt3DRender::Render::Transform::m_rotation' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Render::Transform. It keeps this object alive while it is
    held.
    """
    #  reads the data member QQuaternion
    #      Qt3DRender::Render::Transform::m_rotation
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Transform10m_rotation',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteInside(address, self)

  @m_scale.GET
  def _getM_scale(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D Qt3DRender::Render::Transform::m_scale'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Render::Transform. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVector3D Qt3DRender::Render::Transform::m_scale
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Transform7m_scale',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_translation.GET
  def _getM_translation(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::Render::Transform::m_translation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Render::Transform. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::Render::Transform::m_translation
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Transform13m_translation',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  def transformMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'Matrix4x4 Qt3DRender::Render::Transform::transformMatrix()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#transformMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  Matrix4x4 Qt3DRender::Render::Transform::transformMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Transform15transformMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def hasViewMatrix(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::Transform::hasViewMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#hasViewMatrix
    """
    #  bool Qt3DRender::Render::Transform::hasViewMatrix() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Transform13hasViewMatrixEv',
    )

  def viewMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'const Matrix4x4 &Qt3DRender::Render::Transform::viewMatrix()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#viewMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  const Matrix4x4 &Qt3DRender::Render::Transform::viewMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Transform10viewMatrixEv',
    )
    from ..QtGui import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def scale(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D Qt3DRender::Render::Transform::scale() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#scale

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Qt3DRender::Render::Transform::scale() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Transform5scaleEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  def rotation(self) -> QQuaternion:
    """
    Calls Qt's 'QQuaternion Qt3DRender::Render::Transform::rotation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#rotation

    Returns
    -------

    QQuaternion
      A new cute QQuaternion around the copy Qt gave back. Python owns it.
    """
    #  QQuaternion Qt3DRender::Render::Transform::rotation() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Transform8rotationEv',
    )
    from ..QtGui import QQuaternion
    return QQuaternion._cuteOwning(address)

  def translation(self) -> QVector3D:
    """
    Calls Qt's 'QVector3D Qt3DRender::Render::Transform::translation()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#translation

    Returns
    -------

    QVector3D
      A new cute QVector3D around the copy Qt gave back. Python owns it.
    """
    #  QVector3D Qt3DRender::Render::Transform::translation() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Transform11translationEv',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasViewMatrix.SET
  def _setM_hasViewMatrix(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Transform::m_hasViewMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasViewMatrix', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Transform::m_hasViewMatrix
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Transform15m_hasViewMatrix', value,
    )

  @m_viewMatrix.SET
  def _setM_viewMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'Matrix4x4
    Qt3DRender::Render::Transform::m_viewMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_viewMatrix', value, QMatrix4x4)
    #  writes the data member Matrix4x4
    #      Qt3DRender::Render::Transform::m_viewMatrix
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Transform12m_viewMatrix',
        self._valueOf(value),
    )

  @m_transformMatrix.SET
  def _setM_transformMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'Matrix4x4
    Qt3DRender::Render::Transform::m_transformMatrix'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('m_transformMatrix', value, QMatrix4x4)
    #  writes the data member Matrix4x4
    #      Qt3DRender::Render::Transform::m_transformMatrix
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Transform17m_transformMatrix',
        self._valueOf(value),
    )

  @m_rotation.SET
  def _setM_rotation(self, value: QQuaternion) -> None:
    """
    Writes Qt's data member 'QQuaternion
    Qt3DRender::Render::Transform::m_rotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QQuaternion
    if not isinstance(value, QQuaternion):
      raise TypeException('m_rotation', value, QQuaternion)
    #  writes the data member QQuaternion
    #      Qt3DRender::Render::Transform::m_rotation
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Transform10m_rotation',
        self._valueOf(value),
    )

  @m_scale.SET
  def _setM_scale(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::Render::Transform::m_scale'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_scale', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::Render::Transform::m_scale
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Transform7m_scale',
        self._valueOf(value),
    )

  @m_translation.SET
  def _setM_translation(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::Render::Transform::m_translation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_translation', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::Render::Transform::m_translation
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Transform13m_translation',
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
    'Qt3DRender::Render::Transform::Transform()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#Transform
    """
    #  Qt3DRender::Render::Transform::Transform()
    self._noteCreation(Transform, lambda: Rituals.call(
        'ritual_ZN10Qt3DRender6Render9TransformC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Transform::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#cleanup
    """
    #  void Qt3DRender::Render::Transform::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render9Transform7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Transform::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Transform::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Transform16syncFromFrontEndEPKN8Qt3DC'
        'ore5QNodeEb',
        self._addressOf(frontEnd), firstTime,
    )

  def updateMatrix(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Transform::updateMatrix()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-transform.html#updateMatrix
    """
    #  void Qt3DRender::Render::Transform::updateMatrix()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Transform12updateMatrixEv',
    )
