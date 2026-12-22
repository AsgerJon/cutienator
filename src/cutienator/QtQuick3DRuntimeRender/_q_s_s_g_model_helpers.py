"""
QSSGModelHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGModelHelpers in
#  'ssg/qssgrenderhelpers.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QMatrix4x4
from ..QtQuick3DUtils import QSSGNodeId, QSSGResourceId
from . import QSSGFrameData, QSSGPrepContextId, QSSGRenderablesId
from ._scene_ids import MATERIAL, NODE, dataAddress, preparedNumber
from ._scene_ids import sceneNumber

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class QSSGModelHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGModelHelpers: reads where the models of a scene
  of Qt Quick 3D are and how opaque, and changes the materials, the place and
  the opacity of those an extension draws itself. The scene is not changed;
  see 'QSSGRenderHelpers.createRenderables'.

  What exists
  -----------

  Every function Qt declares, each called on the class: 'setModelMaterials',
  'getGlobalTransform', 'getLocalTransform', 'getGlobalOpacity',
  'getLocalOpacity', 'setGlobalTransform' and 'setGlobalOpacity'.

  What to expect
  --------------

  - An id is looked for before Qt reads it: one that nothing in the scene
    has, or one of another frame, raises 'ValueError'. 'Invalid' is passed
    on where Qt looks for it: Qt then warns and gives an identity, or 0.0.
  - Qt warns and does nothing for a node that is no model.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _checkMaterials(materials: QList[QSSGResourceId]) -> int:
    """
    Looks whether each of a list of ids is that of a material of the scene,
    and gives the address of the C++ list.

    Raises
    ------

    ValueError
      One is not, or is 'Invalid', which Qt would read through nothing.
    """
    name = 'QSSGModelHelpers.setModelMaterials'
    for material in materials:
      if not material.value:
        infoSpec = """%s takes the ids of materials, and
        'QSSGResourceId.Invalid' stands for none."""
        raise ValueError(' '.join((infoSpec % name).split()))
      sceneNumber(name, material, MATERIAL)
    return CuteMixin._valueOf(materials)

  @staticmethod
  def _callModel(
      ritualName: str, frameData: QSSGFrameData, model: QSSGNodeId,
      *args: Any) -> Any:
    """Runs a ritual that takes the frame data and a model, once the model
    is known to be there."""
    data = dataAddress(frameData)
    number = sceneNumber('QSSGModelHelpers', model, NODE)
    return Rituals.callFrom(
        'QtQuick3DRuntimeRender', ritualName, data, number, *args)

  @staticmethod
  @overload(
      QSSGFrameData, QSSGRenderablesId, QSSGNodeId, QList[QSSGResourceId])
  def setModelMaterials(
      frameData: QSSGFrameData,
      renderablesId: QSSGRenderablesId,
      model: QSSGNodeId,
      materials: QList[QSSGResourceId],
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
    MaterialList materials)': what a model is drawn with here.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setModelMaterials

    Parameters
    ----------

    frameData : QSSGFrameData
      What Qt handed the extension for this call.

    renderablesId : QSSGRenderablesId
      The models the extension draws.

    model : QSSGNodeId
      The one of them to change.

    materials : QList[QSSGResourceId]
      The materials, one for each part of the model, also as a list or tuple
      of Python. The last one is used for every part after it.

    Raises
    ------

    ValueError
      Nothing in the scene has one of the ids, one is of something else, or
      the models are of another frame.
    """
    #  static void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    #      &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
    #      MaterialList materials)
    name = 'QSSGModelHelpers.setModelMaterials'
    data = dataAddress(frameData)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_model_helpers_set_model_materials',
        data, preparedNumber(name, renderablesId, data),
        sceneNumber(name, model, NODE),
        QSSGModelHelpers._checkMaterials(materials))

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderablesId, QList[QSSGResourceId])
  def setModelMaterials(
      frameData: QSSGFrameData,
      renderablesId: QSSGRenderablesId,
      materials: QList[QSSGResourceId],
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, MaterialList materials)':
    what every model the extension draws is drawn with; see the form of four
    arguments.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setModelMaterials
    """
    #  static void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
    #      &frameData, QSSGRenderablesId renderablesId, MaterialList
    #      materials)
    data = dataAddress(frameData)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_model_helpers_set_all_materials',
        data,
        preparedNumber(
            'QSSGModelHelpers.setModelMaterials', renderablesId, data),
        QSSGModelHelpers._checkMaterials(materials))

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId)
  @overload(QSSGFrameData, QSSGNodeId, QSSGPrepContextId)
  def getGlobalTransform(
      frameData: QSSGFrameData,
      model: QSSGNodeId,
      prepId: QSSGPrepContextId = QSSGPrepContextId.Invalid,
  ) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGModelHelpers::getGlobalTransform(const
    QSSGFrameData &frameData, QSSGNodeId model, QSSGPrepContextId prepId)':
    where a model is in the scene, or, with a preparation, where it is drawn
    there.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getGlobalTransform

    Raises
    ------

    ValueError
      Nothing in the scene has the id, or the preparation is of another
      frame.
    """
    #  static QMatrix4x4 QSSGModelHelpers::getGlobalTransform(const
    #      QSSGFrameData &frameData, QSSGNodeId model, QSSGPrepContextId
    #      prepId)
    data = dataAddress(frameData)
    return QMatrix4x4._cuteOwning(QSSGModelHelpers._callModel(
        'ritual_cute_model_helpers_get_global_transform', frameData, model,
        preparedNumber('QSSGModelHelpers.getGlobalTransform', prepId, data)))

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId)
  def getLocalTransform(
      frameData: QSSGFrameData, model: QSSGNodeId) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QSSGModelHelpers::getLocalTransform(const
    QSSGFrameData &frameData, QSSGNodeId model)': where a model is in the
    node it is in.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getLocalTransform
    """
    #  static QMatrix4x4 QSSGModelHelpers::getLocalTransform(const
    #      QSSGFrameData &frameData, QSSGNodeId model)
    return QMatrix4x4._cuteOwning(QSSGModelHelpers._callModel(
        'ritual_cute_model_helpers_get_local_transform', frameData, model))

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId)
  @overload(QSSGFrameData, QSSGNodeId, QSSGPrepContextId)
  def getGlobalOpacity(
      frameData: QSSGFrameData,
      model: QSSGNodeId,
      prepId: QSSGPrepContextId = QSSGPrepContextId.Invalid,
  ) -> float:
    """
    Calls Qt's 'float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData
    &frameData, QSSGNodeId model, QSSGPrepContextId prepId)': how opaque a
    model is in the scene, or, with a preparation, as it is drawn there.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getGlobalOpacity
    """
    #  static float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData
    #      &frameData, QSSGNodeId model, QSSGPrepContextId prepId)
    data = dataAddress(frameData)
    return QSSGModelHelpers._callModel(
        'ritual_cute_model_helpers_get_global_opacity', frameData, model,
        preparedNumber('QSSGModelHelpers.getGlobalOpacity', prepId, data))

  @staticmethod
  @overload(QSSGFrameData, QSSGNodeId)
  def getLocalOpacity(frameData: QSSGFrameData, model: QSSGNodeId) -> float:
    """
    Calls Qt's 'float QSSGModelHelpers::getLocalOpacity(const QSSGFrameData
    &frameData, QSSGNodeId model)': how opaque a model is by itself.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#getLocalOpacity
    """
    #  static float QSSGModelHelpers::getLocalOpacity(const QSSGFrameData
    #      &frameData, QSSGNodeId model)
    return QSSGModelHelpers._callModel(
        'ritual_cute_model_helpers_get_local_opacity', frameData, model)

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderablesId, QSSGNodeId, QMatrix4x4)
  def setGlobalTransform(
      frameData: QSSGFrameData,
      prepId: QSSGRenderablesId,
      model: QSSGNodeId,
      transform: QMatrix4x4,
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setGlobalTransform(const QSSGFrameData
    &frameData, QSSGRenderablesId prepId, QSSGNodeId model, const QMatrix4x4
    &transform)': where the extension draws a model.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setGlobalTransform
    """
    #  static void QSSGModelHelpers::setGlobalTransform(const QSSGFrameData
    #      &frameData, QSSGRenderablesId prepId, QSSGNodeId model, const
    #      QMatrix4x4 &transform)
    name = 'QSSGModelHelpers.setGlobalTransform'
    data = dataAddress(frameData)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_model_helpers_set_global_transform',
        data, preparedNumber(name, prepId, data),
        sceneNumber(name, model, NODE), CuteMixin._valueOf(transform))

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderablesId, QSSGNodeId, float)
  def setGlobalOpacity(
      frameData: QSSGFrameData,
      renderablesId: QSSGRenderablesId,
      model: QSSGNodeId,
      opacity: float,
  ) -> None:
    """
    Calls Qt's 'void QSSGModelHelpers::setGlobalOpacity(const QSSGFrameData
    &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model, float
    opacity)': how opaque the extension draws a model.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgmodelhelpers.html#setGlobalOpacity
    """
    #  static void QSSGModelHelpers::setGlobalOpacity(const QSSGFrameData
    #      &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
    #      float opacity)
    name = 'QSSGModelHelpers.setGlobalOpacity'
    data = dataAddress(frameData)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_model_helpers_set_global_opacity',
        data, preparedNumber(name, renderablesId, data),
        sceneNumber(name, model, NODE), opacity)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGModelHelpers'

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
    infoSpec = """A QSSGModelHelpers cannot be made: Qt declares
    its constructor private. Call its functions on the class, as
    'QSSGModelHelpers.getGlobalTransform(...)'."""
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
