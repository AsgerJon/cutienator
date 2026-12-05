"""
QSSGRenderSkyMaterialManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderSkyMaterialManager to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGRenderContextInterface, QSSGRenderImageTexture
  from . import QSSGRenderSkyMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGRenderContextInterface = WAIT['QSSGRenderContextInterface']
  QSSGRenderSkyMaterial = WAIT['QSSGRenderSkyMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSSGRenderSkyMaterialManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderSkyMaterialManager: a plain Python object
  standing in front of one C++ QSSGRenderSkyMaterialManager.

  What exists
  -----------

  Every function of Qt's QSSGRenderSkyMaterialManager that has a ritual and
  that Python can call so far, 4 names in all: 'releaseCachedResources',
  'resolve', 'ensureEnvironmentMap', 'clearPrefilterCache'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderSkyMaterialManager that Python can read are attributes, 14 in
  all: 'm_context', 'm_skyIblTexture', 'm_envCubeMap',
  'm_prefilteredCubeMap', 'm_cubeMapSize', 'm_prefilteredMipCount',
  'm_prefilterAccumulators', 'm_finalizeIblPending', 'm_accumulatedSamples',
  'm_accumIblSampleCount', 'm_haveConvergedResult',
  'm_envTailMipsInitialized', 'm_prefilteredTailMipsInitialized', 'm_cache';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderSkyMaterialManager::~QSSGRenderSkyMaterialManager()': the
    destructor: Python never removes a C++ QSSGRenderSkyMaterialManager.

  What has no ritual
  ------------------

  11 of the 17 functions Qt declares: 8 the compiler refuses its ritual as it
  would be written here; 2 forbidden; 1 takes or gives a type that cannot be
  passed yet.

  What to expect
  --------------

  - The C++ QSSGRenderSkyMaterialManager is created at the first use, not by
    'QSSGRenderSkyMaterialManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderSkyMaterialManager.
  - Each name of Qt's QSSGRenderSkyMaterialManager that has no cute function
    yet, 'computeFrameState', 'deriveCycleState', 'ensureSharedResources',
    'ensureTextures', 'initializeTailMips', 'renderEnvironmentCube',
    'runEnvironmentMipChain', 'runPrefilterCycle',
    'validateAndUpdateCacheKey', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QSSGRenderSkyMaterialManager, each a class
  #  in here as in C++.

  class PrefilterResourceCache(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QSSGRenderSkyMaterialManager::PrefilterResourceCache: a plain Python
    object standing in front of one C++
    QSSGRenderSkyMaterialManager::PrefilterResourceCache.

    C++ hands a QSSGRenderSkyMaterialManager::PrefilterResourceCache around
    as a copy, so every C++
    QSSGRenderSkyMaterialManager::PrefilterResourceCache behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QSSGRenderSkyMaterialManager::PrefilterResourceCache
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QSSGRenderSkyMaterialManager::PrefilterResourceCache that
    Python can read are attributes, 22 in all: 'environmentMapSize',
    'enableIBL', 'prefilterTotalMipCount', 'envCubeMap',
    'prefilteredCubeMap', 'prefilterAccumulators', 'envShaderPipeline',
    'vertexBuffer', 'uBuf', 'uBufSlice', 'uBufNormalize', 'uBufIrradiance',
    'envFaceTargets', 'prefilterTargets', 'accumPreserveFaceTargets',
    'accumClearFaceTargets', 'sliceSrb', 'irradianceSrb', 'envMapPipeline',
    'slicePipeline', 'normalizeCubePipeline', 'irradiancePipeline'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      ~PrefilterResourceCache()': the destructor: Python removes its C++
      QSSGRenderSkyMaterialManager::PrefilterResourceCache by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QSSGRenderSkyMaterialManager::PrefilterResourceCache is created
      at the first use, not by
      'QSSGRenderSkyMaterialManager::PrefilterResourceCache(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QSSGRenderSkyMaterialManager::PrefilterResourceCache back gives a copy
      the ritual made for Python, in a new cute
      QSSGRenderSkyMaterialManager::PrefilterResourceCache.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGRenderSkyMaterialManager::PrefilterResourceCache'

    #  Qt's '~QSSGRenderSkyMaterialManager::PrefilterResourceCache()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QSSGRenderSkyMaterialManager::PrefilterResourceCache behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN28QSSGRenderSkyMaterialManager22PrefilterResourceCacheD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QSSGRenderSkyMaterialManager::PrefilterResourceCache, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    environmentMapSize = Field()
    enableIBL = Field()
    prefilterTotalMipCount = Field()
    envCubeMap = Field()
    prefilteredCubeMap = Field()
    prefilterAccumulators = Field()
    envShaderPipeline = Field()
    vertexBuffer = Field()
    uBuf = Field()
    uBufSlice = Field()
    uBufNormalize = Field()
    uBufIrradiance = Field()
    envFaceTargets = Field()
    prefilterTargets = Field()
    accumPreserveFaceTargets = Field()
    accumClearFaceTargets = Field()
    sliceSrb = Field()
    irradianceSrb = Field()
    envMapPipeline = Field()
    slicePipeline = Field()
    normalizeCubePipeline = Field()
    irradiancePipeline = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @environmentMapSize.GET
    def _getEnvironmentMapSize(self) -> QSize:
      """
      Reads Qt's data member 'QSize
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::environmentMapSize'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QSSGRenderSkyMaterialManager::PrefilterResourceCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSize
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      environmentMapSize
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e18environmentMapSize',
      )
      from ..QtCore import QSize
      return QSize._cuteInside(address, self)

    @enableIBL.GET
    def _getEnableIBL(self) -> bool:
      """
      Reads Qt's data member 'bool
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::enableIBL'.
      """
      #  reads the data member bool
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::enableIBL
      return self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e9enableIBL',
      )

    @prefilterTotalMipCount.GET
    def _getPrefilterTotalMipCount(self) -> int:
      """
      Reads Qt's data member 'int
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterTotalMipCount'.
      """
      #  reads the data member int
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilterTotalMipCount
      return self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e22prefilterTotalMipCount',
      )

    @envCubeMap.GET
    def _getEnvCubeMap(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envCubeMap'.
      """
      #  reads the data member QRhiTexture *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envCubeMap
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e10envCubeMap',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @prefilteredCubeMap.GET
    def _getPrefilteredCubeMap(self) -> Optional[QRhiTexture]:
      """
      Reads Qt's data member 'QRhiTexture *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilteredCubeMap'.
      """
      #  reads the data member QRhiTexture *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilteredCubeMap
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e18prefilteredCubeMap',
      )
      from ..QtGui import QRhiTexture
      return QRhiTexture._cuteAt(address)

    @prefilterAccumulators.GET
    def _getPrefilterAccumulators(self) -> QList[QRhiTexture]:
      """
      Reads Qt's data member 'QList<QRhiTexture *>
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterAccumulators'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QSSGRenderSkyMaterialManager::PrefilterResourceCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QRhiTexture *>
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilterAccumulators
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e21prefilterAccumulators',
      )
      from ..QtGui import QRhiTexture
      return QList[QRhiTexture]._cuteInside(address, self)

    @envShaderPipeline.GET
    def _getEnvShaderPipeline(self) -> Optional[QSSGRhiShaderPipeline]:
      """
      Reads Qt's data member 'QSSGRhiShaderPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envShaderPipeline'.
      """
      #  reads the data member QSSGRhiShaderPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      envShaderPipeline
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e17envShaderPipeline',
      )
      from . import QSSGRhiShaderPipeline
      return QSSGRhiShaderPipeline._cuteAt(address)

    @vertexBuffer.GET
    def _getVertexBuffer(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::vertexBuffer'.
      """
      #  reads the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      vertexBuffer
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e12vertexBuffer',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @uBuf.GET
    def _getUBuf(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBuf'.
      """
      #  reads the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBuf
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e4uBuf',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @uBufSlice.GET
    def _getUBufSlice(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufSlice'.
      """
      #  reads the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufSlice
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e9uBufSlice',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @uBufNormalize.GET
    def _getUBufNormalize(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufNormalize'.
      """
      #  reads the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      uBufNormalize
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e13uBufNormalize',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @uBufIrradiance.GET
    def _getUBufIrradiance(self) -> Optional[QRhiBuffer]:
      """
      Reads Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufIrradiance'.
      """
      #  reads the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      uBufIrradiance
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e14uBufIrradiance',
      )
      from ..QtGui import QRhiBuffer
      return QRhiBuffer._cuteAt(address)

    @envFaceTargets.GET
    def _getEnvFaceTargets(self) -> QSSGSkyIblFaceTargets:
      """
      Reads Qt's data member 'QSSGSkyIblFaceTargets
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envFaceTargets'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QSSGRenderSkyMaterialManager::PrefilterResourceCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSSGSkyIblFaceTargets
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      envFaceTargets
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e14envFaceTargets',
      )
      from . import QSSGSkyIblFaceTargets
      return QSSGSkyIblFaceTargets._cuteInside(address, self)

    @prefilterTargets.GET
    def _getPrefilterTargets(self) -> QSSGSkyIblPrefilterTargets:
      """
      Reads Qt's data member 'QSSGSkyIblPrefilterTargets
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterTargets'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QSSGRenderSkyMaterialManager::PrefilterResourceCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QSSGSkyIblPrefilterTargets
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilterTargets
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e16prefilterTargets',
      )
      from . import QSSGSkyIblPrefilterTargets
      return QSSGSkyIblPrefilterTargets._cuteInside(address, self)

    @accumPreserveFaceTargets.GET
    def _getAccumPreserveFaceTargets(self) -> QList[QSSGSkyIblFaceTargets]:
      """
      Reads Qt's data member 'QList<QSSGSkyIblFaceTargets>
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::accumPreserveFaceTargets'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QSSGRenderSkyMaterialManager::PrefilterResourceCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QSSGSkyIblFaceTargets>
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      accumPreserveFaceTargets
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e24accumPreserveFaceTargets',
      )
      from . import QSSGSkyIblFaceTargets
      return QList[QSSGSkyIblFaceTargets]._cuteInside(address, self)

    @accumClearFaceTargets.GET
    def _getAccumClearFaceTargets(self) -> QList[QSSGSkyIblFaceTargets]:
      """
      Reads Qt's data member 'QList<QSSGSkyIblFaceTargets>
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::accumClearFaceTargets'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QSSGRenderSkyMaterialManager::PrefilterResourceCache. It keeps this
      object alive while it is held.
      """
      #  reads the data member QList<QSSGSkyIblFaceTargets>
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      accumClearFaceTargets
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e21accumClearFaceTargets',
      )
      from . import QSSGSkyIblFaceTargets
      return QList[QSSGSkyIblFaceTargets]._cuteInside(address, self)

    @sliceSrb.GET
    def _getSliceSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::sliceSrb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::sliceSrb
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e8sliceSrb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    @irradianceSrb.GET
    def _getIrradianceSrb(self) -> Optional[QRhiShaderResourceBindings]:
      """
      Reads Qt's data member 'QRhiShaderResourceBindings *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradianceSrb'.
      """
      #  reads the data member QRhiShaderResourceBindings *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      irradianceSrb
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e13irradianceSrb',
      )
      from ..QtGui import QRhiShaderResourceBindings
      return QRhiShaderResourceBindings._cuteAt(address)

    @envMapPipeline.GET
    def _getEnvMapPipeline(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envMapPipeline'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      envMapPipeline
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e14envMapPipeline',
      )
      from ..QtGui import QRhiGraphicsPipeline
      return QRhiGraphicsPipeline._cuteAt(address)

    @slicePipeline.GET
    def _getSlicePipeline(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::slicePipeline'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      slicePipeline
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e13slicePipeline',
      )
      from ..QtGui import QRhiGraphicsPipeline
      return QRhiGraphicsPipeline._cuteAt(address)

    @normalizeCubePipeline.GET
    def _getNormalizeCubePipeline(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::normalizeCubePipeline'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      normalizeCubePipeline
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e21normalizeCubePipeline',
      )
      from ..QtGui import QRhiGraphicsPipeline
      return QRhiGraphicsPipeline._cuteAt(address)

    @irradiancePipeline.GET
    def _getIrradiancePipeline(self) -> Optional[QRhiGraphicsPipeline]:
      """
      Reads Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradiancePipeline'.
      """
      #  reads the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      irradiancePipeline
      address = self.uglySide.call(
          'ritual_get_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e18irradiancePipeline',
      )
      from ..QtGui import QRhiGraphicsPipeline
      return QRhiGraphicsPipeline._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @environmentMapSize.SET
    def _setEnvironmentMapSize(self, value: QSize) -> None:
      """
      Writes Qt's data member 'QSize
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::environmentMapSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QSize
      if not isinstance(value, QSize):
        raise TypeException('environmentMapSize', value, QSize)
      #  writes the data member QSize
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      environmentMapSize
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e18environmentMapSize',
          self._valueOf(value),
      )

    @enableIBL.SET
    def _setEnableIBL(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::enableIBL'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('enableIBL', value, bool)
      #  writes the data member bool
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::enableIBL
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e9enableIBL',
          value,
      )

    @prefilterTotalMipCount.SET
    def _setPrefilterTotalMipCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterTotalMipCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('prefilterTotalMipCount', value, int)
      #  writes the data member int
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilterTotalMipCount
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e22prefilterTotalMipCount',
          value,
      )

    @envCubeMap.SET
    def _setEnvCubeMap(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envCubeMap'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException('envCubeMap', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envCubeMap
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e10envCubeMap',
          self._addressOf(value),
      )

    @prefilteredCubeMap.SET
    def _setPrefilteredCubeMap(self, value: QRhiTexture) -> None:
      """
      Writes Qt's data member 'QRhiTexture *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilteredCubeMap'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if not isinstance(value, (QRhiTexture, NoneType)):
        raise TypeException(
            'prefilteredCubeMap', value, QRhiTexture, NoneType)
      #  writes the data member QRhiTexture *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilteredCubeMap
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e18prefilteredCubeMap',
          self._addressOf(value),
      )

    @prefilterAccumulators.SET
    def _setPrefilterAccumulators(self, value: QList[QRhiTexture]) -> None:
      """
      Writes Qt's data member 'QList<QRhiTexture *>
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterAccumulators'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiTexture
      if isinstance(value, (list, tuple)):
        value = QList[QRhiTexture](value)
      if not isinstance(value, QList[QRhiTexture]):
        raise TypeException(
            'prefilterAccumulators', value, QList[QRhiTexture])
      #  writes the data member QList<QRhiTexture *>
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilterAccumulators
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e21prefilterAccumulators',
          self._valueOf(value),
      )

    @envShaderPipeline.SET
    def _setEnvShaderPipeline(self, value: QSSGRhiShaderPipeline) -> None:
      """
      Writes Qt's data member 'QSSGRhiShaderPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envShaderPipeline'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGRhiShaderPipeline
      if not isinstance(value, (QSSGRhiShaderPipeline, NoneType)):
        raise TypeException(
            'envShaderPipeline', value, QSSGRhiShaderPipeline, NoneType)
      #  writes the data member QSSGRhiShaderPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      envShaderPipeline
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e17envShaderPipeline',
          self._addressOf(value),
      )

    @vertexBuffer.SET
    def _setVertexBuffer(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::vertexBuffer'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('vertexBuffer', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      vertexBuffer
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e12vertexBuffer',
          self._addressOf(value),
      )

    @uBuf.SET
    def _setUBuf(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBuf'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('uBuf', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBuf
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e4uBuf',
          self._addressOf(value),
      )

    @uBufSlice.SET
    def _setUBufSlice(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufSlice'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('uBufSlice', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufSlice
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e9uBufSlice',
          self._addressOf(value),
      )

    @uBufNormalize.SET
    def _setUBufNormalize(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufNormalize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('uBufNormalize', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      uBufNormalize
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e13uBufNormalize',
          self._addressOf(value),
      )

    @uBufIrradiance.SET
    def _setUBufIrradiance(self, value: QRhiBuffer) -> None:
      """
      Writes Qt's data member 'QRhiBuffer *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::uBufIrradiance'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiBuffer
      if not isinstance(value, (QRhiBuffer, NoneType)):
        raise TypeException('uBufIrradiance', value, QRhiBuffer, NoneType)
      #  writes the data member QRhiBuffer *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      uBufIrradiance
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e14uBufIrradiance',
          self._addressOf(value),
      )

    @envFaceTargets.SET
    def _setEnvFaceTargets(self, value: QSSGSkyIblFaceTargets) -> None:
      """
      Writes Qt's data member 'QSSGSkyIblFaceTargets
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envFaceTargets'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGSkyIblFaceTargets
      if not isinstance(value, QSSGSkyIblFaceTargets):
        raise TypeException('envFaceTargets', value, QSSGSkyIblFaceTargets)
      #  writes the data member QSSGSkyIblFaceTargets
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      envFaceTargets
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e14envFaceTargets',
          self._valueOf(value),
      )

    @prefilterTargets.SET
    def _setPrefilterTargets(
        self,
        value: QSSGSkyIblPrefilterTargets,
    ) -> None:
      """
      Writes Qt's data member 'QSSGSkyIblPrefilterTargets
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::prefilterTargets'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGSkyIblPrefilterTargets
      if not isinstance(value, QSSGSkyIblPrefilterTargets):
        raise TypeException(
            'prefilterTargets', value, QSSGSkyIblPrefilterTargets)
      #  writes the data member QSSGSkyIblPrefilterTargets
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      prefilterTargets
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e16prefilterTargets',
          self._valueOf(value),
      )

    @accumPreserveFaceTargets.SET
    def _setAccumPreserveFaceTargets(
        self,
        value: QList[QSSGSkyIblFaceTargets],
    ) -> None:
      """
      Writes Qt's data member 'QList<QSSGSkyIblFaceTargets>
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::accumPreserveFaceTargets'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGSkyIblFaceTargets
      if isinstance(value, (list, tuple)):
        value = QList[QSSGSkyIblFaceTargets](value)
      if not isinstance(value, QList[QSSGSkyIblFaceTargets]):
        raise TypeException(
            'accumPreserveFaceTargets', value, QList[QSSGSkyIblFaceTargets])
      #  writes the data member QList<QSSGSkyIblFaceTargets>
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      accumPreserveFaceTargets
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e24accumPreserveFaceTargets',
          self._valueOf(value),
      )

    @accumClearFaceTargets.SET
    def _setAccumClearFaceTargets(
        self,
        value: QList[QSSGSkyIblFaceTargets],
    ) -> None:
      """
      Writes Qt's data member 'QList<QSSGSkyIblFaceTargets>
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::accumClearFaceTargets'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QSSGSkyIblFaceTargets
      if isinstance(value, (list, tuple)):
        value = QList[QSSGSkyIblFaceTargets](value)
      if not isinstance(value, QList[QSSGSkyIblFaceTargets]):
        raise TypeException(
            'accumClearFaceTargets', value, QList[QSSGSkyIblFaceTargets])
      #  writes the data member QList<QSSGSkyIblFaceTargets>
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      accumClearFaceTargets
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e21accumClearFaceTargets',
          self._valueOf(value),
      )

    @sliceSrb.SET
    def _setSliceSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::sliceSrb'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'sliceSrb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::sliceSrb
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e8sliceSrb',
          self._addressOf(value),
      )

    @irradianceSrb.SET
    def _setIrradianceSrb(self, value: QRhiShaderResourceBindings) -> None:
      """
      Writes Qt's data member 'QRhiShaderResourceBindings *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradianceSrb'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiShaderResourceBindings
      if not isinstance(value, (QRhiShaderResourceBindings, NoneType)):
        raise TypeException(
            'irradianceSrb', value, QRhiShaderResourceBindings, NoneType)
      #  writes the data member QRhiShaderResourceBindings *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      irradianceSrb
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e13irradianceSrb',
          self._addressOf(value),
      )

    @envMapPipeline.SET
    def _setEnvMapPipeline(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::envMapPipeline'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiGraphicsPipeline
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException(
            'envMapPipeline', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      envMapPipeline
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e14envMapPipeline',
          self._addressOf(value),
      )

    @slicePipeline.SET
    def _setSlicePipeline(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::slicePipeline'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiGraphicsPipeline
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException(
            'slicePipeline', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      slicePipeline
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e13slicePipeline',
          self._addressOf(value),
      )

    @normalizeCubePipeline.SET
    def _setNormalizeCubePipeline(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::normalizeCubePipeline'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiGraphicsPipeline
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException(
            'normalizeCubePipeline', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      normalizeCubePipeline
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e21normalizeCubePipeline',
          self._addressOf(value),
      )

    @irradiancePipeline.SET
    def _setIrradiancePipeline(self, value: QRhiGraphicsPipeline) -> None:
      """
      Writes Qt's data member 'QRhiGraphicsPipeline *
      QSSGRenderSkyMaterialManager::PrefilterResourceCache::irradiancePipeline'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRhiGraphicsPipeline
      if not isinstance(value, (QRhiGraphicsPipeline, NoneType)):
        raise TypeException(
            'irradiancePipeline', value, QRhiGraphicsPipeline, NoneType)
      #  writes the data member QRhiGraphicsPipeline *
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      irradiancePipeline
      self.uglySide.call(
          'ritual_set_28QSSGRenderSkyMaterialManager22PrefilterResourceCach'
          'e18irradiancePipeline',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PrefilterResourceCache:
      """
      Gives a new QSSGRenderSkyMaterialManager::PrefilterResourceCache made
      by Qt's copy constructor: a C++
      QSSGRenderSkyMaterialManager::PrefilterResourceCache of its own, which
      Python owns, holding what this one holds.
      """
      return QSSGRenderSkyMaterialManager.PrefilterResourceCache(self)

    def __deepcopy__(self, memo: dict) -> PrefilterResourceCache:
      """As '__copy__': C++ copies a QSSGRenderSkyMaterialManager::PrefilterResourceCache whole."""
      return QSSGRenderSkyMaterialManager.PrefilterResourceCache(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      PrefilterResourceCache()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderskymaterialmanager-prefilterresourcecache.html
      """
      #  QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      PrefilterResourceCache()
      self._noteCreation(
          QSSGRenderSkyMaterialManager.PrefilterResourceCache,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN28QSSGRenderSkyMaterialManager22PrefilterResourceCa'
              'cheC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QSSGRenderSkyMaterialManager.PrefilterResourceCache,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      PrefilterResourceCache(const
      QSSGRenderSkyMaterialManager::PrefilterResourceCache &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qssgrenderskymaterialmanager-prefilterresourcecache.html

      Parameters
      ----------

      other : QSSGRenderSkyMaterialManager.PrefilterResourceCache
        Passed on as a value: Qt reads the C++
        QSSGRenderSkyMaterialManager::PrefilterResourceCache, which stays
        Python's own.
      """
      #  QSSGRenderSkyMaterialManager::PrefilterResourceCache::
      #      PrefilterResourceCache(const
      #      QSSGRenderSkyMaterialManager::PrefilterResourceCache &other)
      self._noteCreation(
          QSSGRenderSkyMaterialManager.PrefilterResourceCache,
          lambda: Rituals.callFrom(
              'QtQuick3DRuntimeRender',
              'ritual_ZN28QSSGRenderSkyMaterialManager22PrefilterResourceCa'
              'cheC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderSkyMaterialManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderSkyMaterialManager, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_context = Field()
  m_skyIblTexture = Field()
  m_envCubeMap = Field()
  m_prefilteredCubeMap = Field()
  m_cubeMapSize = Field()
  m_prefilteredMipCount = Field()
  m_prefilterAccumulators = Field()
  m_finalizeIblPending = Field()
  m_accumulatedSamples = Field()
  m_accumIblSampleCount = Field()
  m_haveConvergedResult = Field()
  m_envTailMipsInitialized = Field()
  m_prefilteredTailMipsInitialized = Field()
  m_cache = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_context.GET
  def _getM_context(self) -> Optional[QSSGRenderContextInterface]:
    """
    Reads Qt's data member 'const QSSGRenderContextInterface &
    QSSGRenderSkyMaterialManager::m_context'.
    """
    #  reads the data member const QSSGRenderContextInterface &
    #      QSSGRenderSkyMaterialManager::m_context
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager9m_context',
    )
    from . import QSSGRenderContextInterface
    return QSSGRenderContextInterface._cuteAt(address)

  @m_skyIblTexture.GET
  def _getM_skyIblTexture(self) -> QSSGRenderImageTexture:
    """
    Reads Qt's data member 'QSSGRenderImageTexture
    QSSGRenderSkyMaterialManager::m_skyIblTexture' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderSkyMaterialManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSSGRenderImageTexture
    #      QSSGRenderSkyMaterialManager::m_skyIblTexture
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager15m_skyIblTexture',
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteInside(address, self)

  @m_envCubeMap.GET
  def _getM_envCubeMap(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_envCubeMap'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_envCubeMap
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager12m_envCubeMap',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_prefilteredCubeMap.GET
  def _getM_prefilteredCubeMap(self) -> Optional[QRhiTexture]:
    """
    Reads Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_prefilteredCubeMap'.
    """
    #  reads the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_prefilteredCubeMap
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager20m_prefilteredCubeMap',
    )
    from ..QtGui import QRhiTexture
    return QRhiTexture._cuteAt(address)

  @m_cubeMapSize.GET
  def _getM_cubeMapSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QSSGRenderSkyMaterialManager::m_cubeMapSize' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderSkyMaterialManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize
    #      QSSGRenderSkyMaterialManager::m_cubeMapSize
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager13m_cubeMapSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_prefilteredMipCount.GET
  def _getM_prefilteredMipCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_prefilteredMipCount'.
    """
    #  reads the data member int
    #      QSSGRenderSkyMaterialManager::m_prefilteredMipCount
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager21m_prefilteredMipCount',
    )

  @m_prefilterAccumulators.GET
  def _getM_prefilterAccumulators(self) -> QList[QRhiTexture]:
    """
    Reads Qt's data member 'QList<QRhiTexture *>
    QSSGRenderSkyMaterialManager::m_prefilterAccumulators' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRenderSkyMaterialManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QRhiTexture *>
    #      QSSGRenderSkyMaterialManager::m_prefilterAccumulators
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager23m_prefilterAccumulators',
    )
    from ..QtGui import QRhiTexture
    return QList[QRhiTexture]._cuteInside(address, self)

  @m_finalizeIblPending.GET
  def _getM_finalizeIblPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_finalizeIblPending'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_finalizeIblPending
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager20m_finalizeIblPending',
    )

  @m_accumulatedSamples.GET
  def _getM_accumulatedSamples(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumulatedSamples'.
    """
    #  reads the data member int
    #      QSSGRenderSkyMaterialManager::m_accumulatedSamples
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager20m_accumulatedSamples',
    )

  @m_accumIblSampleCount.GET
  def _getM_accumIblSampleCount(self) -> int:
    """
    Reads Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumIblSampleCount'.
    """
    #  reads the data member int
    #      QSSGRenderSkyMaterialManager::m_accumIblSampleCount
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager21m_accumIblSampleCount',
    )

  @m_haveConvergedResult.GET
  def _getM_haveConvergedResult(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_haveConvergedResult'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_haveConvergedResult
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager21m_haveConvergedResult',
    )

  @m_envTailMipsInitialized.GET
  def _getM_envTailMipsInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_envTailMipsInitialized'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_envTailMipsInitialized
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager24m_envTailMipsInitialize'
        'd',
    )

  @m_prefilteredTailMipsInitialized.GET
  def _getM_prefilteredTailMipsInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized'.
    """
    #  reads the data member bool
    #      QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized
    return self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager32m_prefilteredTailMipsIn'
        'itialized',
    )

  @m_cache.GET
  def _getM_cache(self) -> PrefilterResourceCache:
    """
    Reads Qt's data member
    'QSSGRenderSkyMaterialManager::PrefilterResourceCache
    QSSGRenderSkyMaterialManager::m_cache' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderSkyMaterialManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member PrefilterResourceCache
    #      QSSGRenderSkyMaterialManager::m_cache
    address = self.uglySide.call(
        'ritual_get_28QSSGRenderSkyMaterialManager7m_cache',
    )
    return QSSGRenderSkyMaterialManager.PrefilterResourceCache._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_skyIblTexture.SET
  def _setM_skyIblTexture(self, value: QSSGRenderImageTexture) -> None:
    """
    Writes Qt's data member 'QSSGRenderImageTexture
    QSSGRenderSkyMaterialManager::m_skyIblTexture'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSSGRenderImageTexture
    if not isinstance(value, QSSGRenderImageTexture):
      raise TypeException('m_skyIblTexture', value, QSSGRenderImageTexture)
    #  writes the data member QSSGRenderImageTexture
    #      QSSGRenderSkyMaterialManager::m_skyIblTexture
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager15m_skyIblTexture',
        self._valueOf(value),
    )

  @m_envCubeMap.SET
  def _setM_envCubeMap(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_envCubeMap'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException('m_envCubeMap', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_envCubeMap
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager12m_envCubeMap',
        self._addressOf(value),
    )

  @m_prefilteredCubeMap.SET
  def _setM_prefilteredCubeMap(self, value: QRhiTexture) -> None:
    """
    Writes Qt's data member 'QRhiTexture *
    QSSGRenderSkyMaterialManager::m_prefilteredCubeMap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if not isinstance(value, (QRhiTexture, NoneType)):
      raise TypeException(
          'm_prefilteredCubeMap', value, QRhiTexture, NoneType)
    #  writes the data member QRhiTexture *
    #      QSSGRenderSkyMaterialManager::m_prefilteredCubeMap
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager20m_prefilteredCubeMap',
        self._addressOf(value),
    )

  @m_cubeMapSize.SET
  def _setM_cubeMapSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QSSGRenderSkyMaterialManager::m_cubeMapSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_cubeMapSize', value, QSize)
    #  writes the data member QSize
    #      QSSGRenderSkyMaterialManager::m_cubeMapSize
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager13m_cubeMapSize',
        self._valueOf(value),
    )

  @m_prefilteredMipCount.SET
  def _setM_prefilteredMipCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_prefilteredMipCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_prefilteredMipCount', value, int)
    #  writes the data member int
    #      QSSGRenderSkyMaterialManager::m_prefilteredMipCount
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager21m_prefilteredMipCount',
        value,
    )

  @m_prefilterAccumulators.SET
  def _setM_prefilterAccumulators(self, value: QList[QRhiTexture]) -> None:
    """
    Writes Qt's data member 'QList<QRhiTexture *>
    QSSGRenderSkyMaterialManager::m_prefilterAccumulators'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiTexture
    if isinstance(value, (list, tuple)):
      value = QList[QRhiTexture](value)
    if not isinstance(value, QList[QRhiTexture]):
      raise TypeException(
          'm_prefilterAccumulators', value, QList[QRhiTexture])
    #  writes the data member QList<QRhiTexture *>
    #      QSSGRenderSkyMaterialManager::m_prefilterAccumulators
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager23m_prefilterAccumulators',
        self._valueOf(value),
    )

  @m_finalizeIblPending.SET
  def _setM_finalizeIblPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_finalizeIblPending'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_finalizeIblPending', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_finalizeIblPending
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager20m_finalizeIblPending',
        value,
    )

  @m_accumulatedSamples.SET
  def _setM_accumulatedSamples(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumulatedSamples'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_accumulatedSamples', value, int)
    #  writes the data member int
    #      QSSGRenderSkyMaterialManager::m_accumulatedSamples
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager20m_accumulatedSamples',
        value,
    )

  @m_accumIblSampleCount.SET
  def _setM_accumIblSampleCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSSGRenderSkyMaterialManager::m_accumIblSampleCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_accumIblSampleCount', value, int)
    #  writes the data member int
    #      QSSGRenderSkyMaterialManager::m_accumIblSampleCount
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager21m_accumIblSampleCount',
        value,
    )

  @m_haveConvergedResult.SET
  def _setM_haveConvergedResult(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_haveConvergedResult'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_haveConvergedResult', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_haveConvergedResult
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager21m_haveConvergedResult',
        value,
    )

  @m_envTailMipsInitialized.SET
  def _setM_envTailMipsInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_envTailMipsInitialized'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_envTailMipsInitialized', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_envTailMipsInitialized
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager24m_envTailMipsInitialize'
        'd',
        value,
    )

  @m_prefilteredTailMipsInitialized.SET
  def _setM_prefilteredTailMipsInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_prefilteredTailMipsInitialized', value, bool)
    #  writes the data member bool
    #      QSSGRenderSkyMaterialManager::m_prefilteredTailMipsInitialized
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager32m_prefilteredTailMipsIn'
        'itialized',
        value,
    )

  @m_cache.SET
  def _setM_cache(self, value: PrefilterResourceCache) -> None:
    """
    Writes Qt's data member
    'QSSGRenderSkyMaterialManager::PrefilterResourceCache
    QSSGRenderSkyMaterialManager::m_cache'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderSkyMaterialManager.PrefilterResourceCache):
      raise TypeException(
          'm_cache', value, QSSGRenderSkyMaterialManager.PrefilterResourceCache)
    #  writes the data member PrefilterResourceCache
    #      QSSGRenderSkyMaterialManager::m_cache
    self.uglySide.call(
        'ritual_set_28QSSGRenderSkyMaterialManager7m_cache',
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

  @overload(QSSGRenderContextInterface)
  def __init__(self, inContext: QSSGRenderContextInterface) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderSkyMaterialManager::QSSGRenderSkyMaterialManager(const
    QSSGRenderContextInterface &inContext)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html

    Parameters
    ----------

    inContext : QSSGRenderContextInterface
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSSGRenderSkyMaterialManager::QSSGRenderSkyMaterialManager(const
    #      QSSGRenderContextInterface &inContext)
    self._noteCreation(
        QSSGRenderSkyMaterialManager, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN28QSSGRenderSkyMaterialManagerC1ERK26QSSGRenderContex'
            'tInterface',
            self._addressOf(inContext),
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

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QSSGRenderSkyMaterialManager::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html
    """
    #  void QSSGRenderSkyMaterialManager::releaseCachedResources()
    self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager22releaseCachedResourcesEv',
    )

  @overload(QSSGRenderSkyMaterial)
  @overload(NoneType)
  def resolve(
      self,
      settings: Optional[QSSGRenderSkyMaterial],
  ) -> QSSGRenderImageTexture:
    """
    Calls Qt's 'QSSGRenderImageTexture
    QSSGRenderSkyMaterialManager::resolve(QSSGRenderSkyMaterial *settings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html#resolve

    Parameters
    ----------

    settings : Optional[QSSGRenderSkyMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QSSGRenderImageTexture
      A new cute QSSGRenderImageTexture around the copy Qt gave back. Python
      owns it.
    """
    #  QSSGRenderImageTexture
    #      QSSGRenderSkyMaterialManager::resolve(QSSGRenderSkyMaterial
    #      *settings)
    address = self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager7resolveEP21QSSGRenderSkyMa'
        'terial',
        self._addressOf(settings),
    )
    from . import QSSGRenderImageTexture
    return QSSGRenderImageTexture._cuteOwning(address)

  @overload(QSSGRenderSkyMaterial)
  @overload(NoneType)
  def ensureEnvironmentMap(
      self,
      settings: Optional[QSSGRenderSkyMaterial],
  ) -> bool:
    """
    Calls Qt's 'bool
    QSSGRenderSkyMaterialManager::ensureEnvironmentMap(QSSGRenderSkyMaterial
    *settings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html

    Parameters
    ----------

    settings : Optional[QSSGRenderSkyMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QSSGRenderSkyMaterialManager::ensureEnvironmentMap(
    #      QSSGRenderSkyMaterial *settings)
    return self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager20ensureEnvironmentMapEP21Q'
        'SSGRenderSkyMaterial',
        self._addressOf(settings),
    )

  def clearPrefilterCache(self) -> None:
    """
    Calls Qt's 'void QSSGRenderSkyMaterialManager::clearPrefilterCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderskymaterialmanager.html
    """
    #  void QSSGRenderSkyMaterialManager::clearPrefilterCache()
    self.uglySide.call(
        'ritual_ZN28QSSGRenderSkyMaterialManager19clearPrefilterCacheEv',
    )

  @staticmethod
  def computeFrameState(*__, **_) -> Never:
    """
    Qt's 'bool
    QSSGRenderSkyMaterialManager::computeFrameState(QSSGRenderSkyMaterial
    *inSky, FrameState &fs)': the compiler refuses its ritual as it would be
    written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.computeFrameState' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::computeFrameState(QSSGRenderSkyMateri"
        "al *inSky, FrameState &fs)': the compiler refuses its ritual as it "
        "would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def deriveCycleState(*__, **_) -> Never:
    """
    Qt's 'void
    QSSGRenderSkyMaterialManager::deriveCycleState(QSSGRenderSkyMaterial
    *inSky, FrameState &fs)': the compiler refuses its ritual as it would be
    written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.deriveCycleState' has no cute "
        "function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::deriveCycleState(QSSGRenderSkyMateria"
        "l *inSky, FrameState &fs)': the compiler refuses its ritual as it "
        "would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def ensureSharedResources(*__, **_) -> Never:
    """
    Qt's 'bool QSSGRenderSkyMaterialManager::ensureSharedResources(FrameState
    &fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual as it would
    be written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.ensureSharedResources' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::ensureSharedResources(FrameState "
        "&fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual as "
        "it would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def ensureTextures(*__, **_) -> Never:
    """
    Qt's 'bool QSSGRenderSkyMaterialManager::ensureTextures(FrameState &fs)':
    the compiler refuses its ritual as it would be written here: unknown type
    name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.ensureTextures' has no cute function "
        "yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::ensureTextures(FrameState &fs)': the "
        "compiler refuses its ritual as it would be written here: unknown "
        "type name 'FrameState'; did you mean "
        "'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def initializeTailMips(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderSkyMaterialManager::initializeTailMips(const
    FrameState &fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual
    as it would be written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.initializeTailMips' has no cute "
        "function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::initializeTailMips(const FrameState "
        "&fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual as "
        "it would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def renderEnvironmentCube(*__, **_) -> Never:
    """
    Qt's 'bool
    QSSGRenderSkyMaterialManager::renderEnvironmentCube(QSSGRenderSkyMaterial
    *inSky, const FrameState &fs, const QSSGRhiShaderPipelinePtr
    &shaderPipeline, QRhiCommandBuffer *cb, QRhiResourceUpdateBatch *rub)':
    the compiler refuses its ritual as it would be written here: unknown type
    name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.renderEnvironmentCube' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::renderEnvironmentCube(QSSGRenderSkyMa"
        "terial *inSky, const FrameState &fs, const "
        "QSSGRhiShaderPipelinePtr &shaderPipeline, QRhiCommandBuffer *cb, "
        "QRhiResourceUpdateBatch *rub)': the compiler refuses its ritual as "
        "it would be written here: unknown type name 'FrameState'; did you "
        "mean 'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def runEnvironmentMipChain(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderSkyMaterialManager::runEnvironmentMipChain(const
    FrameState &fs, QRhiCommandBuffer *cb)': the compiler refuses its ritual
    as it would be written here: unknown type name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.runEnvironmentMipChain' has no cute "
        "function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::runEnvironmentMipChain(const "
        "FrameState &fs, QRhiCommandBuffer *cb)': the compiler refuses its "
        "ritual as it would be written here: unknown type name "
        "'FrameState'; did you mean "
        "'QSSGRenderSkyMaterialManager::FrameState'?.")

  @staticmethod
  def runPrefilterCycle(*__, **_) -> Never:
    """
    Qt's 'bool
    QSSGRenderSkyMaterialManager::runPrefilterCycle(QSSGRenderSkyMaterial
    *inSky, const FrameState &fs, QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *&rub)': takes or gives a type that cannot be
    passed yet: QRhiResourceUpdateBatch *&.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.runPrefilterCycle' has no cute "
        "function yet. Qt's 'bool "
        "QSSGRenderSkyMaterialManager::runPrefilterCycle(QSSGRenderSkyMateri"
        "al *inSky, const FrameState &fs, QRhiCommandBuffer *cb, "
        "QRhiResourceUpdateBatch *&rub)': takes or gives a type that cannot "
        "be passed yet: QRhiResourceUpdateBatch *&.")

  @staticmethod
  def validateAndUpdateCacheKey(*__, **_) -> Never:
    """
    Qt's 'void QSSGRenderSkyMaterialManager::validateAndUpdateCacheKey(const
    FrameState &fs, QSSGRhiShaderPipeline *envShaderPipelineKey)': the
    compiler refuses its ritual as it would be written here: unknown type
    name 'FrameState'; did you mean
    'QSSGRenderSkyMaterialManager::FrameState'?.
    """
    raise NotImplementedError(
        "'QSSGRenderSkyMaterialManager.validateAndUpdateCacheKey' has no "
        "cute function yet. Qt's 'void "
        "QSSGRenderSkyMaterialManager::validateAndUpdateCacheKey(const "
        "FrameState &fs, QSSGRhiShaderPipeline *envShaderPipelineKey)': the "
        "compiler refuses its ritual as it would be written here: unknown "
        "type name 'FrameState'; did you mean "
        "'QSSGRenderSkyMaterialManager::FrameState'?.")
