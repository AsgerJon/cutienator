"""
QSSGParticleRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhiparticles_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGParticleRenderer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick3DUtils import QSSGRenderTextureCubeFace

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArray
  from ..QtGui import QRhiRenderPassDescriptor
  from . import QSSGLayerRenderData, QSSGParticlesRenderable
  from . import QSSGReflectionMapEntry, QSSGRenderCamera, QSSGRenderModel
  from . import QSSGRenderer, QSSGRhiContext, QSSGRhiGraphicsPipelineState
  from . import QSSGRhiShaderPipeline, QSSGRhiShaderResourceBindingList
  from . import QSSGShaderFeatures, QSSGShaderParticleMaterialKeyProperties
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QRhiRenderPassDescriptor = WAIT['QRhiRenderPassDescriptor']
  QSSGLayerRenderData = WAIT['QSSGLayerRenderData']
  QSSGParticlesRenderable = WAIT['QSSGParticlesRenderable']
  QSSGReflectionMapEntry = WAIT['QSSGReflectionMapEntry']
  QSSGRenderCamera = WAIT['QSSGRenderCamera']
  QSSGRenderModel = WAIT['QSSGRenderModel']
  QSSGRenderer = WAIT['QSSGRenderer']
  QSSGRhiContext = WAIT['QSSGRhiContext']
  QSSGRhiGraphicsPipelineState = WAIT['QSSGRhiGraphicsPipelineState']
  QSSGRhiShaderPipeline = WAIT['QSSGRhiShaderPipeline']
  QSSGRhiShaderResourceBindingList = WAIT['QSSGRhiShaderResourceBindingList']
  QSSGShaderFeatures = WAIT['QSSGShaderFeatures']
  QSSGShaderParticleMaterialKeyProperties = WAIT['QSSGShaderParticleMaterialKeyProperties']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGParticleRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGParticleRenderer: a plain Python object standing
  in front of one C++ QSSGParticleRenderer.

  C++ hands a QSSGParticleRenderer around as a copy, so every C++
  QSSGParticleRenderer behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGParticleRenderer that has a ritual and that
  Python can call so far, 8 names in all: 'updateUniformsForParticleModel',
  'getShaderPipelineParticles', 'generateRhiShaderPipeline',
  'rhiPrepareRenderable', 'rhiRenderRenderable', 'prepareParticlesForModel',
  'particleShaderFeatures', 'setShaderCacheEnabled'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QSSGParticleRenderer::updateUniformsForParticles(const
    QSSGLayerRenderData &inData, QSSGRhiShaderPipeline &shaderPipeline,
    QSSGRhiContext *rhiCtx, char *ubufData, QSSGParticlesRenderable
    &renderable, const QSSGRenderCameraList &cameras)': names
    'QSSGRenderCameraList', which has no cute class yet.
  - Qt's 'QSSGParticleRenderer::~QSSGParticleRenderer()': the destructor:
    Python removes its C++ QSSGParticleRenderer by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSSGParticleRenderer is created at the first use, not by
    'QSSGParticleRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGParticleRenderer back gives a copy the ritual
    made for Python, in a new cute QSSGParticleRenderer.
  - Each name of Qt's QSSGParticleRenderer that has no cute function yet,
    'updateUniformsForParticles', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QSSGRhiShaderPipeline, object, QSSGRenderModel, int)
  @overload(QSSGRhiShaderPipeline, object, NoneType, int)
  def updateUniformsForParticleModel(
      shaderPipeline: QSSGRhiShaderPipeline,
      ubufData: object,
      model: Optional[QSSGRenderModel],
      offset: int,
  ) -> None:
    """
    Calls Qt's 'void QSSGParticleRenderer::updateUniformsForParticleModel(
    QSSGRhiShaderPipeline &shaderPipeline, char *ubufData, const
    QSSGRenderModel *model, quint32 offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html

    Parameters
    ----------

    shaderPipeline : QSSGRhiShaderPipeline
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    ubufData : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    model : Optional[QSSGRenderModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : int
      Passed on as it is.
    """
    #  void QSSGParticleRenderer::updateUniformsForParticleModel(
    #      QSSGRhiShaderPipeline &shaderPipeline, char *ubufData, const
    #      QSSGRenderModel *model, quint32 offset)
    ubufData = CuteMixin._memoryOf(ubufData, ctypes.c_char, True)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer30updateUniformsForParticleModelER2'
        '1QSSGRhiShaderPipelinePcPK15QSSGRenderModelj',
        CuteMixin._addressOf(shaderPipeline), ubufData[0],
        CuteMixin._addressOf(model), offset,
    )

  @staticmethod
  @overload(QSSGRenderer, QSSGParticlesRenderable, QSSGShaderFeatures)
  def getShaderPipelineParticles(
      renderer: QSSGRenderer,
      inRenderable: QSSGParticlesRenderable,
      inFeatureSet: QSSGShaderFeatures,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGParticleRenderer::getShaderPipelineParticles(QSSGRenderer &renderer,
    QSSGParticlesRenderable &inRenderable, const QSSGShaderFeatures
    &inFeatureSet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inRenderable : QSSGParticlesRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inFeatureSet : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGParticleRenderer::getShaderPipelineParticles(QSSGRenderer
    #      &renderer, QSSGParticlesRenderable &inRenderable, const
    #      QSSGShaderFeatures &inFeatureSet)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer26getShaderPipelineParticlesER12QSS'
        'GRendererR23QSSGParticlesRenderableRK18QSSGShaderFeatures',
        CuteMixin._addressOf(renderer), CuteMixin._addressOf(inRenderable),
        CuteMixin._valueOf(inFeatureSet),
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGParticleRenderer__ssp_QSSGRhiShaderPipeline')

  @staticmethod
  @overload(
      QSSGRenderer, QSSGParticlesRenderable, QSSGShaderFeatures, QByteArray,
      QSSGShaderParticleMaterialKeyProperties,
  )
  def generateRhiShaderPipeline(
      renderer: QSSGRenderer,
      inRenderable: QSSGParticlesRenderable,
      inFeatureSet: QSSGShaderFeatures,
      shaderString: QByteArray,
      shaderKeyProperties: QSSGShaderParticleMaterialKeyProperties,
  ) -> Optional[QSSGRhiShaderPipeline]:
    """
    Calls Qt's 'QSSGRhiShaderPipelinePtr
    QSSGParticleRenderer::generateRhiShaderPipeline(QSSGRenderer &renderer,
    QSSGParticlesRenderable &inRenderable, const QSSGShaderFeatures
    &inFeatureSet, QByteArray &shaderString, const
    QSSGShaderParticleMaterialKeyProperties &shaderKeyProperties)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html

    Parameters
    ----------

    renderer : QSSGRenderer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inRenderable : QSSGParticlesRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inFeatureSet : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    shaderString : QByteArray
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    shaderKeyProperties : QSSGShaderParticleMaterialKeyProperties
      Passed on as a value: Qt reads the C++
      QSSGShaderParticleMaterialKeyProperties, which stays Python's own.

    Returns
    -------

    Optional[QSSGRhiShaderPipeline]
      The cute object the std::shared_ptr<QSSGRhiShaderPipeline> Qt gave back
      points at, which holds a copy of it, so the object lives as long as
      Python holds it; None when it points at none.
    """
    #  QSSGRhiShaderPipelinePtr
    #      QSSGParticleRenderer::generateRhiShaderPipeline(QSSGRenderer
    #      &renderer, QSSGParticlesRenderable &inRenderable, const
    #      QSSGShaderFeatures &inFeatureSet, QByteArray &shaderString, const
    #      QSSGShaderParticleMaterialKeyProperties &shaderKeyProperties)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer25generateRhiShaderPipelineER12QSSG'
        'RendererR23QSSGParticlesRenderableRK18QSSGShaderFeaturesR10QByteAr'
        'rayRK39QSSGShaderParticleMaterialKeyProperties',
        CuteMixin._addressOf(renderer), CuteMixin._addressOf(inRenderable),
        CuteMixin._valueOf(inFeatureSet), CuteMixin._addressOf(shaderString),
        CuteMixin._valueOf(shaderKeyProperties),
    )
    from . import QSSGRhiShaderPipeline
    return QSSGRhiShaderPipeline._cuteShared(
        address,
        'QtQuick3DRuntimeRender',
        'QSSGParticleRenderer__ssp_QSSGRhiShaderPipeline')

  @staticmethod
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int, NoneType,
      QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, QSSGRenderCamera,
      QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, NoneType,
      QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int, NoneType,
      QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int, NoneType,
      QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, NoneType,
      QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, NoneType,
      QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
      bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int, NoneType,
      QSSGRenderTextureCubeFace, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, QRhiRenderPassDescriptor, int, int, NoneType,
      QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, QSSGRenderCamera,
      QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, NoneType,
      QSSGRenderTextureCubeFace, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext,
      QSSGRhiGraphicsPipelineState, QSSGParticlesRenderable,
      QSSGLayerRenderData, NoneType, int, int, NoneType,
      QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
      bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
      bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, QSSGRhiContext, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
      bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
      bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, QSSGRhiGraphicsPipelineState,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace,
      QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
      bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, QRhiRenderPassDescriptor,
      int, int, NoneType, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry,
      bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      QSSGRenderCamera, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, QSSGReflectionMapEntry, bool,
  )
  @overload(
      QSSGRhiShaderPipeline, object, NoneType, NoneType,
      QSSGParticlesRenderable, QSSGLayerRenderData, NoneType, int, int,
      NoneType, QSSGRenderTextureCubeFace, NoneType, bool,
  )
  def rhiPrepareRenderable(
      shaderPipeline: QSSGRhiShaderPipeline,
      passKey: object,
      rhiCtx: Optional[QSSGRhiContext],
      ps: Optional[QSSGRhiGraphicsPipelineState],
      renderable: QSSGParticlesRenderable,
      inData: QSSGLayerRenderData,
      renderPassDescriptor: Optional[QRhiRenderPassDescriptor],
      samples: int,
      viewCount: int,
      alteredCamera: Optional[QSSGRenderCamera],
      cubeFace: QSSGRenderTextureCubeFace,
      entry: Optional[QSSGReflectionMapEntry] = None,
      oit: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QSSGParticleRenderer::rhiPrepareRenderable(QSSGRhiShaderPipeline
    &shaderPipeline, QSSGPassKey passKey, QSSGRhiContext *rhiCtx,
    QSSGRhiGraphicsPipelineState *ps, QSSGParticlesRenderable &renderable,
    const QSSGLayerRenderData &inData, QRhiRenderPassDescriptor
    *renderPassDescriptor, int samples, int viewCount, QSSGRenderCamera
    *alteredCamera, QSSGRenderTextureCubeFace cubeFace,
    QSSGReflectionMapEntry *entry, bool oit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html#rhiPrepareRenderable

    Parameters
    ----------

    shaderPipeline : QSSGRhiShaderPipeline
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    passKey : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QSSGRhiGraphicsPipelineState]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderable : QSSGParticlesRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    inData : QSSGLayerRenderData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    renderPassDescriptor : Optional[QRhiRenderPassDescriptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    samples : int
      Passed on as it is.

    viewCount : int
      Passed on as it is.

    alteredCamera : Optional[QSSGRenderCamera]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cubeFace : QSSGRenderTextureCubeFace
      Passed on as its number.

    entry : Optional[QSSGReflectionMapEntry]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    oit : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QSSGParticleRenderer::rhiPrepareRenderable(QSSGRhiShaderPipeline
    #      &shaderPipeline, QSSGPassKey passKey, QSSGRhiContext *rhiCtx,
    #      QSSGRhiGraphicsPipelineState *ps, QSSGParticlesRenderable
    #      &renderable, const QSSGLayerRenderData &inData,
    #      QRhiRenderPassDescriptor *renderPassDescriptor, int samples, int
    #      viewCount, QSSGRenderCamera *alteredCamera,
    #      QSSGRenderTextureCubeFace cubeFace, QSSGReflectionMapEntry *entry,
    #      bool oit)
    passKey = CuteMixin._memoryOf(passKey, None, True)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer20rhiPrepareRenderableER21QSSGRhiSh'
        'aderPipelinePvP14QSSGRhiContextP28QSSGRhiGraphicsPipelineStateR23Q'
        'SSGParticlesRenderableRK19QSSGLayerRenderDataP24QRhiRenderPassDesc'
        'riptoriiP16QSSGRenderCamera25QSSGRenderTextureCubeFaceP22QSSGRefle'
        'ctionMapEntryb',
        CuteMixin._addressOf(shaderPipeline), passKey[0],
        CuteMixin._addressOf(rhiCtx), CuteMixin._addressOf(ps),
        CuteMixin._addressOf(renderable), CuteMixin._addressOf(inData),
        CuteMixin._addressOf(renderPassDescriptor), samples, viewCount,
        CuteMixin._addressOf(alteredCamera), cubeFace.value,
        CuteMixin._addressOf(entry), oit,
    )

  @staticmethod
  @overload(
      QSSGRhiContext, QSSGParticlesRenderable, QSSGRenderTextureCubeFace,
      QSSGRhiGraphicsPipelineState,
  )
  @overload(
      NoneType, QSSGParticlesRenderable, QSSGRenderTextureCubeFace,
      QSSGRhiGraphicsPipelineState,
  )
  def rhiRenderRenderable(
      rhiCtx: Optional[QSSGRhiContext],
      renderable: QSSGParticlesRenderable,
      cubeFace: QSSGRenderTextureCubeFace,
      state: QSSGRhiGraphicsPipelineState,
  ) -> bool:
    """
    Calls Qt's 'void QSSGParticleRenderer::rhiRenderRenderable(QSSGRhiContext
    *rhiCtx, QSSGParticlesRenderable &renderable, bool *needsSetViewport,
    QSSGRenderTextureCubeFace cubeFace, const QSSGRhiGraphicsPipelineState
    &state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html#rhiRenderRenderable

    Parameters
    ----------

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    renderable : QSSGParticlesRenderable
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    cubeFace : QSSGRenderTextureCubeFace
      Passed on as its number.

    state : QSSGRhiGraphicsPipelineState
      Passed on as a value: Qt reads the C++ QSSGRhiGraphicsPipelineState,
      which stays Python's own.

    Returns
    -------

    bool
      What Qt left in 'needsSetViewport', in that order.
    """
    #  void QSSGParticleRenderer::rhiRenderRenderable(QSSGRhiContext *rhiCtx,
    #      QSSGParticlesRenderable &renderable, bool *needsSetViewport,
    #      QSSGRenderTextureCubeFace cubeFace, const
    #      QSSGRhiGraphicsPipelineState &state)
    needsSetViewport = ctypes.c_bool()
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer19rhiRenderRenderableEP14QSSGRhiCon'
        'textR23QSSGParticlesRenderablePb25QSSGRenderTextureCubeFaceRK28QSS'
        'GRhiGraphicsPipelineState',
        CuteMixin._addressOf(rhiCtx), CuteMixin._addressOf(renderable),
        ctypes.addressof(needsSetViewport), cubeFace.value,
        CuteMixin._valueOf(state),
    )
    return needsSetViewport.value

  @staticmethod
  @overload(
      QSSGRhiShaderPipeline, QSSGRhiContext,
      QSSGRhiShaderResourceBindingList, QSSGRenderModel,
  )
  @overload(
      QSSGRhiShaderPipeline, QSSGRhiContext,
      QSSGRhiShaderResourceBindingList, NoneType,
  )
  @overload(
      QSSGRhiShaderPipeline, NoneType, QSSGRhiShaderResourceBindingList,
      QSSGRenderModel,
  )
  @overload(
      QSSGRhiShaderPipeline, NoneType, QSSGRhiShaderResourceBindingList,
      NoneType,
  )
  def prepareParticlesForModel(
      shaderPipeline: QSSGRhiShaderPipeline,
      rhiCtx: Optional[QSSGRhiContext],
      bindings: QSSGRhiShaderResourceBindingList,
      model: Optional[QSSGRenderModel],
  ) -> None:
    """
    Calls Qt's 'void
    QSSGParticleRenderer::prepareParticlesForModel(QSSGRhiShaderPipeline
    &shaderPipeline, QSSGRhiContext *rhiCtx, QSSGRhiShaderResourceBindingList
    &bindings, const QSSGRenderModel *model)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html#prepareParticlesForModel

    Parameters
    ----------

    shaderPipeline : QSSGRhiShaderPipeline
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    rhiCtx : Optional[QSSGRhiContext]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bindings : QSSGRhiShaderResourceBindingList
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    model : Optional[QSSGRenderModel]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSSGParticleRenderer::prepareParticlesForModel(
    #      QSSGRhiShaderPipeline &shaderPipeline, QSSGRhiContext *rhiCtx,
    #      QSSGRhiShaderResourceBindingList &bindings, const QSSGRenderModel
    #      *model)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer24prepareParticlesForModelER21QSSGR'
        'hiShaderPipelineP14QSSGRhiContextR32QSSGRhiShaderResourceBindingLi'
        'stPK15QSSGRenderModel',
        CuteMixin._addressOf(shaderPipeline), CuteMixin._addressOf(rhiCtx),
        CuteMixin._addressOf(bindings), CuteMixin._addressOf(model),
    )

  @staticmethod
  @overload(QSSGShaderFeatures)
  def particleShaderFeatures(
      features: QSSGShaderFeatures,
  ) -> QSSGShaderFeatures:
    """
    Calls Qt's 'QSSGShaderFeatures
    QSSGParticleRenderer::particleShaderFeatures(const QSSGShaderFeatures
    &features)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html#particleShaderFeatures

    Parameters
    ----------

    features : QSSGShaderFeatures
      Passed on as a value: Qt reads the C++ QSSGShaderFeatures, which stays
      Python's own.

    Returns
    -------

    QSSGShaderFeatures
      A new cute QSSGShaderFeatures around the copy Qt gave back. Python owns
      it.
    """
    #  QSSGShaderFeatures QSSGParticleRenderer::particleShaderFeatures(const
    #      QSSGShaderFeatures &features)
    address = Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer22particleShaderFeaturesERK18QSSGSh'
        'aderFeatures',
        CuteMixin._valueOf(features),
    )
    from . import QSSGShaderFeatures
    return QSSGShaderFeatures._cuteOwning(address)

  @staticmethod
  @overload(bool)
  def setShaderCacheEnabled(enabled: bool) -> None:
    """
    Calls Qt's 'void QSSGParticleRenderer::setShaderCacheEnabled(bool
    enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html#setShaderCacheEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QSSGParticleRenderer::setShaderCacheEnabled(bool enabled)
    Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN20QSSGParticleRenderer21setShaderCacheEnabledEb',
        enabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGParticleRenderer'

  #  Qt's '~QSSGParticleRenderer()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGParticleRenderer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QSSGParticleRendererD1Ev'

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

  def __copy__(self) -> QSSGParticleRenderer:
    """
    Gives a new QSSGParticleRenderer made by Qt's copy constructor: a C++
    QSSGParticleRenderer of its own, which Python owns, holding what this one
    holds.
    """
    return QSSGParticleRenderer(self)

  def __deepcopy__(self, memo: dict) -> QSSGParticleRenderer:
    """As '__copy__': C++ copies a QSSGParticleRenderer whole."""
    return QSSGParticleRenderer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGParticleRenderer::QSSGParticleRenderer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html#QSSGParticleRenderer
    """
    #  QSSGParticleRenderer::QSSGParticleRenderer()
    self._noteCreation(QSSGParticleRenderer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGParticleRendererC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGParticleRenderer) -> None:
    """
    Notes what was given, for Qt's
    'QSSGParticleRenderer::QSSGParticleRenderer(const QSSGParticleRenderer
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgparticlerenderer.html#QSSGParticleRenderer

    Parameters
    ----------

    other : QSSGParticleRenderer
      Passed on as a value: Qt reads the C++ QSSGParticleRenderer, which
      stays Python's own.
    """
    #  QSSGParticleRenderer::QSSGParticleRenderer(const QSSGParticleRenderer
    #      &other)
    self._noteCreation(QSSGParticleRenderer, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN20QSSGParticleRendererC1ERKS_',
        self._valueOf(other),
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

  @staticmethod
  def updateUniformsForParticles(*__, **_) -> Never:
    """
    Qt's 'void QSSGParticleRenderer::updateUniformsForParticles(const
    QSSGLayerRenderData &inData, QSSGRhiShaderPipeline &shaderPipeline,
    QSSGRhiContext *rhiCtx, char *ubufData, QSSGParticlesRenderable
    &renderable, const QSSGRenderCameraList &cameras)': names
    'QSSGRenderCameraList', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QSSGParticleRenderer.updateUniformsForParticles' has no cute "
        "function yet. Qt's 'void "
        "QSSGParticleRenderer::updateUniformsForParticles(const "
        "QSSGLayerRenderData &inData, QSSGRhiShaderPipeline "
        "&shaderPipeline, QSSGRhiContext *rhiCtx, char *ubufData, "
        "QSSGParticlesRenderable &renderable, const QSSGRenderCameraList "
        "&cameras)': names 'QSSGRenderCameraList', which has no cute class "
        "yet.")
