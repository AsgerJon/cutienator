"""
QQuick3DSceneRenderer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dscenerenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DSceneRenderer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick3DRuntimeRender import QSSGRenderLayer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QPointF, QRect, QSize
  from ..QtGui import QVector3D
  from ..QtQuick3DRuntimeRender import QSSGRenderContextInterface
  from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject, QSSGRenderNode
  from ..QtQuick3DRuntimeRender import QSSGRenderPickResult, QSSGRenderRay
  from . import QQuick3DRenderStats, QQuick3DSceneEnvironment
  from . import QQuick3DViewport
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QQuick3DSceneEnvironment = WAIT['QQuick3DSceneEnvironment']
  QQuick3DViewport = WAIT['QQuick3DViewport']
  QRect = WAIT['QRect']
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderGraphObject = WAIT['QSSGRenderGraphObject']
  QSSGRenderNode = WAIT['QSSGRenderNode']
  QVector3D = WAIT['QVector3D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DSceneRenderer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DSceneRenderer: a plain Python object standing
  in front of one C++ QQuick3DSceneRenderer.

  C++ hands a QQuick3DSceneRenderer around as a copy, so every C++
  QQuick3DSceneRenderer behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuick3DSceneRenderer that has a ritual and that
  Python can call so far, 17 names in all: 'getTonemapMode', 'beginFrame',
  'endFrame', 'rhiPrepare', 'rhiRender', 'invalidateFramebufferObject',
  'surfaceSize', 'releaseCachedResources', 'getRayFromViewportPos',
  'syncPickClosestPoint', 'setGlobalPickingEnabled', 'renderStats',
  'releaseAaDependentRhiResources', 'updateLayerNode', 'addNodeToLayer',
  'removeNodeFromLayer', 'maybeSetupLightmapBaking'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuick3DSceneRenderer that Python can read are attributes, 41 in all:
  'm_sgContext', 'm_layer', 'winAttacment', 'm_surfaceSize', 'fboNode',
  'm_aaIsDirty', 'm_temporalIsDirty', 'm_timeBasedAA', 'm_texture',
  'm_textureRenderTarget', 'm_textureRenderPassDescriptor',
  'm_ssaaTextureToTextureRenderTarget',
  'm_ssaaTextureToTextureRenderPassDescriptor', 'm_msaaRenderBufferLegacy',
  'm_msaaRenderTexture', 'm_msaaMultiViewRenderBuffer', 'm_ssaaTexture',
  'm_temporalAATexture', 'm_prevTempAATexture', 'm_temporalAARenderTarget',
  'm_temporalAARenderPassDescriptor', 'm_depthStencilBuffer',
  'm_multiViewDepthStencilBuffer', 'm_textureNeedsFlip', 'm_backgroundMode',
  'm_userBackgroundColor', 'm_linearBackgroundColor',
  'm_tonemappedBackgroundColor', 'm_samples', 'm_effectSystem',
  'm_renderStats', 'm_sceneRootNode', 'm_importSceneRootNode', 'm_prepared',
  'lmOptions', 'm_lightmapBakingFromCmdRequested',
  'm_lightmapDenoisingFromCmdRequested', 'm_requestedFramesCount',
  'm_postProcessingStack', 'm_useFBO', 'profilingId'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DSceneRenderer::~QQuick3DSceneRenderer()': the destructor:
    Python removes its C++ QQuick3DSceneRenderer by it, and has no other use
    for it.
  - Qt's 'PickResultList QQuick3DSceneRenderer::syncPick(const QSSGRenderRay
    &ray)': gives a type Python has no way to take yet.
  - Qt's 'PickResultList QQuick3DSceneRenderer::syncPickOne(const
    QSSGRenderRay &ray, QSSGRenderNode *node)': gives a type Python has no
    way to take yet.
  - Qt's 'PickResultList QQuick3DSceneRenderer::syncPickSubset(const
    QSSGRenderRay &ray, QVarLengthArray<QSSGRenderNode *> subset)': takes a
    type Python has no way to hand over yet.
  - Qt's 'PickResultList QQuick3DSceneRenderer::syncPickAll(const
    QSSGRenderRay &ray)': gives a type Python has no way to take yet.
  - Qt's 'QList<const QSSGRenderNode *>
    QQuick3DSceneRenderer::syncPickInFrustum(const QSSGFrustum &frustum)':
    gives a type Python has no way to take yet.
  - Qt's 'writes the data member std::shared_ptr<QSSGRenderContextInterface>
    QQuick3DSceneRenderer::m_sgContext': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuick3DWindowAttachment>
    QQuick3DSceneRenderer::winAttacment': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuick3DRenderStats>
    QQuick3DSceneRenderer::m_renderStats': a data member of a type Python has
    no way to hand over yet.

  What has no ritual
  ------------------

  2 of the 27 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QQuick3DSceneRenderer is created at the first use, not by
    'QQuick3DSceneRenderer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DSceneRenderer back gives a copy the ritual
    made for Python, in a new cute QQuick3DSceneRenderer.
  - Each name of Qt's QQuick3DSceneRenderer that has no cute function yet,
    'renderToRhiTexture', 'syncPick', 'syncPickAll', 'syncPickInFrustum',
    'syncPickOne', 'syncPickSubset', 'synchronize', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuick3DSceneEnvironment)
  def getTonemapMode(
      environment: QQuick3DSceneEnvironment,
  ) -> QSSGRenderLayer.TonemapMode:
    """
    Calls Qt's 'QSSGRenderLayer::TonemapMode
    QQuick3DSceneRenderer::getTonemapMode(const QQuick3DSceneEnvironment
    &environment)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#getTonemapMode

    Parameters
    ----------

    environment : QQuick3DSceneEnvironment
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    QSSGRenderLayer.TonemapMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QSSGRenderLayer.TonemapMode(number)' gives.
    """
    #  QSSGRenderLayer::TonemapMode
    #      QQuick3DSceneRenderer::getTonemapMode(const
    #      QQuick3DSceneEnvironment &environment)
    return QSSGRenderLayer.TonemapMode(Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DSceneRenderer14getTonemapModeERK24QQuick3DScene'
        'Environment',
        CuteMixin._addressOf(environment),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DSceneRenderer'

  #  Qt's '~QQuick3DSceneRenderer()'. Naming it makes this a value class:
  #  Python owns every C++ QQuick3DSceneRenderer behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQuick3DSceneRendererD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DSceneRenderer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_sgContext = Field()
  m_layer = Field()
  winAttacment = Field()
  m_surfaceSize = Field()
  fboNode = Field()
  m_aaIsDirty = Field()
  m_temporalIsDirty = Field()
  m_timeBasedAA = Field()
  m_texture = Field()
  m_textureRenderTarget = Field()
  m_textureRenderPassDescriptor = Field()
  m_ssaaTextureToTextureRenderTarget = Field()
  m_ssaaTextureToTextureRenderPassDescriptor = Field()
  m_msaaRenderBufferLegacy = Field()
  m_msaaRenderTexture = Field()
  m_msaaMultiViewRenderBuffer = Field()
  m_ssaaTexture = Field()
  m_temporalAATexture = Field()
  m_prevTempAATexture = Field()
  m_temporalAARenderTarget = Field()
  m_temporalAARenderPassDescriptor = Field()
  m_depthStencilBuffer = Field()
  m_multiViewDepthStencilBuffer = Field()
  m_textureNeedsFlip = Field()
  m_backgroundMode = Field()
  m_userBackgroundColor = Field()
  m_linearBackgroundColor = Field()
  m_tonemappedBackgroundColor = Field()
  m_samples = Field()
  m_effectSystem = Field()
  m_renderStats = Field()
  m_sceneRootNode = Field()
  m_importSceneRootNode = Field()
  m_prepared = Field()
  lmOptions = Field()
  m_lightmapBakingFromCmdRequested = Field()
  m_lightmapDenoisingFromCmdRequested = Field()
  m_requestedFramesCount = Field()
  m_postProcessingStack = Field()
  m_useFBO = Field()
  profilingId = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sgContext.GET
  def _getM_sgContext(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'std::shared_ptr<QSSGRenderContextInterface>
    QQuick3DSceneRenderer::m_sgContext'.
    """
    #  reads the data member std::shared_ptr<QSSGRenderContextInterface>
    #      QQuick3DSceneRenderer::m_sgContext
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer11m_sgContext',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteShared(
        address,
        'QtQuick3D',
        'QQuick3DSceneRenderer__ssp_QSSGRenderContextInterface')

  @m_layer.GET
  def _getM_layer(self) -> Optional[QSSGRenderLayer]:
    """
    Reads Qt's data member 'QSSGRenderLayer *
    QQuick3DSceneRenderer::m_layer'.
    """
    #  reads the data member QSSGRenderLayer * QQuick3DSceneRenderer::m_layer
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer7m_layer',
    )
    return QSSGRenderLayer._cuteAt(address)

  @winAttacment.GET
  def _getWinAttacment(self) -> Optional[QQuick3DWindowAttachment]:
    """
    Reads Qt's data member 'QPointer<QQuick3DWindowAttachment>
    QQuick3DSceneRenderer::winAttacment'.
    """
    #  reads the data member QPointer<QQuick3DWindowAttachment>
    #      QQuick3DSceneRenderer::winAttacment
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer12winAttacment',
    )
    from . import QQuick3DWindowAttachment
    return QQuick3DWindowAttachment._cuteAt(address)

  @m_surfaceSize.GET
  def _getM_surfaceSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QQuick3DSceneRenderer::m_surfaceSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuick3DSceneRenderer. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QQuick3DSceneRenderer::m_surfaceSize
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer13m_surfaceSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @fboNode.GET
  def _getFboNode(self) -> Optional[SGFramebufferObjectNode]:
    """
    Reads Qt's data member 'SGFramebufferObjectNode *
    QQuick3DSceneRenderer::fboNode'.
    """
    #  reads the data member SGFramebufferObjectNode *
    #      QQuick3DSceneRenderer::fboNode
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer7fboNode',
    )
    from . import SGFramebufferObjectNode
    return SGFramebufferObjectNode._cuteAt(address)

  @m_aaIsDirty.GET
  def _getM_aaIsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneRenderer::m_aaIsDirty'.
    """
    #  reads the data member bool QQuick3DSceneRenderer::m_aaIsDirty
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer11m_aaIsDirty',
    )

  @m_temporalIsDirty.GET
  def _getM_temporalIsDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneRenderer::m_temporalIsDirty'.
    """
    #  reads the data member bool QQuick3DSceneRenderer::m_temporalIsDirty
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer17m_temporalIsDirty',
    )

  @m_timeBasedAA.GET
  def _getM_timeBasedAA(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneRenderer::m_timeBasedAA'.
    """
    #  reads the data member bool QQuick3DSceneRenderer::m_timeBasedAA
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer13m_timeBasedAA',
    )

  @m_texture.GET
  def _getM_texture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture * QQuick3DSceneRenderer::m_texture'.
    """
    #  reads the data member QRhiTexture * QQuick3DSceneRenderer::m_texture
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer9m_texture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_textureRenderTarget.GET
  def _getM_textureRenderTarget(self) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    QQuick3DSceneRenderer::m_textureRenderTarget'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      QQuick3DSceneRenderer::m_textureRenderTarget
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer21m_textureRenderTarget',
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @m_textureRenderPassDescriptor.GET
  def _getM_textureRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QQuick3DSceneRenderer::m_textureRenderPassDescriptor'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QQuick3DSceneRenderer::m_textureRenderPassDescriptor
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer29m_textureRenderPassDescriptor',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_ssaaTextureToTextureRenderTarget.GET
  def _getM_ssaaTextureToTextureRenderTarget(
      self,
  ) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderTarget'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderTarget
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer34m_ssaaTextureToTextureRenderTa'
        'rget',
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @m_ssaaTextureToTextureRenderPassDescriptor.GET
  def _getM_ssaaTextureToTextureRenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderPassDescriptor'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderPassDescriptor
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer42m_ssaaTextureToTextureRenderPa'
        'ssDescriptor',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_msaaRenderBufferLegacy.GET
  def _getM_msaaRenderBufferLegacy(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QQuick3DSceneRenderer::m_msaaRenderBufferLegacy'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QQuick3DSceneRenderer::m_msaaRenderBufferLegacy
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer24m_msaaRenderBufferLegacy',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @m_msaaRenderTexture.GET
  def _getM_msaaRenderTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_msaaRenderTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_msaaRenderTexture
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer19m_msaaRenderTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_msaaMultiViewRenderBuffer.GET
  def _getM_msaaMultiViewRenderBuffer(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_msaaMultiViewRenderBuffer'.
    """
    #  reads the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_msaaMultiViewRenderBuffer
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer27m_msaaMultiViewRenderBuffer',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_ssaaTexture.GET
  def _getM_ssaaTexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_ssaaTexture'.
    """
    #  reads the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_ssaaTexture
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer13m_ssaaTexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_temporalAATexture.GET
  def _getM_temporalAATexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_temporalAATexture'.
    """
    #  reads the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_temporalAATexture
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer19m_temporalAATexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_prevTempAATexture.GET
  def _getM_prevTempAATexture(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_prevTempAATexture'.
    """
    #  reads the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_prevTempAATexture
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer19m_prevTempAATexture',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_temporalAARenderTarget.GET
  def _getM_temporalAARenderTarget(
      self,
  ) -> Optional[QRhiTextureRenderTarget]:
    """
    Reads Qt's data member 'QRhiTextureRenderTarget *
    QQuick3DSceneRenderer::m_temporalAARenderTarget'.
    """
    #  reads the data member QRhiTextureRenderTarget *
    #      QQuick3DSceneRenderer::m_temporalAARenderTarget
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer24m_temporalAARenderTarget',
    )
    from ..QtGui import QRhiTextureRenderTarget
    return QRhiTextureRenderTarget._cuteAt(address)

  @m_temporalAARenderPassDescriptor.GET
  def _getM_temporalAARenderPassDescriptor(
      self,
  ) -> Optional[QRhiRenderPassDescriptor]:
    """
    Reads Qt's data member 'QRhiRenderPassDescriptor *
    QQuick3DSceneRenderer::m_temporalAARenderPassDescriptor'.
    """
    #  reads the data member QRhiRenderPassDescriptor *
    #      QQuick3DSceneRenderer::m_temporalAARenderPassDescriptor
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer32m_temporalAARenderPassDescript'
        'or',
    )
    from ..QtGui import QRhiRenderPassDescriptor
    return QRhiRenderPassDescriptor._cuteAt(address)

  @m_depthStencilBuffer.GET
  def _getM_depthStencilBuffer(self) -> Optional[QRhiRenderBuffer]:
    """
    Reads Qt's data member 'QRhiRenderBuffer *
    QQuick3DSceneRenderer::m_depthStencilBuffer'.
    """
    #  reads the data member QRhiRenderBuffer *
    #      QQuick3DSceneRenderer::m_depthStencilBuffer
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer20m_depthStencilBuffer',
    )
    from ..QtGui import QRhiRenderBuffer
    return QRhiRenderBuffer._cuteAt(address)

  @m_multiViewDepthStencilBuffer.GET
  def _getM_multiViewDepthStencilBuffer(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_multiViewDepthStencilBuffer'.
    """
    #  reads the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_multiViewDepthStencilBuffer
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer29m_multiViewDepthStencilBuffer',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_textureNeedsFlip.GET
  def _getM_textureNeedsFlip(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneRenderer::m_textureNeedsFlip'.
    """
    #  reads the data member bool QQuick3DSceneRenderer::m_textureNeedsFlip
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer18m_textureNeedsFlip',
    )

  @m_backgroundMode.GET
  def _getM_backgroundMode(self) -> QSSGRenderLayer.Background:
    """
    Reads Qt's data member 'QSSGRenderLayer::Background
    QQuick3DSceneRenderer::m_backgroundMode'.
    """
    #  reads the data member QSSGRenderLayer::Background
    #      QQuick3DSceneRenderer::m_backgroundMode
    return QSSGRenderLayer.Background(self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer16m_backgroundMode',
    ))

  @m_userBackgroundColor.GET
  def _getM_userBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQuick3DSceneRenderer::m_userBackgroundColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQuick3DSceneRenderer::m_userBackgroundColor
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer21m_userBackgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_linearBackgroundColor.GET
  def _getM_linearBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQuick3DSceneRenderer::m_linearBackgroundColor' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuick3DSceneRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQuick3DSceneRenderer::m_linearBackgroundColor
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer23m_linearBackgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_tonemappedBackgroundColor.GET
  def _getM_tonemappedBackgroundColor(self) -> QColor:
    """
    Reads Qt's data member 'QColor
    QQuick3DSceneRenderer::m_tonemappedBackgroundColor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuick3DSceneRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QColor
    #      QQuick3DSceneRenderer::m_tonemappedBackgroundColor
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer27m_tonemappedBackgroundColor',
    )
    from ..QtGui import QColor
    return QColor._cuteInside(address, self)

  @m_samples.GET
  def _getM_samples(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DSceneRenderer::m_samples'.
    """
    #  reads the data member int QQuick3DSceneRenderer::m_samples
    return self.uglySide.call('ritual_get_21QQuick3DSceneRenderer9m_samples')

  @m_effectSystem.GET
  def _getM_effectSystem(self) -> Optional[QSSGRhiEffectSystem]:
    """
    Reads Qt's data member 'QSSGRhiEffectSystem *
    QQuick3DSceneRenderer::m_effectSystem'.
    """
    #  reads the data member QSSGRhiEffectSystem *
    #      QQuick3DSceneRenderer::m_effectSystem
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer14m_effectSystem',
    )
    from ..QtQuick3DRuntimeRender import QSSGRhiEffectSystem
    return QSSGRhiEffectSystem._cuteAt(address)

  @m_renderStats.GET
  def _getM_renderStats(self) -> Optional[QQuick3DRenderStats]:
    """
    Reads Qt's data member 'QPointer<QQuick3DRenderStats>
    QQuick3DSceneRenderer::m_renderStats'.
    """
    #  reads the data member QPointer<QQuick3DRenderStats>
    #      QQuick3DSceneRenderer::m_renderStats
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer13m_renderStats',
    )
    from . import QQuick3DRenderStats
    return QQuick3DRenderStats._cuteAt(address)

  @m_sceneRootNode.GET
  def _getM_sceneRootNode(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode *
    QQuick3DSceneRenderer::m_sceneRootNode'.
    """
    #  reads the data member QSSGRenderNode *
    #      QQuick3DSceneRenderer::m_sceneRootNode
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer15m_sceneRootNode',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderNode
    return QSSGRenderNode._cuteAt(address)

  @m_importSceneRootNode.GET
  def _getM_importSceneRootNode(self) -> Optional[QSSGRenderNode]:
    """
    Reads Qt's data member 'QSSGRenderNode *
    QQuick3DSceneRenderer::m_importSceneRootNode'.
    """
    #  reads the data member QSSGRenderNode *
    #      QQuick3DSceneRenderer::m_importSceneRootNode
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer21m_importSceneRootNode',
    )
    from ..QtQuick3DRuntimeRender import QSSGRenderNode
    return QSSGRenderNode._cuteAt(address)

  @m_prepared.GET
  def _getM_prepared(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneRenderer::m_prepared'.
    """
    #  reads the data member bool QQuick3DSceneRenderer::m_prepared
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer10m_prepared',
    )

  @lmOptions.GET
  def _getLmOptions(self) -> QSSGLightmapperOptions:
    """
    Reads Qt's data member 'QSSGLightmapperOptions
    QQuick3DSceneRenderer::lmOptions' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuick3DSceneRenderer. It keeps this object alive while it is held.
    """
    #  reads the data member QSSGLightmapperOptions
    #      QQuick3DSceneRenderer::lmOptions
    address = self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer9lmOptions',
    )
    from ..QtQuick3DRuntimeRender import QSSGLightmapperOptions
    return QSSGLightmapperOptions._cuteInside(address, self)

  @m_lightmapBakingFromCmdRequested.GET
  def _getM_lightmapBakingFromCmdRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneRenderer::m_lightmapBakingFromCmdRequested'.
    """
    #  reads the data member bool
    #      QQuick3DSceneRenderer::m_lightmapBakingFromCmdRequested
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer32m_lightmapBakingFromCmdRequest'
        'ed',
    )

  @m_lightmapDenoisingFromCmdRequested.GET
  def _getM_lightmapDenoisingFromCmdRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneRenderer::m_lightmapDenoisingFromCmdRequested'.
    """
    #  reads the data member bool
    #      QQuick3DSceneRenderer::m_lightmapDenoisingFromCmdRequested
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer35m_lightmapDenoisingFromCmdRequ'
        'ested',
    )

  @m_requestedFramesCount.GET
  def _getM_requestedFramesCount(self) -> int:
    """
    Reads Qt's data member 'int
    QQuick3DSceneRenderer::m_requestedFramesCount'.
    """
    #  reads the data member int
    #      QQuick3DSceneRenderer::m_requestedFramesCount
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer22m_requestedFramesCount',
    )

  @m_postProcessingStack.GET
  def _getM_postProcessingStack(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuick3DSceneRenderer::m_postProcessingStack'.
    """
    #  reads the data member bool
    #      QQuick3DSceneRenderer::m_postProcessingStack
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer21m_postProcessingStack',
    )

  @m_useFBO.GET
  def _getM_useFBO(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DSceneRenderer::m_useFBO'.
    """
    #  reads the data member bool QQuick3DSceneRenderer::m_useFBO
    return self.uglySide.call('ritual_get_21QQuick3DSceneRenderer8m_useFBO')

  @profilingId.GET
  def _getProfilingId(self) -> int:
    """
    Reads Qt's data member 'int QQuick3DSceneRenderer::profilingId'.
    """
    #  reads the data member int QQuick3DSceneRenderer::profilingId
    return self.uglySide.call(
        'ritual_get_21QQuick3DSceneRenderer11profilingId',
    )

  def surfaceSize(self) -> QSize:
    """
    Calls Qt's 'QSize QQuick3DSceneRenderer::surfaceSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#surfaceSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QQuick3DSceneRenderer::surfaceSize() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuick3DSceneRenderer11surfaceSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_layer.SET
  def _setM_layer(self, value: QSSGRenderLayer) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer *
    QQuick3DSceneRenderer::m_layer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGRenderLayer, NoneType)):
      raise TypeException('m_layer', value, QSSGRenderLayer, NoneType)
    #  writes the data member QSSGRenderLayer *
    #      QQuick3DSceneRenderer::m_layer
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer7m_layer', self._addressOf(value),
    )

  @m_surfaceSize.SET
  def _setM_surfaceSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QQuick3DSceneRenderer::m_surfaceSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_surfaceSize', value, QSize)
    #  writes the data member QSize QQuick3DSceneRenderer::m_surfaceSize
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer13m_surfaceSize',
        self._valueOf(value),
    )

  @fboNode.SET
  def _setFboNode(self, value: SGFramebufferObjectNode) -> None:
    """
    Writes Qt's data member 'SGFramebufferObjectNode *
    QQuick3DSceneRenderer::fboNode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import SGFramebufferObjectNode
    if not isinstance(value, (SGFramebufferObjectNode, NoneType)):
      raise TypeException(
          'fboNode', value, SGFramebufferObjectNode, NoneType)
    #  writes the data member SGFramebufferObjectNode *
    #      QQuick3DSceneRenderer::fboNode
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer7fboNode', self._addressOf(value),
    )

  @m_aaIsDirty.SET
  def _setM_aaIsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneRenderer::m_aaIsDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_aaIsDirty', value, bool)
    #  writes the data member bool QQuick3DSceneRenderer::m_aaIsDirty
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer11m_aaIsDirty', value,
    )

  @m_temporalIsDirty.SET
  def _setM_temporalIsDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneRenderer::m_temporalIsDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_temporalIsDirty', value, bool)
    #  writes the data member bool QQuick3DSceneRenderer::m_temporalIsDirty
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer17m_temporalIsDirty', value,
    )

  @m_timeBasedAA.SET
  def _setM_timeBasedAA(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneRenderer::m_timeBasedAA'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_timeBasedAA', value, bool)
    #  writes the data member bool QQuick3DSceneRenderer::m_timeBasedAA
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer13m_timeBasedAA', value,
    )

  @m_texture.SET
  def _setM_texture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture * QQuick3DSceneRenderer::m_texture'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_texture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture * QQuick3DSceneRenderer::m_texture
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer9m_texture',
        self._addressOf(value),
    )

  @m_textureRenderTarget.SET
  def _setM_textureRenderTarget(
      self,
      value: QRhiTextureRenderTarget,
  ) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    QQuick3DSceneRenderer::m_textureRenderTarget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException(
          'm_textureRenderTarget', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      QQuick3DSceneRenderer::m_textureRenderTarget
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer21m_textureRenderTarget',
        self._addressOf(value),
    )

  @m_textureRenderPassDescriptor.SET
  def _setM_textureRenderPassDescriptor(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QQuick3DSceneRenderer::m_textureRenderPassDescriptor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_textureRenderPassDescriptor', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QQuick3DSceneRenderer::m_textureRenderPassDescriptor
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer29m_textureRenderPassDescriptor',
        self._addressOf(value),
    )

  @m_ssaaTextureToTextureRenderTarget.SET
  def _setM_ssaaTextureToTextureRenderTarget(
      self,
      value: QRhiTextureRenderTarget,
  ) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderTarget'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException(
          'm_ssaaTextureToTextureRenderTarget', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderTarget
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer34m_ssaaTextureToTextureRenderTa'
        'rget',
        self._addressOf(value),
    )

  @m_ssaaTextureToTextureRenderPassDescriptor.SET
  def _setM_ssaaTextureToTextureRenderPassDescriptor(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderPassDescriptor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_ssaaTextureToTextureRenderPassDescriptor', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QQuick3DSceneRenderer::m_ssaaTextureToTextureRenderPassDescriptor
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer42m_ssaaTextureToTextureRenderPa'
        'ssDescriptor',
        self._addressOf(value),
    )

  @m_msaaRenderBufferLegacy.SET
  def _setM_msaaRenderBufferLegacy(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QQuick3DSceneRenderer::m_msaaRenderBufferLegacy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'm_msaaRenderBufferLegacy', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QQuick3DSceneRenderer::m_msaaRenderBufferLegacy
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer24m_msaaRenderBufferLegacy',
        self._addressOf(value),
    )

  @m_msaaRenderTexture.SET
  def _setM_msaaRenderTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_msaaRenderTexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_msaaRenderTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_msaaRenderTexture
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer19m_msaaRenderTexture',
        self._addressOf(value),
    )

  @m_msaaMultiViewRenderBuffer.SET
  def _setM_msaaMultiViewRenderBuffer(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_msaaMultiViewRenderBuffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_msaaMultiViewRenderBuffer', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_msaaMultiViewRenderBuffer
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer27m_msaaMultiViewRenderBuffer',
        self._addressOf(value),
    )

  @m_ssaaTexture.SET
  def _setM_ssaaTexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_ssaaTexture'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_ssaaTexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_ssaaTexture
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer13m_ssaaTexture',
        self._addressOf(value),
    )

  @m_temporalAATexture.SET
  def _setM_temporalAATexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_temporalAATexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_temporalAATexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_temporalAATexture
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer19m_temporalAATexture',
        self._addressOf(value),
    )

  @m_prevTempAATexture.SET
  def _setM_prevTempAATexture(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_prevTempAATexture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_prevTempAATexture', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_prevTempAATexture
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer19m_prevTempAATexture',
        self._addressOf(value),
    )

  @m_temporalAARenderTarget.SET
  def _setM_temporalAARenderTarget(
      self,
      value: QRhiTextureRenderTarget,
  ) -> None:
    """
    Writes Qt's data member 'QRhiTextureRenderTarget *
    QQuick3DSceneRenderer::m_temporalAARenderTarget'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTextureRenderTarget
    if not isinstance(value, (QRhiTextureRenderTarget, NoneType)):
      raise TypeException(
          'm_temporalAARenderTarget', value, QRhiTextureRenderTarget, NoneType)
    #  writes the data member QRhiTextureRenderTarget *
    #      QQuick3DSceneRenderer::m_temporalAARenderTarget
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer24m_temporalAARenderTarget',
        self._addressOf(value),
    )

  @m_temporalAARenderPassDescriptor.SET
  def _setM_temporalAARenderPassDescriptor(
      self,
      value: QRhiRenderPassDescriptor,
  ) -> None:
    """
    Writes Qt's data member 'QRhiRenderPassDescriptor *
    QQuick3DSceneRenderer::m_temporalAARenderPassDescriptor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderPassDescriptor
    if not isinstance(value, (QRhiRenderPassDescriptor, NoneType)):
      raise TypeException(
          'm_temporalAARenderPassDescriptor', value, QRhiRenderPassDescriptor, NoneType)
    #  writes the data member QRhiRenderPassDescriptor *
    #      QQuick3DSceneRenderer::m_temporalAARenderPassDescriptor
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer32m_temporalAARenderPassDescript'
        'or',
        self._addressOf(value),
    )

  @m_depthStencilBuffer.SET
  def _setM_depthStencilBuffer(self, value: QRhiRenderBuffer) -> None:
    """
    Writes Qt's data member 'QRhiRenderBuffer *
    QQuick3DSceneRenderer::m_depthStencilBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiRenderBuffer
    if not isinstance(value, (QRhiRenderBuffer, NoneType)):
      raise TypeException(
          'm_depthStencilBuffer', value, QRhiRenderBuffer, NoneType)
    #  writes the data member QRhiRenderBuffer *
    #      QQuick3DSceneRenderer::m_depthStencilBuffer
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer20m_depthStencilBuffer',
        self._addressOf(value),
    )

  @m_multiViewDepthStencilBuffer.SET
  def _setM_multiViewDepthStencilBuffer(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QQuick3DSceneRenderer::m_multiViewDepthStencilBuffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_multiViewDepthStencilBuffer', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QQuick3DSceneRenderer::m_multiViewDepthStencilBuffer
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer29m_multiViewDepthStencilBuffer',
        self._addressOf(value),
    )

  @m_textureNeedsFlip.SET
  def _setM_textureNeedsFlip(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneRenderer::m_textureNeedsFlip'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_textureNeedsFlip', value, bool)
    #  writes the data member bool QQuick3DSceneRenderer::m_textureNeedsFlip
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer18m_textureNeedsFlip', value,
    )

  @m_backgroundMode.SET
  def _setM_backgroundMode(self, value: QSSGRenderLayer.Background) -> None:
    """
    Writes Qt's data member 'QSSGRenderLayer::Background
    QQuick3DSceneRenderer::m_backgroundMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderLayer.Background):
      raise TypeException(
          'm_backgroundMode', value, QSSGRenderLayer.Background)
    #  writes the data member QSSGRenderLayer::Background
    #      QQuick3DSceneRenderer::m_backgroundMode
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer16m_backgroundMode', value.value,
    )

  @m_userBackgroundColor.SET
  def _setM_userBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuick3DSceneRenderer::m_userBackgroundColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_userBackgroundColor', value, QColor)
    #  writes the data member QColor
    #      QQuick3DSceneRenderer::m_userBackgroundColor
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer21m_userBackgroundColor',
        self._valueOf(value),
    )

  @m_linearBackgroundColor.SET
  def _setM_linearBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuick3DSceneRenderer::m_linearBackgroundColor'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_linearBackgroundColor', value, QColor)
    #  writes the data member QColor
    #      QQuick3DSceneRenderer::m_linearBackgroundColor
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer23m_linearBackgroundColor',
        self._valueOf(value),
    )

  @m_tonemappedBackgroundColor.SET
  def _setM_tonemappedBackgroundColor(self, value: QColor) -> None:
    """
    Writes Qt's data member 'QColor
    QQuick3DSceneRenderer::m_tonemappedBackgroundColor'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QColor
    if not isinstance(value, QColor):
      raise TypeException('m_tonemappedBackgroundColor', value, QColor)
    #  writes the data member QColor
    #      QQuick3DSceneRenderer::m_tonemappedBackgroundColor
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer27m_tonemappedBackgroundColor',
        self._valueOf(value),
    )

  @m_samples.SET
  def _setM_samples(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DSceneRenderer::m_samples'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_samples', value, int)
    #  writes the data member int QQuick3DSceneRenderer::m_samples
    self.uglySide.call('ritual_set_21QQuick3DSceneRenderer9m_samples', value)

  @m_effectSystem.SET
  def _setM_effectSystem(self, value: QSSGRhiEffectSystem) -> None:
    """
    Writes Qt's data member 'QSSGRhiEffectSystem *
    QQuick3DSceneRenderer::m_effectSystem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRhiEffectSystem
    if not isinstance(value, (QSSGRhiEffectSystem, NoneType)):
      raise TypeException(
          'm_effectSystem', value, QSSGRhiEffectSystem, NoneType)
    #  writes the data member QSSGRhiEffectSystem *
    #      QQuick3DSceneRenderer::m_effectSystem
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer14m_effectSystem',
        self._addressOf(value),
    )

  @m_sceneRootNode.SET
  def _setM_sceneRootNode(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode *
    QQuick3DSceneRenderer::m_sceneRootNode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderNode
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException('m_sceneRootNode', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode *
    #      QQuick3DSceneRenderer::m_sceneRootNode
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer15m_sceneRootNode',
        self._addressOf(value),
    )

  @m_importSceneRootNode.SET
  def _setM_importSceneRootNode(self, value: QSSGRenderNode) -> None:
    """
    Writes Qt's data member 'QSSGRenderNode *
    QQuick3DSceneRenderer::m_importSceneRootNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGRenderNode
    if not isinstance(value, (QSSGRenderNode, NoneType)):
      raise TypeException(
          'm_importSceneRootNode', value, QSSGRenderNode, NoneType)
    #  writes the data member QSSGRenderNode *
    #      QQuick3DSceneRenderer::m_importSceneRootNode
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer21m_importSceneRootNode',
        self._addressOf(value),
    )

  @m_prepared.SET
  def _setM_prepared(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneRenderer::m_prepared'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_prepared', value, bool)
    #  writes the data member bool QQuick3DSceneRenderer::m_prepared
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer10m_prepared', value,
    )

  @lmOptions.SET
  def _setLmOptions(self, value: QSSGLightmapperOptions) -> None:
    """
    Writes Qt's data member 'QSSGLightmapperOptions
    QQuick3DSceneRenderer::lmOptions'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3DRuntimeRender import QSSGLightmapperOptions
    if not isinstance(value, QSSGLightmapperOptions):
      raise TypeException('lmOptions', value, QSSGLightmapperOptions)
    #  writes the data member QSSGLightmapperOptions
    #      QQuick3DSceneRenderer::lmOptions
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer9lmOptions', self._valueOf(value),
    )

  @m_lightmapBakingFromCmdRequested.SET
  def _setM_lightmapBakingFromCmdRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneRenderer::m_lightmapBakingFromCmdRequested'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lightmapBakingFromCmdRequested', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneRenderer::m_lightmapBakingFromCmdRequested
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer32m_lightmapBakingFromCmdRequest'
        'ed',
        value,
    )

  @m_lightmapDenoisingFromCmdRequested.SET
  def _setM_lightmapDenoisingFromCmdRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneRenderer::m_lightmapDenoisingFromCmdRequested'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_lightmapDenoisingFromCmdRequested', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneRenderer::m_lightmapDenoisingFromCmdRequested
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer35m_lightmapDenoisingFromCmdRequ'
        'ested',
        value,
    )

  @m_requestedFramesCount.SET
  def _setM_requestedFramesCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuick3DSceneRenderer::m_requestedFramesCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_requestedFramesCount', value, int)
    #  writes the data member int
    #      QQuick3DSceneRenderer::m_requestedFramesCount
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer22m_requestedFramesCount', value,
    )

  @m_postProcessingStack.SET
  def _setM_postProcessingStack(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuick3DSceneRenderer::m_postProcessingStack'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_postProcessingStack', value, bool)
    #  writes the data member bool
    #      QQuick3DSceneRenderer::m_postProcessingStack
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer21m_postProcessingStack', value,
    )

  @m_useFBO.SET
  def _setM_useFBO(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DSceneRenderer::m_useFBO'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_useFBO', value, bool)
    #  writes the data member bool QQuick3DSceneRenderer::m_useFBO
    self.uglySide.call('ritual_set_21QQuick3DSceneRenderer8m_useFBO', value)

  @profilingId.SET
  def _setProfilingId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuick3DSceneRenderer::profilingId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('profilingId', value, int)
    #  writes the data member int QQuick3DSceneRenderer::profilingId
    self.uglySide.call(
        'ritual_set_21QQuick3DSceneRenderer11profilingId', value,
    )

  @overload(bool)
  def setGlobalPickingEnabled(self, isEnabled: bool) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::setGlobalPickingEnabled(bool
    isEnabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#setGlobalPickingEnabled

    Parameters
    ----------

    isEnabled : bool
      Passed on as it is.
    """
    #  void QQuick3DSceneRenderer::setGlobalPickingEnabled(bool isEnabled)
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer23setGlobalPickingEnabledEb',
        isEnabled,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DSceneRenderer:
    """
    Gives a new QQuick3DSceneRenderer made by Qt's copy constructor: a C++
    QQuick3DSceneRenderer of its own, which Python owns, holding what this
    one holds.
    """
    return QQuick3DSceneRenderer(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DSceneRenderer:
    """As '__copy__': C++ copies a QQuick3DSceneRenderer whole."""
    return QQuick3DSceneRenderer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderContextInterface)
  @overload(NoneType)
  def __init__(self, rci: Optional[QSSGRenderContextInterface]) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DSceneRenderer::QQuick3DSceneRenderer(const
    std::shared_ptr<QSSGRenderContextInterface> &rci)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#QQuick3DSceneRenderer

    Parameters
    ----------

    rci : Optional[QSSGRenderContextInterface]
      Passed on as a std::shared_ptr<QSSGRenderContextInterface> Qt shares
      the object by: the one the object holds, or, for an object Python owned
      alone, a first one, which takes the object over. None is passed on as
      no object.
    """
    #  QQuick3DSceneRenderer::QQuick3DSceneRenderer(const
    #      std::shared_ptr<QSSGRenderContextInterface> &rci)
    self._noteCreation(QQuick3DSceneRenderer, lambda: Rituals.callFrom(
        'QtQuick3D',
        'ritual_ZN21QQuick3DSceneRendererC1ERKSt10shared_ptrI26QSSGRenderCo'
        'ntextInterfaceE',
        self._sharedOf(rci, 'QtQuick3D',
        'QQuick3DSceneRenderer__ssp_QSSGRenderContextInterface'),
    ))

  @overload(THIS)
  def __init__(self, other: QQuick3DSceneRenderer) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DSceneRenderer::QQuick3DSceneRenderer(const QQuick3DSceneRenderer
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#QQuick3DSceneRenderer

    Parameters
    ----------

    other : QQuick3DSceneRenderer
      Passed on as a value: Qt reads the C++ QQuick3DSceneRenderer, which
      stays Python's own.
    """
    #  QQuick3DSceneRenderer::QQuick3DSceneRenderer(const
    #      QQuick3DSceneRenderer &other)
    self._noteCreation(QQuick3DSceneRenderer, lambda: Rituals.callFrom(
        'QtQuick3D', 'ritual_ZN21QQuick3DSceneRendererC1ERKS_',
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

  def beginFrame(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::beginFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#beginFrame
    """
    #  void QQuick3DSceneRenderer::beginFrame()
    self.uglySide.call('ritual_ZN21QQuick3DSceneRenderer10beginFrameEv')

  def endFrame(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::endFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#endFrame
    """
    #  void QQuick3DSceneRenderer::endFrame()
    self.uglySide.call('ritual_ZN21QQuick3DSceneRenderer8endFrameEv')

  @overload(QRect, float)
  def rhiPrepare(self, viewport: QRect, displayPixelRatio: float) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::rhiPrepare(const QRect &viewport,
    qreal displayPixelRatio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#rhiPrepare

    Parameters
    ----------

    viewport : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    displayPixelRatio : float
      Passed on as it is.
    """
    #  void QQuick3DSceneRenderer::rhiPrepare(const QRect &viewport, qreal
    #      displayPixelRatio)
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer10rhiPrepareERK5QRectd',
        self._valueOf(viewport), displayPixelRatio,
    )

  def rhiRender(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::rhiRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#rhiRender
    """
    #  void QQuick3DSceneRenderer::rhiRender()
    self.uglySide.call('ritual_ZN21QQuick3DSceneRenderer9rhiRenderEv')

  def invalidateFramebufferObject(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::invalidateFramebufferObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html
    """
    #  void QQuick3DSceneRenderer::invalidateFramebufferObject()
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer27invalidateFramebufferObjectEv',
    )

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#releaseCachedResources
    """
    #  void QQuick3DSceneRenderer::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer22releaseCachedResourcesEv',
    )

  @overload(QPointF)
  def getRayFromViewportPos(self, pos: QPointF) -> Optional[QSSGRenderRay]:
    """
    Calls Qt's 'std::optional<QSSGRenderRay>
    QQuick3DSceneRenderer::getRayFromViewportPos(const QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#getRayFromViewportPos

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Returns
    -------

    Optional[QSSGRenderRay]
      A new cute QSSGRenderRay around the copy Qt gave back. Python owns it.
      None where Qt gave back none.
    """
    #  std::optional<QSSGRenderRay>
    #      QQuick3DSceneRenderer::getRayFromViewportPos(const QPointF &pos)
    address = self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer21getRayFromViewportPosERK7QPointF',
        self._valueOf(pos, 'QPointF'),
    )
    if address is None:
      return None
    from ..QtQuick3DRuntimeRender import QSSGRenderRay
    return QSSGRenderRay._cuteOwning(address)

  @overload(QVector3D, float, QSSGRenderNode)
  @overload(QVector3D, float, NoneType)
  def syncPickClosestPoint(
      self,
      center: QVector3D,
      radiusSquared: float,
      node: Optional[QSSGRenderNode],
  ) -> Optional[QSSGRenderPickResult]:
    """
    Calls Qt's 'std::optional<QSSGRenderPickResult>
    QQuick3DSceneRenderer::syncPickClosestPoint(const QVector3D &center,
    float radiusSquared, QSSGRenderNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#syncPickClosestPoint

    Parameters
    ----------

    center : QVector3D
      Passed on as a value: Qt reads the C++ QVector3D, which stays Python's
      own.

    radiusSquared : float
      Passed on as it is.

    node : Optional[QSSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSSGRenderPickResult]
      A new cute QSSGRenderPickResult around the copy Qt gave back. Python
      owns it. None where Qt gave back none.
    """
    #  std::optional<QSSGRenderPickResult>
    #      QQuick3DSceneRenderer::syncPickClosestPoint(const QVector3D
    #      &center, float radiusSquared, QSSGRenderNode *node)
    address = self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer20syncPickClosestPointERK9QVector3'
        'DfP14QSSGRenderNode',
        self._valueOf(center), radiusSquared, self._addressOf(node),
    )
    if address is None:
      return None
    from ..QtQuick3DRuntimeRender import QSSGRenderPickResult
    return QSSGRenderPickResult._cuteOwning(address)

  def renderStats(self) -> Optional[QQuick3DRenderStats]:
    """
    Calls Qt's 'QQuick3DRenderStats *QQuick3DSceneRenderer::renderStats()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#renderStats

    Returns
    -------

    Optional[QQuick3DRenderStats]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DRenderStats *QQuick3DSceneRenderer::renderStats()
    address = self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer11renderStatsEv',
    )
    from . import QQuick3DRenderStats
    return QQuick3DRenderStats._cuteAt(address)

  def releaseAaDependentRhiResources(self) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneRenderer::releaseAaDependentRhiResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html
    """
    #  void QQuick3DSceneRenderer::releaseAaDependentRhiResources()
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer30releaseAaDependentRhiResourcesEv',
    )

  @overload(QSSGRenderLayer, QQuick3DViewport, QList[QSSGRenderGraphObject])
  def updateLayerNode(
      self,
      layerNode: QSSGRenderLayer,
      view3D: QQuick3DViewport,
      resourceLoaders: QList[QSSGRenderGraphObject],
  ) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::updateLayerNode(QSSGRenderLayer
    &layerNode, const QQuick3DViewport &view3D, const
    QList<QSSGRenderGraphObject *> &resourceLoaders)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#updateLayerNode

    Parameters
    ----------

    layerNode : QSSGRenderLayer
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    view3D : QQuick3DViewport
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    resourceLoaders : QList[QSSGRenderGraphObject]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQuick3DSceneRenderer::updateLayerNode(QSSGRenderLayer
    #      &layerNode, const QQuick3DViewport &view3D, const
    #      QList<QSSGRenderGraphObject *> &resourceLoaders)
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer15updateLayerNodeER15QSSGRenderLay'
        'erRK16QQuick3DViewportRK5QListIP21QSSGRenderGraphObjectE',
        self._addressOf(layerNode), self._addressOf(view3D),
        self._valueOf(resourceLoaders),
    )

  @overload(QSSGRenderNode)
  @overload(NoneType)
  def addNodeToLayer(self, node: Optional[QSSGRenderNode]) -> None:
    """
    Calls Qt's 'void QQuick3DSceneRenderer::addNodeToLayer(QSSGRenderNode
    *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#addNodeToLayer

    Parameters
    ----------

    node : Optional[QSSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneRenderer::addNodeToLayer(QSSGRenderNode *node)
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer14addNodeToLayerEP14QSSGRenderNode',
        self._addressOf(node),
    )

  @overload(QSSGRenderNode)
  @overload(NoneType)
  def removeNodeFromLayer(self, node: Optional[QSSGRenderNode]) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneRenderer::removeNodeFromLayer(QSSGRenderNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html#removeNodeFromLayer

    Parameters
    ----------

    node : Optional[QSSGRenderNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneRenderer::removeNodeFromLayer(QSSGRenderNode *node)
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer19removeNodeFromLayerEP14QSSGRende'
        'rNode',
        self._addressOf(node),
    )

  @overload(QQuick3DViewport)
  @overload(NoneType)
  def maybeSetupLightmapBaking(
      self,
      view3D: Optional[QQuick3DViewport],
  ) -> None:
    """
    Calls Qt's 'void
    QQuick3DSceneRenderer::maybeSetupLightmapBaking(QQuick3DViewport
    *view3D)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dscenerenderer.html

    Parameters
    ----------

    view3D : Optional[QQuick3DViewport]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuick3DSceneRenderer::maybeSetupLightmapBaking(QQuick3DViewport
    #      *view3D)
    self.uglySide.call(
        'ritual_ZN21QQuick3DSceneRenderer24maybeSetupLightmapBakingEP16QQui'
        'ck3DViewport',
        self._addressOf(view3D),
    )

  @staticmethod
  def renderToRhiTexture(*__, **_) -> Never:
    """
    Qt's 'QRhiTexture *QQuick3DSceneRenderer::renderToRhiTexture(QQuickWindow
    *qw)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'QSSG_prepareFrame_entry'.
    """
    raise NotImplementedError(
        "'QQuick3DSceneRenderer.renderToRhiTexture' has no cute function "
        "yet. Qt's 'QRhiTexture "
        "*QQuick3DSceneRenderer::renderToRhiTexture(QQuickWindow *qw)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'QSSG_prepareFrame_entry'.")

  @staticmethod
  def syncPick(*__, **_) -> Never:
    """
    Qt's 'PickResultList QQuick3DSceneRenderer::syncPick(const QSSGRenderRay
    &ray)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DSceneRenderer.syncPick' has no cute function yet. Qt's "
        "'PickResultList QQuick3DSceneRenderer::syncPick(const "
        "QSSGRenderRay &ray)': gives a type Python has no way to take yet.")

  @staticmethod
  def syncPickAll(*__, **_) -> Never:
    """
    Qt's 'PickResultList QQuick3DSceneRenderer::syncPickAll(const
    QSSGRenderRay &ray)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DSceneRenderer.syncPickAll' has no cute function yet. Qt's "
        "'PickResultList QQuick3DSceneRenderer::syncPickAll(const "
        "QSSGRenderRay &ray)': gives a type Python has no way to take yet.")

  @staticmethod
  def syncPickInFrustum(*__, **_) -> Never:
    """
    Qt's 'QList<const QSSGRenderNode *>
    QQuick3DSceneRenderer::syncPickInFrustum(const QSSGFrustum &frustum)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DSceneRenderer.syncPickInFrustum' has no cute function "
        "yet. Qt's 'QList<const QSSGRenderNode *> "
        "QQuick3DSceneRenderer::syncPickInFrustum(const QSSGFrustum "
        "&frustum)': gives a type Python has no way to take yet.")

  @staticmethod
  def syncPickOne(*__, **_) -> Never:
    """
    Qt's 'PickResultList QQuick3DSceneRenderer::syncPickOne(const
    QSSGRenderRay &ray, QSSGRenderNode *node)': gives a type Python has no
    way to take yet.
    """
    raise NotImplementedError(
        "'QQuick3DSceneRenderer.syncPickOne' has no cute function yet. Qt's "
        "'PickResultList QQuick3DSceneRenderer::syncPickOne(const "
        "QSSGRenderRay &ray, QSSGRenderNode *node)': gives a type Python "
        "has no way to take yet.")

  @staticmethod
  def syncPickSubset(*__, **_) -> Never:
    """
    Qt's 'PickResultList QQuick3DSceneRenderer::syncPickSubset(const
    QSSGRenderRay &ray, QVarLengthArray<QSSGRenderNode *> subset)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQuick3DSceneRenderer.syncPickSubset' has no cute function yet. "
        "Qt's 'PickResultList QQuick3DSceneRenderer::syncPickSubset(const "
        "QSSGRenderRay &ray, QVarLengthArray<QSSGRenderNode *> subset)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def synchronize(*__, **_) -> Never:
    """
    Qt's 'void QQuick3DSceneRenderer::synchronize(QQuick3DViewport *view3D,
    const QSize &size, float dpr)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'QSSG_synchronize'; did you mean 'synchronize'?.
    """
    raise NotImplementedError(
        "'QQuick3DSceneRenderer.synchronize' has no cute function yet. Qt's "
        "'void QQuick3DSceneRenderer::synchronize(QQuick3DViewport *view3D, "
        "const QSize &size, float dpr)': Qt's library has no name for it, "
        "and its code in Qt's source does not compile apart from its file: "
        "use of undeclared identifier 'QSSG_synchronize'; did you mean "
        "'synchronize'?.")
