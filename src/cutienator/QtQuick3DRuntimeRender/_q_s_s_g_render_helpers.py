"""
QSSGRenderHelpers binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-22, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QSSGRenderHelpers in
#  'ssg/qssgrenderhelpers.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

from worktoy.dispatch import overload

from ..cute import CuteFlags, CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from ..QtGui import QRhiRenderPassDescriptor
from ..QtQuick3DUtils import QSSGCameraId, QSSGNodeId
from . import QSSGFrameData, QSSGPrepContextId, QSSGPrepResultId
from . import QSSGRenderablesFilter, QSSGRenderablesId, QSSGRenderExtension
from . import QSSGRhiGraphicsPipelineState
from ._scene_ids import CAMERA, NODE, dataAddress, preparedNumber
from ._scene_ids import sceneNumber


class QSSGRenderHelpers(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderHelpers: how an extension of Qt Quick 3D
  draws models of the scene itself, as an outline around one.

  What exists
  -----------

  Every function Qt declares, each called on the class, in the order an
  extension uses them: 'prepareForRender', 'createRenderables' and 'commit'
  in 'prepareData', 'prepareRenderables' in 'prepareRender', and
  'renderRenderables' in 'render'. Between the second and the third
  'QSSGModelHelpers' changes how the models are drawn.

  What to expect
  --------------

  - An id is looked for before Qt reads it: one that nothing in the scene
    has, or one of another frame, raises 'ValueError'. 'Invalid' is passed
    on: Qt then draws nothing, warns, and gives 'Invalid' back.
  - Only a model Qt draws in this frame itself can be drawn by an extension:
    of a hidden one it has no mesh. 'CreateFlag.Steal' has Qt not draw it.
  - A slot of an extension can be prepared with another camera at any time.
    Qt itself goes on with the first camera a slot was given, also after its
    removal, so each camera is given a slot of its own here.
  """

  class CreateFlag(CuteFlags, number='unsigned int', scoped=True):
    """
    The flags enum 'QSSGRenderHelpers::CreateFlag' of Qt. Qt names the type
    of its combinations 'QSSGRenderHelpers::CreateFlags'. Qt's name 'None'
    is a word of Python's own, so that one is 'NULL' here.
    """

    Recurse = 0x1
    Steal = 0x2

  CreateFlags = CreateFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGFrameData, QSSGRenderExtension, QSSGCameraId)
  @overload(QSSGFrameData, QSSGRenderExtension, QSSGCameraId, int)
  def prepareForRender(
      frameData: QSSGFrameData,
      ext: QSSGRenderExtension,
      cameraId: QSSGCameraId,
      slot: int = 0,
  ) -> QSSGPrepContextId:
    """
    Calls Qt's 'QSSGPrepContextId QSSGRenderHelpers::prepareForRender(const
    QSSGFrameData &frameData, const QSSGRenderExtension &ext, QSSGCameraId
    cameraId, quint32 slot)': begins a preparation.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#prepareForRender

    Parameters
    ----------

    frameData : QSSGFrameData
      What Qt handed the extension for this call.

    ext : QSSGRenderExtension
      The extension that draws, which is 'self' there.

    cameraId : QSSGCameraId
      The camera the models are seen by, as 'frameData.activeCamera()'. With
      another one Qt orders the models by their distance from that one, and
      places by it only those 'QSSGModelHelpers.setGlobalTransform' was
      called for, be it with the place they have. Every other is placed by
      the camera of the scene, by which light and reflections are worked out
      for all of them.

    slot : int
      Tells several preparations of one extension apart. May be left out, as
      in Qt: it is then 0.

    Returns
    -------

    QSSGPrepContextId
      The id of the preparation, good for this frame.

    Raises
    ------

    ValueError
      No camera in the scene has the id.
    """
    #  static QSSGPrepContextId QSSGRenderHelpers::prepareForRender(const
    #      QSSGFrameData &frameData, const QSSGRenderExtension &ext,
    #      QSSGCameraId cameraId, quint32 slot)
    return QSSGPrepContextId(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_render_helpers_prepare_for_render',
        dataAddress(frameData), CuteMixin._valueOf(ext),
        sceneNumber('QSSGRenderHelpers.prepareForRender', cameraId, CAMERA),
        slot))

  @staticmethod
  @overload(QSSGFrameData, QSSGPrepContextId, QList[QSSGNodeId])
  @overload(QSSGFrameData, QSSGPrepContextId, QList[QSSGNodeId], CreateFlags)
  def createRenderables(
      frameData: QSSGFrameData,
      prepId: QSSGPrepContextId,
      nodes: QList[QSSGNodeId],
      flags: CreateFlags = CreateFlags(),
  ) -> QSSGRenderablesId:
    """
    Calls Qt's 'QSSGRenderablesId QSSGRenderHelpers::createRenderables(const
    QSSGFrameData &frameData, QSSGPrepContextId prepId, const QSSGNodeIdList
    &nodes, CreateFlags flags)': takes the models a preparation draws.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#createRenderables

    Parameters
    ----------

    frameData : QSSGFrameData
      What Qt handed the extension for this call.

    prepId : QSSGPrepContextId
      The preparation.

    nodes : QList[QSSGNodeId]
      The nodes, also as a list or tuple of Python. Only models are drawn,
      and each has to be one Qt draws in this frame: visible, with every node
      above it, and in a layer of the camera of the scene. Of the models
      below a node, 'Recurse' takes those alone. In the 'importScene' of a
      'View3D' a model needs a Node above it that is in a layer itself, as Qt
      tells of no other whether it draws it: put a model that is to be the
      'importScene' into a Node.

    flags : CreateFlags
      'Recurse' to take the models below each node as well, 'Steal' to have
      Qt Quick 3D not draw them itself. May be left out, as in Qt: neither.

    Returns
    -------

    QSSGRenderablesId
      The id of the models, good for this frame, or 'Invalid' where there is
      none among the nodes.

    Raises
    ------

    ValueError
      Nothing in the scene has the id of one of the nodes, or the preparation
      is of another frame. Or a model is not drawn in this frame, where Qt
      would read a mesh it has freed, or nothing tells whether it is.
    """
    #  static QSSGRenderablesId QSSGRenderHelpers::createRenderables(const
    #      QSSGFrameData &frameData, QSSGPrepContextId prepId, const
    #      QSSGNodeIdList &nodes, CreateFlags flags)
    name = 'QSSGRenderHelpers.createRenderables'
    data = dataAddress(frameData)
    for node in nodes:
      number = sceneNumber(name, node, NODE)
      if number and not Rituals.callFrom(
          'QtQuick3DRuntimeRender', 'ritual_cute_render_is_drawn', number):
        infoSpec = """%s was handed the id of a model Qt does not draw in
        this frame, so that it has no mesh: the model or a node above it is
        hidden, or it is in no layer of the camera of the scene. Or it is in
        an 'importScene' with no Node of a layer above it, where Qt does not
        tell."""
        raise ValueError(' '.join((infoSpec % name).split()))
    return QSSGRenderablesId(Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_render_helpers_create_renderables',
        data, preparedNumber(name, prepId, data), CuteMixin._valueOf(nodes),
        flags.value))

  @staticmethod
  @overload(QSSGFrameData, QSSGPrepContextId, QSSGRenderablesId)
  @overload(QSSGFrameData, QSSGPrepContextId, QSSGRenderablesId, float)
  def commit(
      frameData: QSSGFrameData,
      prepId: QSSGPrepContextId,
      renderablesId: QSSGRenderablesId,
      lodThreshold: float = 1.0,
  ) -> QSSGPrepResultId:
    """
    Calls Qt's 'QSSGPrepResultId QSSGRenderHelpers::commit(const
    QSSGFrameData &frameData, QSSGPrepContextId prepId, QSSGRenderablesId
    renderablesId, float lodThreshold)': ends a preparation, once everything
    about its models is set.

    Qt's own words: https://doc.qt.io/qt-6/qssgrenderhelpers.html#commit

    Returns
    -------

    QSSGPrepResultId
      The id of the result, good for this frame.

    Raises
    ------

    ValueError
      The preparation or the models are of another frame.
    """
    #  static QSSGPrepResultId QSSGRenderHelpers::commit(const QSSGFrameData
    #      &frameData, QSSGPrepContextId prepId, QSSGRenderablesId
    #      renderablesId, float lodThreshold)
    name = 'QSSGRenderHelpers.commit'
    data = dataAddress(frameData)
    return QSSGPrepResultId(Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_cute_render_helpers_commit',
        data, preparedNumber(name, prepId, data),
        preparedNumber(name, renderablesId, data), lodThreshold))

  @staticmethod
  @overload(
      QSSGFrameData, QSSGPrepResultId, QRhiRenderPassDescriptor,
      QSSGRhiGraphicsPipelineState)
  @overload(
      QSSGFrameData, QSSGPrepResultId, QRhiRenderPassDescriptor,
      QSSGRhiGraphicsPipelineState, QSSGRenderablesFilter)
  def prepareRenderables(
      frameData: QSSGFrameData,
      prepId: QSSGPrepResultId,
      renderPassDescriptor: QRhiRenderPassDescriptor,
      ps: QSSGRhiGraphicsPipelineState,
      filter: QSSGRenderablesFilter = QSSGRenderablesFilter.All,
  ) -> None:
    """
    Calls Qt's 'void QSSGRenderHelpers::prepareRenderables(const
    QSSGFrameData &frameData, QSSGPrepResultId prepId,
    QRhiRenderPassDescriptor *renderPassDescriptor,
    QSSGRhiGraphicsPipelineState &ps, QSSGRenderablesFilters filter)': makes
    the pipelines the models are drawn with.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#prepareRenderables

    Parameters
    ----------

    frameData : QSSGFrameData
      What Qt handed the extension for this call.

    prepId : QSSGPrepResultId
      What 'commit' gave.

    renderPassDescriptor : QRhiRenderPassDescriptor
      What is drawn into, as 'mainRenderPassDescriptor()' of the
      QSSGRhiContext for the pass of the scene.

    ps : QSSGRhiGraphicsPipelineState
      How it is drawn. Qt changes nothing in it.

    filter : QSSGRenderablesFilter
      Which models. May be left out, as in Qt: all of them.

    Raises
    ------

    ValueError
      The result is of another frame.
    """
    #  static void QSSGRenderHelpers::prepareRenderables(const QSSGFrameData
    #      &frameData, QSSGPrepResultId prepId, QRhiRenderPassDescriptor
    #      *renderPassDescriptor, QSSGRhiGraphicsPipelineState &ps,
    #      QSSGRenderablesFilters filter)
    data = dataAddress(frameData)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_render_helpers_prepare_renderables',
        data,
        preparedNumber('QSSGRenderHelpers.prepareRenderables', prepId, data),
        CuteMixin._valueOf(renderPassDescriptor), CuteMixin._valueOf(ps),
        filter.value)

  @staticmethod
  @overload(QSSGFrameData, QSSGPrepResultId)
  def renderRenderables(
      frameData: QSSGFrameData, prepId: QSSGPrepResultId) -> None:
    """
    Calls Qt's 'void QSSGRenderHelpers::renderRenderables(const QSSGFrameData
    &frameData, QSSGPrepResultId prepId)': draws the models. A pass has to
    have begun, as it has in 'render' of an extension of the mode 'Main'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderhelpers.html#renderRenderables

    Raises
    ------

    ValueError
      The result is of another frame.
    """
    #  static void QSSGRenderHelpers::renderRenderables(const QSSGFrameData
    #      &frameData, QSSGPrepResultId prepId)
    data = dataAddress(frameData)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_cute_render_helpers_render_renderables',
        data,
        preparedNumber('QSSGRenderHelpers.renderRenderables', prepId, data))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderHelpers'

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
    infoSpec = """A QSSGRenderHelpers cannot be made: Qt declares
    its constructor private. Call its functions on the class, as
    'QSSGRenderHelpers.commit(...)'."""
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
