"""
QSSGCameraHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGCameraHelpers in
#  'ssg/qssgrenderhelpers.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtGui import QMatrix4x4
from ..QtQuick3DUtils import QSSGCameraId
from ._scene_ids import CAMERA, sceneNumber

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QSSGCameraHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCameraHelpers: what an extension of Qt Quick 3D
  needs to draw as a camera of the scene sees it.

  What exists
  -----------

  The one function Qt declares, called on the class:
  'getViewProjectionMatrix'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGCameraId)
  @overload(QSSGCameraId, QMatrix4x4)
  @overload(QSSGCameraId, NoneType)
  def getViewProjectionMatrix(
      cameraId: QSSGCameraId,
      globalTransform: Optional[QMatrix4x4] = None,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const
    QSSGCameraId cameraId, const QMatrix4x4 *globalTransform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcamerahelpers.html#getViewProjectionMatrix

    Parameters
    ----------

    cameraId : QSSGCameraId
      The camera, as 'QSSGFrameData.activeCamera()' inside a call of an
      extension.

    globalTransform : Optional[QMatrix4x4]
      Where the camera is in the scene, or is to be. May be left out, as in
      Qt, which then takes the place of the camera in the node it is in, and
      not in the scene, against its own words: for a camera inside a node
      that is moved, turned or scaled, hand over the property of its object,
      'camera.property('sceneTransform').value()'.

    Returns
    -------

    QMatrix4x4
      What brings a place of the scene to where the camera shows it. Multiply
      it with 'QRhi.clipSpaceCorrMatrix()' before it goes to a shader. Qt
      works out how a camera shows depth and width as it draws the scene with
      it, or in 'QSSGRenderHelpers.commit' of a preparation with it: for any
      other camera the matrix says where a place is from the camera, and no
      more. An identity for 'QSSGCameraId.Invalid'.

    Raises
    ------

    ValueError
      No camera has the id now.
    """
    #  static QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const
    #      QSSGCameraId cameraId, const QMatrix4x4 *globalTransform)
    number = sceneNumber(
        'QSSGCameraHelpers.getViewProjectionMatrix', cameraId, CAMERA)
    transform = None
    if globalTransform is not None:
      transform = CuteMixin._valueOf(globalTransform)
    return QMatrix4x4._cuteOwning(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_camera_helpers_get_view_projection_matrix',
        number, transform))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGCameraHelpers'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, *args: object, **kwargs: object) -> None:
    """
    Refuses: Qt declares the one constructor private, so nobody makes one,
    in C++ either. Its functions are called on the class.

    Raises
    ------

    TypeError
      Always.
    """
    infoSpec = """A QSSGCameraHelpers cannot be made: Qt declares
    its constructor private. Call its functions on the class, as
    'QSSGCameraHelpers.getViewProjectionMatrix(...)'."""
    raise TypeError(' '.join(infoSpec.split()))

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
