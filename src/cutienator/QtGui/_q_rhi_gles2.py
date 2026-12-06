"""
QRhiGles2 binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QRhiGles2 to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QGles2Buffer, QGles2Texture, QRhi, QRhiBuffer
from . import QRhiCommandBuffer, QRhiImplementation, QRhiPassResourceTracker
from . import QRhiRenderBuffer, QRhiSampler, QRhiTexture
from . import QRhiTextureRenderTarget, QShader, QShaderDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QSize
  from . import QColor, QGles2CommandBuffer, QGles2GraphicsPipeline
  from . import QGles2RenderTargetData, QGles2Sampler, QMatrix4x4
  from . import QRhiComputePipeline, QRhiDepthStencilClearValue
  from . import QRhiDriverInfo, QRhiGraphicsPipeline, QRhiNativeHandles
  from . import QRhiRenderTarget, QRhiResourceUpdateBatch, QRhiScissor
  from . import QRhiShaderResourceBindings, QRhiShaderStage
  from . import QRhiShadingRateMap, QRhiStats, QRhiSwapChain
  from . import QRhiTextureRenderTargetDescription
  from . import QRhiTextureSubresourceUploadDescription, QRhiViewport
  from . import QShaderVersion, QSurface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QColor = WAIT['QColor']
  QGles2CommandBuffer = WAIT['QGles2CommandBuffer']
  QGles2GraphicsPipeline = WAIT['QGles2GraphicsPipeline']
  QGles2Sampler = WAIT['QGles2Sampler']
  QRhiComputePipeline = WAIT['QRhiComputePipeline']
  QRhiDepthStencilClearValue = WAIT['QRhiDepthStencilClearValue']
  QRhiGraphicsPipeline = WAIT['QRhiGraphicsPipeline']
  QRhiNativeHandles = WAIT['QRhiNativeHandles']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiScissor = WAIT['QRhiScissor']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QRhiShaderStage = WAIT['QRhiShaderStage']
  QRhiSwapChain = WAIT['QRhiSwapChain']
  QRhiTextureRenderTargetDescription = WAIT['QRhiTextureRenderTargetDescription']
  QRhiTextureSubresourceUploadDescription = WAIT['QRhiTextureSubresourceUploadDescription']
  QRhiViewport = WAIT['QRhiViewport']
  QShaderVersion = WAIT['QShaderVersion']
  QSize = WAIT['QSize']
  QSurface = WAIT['QSurface']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiGles2(QRhiImplementation):
  """
  The cute side of Qt's QRhiGles2: a plain Python object standing in front of
  one C++ QRhiGles2.

  It is built on the cute 'QRhiImplementation', as Qt's QRhiGles2 is built on
  Qt's QRhiImplementation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRhiGles2 that has a ritual and that Python can call
  so far, 86 names in all: 'create', 'destroy', 'createGraphicsPipeline',
  'createComputePipeline', 'createShaderResourceBindings', 'createBuffer',
  'createRenderBuffer', 'createTexture', 'createSampler',
  'createTextureRenderTarget', 'createShadingRateMap', 'createSwapChain',
  'endFrame', 'endOffscreenFrame', 'finish', 'resourceUpdate', 'beginPass',
  'endPass', 'setGraphicsPipeline', 'setShaderResources', 'setVertexInput',
  'setViewport', 'setScissor', 'setBlendConstants', 'setStencilRef',
  'setShadingRate', 'draw', 'drawIndexed', 'drawIndirect',
  'drawIndexedIndirect', 'debugMarkBegin', 'debugMarkEnd', 'debugMarkMsg',
  'beginComputePass', 'endComputePass', 'setComputePipeline', 'dispatch',
  'nativeHandles', 'beginExternal', 'endExternal', 'lastCompletedGpuTime',
  'supportedSampleCounts', 'supportedShadingRates', 'ubufAlignment',
  'isYUpInFramebuffer', 'isYUpInNDC', 'isClipDepthZeroToOne',
  'clipSpaceCorrMatrix', 'isTextureFormatSupported', 'isFeatureSupported',
  'resourceLimit', 'driverInfo', 'statistics',
  'makeThreadLocalNativeContextCurrent', 'setQueueSubmitParams',
  'releaseCachedResources', 'isDeviceLost', 'pipelineCacheData',
  'setPipelineCacheData', 'ensureContext', 'evaluateFallbackSurface',
  'executeDeferredReleases', 'trackedBufferBarrier', 'trackedImageBarrier',
  'enqueueSubresUpload', 'enqueueResourceUpdates', 'trackedRegisterBuffer',
  'trackedRegisterTexture', 'executeCommandBuffer',
  'executeBindGraphicsPipeline', 'bindCombinedSampler',
  'bindShaderResources', 'enqueueBindFramebuffer', 'enqueueBarriersForPass',
  'glslVersionsToTry', 'commonGlslEsVersion', 'shaderSource',
  'compileShader', 'linkProgram', 'registerUniformIfActive',
  'gatherUniforms', 'gatherSamplers', 'gatherGeneratedSamplers',
  'sanityCheckVertexFragmentInterface', 'isProgramBinaryDiskCacheEnabled',
  'trySaveToPipelineCache'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QRhiGles2 that Python can read are attributes, 35 in all: 'rhiFlags',
  'ctx', 'importedContext', 'requestedFormat', 'fallbackSurface',
  'maybeWindow', 'maybeShareContext', 'needsMakeCurrentDueToSwap', 'f',
  'glPolygonMode', 'glTexImage1D', 'glTexStorage1D', 'glTexSubImage1D',
  'glCopyTexSubImage1D', 'glCompressedTexImage1D',
  'glCompressedTexSubImage1D', 'glFramebufferTexture1D',
  'glFramebufferTextureMultiviewOVR', 'glQueryCounter',
  'glGetQueryObjectui64v', 'glObjectLabel',
  'glFramebufferTexture2DMultisampleEXT',
  'glFramebufferTextureMultisampleMultiviewOVR',
  'glRenderbufferStorageMultisampleEXT', 'glMultiDrawArraysIndirect',
  'glMultiDrawElementsIndirect', 'vao', 'currentSwapChain',
  'supportedCompressedFormats', 'supportedSampleCountList',
  'nativeHandlesStruct', 'driverInfoStruct', 'contextLost', 'frameNo',
  'releaseQueue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhi::FrameOpResult QRhiGles2::beginFrame(QRhiSwapChain *swapChain,
    QRhi::BeginFrameFlags flags)': names the enum 'QRhi::BeginFrameFlag',
    whose class cannot be named here.
  - Qt's 'QRhi::FrameOpResult
    QRhiGles2::beginOffscreenFrame(QRhiCommandBuffer **cb,
    QRhi::BeginFrameFlags flags)': names the enum 'QRhi::BeginFrameFlag',
    whose class cannot be named here.
  - Qt's 'writes the data member QPointer<QWindow> QRhiGles2::maybeWindow': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum)
    QRhiGles2::glPolygonMode': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
    GLint, GLenum, GLenum, const void *) QRhiGles2::glTexImage1D': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLsizei)
    QRhiGles2::glTexStorage1D': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
    GLenum, GLenum, const GLvoid *) QRhiGles2::glTexSubImage1D': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
    GLsizei) QRhiGles2::glCopyTexSubImage1D': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLenum, GLsizei,
    GLint, GLsizei, const GLvoid *) QRhiGles2::glCompressedTexImage1D': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLint, GLint, GLsizei,
    GLenum, GLsizei, const GLvoid *) QRhiGles2::glCompressedTexSubImage1D': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint,
    GLint) QRhiGles2::glFramebufferTexture1D': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLint,
    GLint, GLsizei) QRhiGles2::glFramebufferTextureMultiviewOVR': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum)
    QRhiGles2::glQueryCounter': a data member of a type Python has no way to
    hand over yet.
  - Qt's 'writes the data member void (*)(GLuint, GLenum, quint64 *)
    QRhiGles2::glGetQueryObjectui64v': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLuint, GLsizei, const
    GLchar *) QRhiGles2::glObjectLabel': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum, GLenum, GLuint,
    GLint, GLsizei) QRhiGles2::glFramebufferTexture2DMultisampleEXT': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum, GLuint, GLint,
    GLsizei, GLint, GLsizei)
    QRhiGles2::glFramebufferTextureMultisampleMultiviewOVR': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei) QRhiGles2::glRenderbufferStorageMultisampleEXT': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, const void *, GLsizei,
    GLsizei) QRhiGles2::glMultiDrawArraysIndirect': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member void (*)(GLenum, GLenum, const void *,
    GLsizei, GLsizei) QRhiGles2::glMultiDrawElementsIndirect': a data member
    of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 94 functions Qt declares: 2 cannot be called and cannot be called
  through the meta-object and cannot be copied; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'QRHI_LOG_INFO()', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QRhiGles2 is created at the first use, not by 'QRhiGles2(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRhiGles2.
  - Each name of Qt's QRhiGles2 that has no cute function yet, '__init__',
    'tryLoadFromDiskOrPipelineCache', 'trySaveToDiskCache', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QRhiGles2, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ProgramCacheResult(CuteNum):
    """
    The enum 'QRhiGles2::ProgramCacheResult' of Qt, with the 3 names Qt gives
    in it.
    """

    ProgramCacheHit = Kee[int](0)
    ProgramCacheMiss = Kee[int](1)
    ProgramCacheError = Kee[int](2)

  #  The classes Qt writes inside QRhiGles2, each a class in here as in C++.

  class Caps(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGles2::Caps: a plain Python object standing in
    front of one C++ QRhiGles2::Caps.

    C++ hands a QRhiGles2::Caps around as a copy, so every C++
    QRhiGles2::Caps behind a cute one is Python's own: it is removed, by the
    ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QRhiGles2::Caps yet. It can be made from Python, in 2
    ways; see '__init__'. The data members of Qt's QRhiGles2::Caps that
    Python can read are attributes, 65 in all: 'ctxMajor', 'ctxMinor',
    'maxTextureSize', 'maxDrawBuffers', 'maxSamples', 'maxTextureArraySize',
    'maxThreadGroupsPerDimension', 'maxThreadsPerThreadGroup',
    'maxThreadGroupsX', 'maxThreadGroupsY', 'maxThreadGroupsZ',
    'maxUniformVectors', 'maxVertexInputs', 'maxVertexOutputs',
    'msaaRenderBuffer', 'multisampledTexture', 'npotTextureFull', 'gles',
    'fixedIndexPrimitiveRestart', 'bgraExternalFormat', 'bgraInternalFormat',
    'r8Format', 'r16Format', 'r32uiFormat', 'floatFormats', 'rgb10Formats',
    'depthTexture', 'packedDepthStencil', 'needsDepthStencilCombinedAttach',
    'srgbWriteControl', 'coreProfile', 'vertexArrayObject', 'uniformBuffers',
    'elementIndexUint', 'depth24', 'rgba8Format', 'instancing', 'baseVertex',
    'compute', 'textureCompareMode', 'depthClamp', 'properMapBuffer',
    'nonBaseLevelFramebufferTexture', 'texelFetch', 'intAttributes',
    'screenSpaceDerivatives', 'programBinary', 'texture3D', 'tessellation',
    'geometryShader', 'texture1D', 'hasDrawBuffersFunc', 'halfAttributes',
    'multiView', 'timestamps', 'objectLabel',
    'glesMultisampleRenderToTexture',
    'glesMultiviewMultisampleRenderToTexture', 'unpackRowLength',
    'perRenderTargetBlending', 'sampleVariables', 'drawIndirect',
    'drawIndirectMulti', 'shaderDrawParameters', 'imageLoadStore'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiGles2::Caps::~Caps()': the destructor: Python removes its C++
      QRhiGles2::Caps by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRhiGles2::Caps is created at the first use, not by
      'QRhiGles2::Caps(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiGles2::Caps back gives a copy the ritual made
      for Python, in a new cute QRhiGles2::Caps.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiGles2::Caps'

    #  Qt's '~QRhiGles2::Caps()'. Naming it makes this a value class: Python
    #  owns every C++ QRhiGles2::Caps behind a cute one, and removes it by
    #  this ritual.
    __delete_ritual__ = 'ritual_ZN9QRhiGles24CapsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiGles2::Caps, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    ctxMajor = Field()
    ctxMinor = Field()
    maxTextureSize = Field()
    maxDrawBuffers = Field()
    maxSamples = Field()
    maxTextureArraySize = Field()
    maxThreadGroupsPerDimension = Field()
    maxThreadsPerThreadGroup = Field()
    maxThreadGroupsX = Field()
    maxThreadGroupsY = Field()
    maxThreadGroupsZ = Field()
    maxUniformVectors = Field()
    maxVertexInputs = Field()
    maxVertexOutputs = Field()
    msaaRenderBuffer = Field()
    multisampledTexture = Field()
    npotTextureFull = Field()
    gles = Field()
    fixedIndexPrimitiveRestart = Field()
    bgraExternalFormat = Field()
    bgraInternalFormat = Field()
    r8Format = Field()
    r16Format = Field()
    r32uiFormat = Field()
    floatFormats = Field()
    rgb10Formats = Field()
    depthTexture = Field()
    packedDepthStencil = Field()
    needsDepthStencilCombinedAttach = Field()
    srgbWriteControl = Field()
    coreProfile = Field()
    vertexArrayObject = Field()
    uniformBuffers = Field()
    elementIndexUint = Field()
    depth24 = Field()
    rgba8Format = Field()
    instancing = Field()
    baseVertex = Field()
    compute = Field()
    textureCompareMode = Field()
    depthClamp = Field()
    properMapBuffer = Field()
    nonBaseLevelFramebufferTexture = Field()
    texelFetch = Field()
    intAttributes = Field()
    screenSpaceDerivatives = Field()
    programBinary = Field()
    texture3D = Field()
    tessellation = Field()
    geometryShader = Field()
    texture1D = Field()
    hasDrawBuffersFunc = Field()
    halfAttributes = Field()
    multiView = Field()
    timestamps = Field()
    objectLabel = Field()
    glesMultisampleRenderToTexture = Field()
    glesMultiviewMultisampleRenderToTexture = Field()
    unpackRowLength = Field()
    perRenderTargetBlending = Field()
    sampleVariables = Field()
    drawIndirect = Field()
    drawIndirectMulti = Field()
    shaderDrawParameters = Field()
    imageLoadStore = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ctxMajor.GET
    def _getCtxMajor(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::ctxMajor'.
      """
      #  reads the data member int QRhiGles2::Caps::ctxMajor
      return self.uglySide.call('ritual_get_9QRhiGles24Caps8ctxMajor')

    @ctxMinor.GET
    def _getCtxMinor(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::ctxMinor'.
      """
      #  reads the data member int QRhiGles2::Caps::ctxMinor
      return self.uglySide.call('ritual_get_9QRhiGles24Caps8ctxMinor')

    @maxTextureSize.GET
    def _getMaxTextureSize(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxTextureSize'.
      """
      #  reads the data member int QRhiGles2::Caps::maxTextureSize
      return self.uglySide.call('ritual_get_9QRhiGles24Caps14maxTextureSize')

    @maxDrawBuffers.GET
    def _getMaxDrawBuffers(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxDrawBuffers'.
      """
      #  reads the data member int QRhiGles2::Caps::maxDrawBuffers
      return self.uglySide.call('ritual_get_9QRhiGles24Caps14maxDrawBuffers')

    @maxSamples.GET
    def _getMaxSamples(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxSamples'.
      """
      #  reads the data member int QRhiGles2::Caps::maxSamples
      return self.uglySide.call('ritual_get_9QRhiGles24Caps10maxSamples')

    @maxTextureArraySize.GET
    def _getMaxTextureArraySize(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxTextureArraySize'.
      """
      #  reads the data member int QRhiGles2::Caps::maxTextureArraySize
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps19maxTextureArraySize',
      )

    @maxThreadGroupsPerDimension.GET
    def _getMaxThreadGroupsPerDimension(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiGles2::Caps::maxThreadGroupsPerDimension'.
      """
      #  reads the data member int
      #      QRhiGles2::Caps::maxThreadGroupsPerDimension
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps27maxThreadGroupsPerDimension',
      )

    @maxThreadsPerThreadGroup.GET
    def _getMaxThreadsPerThreadGroup(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxThreadsPerThreadGroup'.
      """
      #  reads the data member int QRhiGles2::Caps::maxThreadsPerThreadGroup
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps24maxThreadsPerThreadGroup',
      )

    @maxThreadGroupsX.GET
    def _getMaxThreadGroupsX(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxThreadGroupsX'.
      """
      #  reads the data member int QRhiGles2::Caps::maxThreadGroupsX
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps16maxThreadGroupsX',
      )

    @maxThreadGroupsY.GET
    def _getMaxThreadGroupsY(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxThreadGroupsY'.
      """
      #  reads the data member int QRhiGles2::Caps::maxThreadGroupsY
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps16maxThreadGroupsY',
      )

    @maxThreadGroupsZ.GET
    def _getMaxThreadGroupsZ(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxThreadGroupsZ'.
      """
      #  reads the data member int QRhiGles2::Caps::maxThreadGroupsZ
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps16maxThreadGroupsZ',
      )

    @maxUniformVectors.GET
    def _getMaxUniformVectors(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxUniformVectors'.
      """
      #  reads the data member int QRhiGles2::Caps::maxUniformVectors
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps17maxUniformVectors',
      )

    @maxVertexInputs.GET
    def _getMaxVertexInputs(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxVertexInputs'.
      """
      #  reads the data member int QRhiGles2::Caps::maxVertexInputs
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps15maxVertexInputs',
      )

    @maxVertexOutputs.GET
    def _getMaxVertexOutputs(self) -> int:
      """
      Reads Qt's data member 'int QRhiGles2::Caps::maxVertexOutputs'.
      """
      #  reads the data member int QRhiGles2::Caps::maxVertexOutputs
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps16maxVertexOutputs',
      )

    @msaaRenderBuffer.GET
    def _getMsaaRenderBuffer(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::msaaRenderBuffer'.
      """
      #  reads the data member uint QRhiGles2::Caps::msaaRenderBuffer
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps16msaaRenderBuffer',
      )

    @multisampledTexture.GET
    def _getMultisampledTexture(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::multisampledTexture'.
      """
      #  reads the data member uint QRhiGles2::Caps::multisampledTexture
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps19multisampledTexture',
      )

    @npotTextureFull.GET
    def _getNpotTextureFull(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::npotTextureFull'.
      """
      #  reads the data member uint QRhiGles2::Caps::npotTextureFull
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps15npotTextureFull',
      )

    @gles.GET
    def _getGles(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::gles'.
      """
      #  reads the data member uint QRhiGles2::Caps::gles
      return self.uglySide.call('ritual_get_9QRhiGles24Caps4gles')

    @fixedIndexPrimitiveRestart.GET
    def _getFixedIndexPrimitiveRestart(self) -> int:
      """
      Reads Qt's data member 'uint
      QRhiGles2::Caps::fixedIndexPrimitiveRestart'.
      """
      #  reads the data member uint
      #      QRhiGles2::Caps::fixedIndexPrimitiveRestart
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps26fixedIndexPrimitiveRestart',
      )

    @bgraExternalFormat.GET
    def _getBgraExternalFormat(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::bgraExternalFormat'.
      """
      #  reads the data member uint QRhiGles2::Caps::bgraExternalFormat
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps18bgraExternalFormat',
      )

    @bgraInternalFormat.GET
    def _getBgraInternalFormat(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::bgraInternalFormat'.
      """
      #  reads the data member uint QRhiGles2::Caps::bgraInternalFormat
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps18bgraInternalFormat',
      )

    @r8Format.GET
    def _getR8Format(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::r8Format'.
      """
      #  reads the data member uint QRhiGles2::Caps::r8Format
      return self.uglySide.call('ritual_get_9QRhiGles24Caps8r8Format')

    @r16Format.GET
    def _getR16Format(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::r16Format'.
      """
      #  reads the data member uint QRhiGles2::Caps::r16Format
      return self.uglySide.call('ritual_get_9QRhiGles24Caps9r16Format')

    @r32uiFormat.GET
    def _getR32uiFormat(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::r32uiFormat'.
      """
      #  reads the data member uint QRhiGles2::Caps::r32uiFormat
      return self.uglySide.call('ritual_get_9QRhiGles24Caps11r32uiFormat')

    @floatFormats.GET
    def _getFloatFormats(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::floatFormats'.
      """
      #  reads the data member uint QRhiGles2::Caps::floatFormats
      return self.uglySide.call('ritual_get_9QRhiGles24Caps12floatFormats')

    @rgb10Formats.GET
    def _getRgb10Formats(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::rgb10Formats'.
      """
      #  reads the data member uint QRhiGles2::Caps::rgb10Formats
      return self.uglySide.call('ritual_get_9QRhiGles24Caps12rgb10Formats')

    @depthTexture.GET
    def _getDepthTexture(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::depthTexture'.
      """
      #  reads the data member uint QRhiGles2::Caps::depthTexture
      return self.uglySide.call('ritual_get_9QRhiGles24Caps12depthTexture')

    @packedDepthStencil.GET
    def _getPackedDepthStencil(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::packedDepthStencil'.
      """
      #  reads the data member uint QRhiGles2::Caps::packedDepthStencil
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps18packedDepthStencil',
      )

    @needsDepthStencilCombinedAttach.GET
    def _getNeedsDepthStencilCombinedAttach(self) -> int:
      """
      Reads Qt's data member 'uint
      QRhiGles2::Caps::needsDepthStencilCombinedAttach'.
      """
      #  reads the data member uint
      #      QRhiGles2::Caps::needsDepthStencilCombinedAttach
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps31needsDepthStencilCombinedAttach',
      )

    @srgbWriteControl.GET
    def _getSrgbWriteControl(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::srgbWriteControl'.
      """
      #  reads the data member uint QRhiGles2::Caps::srgbWriteControl
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps16srgbWriteControl',
      )

    @coreProfile.GET
    def _getCoreProfile(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::coreProfile'.
      """
      #  reads the data member uint QRhiGles2::Caps::coreProfile
      return self.uglySide.call('ritual_get_9QRhiGles24Caps11coreProfile')

    @vertexArrayObject.GET
    def _getVertexArrayObject(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::vertexArrayObject'.
      """
      #  reads the data member uint QRhiGles2::Caps::vertexArrayObject
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps17vertexArrayObject',
      )

    @uniformBuffers.GET
    def _getUniformBuffers(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::uniformBuffers'.
      """
      #  reads the data member uint QRhiGles2::Caps::uniformBuffers
      return self.uglySide.call('ritual_get_9QRhiGles24Caps14uniformBuffers')

    @elementIndexUint.GET
    def _getElementIndexUint(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::elementIndexUint'.
      """
      #  reads the data member uint QRhiGles2::Caps::elementIndexUint
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps16elementIndexUint',
      )

    @depth24.GET
    def _getDepth24(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::depth24'.
      """
      #  reads the data member uint QRhiGles2::Caps::depth24
      return self.uglySide.call('ritual_get_9QRhiGles24Caps7depth24')

    @rgba8Format.GET
    def _getRgba8Format(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::rgba8Format'.
      """
      #  reads the data member uint QRhiGles2::Caps::rgba8Format
      return self.uglySide.call('ritual_get_9QRhiGles24Caps11rgba8Format')

    @instancing.GET
    def _getInstancing(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::instancing'.
      """
      #  reads the data member uint QRhiGles2::Caps::instancing
      return self.uglySide.call('ritual_get_9QRhiGles24Caps10instancing')

    @baseVertex.GET
    def _getBaseVertex(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::baseVertex'.
      """
      #  reads the data member uint QRhiGles2::Caps::baseVertex
      return self.uglySide.call('ritual_get_9QRhiGles24Caps10baseVertex')

    @compute.GET
    def _getCompute(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::compute'.
      """
      #  reads the data member uint QRhiGles2::Caps::compute
      return self.uglySide.call('ritual_get_9QRhiGles24Caps7compute')

    @textureCompareMode.GET
    def _getTextureCompareMode(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::textureCompareMode'.
      """
      #  reads the data member uint QRhiGles2::Caps::textureCompareMode
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps18textureCompareMode',
      )

    @depthClamp.GET
    def _getDepthClamp(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::depthClamp'.
      """
      #  reads the data member uint QRhiGles2::Caps::depthClamp
      return self.uglySide.call('ritual_get_9QRhiGles24Caps10depthClamp')

    @properMapBuffer.GET
    def _getProperMapBuffer(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::properMapBuffer'.
      """
      #  reads the data member uint QRhiGles2::Caps::properMapBuffer
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps15properMapBuffer',
      )

    @nonBaseLevelFramebufferTexture.GET
    def _getNonBaseLevelFramebufferTexture(self) -> int:
      """
      Reads Qt's data member 'uint
      QRhiGles2::Caps::nonBaseLevelFramebufferTexture'.
      """
      #  reads the data member uint
      #      QRhiGles2::Caps::nonBaseLevelFramebufferTexture
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps30nonBaseLevelFramebufferTexture',
      )

    @texelFetch.GET
    def _getTexelFetch(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::texelFetch'.
      """
      #  reads the data member uint QRhiGles2::Caps::texelFetch
      return self.uglySide.call('ritual_get_9QRhiGles24Caps10texelFetch')

    @intAttributes.GET
    def _getIntAttributes(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::intAttributes'.
      """
      #  reads the data member uint QRhiGles2::Caps::intAttributes
      return self.uglySide.call('ritual_get_9QRhiGles24Caps13intAttributes')

    @screenSpaceDerivatives.GET
    def _getScreenSpaceDerivatives(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::screenSpaceDerivatives'.
      """
      #  reads the data member uint QRhiGles2::Caps::screenSpaceDerivatives
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps22screenSpaceDerivatives',
      )

    @programBinary.GET
    def _getProgramBinary(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::programBinary'.
      """
      #  reads the data member uint QRhiGles2::Caps::programBinary
      return self.uglySide.call('ritual_get_9QRhiGles24Caps13programBinary')

    @texture3D.GET
    def _getTexture3D(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::texture3D'.
      """
      #  reads the data member uint QRhiGles2::Caps::texture3D
      return self.uglySide.call('ritual_get_9QRhiGles24Caps9texture3D')

    @tessellation.GET
    def _getTessellation(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::tessellation'.
      """
      #  reads the data member uint QRhiGles2::Caps::tessellation
      return self.uglySide.call('ritual_get_9QRhiGles24Caps12tessellation')

    @geometryShader.GET
    def _getGeometryShader(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::geometryShader'.
      """
      #  reads the data member uint QRhiGles2::Caps::geometryShader
      return self.uglySide.call('ritual_get_9QRhiGles24Caps14geometryShader')

    @texture1D.GET
    def _getTexture1D(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::texture1D'.
      """
      #  reads the data member uint QRhiGles2::Caps::texture1D
      return self.uglySide.call('ritual_get_9QRhiGles24Caps9texture1D')

    @hasDrawBuffersFunc.GET
    def _getHasDrawBuffersFunc(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::hasDrawBuffersFunc'.
      """
      #  reads the data member uint QRhiGles2::Caps::hasDrawBuffersFunc
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps18hasDrawBuffersFunc',
      )

    @halfAttributes.GET
    def _getHalfAttributes(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::halfAttributes'.
      """
      #  reads the data member uint QRhiGles2::Caps::halfAttributes
      return self.uglySide.call('ritual_get_9QRhiGles24Caps14halfAttributes')

    @multiView.GET
    def _getMultiView(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::multiView'.
      """
      #  reads the data member uint QRhiGles2::Caps::multiView
      return self.uglySide.call('ritual_get_9QRhiGles24Caps9multiView')

    @timestamps.GET
    def _getTimestamps(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::timestamps'.
      """
      #  reads the data member uint QRhiGles2::Caps::timestamps
      return self.uglySide.call('ritual_get_9QRhiGles24Caps10timestamps')

    @objectLabel.GET
    def _getObjectLabel(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::objectLabel'.
      """
      #  reads the data member uint QRhiGles2::Caps::objectLabel
      return self.uglySide.call('ritual_get_9QRhiGles24Caps11objectLabel')

    @glesMultisampleRenderToTexture.GET
    def _getGlesMultisampleRenderToTexture(self) -> int:
      """
      Reads Qt's data member 'uint
      QRhiGles2::Caps::glesMultisampleRenderToTexture'.
      """
      #  reads the data member uint
      #      QRhiGles2::Caps::glesMultisampleRenderToTexture
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps30glesMultisampleRenderToTexture',
      )

    @glesMultiviewMultisampleRenderToTexture.GET
    def _getGlesMultiviewMultisampleRenderToTexture(self) -> int:
      """
      Reads Qt's data member 'uint
      QRhiGles2::Caps::glesMultiviewMultisampleRenderToTexture'.
      """
      #  reads the data member uint
      #      QRhiGles2::Caps::glesMultiviewMultisampleRenderToTexture
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps39glesMultiviewMultisampleRenderToText'
          'ure',
      )

    @unpackRowLength.GET
    def _getUnpackRowLength(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::unpackRowLength'.
      """
      #  reads the data member uint QRhiGles2::Caps::unpackRowLength
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps15unpackRowLength',
      )

    @perRenderTargetBlending.GET
    def _getPerRenderTargetBlending(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::perRenderTargetBlending'.
      """
      #  reads the data member uint QRhiGles2::Caps::perRenderTargetBlending
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps23perRenderTargetBlending',
      )

    @sampleVariables.GET
    def _getSampleVariables(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::sampleVariables'.
      """
      #  reads the data member uint QRhiGles2::Caps::sampleVariables
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps15sampleVariables',
      )

    @drawIndirect.GET
    def _getDrawIndirect(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::drawIndirect'.
      """
      #  reads the data member uint QRhiGles2::Caps::drawIndirect
      return self.uglySide.call('ritual_get_9QRhiGles24Caps12drawIndirect')

    @drawIndirectMulti.GET
    def _getDrawIndirectMulti(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::drawIndirectMulti'.
      """
      #  reads the data member uint QRhiGles2::Caps::drawIndirectMulti
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps17drawIndirectMulti',
      )

    @shaderDrawParameters.GET
    def _getShaderDrawParameters(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::shaderDrawParameters'.
      """
      #  reads the data member uint QRhiGles2::Caps::shaderDrawParameters
      return self.uglySide.call(
          'ritual_get_9QRhiGles24Caps20shaderDrawParameters',
      )

    @imageLoadStore.GET
    def _getImageLoadStore(self) -> int:
      """
      Reads Qt's data member 'uint QRhiGles2::Caps::imageLoadStore'.
      """
      #  reads the data member uint QRhiGles2::Caps::imageLoadStore
      return self.uglySide.call('ritual_get_9QRhiGles24Caps14imageLoadStore')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @ctxMajor.SET
    def _setCtxMajor(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::ctxMajor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ctxMajor', value, int)
      #  writes the data member int QRhiGles2::Caps::ctxMajor
      self.uglySide.call('ritual_set_9QRhiGles24Caps8ctxMajor', value)

    @ctxMinor.SET
    def _setCtxMinor(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::ctxMinor'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('ctxMinor', value, int)
      #  writes the data member int QRhiGles2::Caps::ctxMinor
      self.uglySide.call('ritual_set_9QRhiGles24Caps8ctxMinor', value)

    @maxTextureSize.SET
    def _setMaxTextureSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxTextureSize'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxTextureSize', value, int)
      #  writes the data member int QRhiGles2::Caps::maxTextureSize
      self.uglySide.call('ritual_set_9QRhiGles24Caps14maxTextureSize', value)

    @maxDrawBuffers.SET
    def _setMaxDrawBuffers(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxDrawBuffers'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxDrawBuffers', value, int)
      #  writes the data member int QRhiGles2::Caps::maxDrawBuffers
      self.uglySide.call('ritual_set_9QRhiGles24Caps14maxDrawBuffers', value)

    @maxSamples.SET
    def _setMaxSamples(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxSamples'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxSamples', value, int)
      #  writes the data member int QRhiGles2::Caps::maxSamples
      self.uglySide.call('ritual_set_9QRhiGles24Caps10maxSamples', value)

    @maxTextureArraySize.SET
    def _setMaxTextureArraySize(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxTextureArraySize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxTextureArraySize', value, int)
      #  writes the data member int QRhiGles2::Caps::maxTextureArraySize
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps19maxTextureArraySize', value,
      )

    @maxThreadGroupsPerDimension.SET
    def _setMaxThreadGroupsPerDimension(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiGles2::Caps::maxThreadGroupsPerDimension'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxThreadGroupsPerDimension', value, int)
      #  writes the data member int
      #      QRhiGles2::Caps::maxThreadGroupsPerDimension
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps27maxThreadGroupsPerDimension', value,
      )

    @maxThreadsPerThreadGroup.SET
    def _setMaxThreadsPerThreadGroup(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiGles2::Caps::maxThreadsPerThreadGroup'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxThreadsPerThreadGroup', value, int)
      #  writes the data member int QRhiGles2::Caps::maxThreadsPerThreadGroup
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps24maxThreadsPerThreadGroup', value,
      )

    @maxThreadGroupsX.SET
    def _setMaxThreadGroupsX(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxThreadGroupsX'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxThreadGroupsX', value, int)
      #  writes the data member int QRhiGles2::Caps::maxThreadGroupsX
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps16maxThreadGroupsX', value,
      )

    @maxThreadGroupsY.SET
    def _setMaxThreadGroupsY(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxThreadGroupsY'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxThreadGroupsY', value, int)
      #  writes the data member int QRhiGles2::Caps::maxThreadGroupsY
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps16maxThreadGroupsY', value,
      )

    @maxThreadGroupsZ.SET
    def _setMaxThreadGroupsZ(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxThreadGroupsZ'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxThreadGroupsZ', value, int)
      #  writes the data member int QRhiGles2::Caps::maxThreadGroupsZ
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps16maxThreadGroupsZ', value,
      )

    @maxUniformVectors.SET
    def _setMaxUniformVectors(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxUniformVectors'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxUniformVectors', value, int)
      #  writes the data member int QRhiGles2::Caps::maxUniformVectors
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps17maxUniformVectors', value,
      )

    @maxVertexInputs.SET
    def _setMaxVertexInputs(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxVertexInputs'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxVertexInputs', value, int)
      #  writes the data member int QRhiGles2::Caps::maxVertexInputs
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps15maxVertexInputs', value,
      )

    @maxVertexOutputs.SET
    def _setMaxVertexOutputs(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiGles2::Caps::maxVertexOutputs'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maxVertexOutputs', value, int)
      #  writes the data member int QRhiGles2::Caps::maxVertexOutputs
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps16maxVertexOutputs', value,
      )

    @msaaRenderBuffer.SET
    def _setMsaaRenderBuffer(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::msaaRenderBuffer'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('msaaRenderBuffer', value, int)
      #  writes the data member uint QRhiGles2::Caps::msaaRenderBuffer
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps16msaaRenderBuffer', value,
      )

    @multisampledTexture.SET
    def _setMultisampledTexture(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::multisampledTexture'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('multisampledTexture', value, int)
      #  writes the data member uint QRhiGles2::Caps::multisampledTexture
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps19multisampledTexture', value,
      )

    @npotTextureFull.SET
    def _setNpotTextureFull(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::npotTextureFull'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('npotTextureFull', value, int)
      #  writes the data member uint QRhiGles2::Caps::npotTextureFull
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps15npotTextureFull', value,
      )

    @gles.SET
    def _setGles(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::gles'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('gles', value, int)
      #  writes the data member uint QRhiGles2::Caps::gles
      self.uglySide.call('ritual_set_9QRhiGles24Caps4gles', value)

    @fixedIndexPrimitiveRestart.SET
    def _setFixedIndexPrimitiveRestart(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRhiGles2::Caps::fixedIndexPrimitiveRestart'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('fixedIndexPrimitiveRestart', value, int)
      #  writes the data member uint
      #      QRhiGles2::Caps::fixedIndexPrimitiveRestart
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps26fixedIndexPrimitiveRestart', value,
      )

    @bgraExternalFormat.SET
    def _setBgraExternalFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::bgraExternalFormat'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bgraExternalFormat', value, int)
      #  writes the data member uint QRhiGles2::Caps::bgraExternalFormat
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps18bgraExternalFormat', value,
      )

    @bgraInternalFormat.SET
    def _setBgraInternalFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::bgraInternalFormat'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bgraInternalFormat', value, int)
      #  writes the data member uint QRhiGles2::Caps::bgraInternalFormat
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps18bgraInternalFormat', value,
      )

    @r8Format.SET
    def _setR8Format(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::r8Format'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('r8Format', value, int)
      #  writes the data member uint QRhiGles2::Caps::r8Format
      self.uglySide.call('ritual_set_9QRhiGles24Caps8r8Format', value)

    @r16Format.SET
    def _setR16Format(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::r16Format'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('r16Format', value, int)
      #  writes the data member uint QRhiGles2::Caps::r16Format
      self.uglySide.call('ritual_set_9QRhiGles24Caps9r16Format', value)

    @r32uiFormat.SET
    def _setR32uiFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::r32uiFormat'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('r32uiFormat', value, int)
      #  writes the data member uint QRhiGles2::Caps::r32uiFormat
      self.uglySide.call('ritual_set_9QRhiGles24Caps11r32uiFormat', value)

    @floatFormats.SET
    def _setFloatFormats(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::floatFormats'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('floatFormats', value, int)
      #  writes the data member uint QRhiGles2::Caps::floatFormats
      self.uglySide.call('ritual_set_9QRhiGles24Caps12floatFormats', value)

    @rgb10Formats.SET
    def _setRgb10Formats(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::rgb10Formats'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rgb10Formats', value, int)
      #  writes the data member uint QRhiGles2::Caps::rgb10Formats
      self.uglySide.call('ritual_set_9QRhiGles24Caps12rgb10Formats', value)

    @depthTexture.SET
    def _setDepthTexture(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::depthTexture'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('depthTexture', value, int)
      #  writes the data member uint QRhiGles2::Caps::depthTexture
      self.uglySide.call('ritual_set_9QRhiGles24Caps12depthTexture', value)

    @packedDepthStencil.SET
    def _setPackedDepthStencil(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::packedDepthStencil'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('packedDepthStencil', value, int)
      #  writes the data member uint QRhiGles2::Caps::packedDepthStencil
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps18packedDepthStencil', value,
      )

    @needsDepthStencilCombinedAttach.SET
    def _setNeedsDepthStencilCombinedAttach(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRhiGles2::Caps::needsDepthStencilCombinedAttach'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('needsDepthStencilCombinedAttach', value, int)
      #  writes the data member uint
      #      QRhiGles2::Caps::needsDepthStencilCombinedAttach
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps31needsDepthStencilCombinedAttach',
          value,
      )

    @srgbWriteControl.SET
    def _setSrgbWriteControl(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::srgbWriteControl'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('srgbWriteControl', value, int)
      #  writes the data member uint QRhiGles2::Caps::srgbWriteControl
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps16srgbWriteControl', value,
      )

    @coreProfile.SET
    def _setCoreProfile(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::coreProfile'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('coreProfile', value, int)
      #  writes the data member uint QRhiGles2::Caps::coreProfile
      self.uglySide.call('ritual_set_9QRhiGles24Caps11coreProfile', value)

    @vertexArrayObject.SET
    def _setVertexArrayObject(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::vertexArrayObject'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('vertexArrayObject', value, int)
      #  writes the data member uint QRhiGles2::Caps::vertexArrayObject
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps17vertexArrayObject', value,
      )

    @uniformBuffers.SET
    def _setUniformBuffers(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::uniformBuffers'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('uniformBuffers', value, int)
      #  writes the data member uint QRhiGles2::Caps::uniformBuffers
      self.uglySide.call('ritual_set_9QRhiGles24Caps14uniformBuffers', value)

    @elementIndexUint.SET
    def _setElementIndexUint(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::elementIndexUint'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('elementIndexUint', value, int)
      #  writes the data member uint QRhiGles2::Caps::elementIndexUint
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps16elementIndexUint', value,
      )

    @depth24.SET
    def _setDepth24(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::depth24'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('depth24', value, int)
      #  writes the data member uint QRhiGles2::Caps::depth24
      self.uglySide.call('ritual_set_9QRhiGles24Caps7depth24', value)

    @rgba8Format.SET
    def _setRgba8Format(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::rgba8Format'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('rgba8Format', value, int)
      #  writes the data member uint QRhiGles2::Caps::rgba8Format
      self.uglySide.call('ritual_set_9QRhiGles24Caps11rgba8Format', value)

    @instancing.SET
    def _setInstancing(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::instancing'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('instancing', value, int)
      #  writes the data member uint QRhiGles2::Caps::instancing
      self.uglySide.call('ritual_set_9QRhiGles24Caps10instancing', value)

    @baseVertex.SET
    def _setBaseVertex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::baseVertex'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('baseVertex', value, int)
      #  writes the data member uint QRhiGles2::Caps::baseVertex
      self.uglySide.call('ritual_set_9QRhiGles24Caps10baseVertex', value)

    @compute.SET
    def _setCompute(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::compute'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('compute', value, int)
      #  writes the data member uint QRhiGles2::Caps::compute
      self.uglySide.call('ritual_set_9QRhiGles24Caps7compute', value)

    @textureCompareMode.SET
    def _setTextureCompareMode(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::textureCompareMode'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('textureCompareMode', value, int)
      #  writes the data member uint QRhiGles2::Caps::textureCompareMode
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps18textureCompareMode', value,
      )

    @depthClamp.SET
    def _setDepthClamp(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::depthClamp'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('depthClamp', value, int)
      #  writes the data member uint QRhiGles2::Caps::depthClamp
      self.uglySide.call('ritual_set_9QRhiGles24Caps10depthClamp', value)

    @properMapBuffer.SET
    def _setProperMapBuffer(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::properMapBuffer'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('properMapBuffer', value, int)
      #  writes the data member uint QRhiGles2::Caps::properMapBuffer
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps15properMapBuffer', value,
      )

    @nonBaseLevelFramebufferTexture.SET
    def _setNonBaseLevelFramebufferTexture(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRhiGles2::Caps::nonBaseLevelFramebufferTexture'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('nonBaseLevelFramebufferTexture', value, int)
      #  writes the data member uint
      #      QRhiGles2::Caps::nonBaseLevelFramebufferTexture
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps30nonBaseLevelFramebufferTexture',
          value,
      )

    @texelFetch.SET
    def _setTexelFetch(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::texelFetch'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('texelFetch', value, int)
      #  writes the data member uint QRhiGles2::Caps::texelFetch
      self.uglySide.call('ritual_set_9QRhiGles24Caps10texelFetch', value)

    @intAttributes.SET
    def _setIntAttributes(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::intAttributes'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('intAttributes', value, int)
      #  writes the data member uint QRhiGles2::Caps::intAttributes
      self.uglySide.call('ritual_set_9QRhiGles24Caps13intAttributes', value)

    @screenSpaceDerivatives.SET
    def _setScreenSpaceDerivatives(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::screenSpaceDerivatives'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('screenSpaceDerivatives', value, int)
      #  writes the data member uint QRhiGles2::Caps::screenSpaceDerivatives
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps22screenSpaceDerivatives', value,
      )

    @programBinary.SET
    def _setProgramBinary(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::programBinary'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('programBinary', value, int)
      #  writes the data member uint QRhiGles2::Caps::programBinary
      self.uglySide.call('ritual_set_9QRhiGles24Caps13programBinary', value)

    @texture3D.SET
    def _setTexture3D(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::texture3D'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('texture3D', value, int)
      #  writes the data member uint QRhiGles2::Caps::texture3D
      self.uglySide.call('ritual_set_9QRhiGles24Caps9texture3D', value)

    @tessellation.SET
    def _setTessellation(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::tessellation'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('tessellation', value, int)
      #  writes the data member uint QRhiGles2::Caps::tessellation
      self.uglySide.call('ritual_set_9QRhiGles24Caps12tessellation', value)

    @geometryShader.SET
    def _setGeometryShader(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::geometryShader'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('geometryShader', value, int)
      #  writes the data member uint QRhiGles2::Caps::geometryShader
      self.uglySide.call('ritual_set_9QRhiGles24Caps14geometryShader', value)

    @texture1D.SET
    def _setTexture1D(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::texture1D'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('texture1D', value, int)
      #  writes the data member uint QRhiGles2::Caps::texture1D
      self.uglySide.call('ritual_set_9QRhiGles24Caps9texture1D', value)

    @hasDrawBuffersFunc.SET
    def _setHasDrawBuffersFunc(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::hasDrawBuffersFunc'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hasDrawBuffersFunc', value, int)
      #  writes the data member uint QRhiGles2::Caps::hasDrawBuffersFunc
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps18hasDrawBuffersFunc', value,
      )

    @halfAttributes.SET
    def _setHalfAttributes(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::halfAttributes'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('halfAttributes', value, int)
      #  writes the data member uint QRhiGles2::Caps::halfAttributes
      self.uglySide.call('ritual_set_9QRhiGles24Caps14halfAttributes', value)

    @multiView.SET
    def _setMultiView(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::multiView'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('multiView', value, int)
      #  writes the data member uint QRhiGles2::Caps::multiView
      self.uglySide.call('ritual_set_9QRhiGles24Caps9multiView', value)

    @timestamps.SET
    def _setTimestamps(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::timestamps'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('timestamps', value, int)
      #  writes the data member uint QRhiGles2::Caps::timestamps
      self.uglySide.call('ritual_set_9QRhiGles24Caps10timestamps', value)

    @objectLabel.SET
    def _setObjectLabel(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::objectLabel'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('objectLabel', value, int)
      #  writes the data member uint QRhiGles2::Caps::objectLabel
      self.uglySide.call('ritual_set_9QRhiGles24Caps11objectLabel', value)

    @glesMultisampleRenderToTexture.SET
    def _setGlesMultisampleRenderToTexture(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRhiGles2::Caps::glesMultisampleRenderToTexture'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('glesMultisampleRenderToTexture', value, int)
      #  writes the data member uint
      #      QRhiGles2::Caps::glesMultisampleRenderToTexture
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps30glesMultisampleRenderToTexture',
          value,
      )

    @glesMultiviewMultisampleRenderToTexture.SET
    def _setGlesMultiviewMultisampleRenderToTexture(
        self,
        value: int,
    ) -> None:
      """
      Writes Qt's data member 'uint
      QRhiGles2::Caps::glesMultiviewMultisampleRenderToTexture'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException(
            'glesMultiviewMultisampleRenderToTexture', value, int)
      #  writes the data member uint
      #      QRhiGles2::Caps::glesMultiviewMultisampleRenderToTexture
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps39glesMultiviewMultisampleRenderToText'
          'ure',
          value,
      )

    @unpackRowLength.SET
    def _setUnpackRowLength(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::unpackRowLength'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('unpackRowLength', value, int)
      #  writes the data member uint QRhiGles2::Caps::unpackRowLength
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps15unpackRowLength', value,
      )

    @perRenderTargetBlending.SET
    def _setPerRenderTargetBlending(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QRhiGles2::Caps::perRenderTargetBlending'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('perRenderTargetBlending', value, int)
      #  writes the data member uint QRhiGles2::Caps::perRenderTargetBlending
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps23perRenderTargetBlending', value,
      )

    @sampleVariables.SET
    def _setSampleVariables(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::sampleVariables'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sampleVariables', value, int)
      #  writes the data member uint QRhiGles2::Caps::sampleVariables
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps15sampleVariables', value,
      )

    @drawIndirect.SET
    def _setDrawIndirect(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::drawIndirect'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('drawIndirect', value, int)
      #  writes the data member uint QRhiGles2::Caps::drawIndirect
      self.uglySide.call('ritual_set_9QRhiGles24Caps12drawIndirect', value)

    @drawIndirectMulti.SET
    def _setDrawIndirectMulti(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::drawIndirectMulti'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('drawIndirectMulti', value, int)
      #  writes the data member uint QRhiGles2::Caps::drawIndirectMulti
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps17drawIndirectMulti', value,
      )

    @shaderDrawParameters.SET
    def _setShaderDrawParameters(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::shaderDrawParameters'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('shaderDrawParameters', value, int)
      #  writes the data member uint QRhiGles2::Caps::shaderDrawParameters
      self.uglySide.call(
          'ritual_set_9QRhiGles24Caps20shaderDrawParameters', value,
      )

    @imageLoadStore.SET
    def _setImageLoadStore(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QRhiGles2::Caps::imageLoadStore'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('imageLoadStore', value, int)
      #  writes the data member uint QRhiGles2::Caps::imageLoadStore
      self.uglySide.call('ritual_set_9QRhiGles24Caps14imageLoadStore', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Caps:
      """
      Gives a new QRhiGles2::Caps made by Qt's copy constructor: a C++
      QRhiGles2::Caps of its own, which Python owns, holding what this one
      holds.
      """
      return QRhiGles2.Caps(self)

    def __deepcopy__(self, memo: dict) -> Caps:
      """As '__copy__': C++ copies a QRhiGles2::Caps whole."""
      return QRhiGles2.Caps(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QRhiGles2::Caps::Caps()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qrhigles2-caps.html#Caps
      """
      #  QRhiGles2::Caps::Caps()
      self._noteCreation(QRhiGles2.Caps, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QRhiGles24CapsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QRhiGles2.Caps) -> None:
      """
      Notes what was given, for Qt's 'QRhiGles2::Caps::Caps(const
      QRhiGles2::Caps &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qrhigles2-caps.html#Caps

      Parameters
      ----------

      other : QRhiGles2.Caps
        Passed on as a value: Qt reads the C++ QRhiGles2::Caps, which stays
        Python's own.
      """
      #  QRhiGles2::Caps::Caps(const QRhiGles2::Caps &other)
      self._noteCreation(QRhiGles2.Caps, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QRhiGles24CapsC1ERKS0_', self._valueOf(other),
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

  class DeferredReleaseEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGles2::DeferredReleaseEntry: a plain Python
    object standing in front of one C++ QRhiGles2::DeferredReleaseEntry.

    C++ hands a QRhiGles2::DeferredReleaseEntry around as a copy, so every
    C++ QRhiGles2::DeferredReleaseEntry behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QRhiGles2::DeferredReleaseEntry yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiGles2::DeferredReleaseEntry that Python can read are attributes, 1 in
    all: 'type'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiGles2::DeferredReleaseEntry::~DeferredReleaseEntry()': the
      destructor: Python removes its C++ QRhiGles2::DeferredReleaseEntry by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRhiGles2::DeferredReleaseEntry is created at the first use,
      not by 'QRhiGles2::DeferredReleaseEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiGles2::DeferredReleaseEntry back gives a copy
      the ritual made for Python, in a new cute
      QRhiGles2::DeferredReleaseEntry.
    """

    #  The enums Qt writes inside QRhiGles2::DeferredReleaseEntry, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Type(CuteNum):
      """
      The enum 'QRhiGles2::DeferredReleaseEntry::Type' of Qt, with the 5
      names Qt gives in it.
      """

      Buffer = Kee[int](0)
      Pipeline = Kee[int](1)
      Texture = Kee[int](2)
      RenderBuffer = Kee[int](3)
      TextureRenderTarget = Kee[int](4)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiGles2::DeferredReleaseEntry'

    #  Qt's '~QRhiGles2::DeferredReleaseEntry()'. Naming it makes this a
    #  value class: Python owns every C++ QRhiGles2::DeferredReleaseEntry
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QRhiGles220DeferredReleaseEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiGles2::DeferredReleaseEntry, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    type = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QRhiGles2::DeferredReleaseEntry::Type
      QRhiGles2::DeferredReleaseEntry::type'.
      """
      #  reads the data member Type QRhiGles2::DeferredReleaseEntry::type
      return QRhiGles2.DeferredReleaseEntry.Type(self.uglySide.call(
          'ritual_get_9QRhiGles220DeferredReleaseEntry4type',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QRhiGles2::DeferredReleaseEntry::Type
      QRhiGles2::DeferredReleaseEntry::type'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiGles2.DeferredReleaseEntry.Type):
        raise TypeException(
            'type', value, QRhiGles2.DeferredReleaseEntry.Type)
      #  writes the data member Type QRhiGles2::DeferredReleaseEntry::type
      self.uglySide.call(
          'ritual_set_9QRhiGles220DeferredReleaseEntry4type', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeferredReleaseEntry:
      """
      Gives a new QRhiGles2::DeferredReleaseEntry made by Qt's copy
      constructor: a C++ QRhiGles2::DeferredReleaseEntry of its own, which
      Python owns, holding what this one holds.
      """
      return QRhiGles2.DeferredReleaseEntry(self)

    def __deepcopy__(self, memo: dict) -> DeferredReleaseEntry:
      """As '__copy__': C++ copies a QRhiGles2::DeferredReleaseEntry whole."""
      return QRhiGles2.DeferredReleaseEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGles2::DeferredReleaseEntry::DeferredReleaseEntry()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigles2-deferredreleaseentry.html
      """
      #  QRhiGles2::DeferredReleaseEntry::DeferredReleaseEntry()
      self._noteCreation(
          QRhiGles2.DeferredReleaseEntry, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN9QRhiGles220DeferredReleaseEntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiGles2.DeferredReleaseEntry) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGles2::DeferredReleaseEntry::DeferredReleaseEntry(const
      QRhiGles2::DeferredReleaseEntry &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigles2-deferredreleaseentry.html

      Parameters
      ----------

      other : QRhiGles2.DeferredReleaseEntry
        Passed on as a value: Qt reads the C++
        QRhiGles2::DeferredReleaseEntry, which stays Python's own.
      """
      #  QRhiGles2::DeferredReleaseEntry::DeferredReleaseEntry(const
      #      QRhiGles2::DeferredReleaseEntry &other)
      self._noteCreation(
          QRhiGles2.DeferredReleaseEntry, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN9QRhiGles220DeferredReleaseEntryC1ERKS0_',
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

  #  Qt's 'QList<QRhiGles2::DeferredReleaseEntry>': the list of
  #  QRhiGles2::DeferredReleaseEntry, which 'QList[DeferredReleaseEntry]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QRhiGles2::DeferredReleaseEntry.
  QList.createSpecialization(
      DeferredReleaseEntry, 'value',
      make='ritual_list_make_QRhiGles2__DeferredReleaseEntry',
      add='ritual_list_add_QRhiGles2__DeferredReleaseEntry',
      size='ritual_list_size_QRhiGles2__DeferredReleaseEntry',
      at='ritual_list_at_QRhiGles2__DeferredReleaseEntry',
      drop='ritual_list_drop_QRhiGles2__DeferredReleaseEntry',
  )

  class OffscreenFrame(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGles2::OffscreenFrame: a plain Python object
    standing in front of one C++ QRhiGles2::OffscreenFrame.

    What exists
    -----------

    No function of Qt's QRhiGles2::OffscreenFrame yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QRhiGles2::OffscreenFrame that Python can read are attributes, 1 in all:
    'active'; see the section 'NAMESPACE'.

    What to expect
    --------------

    - The C++ QRhiGles2::OffscreenFrame is created at the first use, not by
      'QRhiGles2::OffscreenFrame(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QRhiGles2::OffscreenFrame.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QRhiImplementation = WAIT['QRhiImplementation']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiGles2::OffscreenFrame'

    #  What C++ makes a QRhiGles2::OffscreenFrame of, unasked, where a
    #  QRhiGles2::OffscreenFrame is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QRhiGles2::OffscreenFrame is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QRhiImplementation',)

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiGles2::OffscreenFrame, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    active = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @active.GET
    def _getActive(self) -> bool:
      """
      Reads Qt's data member 'bool QRhiGles2::OffscreenFrame::active'.
      """
      #  reads the data member bool QRhiGles2::OffscreenFrame::active
      return self.uglySide.call(
          'ritual_get_9QRhiGles214OffscreenFrame6active',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @active.SET
    def _setActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QRhiGles2::OffscreenFrame::active'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('active', value, bool)
      #  writes the data member bool QRhiGles2::OffscreenFrame::active
      self.uglySide.call(
          'ritual_set_9QRhiGles214OffscreenFrame6active', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QRhiImplementation)
    @overload(NoneType)
    def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGles2::OffscreenFrame::OffscreenFrame(QRhiImplementation *rhi)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigles2-offscreenframe.html#OffscreenFrame

      Parameters
      ----------

      rhi : Optional[QRhiImplementation]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QRhiGles2::OffscreenFrame::OffscreenFrame(QRhiImplementation *rhi)
      self._noteCreation(QRhiGles2.OffscreenFrame, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN9QRhiGles214OffscreenFrameC1EP18QRhiImplementation',
          self._addressOf(rhi),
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

  class PipelineCacheData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGles2::PipelineCacheData: a plain Python object
    standing in front of one C++ QRhiGles2::PipelineCacheData.

    C++ hands a QRhiGles2::PipelineCacheData around as a copy, so every C++
    QRhiGles2::PipelineCacheData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRhiGles2::PipelineCacheData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiGles2::PipelineCacheData that Python can read are attributes, 2 in
    all: 'format', 'data'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiGles2::PipelineCacheData::~PipelineCacheData()': the
      destructor: Python removes its C++ QRhiGles2::PipelineCacheData by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QRhiGles2::PipelineCacheData is created at the first use, not
      by 'QRhiGles2::PipelineCacheData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiGles2::PipelineCacheData back gives a copy the
      ritual made for Python, in a new cute QRhiGles2::PipelineCacheData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiGles2::PipelineCacheData'

    #  Qt's '~QRhiGles2::PipelineCacheData()'. Naming it makes this a value
    #  class: Python owns every C++ QRhiGles2::PipelineCacheData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QRhiGles217PipelineCacheDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiGles2::PipelineCacheData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    format = Field()
    data = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.GET
    def _getFormat(self) -> int:
      """
      Reads Qt's data member 'quint32 QRhiGles2::PipelineCacheData::format'.
      """
      #  reads the data member quint32 QRhiGles2::PipelineCacheData::format
      return self.uglySide.call(
          'ritual_get_9QRhiGles217PipelineCacheData6format',
      )

    @data.GET
    def _getData(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QRhiGles2::PipelineCacheData::data'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QRhiGles2::PipelineCacheData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QByteArray QRhiGles2::PipelineCacheData::data
      address = self.uglySide.call(
          'ritual_get_9QRhiGles217PipelineCacheData4data',
      )
      from ..QtCore import QByteArray
      return QByteArray._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @format.SET
    def _setFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QRhiGles2::PipelineCacheData::format'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('format', value, int)
      #  writes the data member quint32 QRhiGles2::PipelineCacheData::format
      self.uglySide.call(
          'ritual_set_9QRhiGles217PipelineCacheData6format', value,
      )

    @data.SET
    def _setData(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray
      QRhiGles2::PipelineCacheData::data'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from ..QtCore import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('data', value, QByteArray)
      #  writes the data member QByteArray QRhiGles2::PipelineCacheData::data
      self.uglySide.call(
          'ritual_set_9QRhiGles217PipelineCacheData4data',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PipelineCacheData:
      """
      Gives a new QRhiGles2::PipelineCacheData made by Qt's copy constructor:
      a C++ QRhiGles2::PipelineCacheData of its own, which Python owns,
      holding what this one holds.
      """
      return QRhiGles2.PipelineCacheData(self)

    def __deepcopy__(self, memo: dict) -> PipelineCacheData:
      """As '__copy__': C++ copies a QRhiGles2::PipelineCacheData whole."""
      return QRhiGles2.PipelineCacheData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGles2::PipelineCacheData::PipelineCacheData()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigles2-pipelinecachedata.html
      """
      #  QRhiGles2::PipelineCacheData::PipelineCacheData()
      self._noteCreation(
          QRhiGles2.PipelineCacheData, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN9QRhiGles217PipelineCacheDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiGles2.PipelineCacheData) -> None:
      """
      Notes what was given, for Qt's
      'QRhiGles2::PipelineCacheData::PipelineCacheData(const
      QRhiGles2::PipelineCacheData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhigles2-pipelinecachedata.html

      Parameters
      ----------

      other : QRhiGles2.PipelineCacheData
        Passed on as a value: Qt reads the C++ QRhiGles2::PipelineCacheData,
        which stays Python's own.
      """
      #  QRhiGles2::PipelineCacheData::PipelineCacheData(const
      #      QRhiGles2::PipelineCacheData &other)
      self._noteCreation(
          QRhiGles2.PipelineCacheData, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN9QRhiGles217PipelineCacheDataC1ERKS0_',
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

  class Scratch(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiGles2::Scratch: a plain Python object standing
    in front of one C++ QRhiGles2::Scratch.

    C++ hands a QRhiGles2::Scratch around as a copy, so every C++
    QRhiGles2::Scratch behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QRhiGles2::Scratch yet. It can be made from Python,
    in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiGles2::Scratch::~Scratch()': the destructor: Python removes
      its C++ QRhiGles2::Scratch by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRhiGles2::Scratch is created at the first use, not by
      'QRhiGles2::Scratch(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiGles2::Scratch back gives a copy the ritual
      made for Python, in a new cute QRhiGles2::Scratch.
    """

    #  The classes Qt writes inside QRhiGles2::Scratch, each a class in here
    #  as in C++.

    class SeparateSampler(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QRhiGles2::Scratch::SeparateSampler: a plain
      Python object standing in front of one C++
      QRhiGles2::Scratch::SeparateSampler.

      C++ hands a QRhiGles2::Scratch::SeparateSampler around as a copy, so
      every C++ QRhiGles2::Scratch::SeparateSampler behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QRhiGles2::Scratch::SeparateSampler yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QRhiGles2::Scratch::SeparateSampler that Python can read are
      attributes, 2 in all: 'sampler', 'binding'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRhiGles2::Scratch::SeparateSampler::~SeparateSampler()': the
        destructor: Python removes its C++
        QRhiGles2::Scratch::SeparateSampler by it, and has no other use for
        it.

      What to expect
      --------------

      - The C++ QRhiGles2::Scratch::SeparateSampler is created at the first
        use, not by 'QRhiGles2::Scratch::SeparateSampler(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QRhiGles2::Scratch::SeparateSampler back gives a
        copy the ritual made for Python, in a new cute
        QRhiGles2::Scratch::SeparateSampler.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRhiGles2::Scratch::SeparateSampler'

      #  Qt's '~QRhiGles2::Scratch::SeparateSampler()'. Naming it makes this
      #  a value class: Python owns every C++
      #  QRhiGles2::Scratch::SeparateSampler behind a cute one, and removes
      #  it by this ritual.
      __delete_ritual__ = 'ritual_ZN9QRhiGles27Scratch15SeparateSamplerD1Ev'

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QRhiGles2::Scratch::SeparateSampler, each
      #  read and written by rituals of its own. A member that is a value of
      #  a class is read in place: what reading it gives stands for the
      #  member itself, so a change made through it changes this object, as
      #  in C++. One that cannot be changed has no function writing it, and
      #  writing it is refused.
      sampler = Field()
      binding = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @sampler.GET
      def _getSampler(self) -> Optional[QGles2Sampler]:
        """
        Reads Qt's data member 'QGles2Sampler *
        QRhiGles2::Scratch::SeparateSampler::sampler'.
        """
        #  reads the data member QGles2Sampler *
        #      QRhiGles2::Scratch::SeparateSampler::sampler
        address = self.uglySide.call(
            'ritual_get_9QRhiGles27Scratch15SeparateSampler7sampler',
        )
        from . import QGles2Sampler
        return QGles2Sampler._cuteAt(address)

      @binding.GET
      def _getBinding(self) -> int:
        """
        Reads Qt's data member 'int
        QRhiGles2::Scratch::SeparateSampler::binding'.
        """
        #  reads the data member int
        #      QRhiGles2::Scratch::SeparateSampler::binding
        return self.uglySide.call(
            'ritual_get_9QRhiGles27Scratch15SeparateSampler7binding',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @sampler.SET
      def _setSampler(self, value: QGles2Sampler) -> None:
        """
        Writes Qt's data member 'QGles2Sampler *
        QRhiGles2::Scratch::SeparateSampler::sampler'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        from . import QGles2Sampler
        if not isinstance(value, (QGles2Sampler, NoneType)):
          raise TypeException('sampler', value, QGles2Sampler, NoneType)
        #  writes the data member QGles2Sampler *
        #      QRhiGles2::Scratch::SeparateSampler::sampler
        self.uglySide.call(
            'ritual_set_9QRhiGles27Scratch15SeparateSampler7sampler',
            self._addressOf(value),
        )

      @binding.SET
      def _setBinding(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QRhiGles2::Scratch::SeparateSampler::binding'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('binding', value, int)
        #  writes the data member int
        #      QRhiGles2::Scratch::SeparateSampler::binding
        self.uglySide.call(
            'ritual_set_9QRhiGles27Scratch15SeparateSampler7binding', value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> SeparateSampler:
        """
        Gives a new QRhiGles2::Scratch::SeparateSampler made by Qt's copy
        constructor: a C++ QRhiGles2::Scratch::SeparateSampler of its own,
        which Python owns, holding what this one holds.
        """
        return QRhiGles2.Scratch.SeparateSampler(self)

      def __deepcopy__(self, memo: dict) -> SeparateSampler:
        """As '__copy__': C++ copies a QRhiGles2::Scratch::SeparateSampler whole."""
        return QRhiGles2.Scratch.SeparateSampler(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QRhiGles2::Scratch::SeparateSampler::SeparateSampler()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhigles2-scratch-separatesampler.html
        """
        #  QRhiGles2::Scratch::SeparateSampler::SeparateSampler()
        self._noteCreation(
            QRhiGles2.Scratch.SeparateSampler, lambda: Rituals.callFrom(
                'QtGui', 'ritual_ZN9QRhiGles27Scratch15SeparateSamplerC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QRhiGles2.Scratch.SeparateSampler) -> None:
        """
        Notes what was given, for Qt's
        'QRhiGles2::Scratch::SeparateSampler::SeparateSampler(const
        QRhiGles2::Scratch::SeparateSampler &other)', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhigles2-scratch-separatesampler.html

        Parameters
        ----------

        other : QRhiGles2.Scratch.SeparateSampler
          Passed on as a value: Qt reads the C++
          QRhiGles2::Scratch::SeparateSampler, which stays Python's own.
        """
        #  QRhiGles2::Scratch::SeparateSampler::SeparateSampler(const
        #      QRhiGles2::Scratch::SeparateSampler &other)
        self._noteCreation(
            QRhiGles2.Scratch.SeparateSampler, lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN9QRhiGles27Scratch15SeparateSamplerC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class SeparateTexture(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QRhiGles2::Scratch::SeparateTexture: a plain
      Python object standing in front of one C++
      QRhiGles2::Scratch::SeparateTexture.

      C++ hands a QRhiGles2::Scratch::SeparateTexture around as a copy, so
      every C++ QRhiGles2::Scratch::SeparateTexture behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QRhiGles2::Scratch::SeparateTexture yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QRhiGles2::Scratch::SeparateTexture that Python can read are
      attributes, 3 in all: 'texture', 'binding', 'elem'; see the section
      'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRhiGles2::Scratch::SeparateTexture::~SeparateTexture()': the
        destructor: Python removes its C++
        QRhiGles2::Scratch::SeparateTexture by it, and has no other use for
        it.

      What to expect
      --------------

      - The C++ QRhiGles2::Scratch::SeparateTexture is created at the first
        use, not by 'QRhiGles2::Scratch::SeparateTexture(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QRhiGles2::Scratch::SeparateTexture back gives a
        copy the ritual made for Python, in a new cute
        QRhiGles2::Scratch::SeparateTexture.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRhiGles2::Scratch::SeparateTexture'

      #  Qt's '~QRhiGles2::Scratch::SeparateTexture()'. Naming it makes this
      #  a value class: Python owns every C++
      #  QRhiGles2::Scratch::SeparateTexture behind a cute one, and removes
      #  it by this ritual.
      __delete_ritual__ = 'ritual_ZN9QRhiGles27Scratch15SeparateTextureD1Ev'

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QRhiGles2::Scratch::SeparateTexture, each
      #  read and written by rituals of its own. A member that is a value of
      #  a class is read in place: what reading it gives stands for the
      #  member itself, so a change made through it changes this object, as
      #  in C++. One that cannot be changed has no function writing it, and
      #  writing it is refused.
      texture = Field()
      binding = Field()
      elem = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @texture.GET
      def _getTexture(self) -> Optional[QGles2Texture]:
        """
        Reads Qt's data member 'QGles2Texture *
        QRhiGles2::Scratch::SeparateTexture::texture'.
        """
        #  reads the data member QGles2Texture *
        #      QRhiGles2::Scratch::SeparateTexture::texture
        address = self.uglySide.call(
            'ritual_get_9QRhiGles27Scratch15SeparateTexture7texture',
        )
        from . import QGles2Texture
        return QGles2Texture._cuteAt(address)

      @binding.GET
      def _getBinding(self) -> int:
        """
        Reads Qt's data member 'int
        QRhiGles2::Scratch::SeparateTexture::binding'.
        """
        #  reads the data member int
        #      QRhiGles2::Scratch::SeparateTexture::binding
        return self.uglySide.call(
            'ritual_get_9QRhiGles27Scratch15SeparateTexture7binding',
        )

      @elem.GET
      def _getElem(self) -> int:
        """
        Reads Qt's data member 'int
        QRhiGles2::Scratch::SeparateTexture::elem'.
        """
        #  reads the data member int
        #      QRhiGles2::Scratch::SeparateTexture::elem
        return self.uglySide.call(
            'ritual_get_9QRhiGles27Scratch15SeparateTexture4elem',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @texture.SET
      def _setTexture(self, value: QGles2Texture) -> None:
        """
        Writes Qt's data member 'QGles2Texture *
        QRhiGles2::Scratch::SeparateTexture::texture'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        from . import QGles2Texture
        if not isinstance(value, (QGles2Texture, NoneType)):
          raise TypeException('texture', value, QGles2Texture, NoneType)
        #  writes the data member QGles2Texture *
        #      QRhiGles2::Scratch::SeparateTexture::texture
        self.uglySide.call(
            'ritual_set_9QRhiGles27Scratch15SeparateTexture7texture',
            self._addressOf(value),
        )

      @binding.SET
      def _setBinding(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QRhiGles2::Scratch::SeparateTexture::binding'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('binding', value, int)
        #  writes the data member int
        #      QRhiGles2::Scratch::SeparateTexture::binding
        self.uglySide.call(
            'ritual_set_9QRhiGles27Scratch15SeparateTexture7binding', value,
        )

      @elem.SET
      def _setElem(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QRhiGles2::Scratch::SeparateTexture::elem'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('elem', value, int)
        #  writes the data member int
        #      QRhiGles2::Scratch::SeparateTexture::elem
        self.uglySide.call(
            'ritual_set_9QRhiGles27Scratch15SeparateTexture4elem', value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> SeparateTexture:
        """
        Gives a new QRhiGles2::Scratch::SeparateTexture made by Qt's copy
        constructor: a C++ QRhiGles2::Scratch::SeparateTexture of its own,
        which Python owns, holding what this one holds.
        """
        return QRhiGles2.Scratch.SeparateTexture(self)

      def __deepcopy__(self, memo: dict) -> SeparateTexture:
        """As '__copy__': C++ copies a QRhiGles2::Scratch::SeparateTexture whole."""
        return QRhiGles2.Scratch.SeparateTexture(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QRhiGles2::Scratch::SeparateTexture::SeparateTexture()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhigles2-scratch-separatetexture.html
        """
        #  QRhiGles2::Scratch::SeparateTexture::SeparateTexture()
        self._noteCreation(
            QRhiGles2.Scratch.SeparateTexture, lambda: Rituals.callFrom(
                'QtGui', 'ritual_ZN9QRhiGles27Scratch15SeparateTextureC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QRhiGles2.Scratch.SeparateTexture) -> None:
        """
        Notes what was given, for Qt's
        'QRhiGles2::Scratch::SeparateTexture::SeparateTexture(const
        QRhiGles2::Scratch::SeparateTexture &other)', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhigles2-scratch-separatetexture.html

        Parameters
        ----------

        other : QRhiGles2.Scratch.SeparateTexture
          Passed on as a value: Qt reads the C++
          QRhiGles2::Scratch::SeparateTexture, which stays Python's own.
        """
        #  QRhiGles2::Scratch::SeparateTexture::SeparateTexture(const
        #      QRhiGles2::Scratch::SeparateTexture &other)
        self._noteCreation(
            QRhiGles2.Scratch.SeparateTexture, lambda: Rituals.callFrom(
                'QtGui',
                'ritual_ZN9QRhiGles27Scratch15SeparateTextureC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    class data32_t(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QRhiGles2::Scratch::data32_t: a plain Python
      object standing in front of one C++ QRhiGles2::Scratch::data32_t.

      C++ hands a QRhiGles2::Scratch::data32_t around as a copy, so every C++
      QRhiGles2::Scratch::data32_t behind a cute one is Python's own: it is
      removed, by the ritual named in '__delete_ritual__', when the cute
      object goes.

      What exists
      -----------

      No function of Qt's QRhiGles2::Scratch::data32_t yet. It can be made
      from Python, in 2 ways; see '__init__'. The data members of Qt's
      QRhiGles2::Scratch::data32_t that Python can read are attributes, 2 in
      all: 'f', 'i'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QRhiGles2::Scratch::data32_t::~data32_t()': the destructor:
        Python removes its C++ QRhiGles2::Scratch::data32_t by it, and has no
        other use for it.

      What to expect
      --------------

      - The C++ QRhiGles2::Scratch::data32_t is created at the first use, not
        by 'QRhiGles2::Scratch::data32_t(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QRhiGles2::Scratch::data32_t back gives a copy
        the ritual made for Python, in a new cute
        QRhiGles2::Scratch::data32_t.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QRhiGles2::Scratch::data32_t'

      #  Qt's '~QRhiGles2::Scratch::data32_t()'. Naming it makes this a value
      #  class: Python owns every C++ QRhiGles2::Scratch::data32_t behind a
      #  cute one, and removes it by this ritual.
      __delete_ritual__ = 'ritual_ZN9QRhiGles27Scratch8data32_tD1Ev'

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QRhiGles2::Scratch::data32_t, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      f = Field()
      i = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @f.GET
      def _getF(self) -> float:
        """
        Reads Qt's data member 'float QRhiGles2::Scratch::data32_t::f'.
        """
        #  reads the data member float QRhiGles2::Scratch::data32_t::f
        return self.uglySide.call('ritual_get_9QRhiGles27Scratch8data32_t1f')

      @i.GET
      def _getI(self) -> int:
        """
        Reads Qt's data member 'qint32 QRhiGles2::Scratch::data32_t::i'.
        """
        #  reads the data member qint32 QRhiGles2::Scratch::data32_t::i
        return self.uglySide.call('ritual_get_9QRhiGles27Scratch8data32_t1i')

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @f.SET
      def _setF(self, value: float) -> None:
        """
        Writes Qt's data member 'float QRhiGles2::Scratch::data32_t::f'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, (int, float)):
          raise TypeException('f', value, int, float)
        #  writes the data member float QRhiGles2::Scratch::data32_t::f
        self.uglySide.call('ritual_set_9QRhiGles27Scratch8data32_t1f', value)

      @i.SET
      def _setI(self, value: int) -> None:
        """
        Writes Qt's data member 'qint32 QRhiGles2::Scratch::data32_t::i'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('i', value, int)
        #  writes the data member qint32 QRhiGles2::Scratch::data32_t::i
        self.uglySide.call('ritual_set_9QRhiGles27Scratch8data32_t1i', value)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> data32_t:
        """
        Gives a new QRhiGles2::Scratch::data32_t made by Qt's copy
        constructor: a C++ QRhiGles2::Scratch::data32_t of its own, which
        Python owns, holding what this one holds.
        """
        return QRhiGles2.Scratch.data32_t(self)

      def __deepcopy__(self, memo: dict) -> data32_t:
        """As '__copy__': C++ copies a QRhiGles2::Scratch::data32_t whole."""
        return QRhiGles2.Scratch.data32_t(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QRhiGles2::Scratch::data32_t::data32_t()', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhigles2-scratch-data32_t.html#data32_t
        """
        #  QRhiGles2::Scratch::data32_t::data32_t()
        self._noteCreation(
            QRhiGles2.Scratch.data32_t, lambda: Rituals.callFrom(
                'QtGui', 'ritual_ZN9QRhiGles27Scratch8data32_tC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QRhiGles2.Scratch.data32_t) -> None:
        """
        Notes what was given, for Qt's
        'QRhiGles2::Scratch::data32_t::data32_t(const
        QRhiGles2::Scratch::data32_t &other)', which is called at the first
        use.

        Qt's own words:
        https://doc.qt.io/qt-6/qrhigles2-scratch-data32_t.html#data32_t

        Parameters
        ----------

        other : QRhiGles2.Scratch.data32_t
          Passed on as a value: Qt reads the C++
          QRhiGles2::Scratch::data32_t, which stays Python's own.
        """
        #  QRhiGles2::Scratch::data32_t::data32_t(const
        #      QRhiGles2::Scratch::data32_t &other)
        self._noteCreation(
            QRhiGles2.Scratch.data32_t, lambda: Rituals.callFrom(
                'QtGui', 'ritual_ZN9QRhiGles27Scratch8data32_tC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiGles2::Scratch'

    #  Qt's '~QRhiGles2::Scratch()'. Naming it makes this a value class:
    #  Python owns every C++ QRhiGles2::Scratch behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN9QRhiGles27ScratchD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Scratch:
      """
      Gives a new QRhiGles2::Scratch made by Qt's copy constructor: a C++
      QRhiGles2::Scratch of its own, which Python owns, holding what this one
      holds.
      """
      return QRhiGles2.Scratch(self)

    def __deepcopy__(self, memo: dict) -> Scratch:
      """As '__copy__': C++ copies a QRhiGles2::Scratch whole."""
      return QRhiGles2.Scratch(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QRhiGles2::Scratch::Scratch()', which
      is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qrhigles2-scratch.html#Scratch
      """
      #  QRhiGles2::Scratch::Scratch()
      self._noteCreation(QRhiGles2.Scratch, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QRhiGles27ScratchC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QRhiGles2.Scratch) -> None:
      """
      Notes what was given, for Qt's 'QRhiGles2::Scratch::Scratch(const
      QRhiGles2::Scratch &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qrhigles2-scratch.html#Scratch

      Parameters
      ----------

      other : QRhiGles2.Scratch
        Passed on as a value: Qt reads the C++ QRhiGles2::Scratch, which
        stays Python's own.
      """
      #  QRhiGles2::Scratch::Scratch(const QRhiGles2::Scratch &other)
      self._noteCreation(QRhiGles2.Scratch, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN9QRhiGles27ScratchC1ERKS0_',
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
  __qt_class__ = 'QRhiGles2'

  #  A C++ QRhiGles2 Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiGles2'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiGles2, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  rhiFlags = Field()
  ctx = Field()
  importedContext = Field()
  requestedFormat = Field()
  fallbackSurface = Field()
  maybeWindow = Field()
  maybeShareContext = Field()
  needsMakeCurrentDueToSwap = Field()
  f = Field()
  glPolygonMode = Field()
  glTexImage1D = Field()
  glTexStorage1D = Field()
  glTexSubImage1D = Field()
  glCopyTexSubImage1D = Field()
  glCompressedTexImage1D = Field()
  glCompressedTexSubImage1D = Field()
  glFramebufferTexture1D = Field()
  glFramebufferTextureMultiviewOVR = Field()
  glQueryCounter = Field()
  glGetQueryObjectui64v = Field()
  glObjectLabel = Field()
  glFramebufferTexture2DMultisampleEXT = Field()
  glFramebufferTextureMultisampleMultiviewOVR = Field()
  glRenderbufferStorageMultisampleEXT = Field()
  glMultiDrawArraysIndirect = Field()
  glMultiDrawElementsIndirect = Field()
  vao = Field()
  currentSwapChain = Field()
  supportedCompressedFormats = Field()
  supportedSampleCountList = Field()
  nativeHandlesStruct = Field()
  driverInfoStruct = Field()
  contextLost = Field()
  frameNo = Field()
  releaseQueue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiFlags.GET
  def _getRhiFlags(self) -> QRhi.Flags:
    """
    Reads Qt's data member 'QRhi::Flags QRhiGles2::rhiFlags'.
    """
    #  reads the data member QRhi::Flags QRhiGles2::rhiFlags
    return QRhi.Flags(self.uglySide.call('ritual_get_9QRhiGles28rhiFlags'))

  @ctx.GET
  def _getCtx(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext * QRhiGles2::ctx'.
    """
    #  reads the data member QOpenGLContext * QRhiGles2::ctx
    address = self.uglySide.call('ritual_get_9QRhiGles23ctx')
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @importedContext.GET
  def _getImportedContext(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiGles2::importedContext'.
    """
    #  reads the data member bool QRhiGles2::importedContext
    return self.uglySide.call('ritual_get_9QRhiGles215importedContext')

  @requestedFormat.GET
  def _getRequestedFormat(self) -> QSurfaceFormat:
    """
    Reads Qt's data member 'QSurfaceFormat QRhiGles2::requestedFormat' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiGles2. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSurfaceFormat QRhiGles2::requestedFormat
    address = self.uglySide.call('ritual_get_9QRhiGles215requestedFormat')
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteInside(address, self)

  @fallbackSurface.GET
  def _getFallbackSurface(self) -> Optional[QSurface]:
    """
    Reads Qt's data member 'QSurface * QRhiGles2::fallbackSurface'.
    """
    #  reads the data member QSurface * QRhiGles2::fallbackSurface
    address = self.uglySide.call('ritual_get_9QRhiGles215fallbackSurface')
    from . import QSurface
    return QSurface._cuteAt(address)

  @maybeWindow.GET
  def _getMaybeWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QPointer<QWindow> QRhiGles2::maybeWindow'.
    """
    #  reads the data member QPointer<QWindow> QRhiGles2::maybeWindow
    address = self.uglySide.call('ritual_get_9QRhiGles211maybeWindow')
    from . import QWindow
    return QWindow._cuteAt(address)

  @maybeShareContext.GET
  def _getMaybeShareContext(self) -> Optional[QOpenGLContext]:
    """
    Reads Qt's data member 'QOpenGLContext * QRhiGles2::maybeShareContext'.
    """
    #  reads the data member QOpenGLContext * QRhiGles2::maybeShareContext
    address = self.uglySide.call('ritual_get_9QRhiGles217maybeShareContext')
    from . import QOpenGLContext
    return QOpenGLContext._cuteAt(address)

  @needsMakeCurrentDueToSwap.GET
  def _getNeedsMakeCurrentDueToSwap(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiGles2::needsMakeCurrentDueToSwap'.
    """
    #  reads the data member bool QRhiGles2::needsMakeCurrentDueToSwap
    return self.uglySide.call(
        'ritual_get_9QRhiGles225needsMakeCurrentDueToSwap',
    )

  @f.GET
  def _getF(self) -> Optional[QOpenGLExtensions]:
    """
    Reads Qt's data member 'QOpenGLExtensions * QRhiGles2::f'.
    """
    #  reads the data member QOpenGLExtensions * QRhiGles2::f
    address = self.uglySide.call('ritual_get_9QRhiGles21f')
    from . import QOpenGLExtensions
    return QOpenGLExtensions._cuteAt(address)

  @glPolygonMode.GET
  def _getGlPolygonMode(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum)
    QRhiGles2::glPolygonMode'.
    """
    #  reads the data member void (*)(GLenum, GLenum)
    #      QRhiGles2::glPolygonMode
    return self.uglySide.call('ritual_get_9QRhiGles213glPolygonMode')

  @glTexImage1D.GET
  def _getGlTexImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLint,
    GLenum, GLenum, const void *) QRhiGles2::glTexImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLint,
    #      GLenum, GLenum, const void *) QRhiGles2::glTexImage1D
    return self.uglySide.call('ritual_get_9QRhiGles212glTexImage1D')

  @glTexStorage1D.GET
  def _getGlTexStorage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLsizei)
    QRhiGles2::glTexStorage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei)
    #      QRhiGles2::glTexStorage1D
    return self.uglySide.call('ritual_get_9QRhiGles214glTexStorage1D')

  @glTexSubImage1D.GET
  def _getGlTexSubImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    GLenum, const GLvoid *) QRhiGles2::glTexSubImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    #      GLenum, const GLvoid *) QRhiGles2::glTexSubImage1D
    return self.uglySide.call('ritual_get_9QRhiGles215glTexSubImage1D')

  @glCopyTexSubImage1D.GET
  def _getGlCopyTexSubImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLint, GLint,
    GLsizei) QRhiGles2::glCopyTexSubImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLint, GLint,
    #      GLsizei) QRhiGles2::glCopyTexSubImage1D
    return self.uglySide.call('ritual_get_9QRhiGles219glCopyTexSubImage1D')

  @glCompressedTexImage1D.GET
  def _getGlCompressedTexImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
    GLsizei, const GLvoid *) QRhiGles2::glCompressedTexImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLenum, GLsizei, GLint,
    #      GLsizei, const GLvoid *) QRhiGles2::glCompressedTexImage1D
    return self.uglySide.call(
        'ritual_get_9QRhiGles222glCompressedTexImage1D',
    )

  @glCompressedTexSubImage1D.GET
  def _getGlCompressedTexSubImage1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    GLsizei, const GLvoid *) QRhiGles2::glCompressedTexSubImage1D'.
    """
    #  reads the data member void (*)(GLenum, GLint, GLint, GLsizei, GLenum,
    #      GLsizei, const GLvoid *) QRhiGles2::glCompressedTexSubImage1D
    return self.uglySide.call(
        'ritual_get_9QRhiGles225glCompressedTexSubImage1D',
    )

  @glFramebufferTexture1D.GET
  def _getGlFramebufferTexture1D(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
    QRhiGles2::glFramebufferTexture1D'.
    """
    #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint)
    #      QRhiGles2::glFramebufferTexture1D
    return self.uglySide.call(
        'ritual_get_9QRhiGles222glFramebufferTexture1D',
    )

  @glFramebufferTextureMultiviewOVR.GET
  def _getGlFramebufferTextureMultiviewOVR(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLint, GLint,
    GLsizei) QRhiGles2::glFramebufferTextureMultiviewOVR'.
    """
    #  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLint,
    #      GLsizei) QRhiGles2::glFramebufferTextureMultiviewOVR
    return self.uglySide.call(
        'ritual_get_9QRhiGles232glFramebufferTextureMultiviewOVR',
    )

  @glQueryCounter.GET
  def _getGlQueryCounter(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum)
    QRhiGles2::glQueryCounter'.
    """
    #  reads the data member void (*)(GLuint, GLenum)
    #      QRhiGles2::glQueryCounter
    return self.uglySide.call('ritual_get_9QRhiGles214glQueryCounter')

  @glGetQueryObjectui64v.GET
  def _getGlGetQueryObjectui64v(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLuint, GLenum, quint64 *)
    QRhiGles2::glGetQueryObjectui64v'.
    """
    #  reads the data member void (*)(GLuint, GLenum, quint64 *)
    #      QRhiGles2::glGetQueryObjectui64v
    return self.uglySide.call('ritual_get_9QRhiGles221glGetQueryObjectui64v')

  @glObjectLabel.GET
  def _getGlObjectLabel(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLuint, GLsizei, const GLchar *)
    QRhiGles2::glObjectLabel'.
    """
    #  reads the data member void (*)(GLenum, GLuint, GLsizei, const GLchar
    #      *) QRhiGles2::glObjectLabel
    return self.uglySide.call('ritual_get_9QRhiGles213glObjectLabel')

  @glFramebufferTexture2DMultisampleEXT.GET
  def _getGlFramebufferTexture2DMultisampleEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum, GLenum, GLuint, GLint,
    GLsizei) QRhiGles2::glFramebufferTexture2DMultisampleEXT'.
    """
    #  reads the data member void (*)(GLenum, GLenum, GLenum, GLuint, GLint,
    #      GLsizei) QRhiGles2::glFramebufferTexture2DMultisampleEXT
    return self.uglySide.call(
        'ritual_get_9QRhiGles236glFramebufferTexture2DMultisampleEXT',
    )

  @glFramebufferTextureMultisampleMultiviewOVR.GET
  def _getGlFramebufferTextureMultisampleMultiviewOVR(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum, GLuint, GLint, GLsizei,
    GLint, GLsizei) QRhiGles2::glFramebufferTextureMultisampleMultiviewOVR'.
    """
    #  reads the data member void (*)(GLenum, GLenum, GLuint, GLint, GLsizei,
    #      GLint, GLsizei)
    #      QRhiGles2::glFramebufferTextureMultisampleMultiviewOVR
    return self.uglySide.call(
        'ritual_get_9QRhiGles243glFramebufferTextureMultisampleMultiviewOVR',
    )

  @glRenderbufferStorageMultisampleEXT.GET
  def _getGlRenderbufferStorageMultisampleEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLsizei, GLenum, GLsizei,
    GLsizei) QRhiGles2::glRenderbufferStorageMultisampleEXT'.
    """
    #  reads the data member void (*)(GLenum, GLsizei, GLenum, GLsizei,
    #      GLsizei) QRhiGles2::glRenderbufferStorageMultisampleEXT
    return self.uglySide.call(
        'ritual_get_9QRhiGles235glRenderbufferStorageMultisampleEXT',
    )

  @glMultiDrawArraysIndirect.GET
  def _getGlMultiDrawArraysIndirect(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, const void *, GLsizei, GLsizei)
    QRhiGles2::glMultiDrawArraysIndirect'.
    """
    #  reads the data member void (*)(GLenum, const void *, GLsizei, GLsizei)
    #      QRhiGles2::glMultiDrawArraysIndirect
    return self.uglySide.call(
        'ritual_get_9QRhiGles225glMultiDrawArraysIndirect',
    )

  @glMultiDrawElementsIndirect.GET
  def _getGlMultiDrawElementsIndirect(self) -> Optional[int]:
    """
    Reads Qt's data member 'void (*)(GLenum, GLenum, const void *, GLsizei,
    GLsizei) QRhiGles2::glMultiDrawElementsIndirect'.
    """
    #  reads the data member void (*)(GLenum, GLenum, const void *, GLsizei,
    #      GLsizei) QRhiGles2::glMultiDrawElementsIndirect
    return self.uglySide.call(
        'ritual_get_9QRhiGles227glMultiDrawElementsIndirect',
    )

  @vao.GET
  def _getVao(self) -> int:
    """
    Reads Qt's data member 'uint QRhiGles2::vao'.
    """
    #  reads the data member uint QRhiGles2::vao
    return self.uglySide.call('ritual_get_9QRhiGles23vao')

  @currentSwapChain.GET
  def _getCurrentSwapChain(self) -> Optional[QGles2SwapChain]:
    """
    Reads Qt's data member 'QGles2SwapChain * QRhiGles2::currentSwapChain'.
    """
    #  reads the data member QGles2SwapChain * QRhiGles2::currentSwapChain
    address = self.uglySide.call('ritual_get_9QRhiGles216currentSwapChain')
    from . import QGles2SwapChain
    return QGles2SwapChain._cuteAt(address)

  @supportedCompressedFormats.GET
  def _getSupportedCompressedFormats(self) -> QSet[int]:
    """
    Reads Qt's data member 'QSet<GLint>
    QRhiGles2::supportedCompressedFormats' in place: what it gives stands for
    the member itself, and a change made through it changes this QRhiGles2.
    It keeps this object alive while it is held.
    """
    #  reads the data member QSet<GLint>
    #      QRhiGles2::supportedCompressedFormats
    address = self.uglySide.call(
        'ritual_get_9QRhiGles226supportedCompressedFormats',
    )
    return QSet[int]._cuteInside(address, self)

  @supportedSampleCountList.GET
  def _getSupportedSampleCountList(self) -> QList[int]:
    """
    Reads Qt's data member 'QList<int> QRhiGles2::supportedSampleCountList'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QRhiGles2. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<int> QRhiGles2::supportedSampleCountList
    address = self.uglySide.call(
        'ritual_get_9QRhiGles224supportedSampleCountList',
    )
    return QList[int]._cuteInside(address, self)

  @nativeHandlesStruct.GET
  def _getNativeHandlesStruct(self) -> QRhiGles2NativeHandles:
    """
    Reads Qt's data member 'QRhiGles2NativeHandles
    QRhiGles2::nativeHandlesStruct' in place: what it gives stands for the
    member itself, and a change made through it changes this QRhiGles2. It
    keeps this object alive while it is held.
    """
    #  reads the data member QRhiGles2NativeHandles
    #      QRhiGles2::nativeHandlesStruct
    address = self.uglySide.call(
        'ritual_get_9QRhiGles219nativeHandlesStruct',
    )
    from . import QRhiGles2NativeHandles
    return QRhiGles2NativeHandles._cuteInside(address, self)

  @driverInfoStruct.GET
  def _getDriverInfoStruct(self) -> QRhiDriverInfo:
    """
    Reads Qt's data member 'QRhiDriverInfo QRhiGles2::driverInfoStruct' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiGles2. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRhiDriverInfo QRhiGles2::driverInfoStruct
    address = self.uglySide.call('ritual_get_9QRhiGles216driverInfoStruct')
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteInside(address, self)

  @contextLost.GET
  def _getContextLost(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiGles2::contextLost'.
    """
    #  reads the data member bool QRhiGles2::contextLost
    return self.uglySide.call('ritual_get_9QRhiGles211contextLost')

  @frameNo.GET
  def _getFrameNo(self) -> int:
    """
    Reads Qt's data member 'uint QRhiGles2::frameNo'.
    """
    #  reads the data member uint QRhiGles2::frameNo
    return self.uglySide.call('ritual_get_9QRhiGles27frameNo')

  @releaseQueue.GET
  def _getReleaseQueue(self) -> QList[DeferredReleaseEntry]:
    """
    Reads Qt's data member 'QList<QRhiGles2::DeferredReleaseEntry>
    QRhiGles2::releaseQueue' in place: what it gives stands for the member
    itself, and a change made through it changes this QRhiGles2. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<DeferredReleaseEntry>
    #      QRhiGles2::releaseQueue
    address = self.uglySide.call('ritual_get_9QRhiGles212releaseQueue')
    return QList[QRhiGles2.DeferredReleaseEntry]._cuteInside(address, self)

  def supportedSampleCounts(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QRhiGles2::supportedSampleCounts() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#supportedSampleCounts

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QRhiGles2::supportedSampleCounts() const
    ritual = 'ritual_ZNK9QRhiGles221supportedSampleCountsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles221supportedSampleCountsEv'
    address = self.uglySide.call(ritual)
    return QList[int]._cuteOwning(address)

  @overload(int)
  def supportedShadingRates(self, sampleCount: int) -> QList[QSize]:
    """
    Calls Qt's 'QList<QSize> QRhiGles2::supportedShadingRates(int
    sampleCount) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#supportedShadingRates

    Parameters
    ----------

    sampleCount : int
      Passed on as it is.

    Returns
    -------

    QList[QSize]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSize> QRhiGles2::supportedShadingRates(int sampleCount) const
    ritual = 'ritual_ZNK9QRhiGles221supportedShadingRatesEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles221supportedShadingRatesEi'
    address = self.uglySide.call(ritual, sampleCount)
    from ..QtCore import QSize
    return QList[QSize]._cuteOwning(address)

  def ubufAlignment(self) -> int:
    """
    Calls Qt's 'int QRhiGles2::ubufAlignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#ubufAlignment
    """
    #  int QRhiGles2::ubufAlignment() const
    ritual = 'ritual_ZNK9QRhiGles213ubufAlignmentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles213ubufAlignmentEv'
    return self.uglySide.call(ritual)

  def isYUpInFramebuffer(self) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::isYUpInFramebuffer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#isYUpInFramebuffer
    """
    #  bool QRhiGles2::isYUpInFramebuffer() const
    ritual = 'ritual_ZNK9QRhiGles218isYUpInFramebufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles218isYUpInFramebufferEv'
    return self.uglySide.call(ritual)

  def isYUpInNDC(self) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::isYUpInNDC() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#isYUpInNDC
    """
    #  bool QRhiGles2::isYUpInNDC() const
    ritual = 'ritual_ZNK9QRhiGles210isYUpInNDCEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles210isYUpInNDCEv'
    return self.uglySide.call(ritual)

  def isClipDepthZeroToOne(self) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::isClipDepthZeroToOne() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#isClipDepthZeroToOne
    """
    #  bool QRhiGles2::isClipDepthZeroToOne() const
    ritual = 'ritual_ZNK9QRhiGles220isClipDepthZeroToOneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles220isClipDepthZeroToOneEv'
    return self.uglySide.call(ritual)

  def clipSpaceCorrMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QRhiGles2::clipSpaceCorrMatrix() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#clipSpaceCorrMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QRhiGles2::clipSpaceCorrMatrix() const
    ritual = 'ritual_ZNK9QRhiGles219clipSpaceCorrMatrixEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles219clipSpaceCorrMatrixEv'
    address = self.uglySide.call(ritual)
    from . import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  @overload(QRhiTexture.Format, QRhiTexture.Flags)
  def isTextureFormatSupported(
      self,
      format: QRhiTexture.Format,
      flags: QRhiTexture.Flags,
  ) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::isTextureFormatSupported(QRhiTexture::Format
    format, QRhiTexture::Flags flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#isTextureFormatSupported

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    flags : QRhiTexture.Flags
      Passed on as its number.
    """
    #  bool QRhiGles2::isTextureFormatSupported(QRhiTexture::Format format,
    #      QRhiTexture::Flags flags) const
    ritual = (
        'ritual_ZNK9QRhiGles224isTextureFormatSupportedEN11QRhiTexture6Form'
        'atE6QFlagsINS0_4FlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QRhiGles224isTextureFormatSupportedEN11QRhiTextur'
          'e6FormatE6QFlagsINS0_4FlagEE')
    return self.uglySide.call(ritual, format.value, flags.value)

  @overload(QRhi.Feature)
  def isFeatureSupported(self, feature: QRhi.Feature) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::isFeatureSupported(QRhi::Feature feature)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#isFeatureSupported

    Parameters
    ----------

    feature : QRhi.Feature
      Passed on as its number.
    """
    #  bool QRhiGles2::isFeatureSupported(QRhi::Feature feature) const
    ritual = 'ritual_ZNK9QRhiGles218isFeatureSupportedEN4QRhi7FeatureE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles218isFeatureSupportedEN4QRhi7FeatureE'
    return self.uglySide.call(ritual, feature.value)

  @overload(QRhi.ResourceLimit)
  def resourceLimit(self, limit: QRhi.ResourceLimit) -> int:
    """
    Calls Qt's 'int QRhiGles2::resourceLimit(QRhi::ResourceLimit limit)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#resourceLimit

    Parameters
    ----------

    limit : QRhi.ResourceLimit
      Passed on as its number.
    """
    #  int QRhiGles2::resourceLimit(QRhi::ResourceLimit limit) const
    ritual = 'ritual_ZNK9QRhiGles213resourceLimitEN4QRhi13ResourceLimitE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9QRhiGles213resourceLimitEN4QRhi13ResourceLimitE')
    return self.uglySide.call(ritual, limit.value)

  def driverInfo(self) -> QRhiDriverInfo:
    """
    Calls Qt's 'QRhiDriverInfo QRhiGles2::driverInfo() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#driverInfo

    Returns
    -------

    QRhiDriverInfo
      A new cute QRhiDriverInfo around the copy Qt gave back. Python owns it.
    """
    #  QRhiDriverInfo QRhiGles2::driverInfo() const
    ritual = 'ritual_ZNK9QRhiGles210driverInfoEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles210driverInfoEv'
    address = self.uglySide.call(ritual)
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteOwning(address)

  def isDeviceLost(self) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::isDeviceLost() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#isDeviceLost
    """
    #  bool QRhiGles2::isDeviceLost() const
    ritual = 'ritual_ZNK9QRhiGles212isDeviceLostEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9QRhiGles212isDeviceLostEv'
    return self.uglySide.call(ritual)

  @overload()
  @overload(QSurface)
  @overload(NoneType)
  def ensureContext(self, surface: Optional[QSurface] = None) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::ensureContext(QSurface *surface) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#ensureContext

    Parameters
    ----------

    surface : Optional[QSurface]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QRhiGles2::ensureContext(QSurface *surface) const
    return self.uglySide.call(
        'ritual_ZNK9QRhiGles213ensureContextEP8QSurface',
        self._addressOf(surface, 'QSurface'),
    )

  def evaluateFallbackSurface(self) -> Optional[QSurface]:
    """
    Calls Qt's 'QSurface *QRhiGles2::evaluateFallbackSurface() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#evaluateFallbackSurface

    Returns
    -------

    Optional[QSurface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSurface *QRhiGles2::evaluateFallbackSurface() const
    address = self.uglySide.call(
        'ritual_ZNK9QRhiGles223evaluateFallbackSurfaceEv',
    )
    from . import QSurface
    return QSurface._cuteAt(address)

  def glslVersionsToTry(self) -> QList[QShaderVersion]:
    """
    Calls Qt's 'QList<QShaderVersion> QRhiGles2::glslVersionsToTry() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#glslVersionsToTry

    Returns
    -------

    QList[QShaderVersion]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QShaderVersion> QRhiGles2::glslVersionsToTry() const
    address = self.uglySide.call('ritual_ZNK9QRhiGles217glslVersionsToTryEv')
    from . import QShaderVersion
    return QList[QShaderVersion]._cuteOwning(address)

  @overload(QRhiShaderStage, int)
  @overload(NoneType, int)
  def commonGlslEsVersion(
      self,
      stages: Optional[QRhiShaderStage],
      stageCount: int,
  ) -> Optional[QShaderVersion]:
    """
    Calls Qt's 'std::optional<QShaderVersion>
    QRhiGles2::commonGlslEsVersion(const QRhiShaderStage *stages, int
    stageCount) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#commonGlslEsVersion

    Parameters
    ----------

    stages : Optional[QRhiShaderStage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    stageCount : int
      Passed on as it is.

    Returns
    -------

    Optional[QShaderVersion]
      A new cute QShaderVersion around the copy Qt gave back. Python owns it.
      None where Qt gave back none.
    """
    #  std::optional<QShaderVersion> QRhiGles2::commonGlslEsVersion(const
    #      QRhiShaderStage *stages, int stageCount) const
    address = self.uglySide.call(
        'ritual_ZNK9QRhiGles219commonGlslEsVersionEPK15QRhiShaderStagei',
        self._addressOf(stages), stageCount,
    )
    if address is None:
      return None
    from . import QShaderVersion
    return QShaderVersion._cuteOwning(address)

  def isProgramBinaryDiskCacheEnabled(self) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::isProgramBinaryDiskCacheEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#isProgramBinaryDiskCacheEnabled
    """
    #  bool QRhiGles2::isProgramBinaryDiskCacheEnabled() const
    return self.uglySide.call(
        'ritual_ZNK9QRhiGles231isProgramBinaryDiskCacheEnabledEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rhiFlags.SET
  def _setRhiFlags(self, value: QRhi.Flags) -> None:
    """
    Writes Qt's data member 'QRhi::Flags QRhiGles2::rhiFlags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhi.Flags):
      raise TypeException('rhiFlags', value, QRhi.Flags)
    #  writes the data member QRhi::Flags QRhiGles2::rhiFlags
    self.uglySide.call('ritual_set_9QRhiGles28rhiFlags', value.value)

  @ctx.SET
  def _setCtx(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext * QRhiGles2::ctx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException('ctx', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext * QRhiGles2::ctx
    self.uglySide.call('ritual_set_9QRhiGles23ctx', self._addressOf(value))

  @importedContext.SET
  def _setImportedContext(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiGles2::importedContext'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('importedContext', value, bool)
    #  writes the data member bool QRhiGles2::importedContext
    self.uglySide.call('ritual_set_9QRhiGles215importedContext', value)

  @requestedFormat.SET
  def _setRequestedFormat(self, value: QSurfaceFormat) -> None:
    """
    Writes Qt's data member 'QSurfaceFormat QRhiGles2::requestedFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSurfaceFormat
    if not isinstance(value, QSurfaceFormat):
      raise TypeException('requestedFormat', value, QSurfaceFormat)
    #  writes the data member QSurfaceFormat QRhiGles2::requestedFormat
    self.uglySide.call(
        'ritual_set_9QRhiGles215requestedFormat', self._valueOf(value),
    )

  @fallbackSurface.SET
  def _setFallbackSurface(self, value: QSurface) -> None:
    """
    Writes Qt's data member 'QSurface * QRhiGles2::fallbackSurface'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QSurface
    if not isinstance(value, (QSurface, NoneType)):
      raise TypeException('fallbackSurface', value, QSurface, NoneType)
    #  writes the data member QSurface * QRhiGles2::fallbackSurface
    self.uglySide.call(
        'ritual_set_9QRhiGles215fallbackSurface',
        self._addressOf(value, 'QSurface'),
    )

  @maybeShareContext.SET
  def _setMaybeShareContext(self, value: QOpenGLContext) -> None:
    """
    Writes Qt's data member 'QOpenGLContext * QRhiGles2::maybeShareContext'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLContext
    if not isinstance(value, (QOpenGLContext, NoneType)):
      raise TypeException(
          'maybeShareContext', value, QOpenGLContext, NoneType)
    #  writes the data member QOpenGLContext * QRhiGles2::maybeShareContext
    self.uglySide.call(
        'ritual_set_9QRhiGles217maybeShareContext', self._addressOf(value),
    )

  @needsMakeCurrentDueToSwap.SET
  def _setNeedsMakeCurrentDueToSwap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiGles2::needsMakeCurrentDueToSwap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('needsMakeCurrentDueToSwap', value, bool)
    #  writes the data member bool QRhiGles2::needsMakeCurrentDueToSwap
    self.uglySide.call(
        'ritual_set_9QRhiGles225needsMakeCurrentDueToSwap', value,
    )

  @f.SET
  def _setF(self, value: QOpenGLExtensions) -> None:
    """
    Writes Qt's data member 'QOpenGLExtensions * QRhiGles2::f'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QOpenGLExtensions
    if not isinstance(value, (QOpenGLExtensions, NoneType)):
      raise TypeException('f', value, QOpenGLExtensions, NoneType)
    #  writes the data member QOpenGLExtensions * QRhiGles2::f
    self.uglySide.call('ritual_set_9QRhiGles21f', self._addressOf(value))

  @vao.SET
  def _setVao(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRhiGles2::vao'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vao', value, int)
    #  writes the data member uint QRhiGles2::vao
    self.uglySide.call('ritual_set_9QRhiGles23vao', value)

  @currentSwapChain.SET
  def _setCurrentSwapChain(self, value: QGles2SwapChain) -> None:
    """
    Writes Qt's data member 'QGles2SwapChain * QRhiGles2::currentSwapChain'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGles2SwapChain
    if not isinstance(value, (QGles2SwapChain, NoneType)):
      raise TypeException(
          'currentSwapChain', value, QGles2SwapChain, NoneType)
    #  writes the data member QGles2SwapChain * QRhiGles2::currentSwapChain
    self.uglySide.call(
        'ritual_set_9QRhiGles216currentSwapChain', self._addressOf(value),
    )

  @supportedCompressedFormats.SET
  def _setSupportedCompressedFormats(self, value: QSet[int]) -> None:
    """
    Writes Qt's data member 'QSet<GLint>
    QRhiGles2::supportedCompressedFormats'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[int](value)
    if not isinstance(value, QSet[int]):
      raise TypeException('supportedCompressedFormats', value, QSet[int])
    #  writes the data member QSet<GLint>
    #      QRhiGles2::supportedCompressedFormats
    self.uglySide.call(
        'ritual_set_9QRhiGles226supportedCompressedFormats',
        self._valueOf(value),
    )

  @supportedSampleCountList.SET
  def _setSupportedSampleCountList(self, value: QList[int]) -> None:
    """
    Writes Qt's data member 'QList<int> QRhiGles2::supportedSampleCountList'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[int](value)
    if not isinstance(value, QList[int]):
      raise TypeException('supportedSampleCountList', value, QList[int])
    #  writes the data member QList<int> QRhiGles2::supportedSampleCountList
    self.uglySide.call(
        'ritual_set_9QRhiGles224supportedSampleCountList',
        self._valueOf(value),
    )

  @nativeHandlesStruct.SET
  def _setNativeHandlesStruct(self, value: QRhiGles2NativeHandles) -> None:
    """
    Writes Qt's data member 'QRhiGles2NativeHandles
    QRhiGles2::nativeHandlesStruct'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QRhiGles2NativeHandles
    if not isinstance(value, QRhiGles2NativeHandles):
      raise TypeException(
          'nativeHandlesStruct', value, QRhiGles2NativeHandles)
    #  writes the data member QRhiGles2NativeHandles
    #      QRhiGles2::nativeHandlesStruct
    self.uglySide.call(
        'ritual_set_9QRhiGles219nativeHandlesStruct', self._valueOf(value),
    )

  @driverInfoStruct.SET
  def _setDriverInfoStruct(self, value: QRhiDriverInfo) -> None:
    """
    Writes Qt's data member 'QRhiDriverInfo QRhiGles2::driverInfoStruct'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhiDriverInfo
    if not isinstance(value, QRhiDriverInfo):
      raise TypeException('driverInfoStruct', value, QRhiDriverInfo)
    #  writes the data member QRhiDriverInfo QRhiGles2::driverInfoStruct
    self.uglySide.call(
        'ritual_set_9QRhiGles216driverInfoStruct', self._valueOf(value),
    )

  @contextLost.SET
  def _setContextLost(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiGles2::contextLost'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('contextLost', value, bool)
    #  writes the data member bool QRhiGles2::contextLost
    self.uglySide.call('ritual_set_9QRhiGles211contextLost', value)

  @frameNo.SET
  def _setFrameNo(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRhiGles2::frameNo'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameNo', value, int)
    #  writes the data member uint QRhiGles2::frameNo
    self.uglySide.call('ritual_set_9QRhiGles27frameNo', value)

  @releaseQueue.SET
  def _setReleaseQueue(self, value: QList[DeferredReleaseEntry]) -> None:
    """
    Writes Qt's data member 'QList<QRhiGles2::DeferredReleaseEntry>
    QRhiGles2::releaseQueue'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRhiGles2.DeferredReleaseEntry](value)
    if not isinstance(value, QList[QRhiGles2.DeferredReleaseEntry]):
      raise TypeException(
          'releaseQueue', value, QList[QRhiGles2.DeferredReleaseEntry])
    #  writes the data member QList<DeferredReleaseEntry>
    #      QRhiGles2::releaseQueue
    self.uglySide.call(
        'ritual_set_9QRhiGles212releaseQueue', self._valueOf(value),
    )

  @overload(QRhiCommandBuffer, QRhiGraphicsPipeline)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiGraphicsPipeline)
  @overload(NoneType, NoneType)
  def setGraphicsPipeline(
      self,
      cb: Optional[QRhiCommandBuffer],
      ps: Optional[QRhiGraphicsPipeline],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setGraphicsPipeline(QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setGraphicsPipeline

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QRhiGraphicsPipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::setGraphicsPipeline(QRhiCommandBuffer *cb,
    #      QRhiGraphicsPipeline *ps)
    ritual = (
        'ritual_ZN9QRhiGles219setGraphicsPipelineEP17QRhiCommandBufferP20QR'
        'hiGraphicsPipeline')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles219setGraphicsPipelineEP17QRhiCommandBuffe'
          'rP20QRhiGraphicsPipeline')
    self.uglySide.call(ritual, self._addressOf(cb), self._addressOf(ps))

  @overload(QRhiCommandBuffer, QRhiShaderResourceBindings, int, int)
  @overload(QRhiCommandBuffer, QRhiShaderResourceBindings, int, NoneType)
  @overload(QRhiCommandBuffer, NoneType, int, int)
  @overload(QRhiCommandBuffer, NoneType, int, NoneType)
  @overload(NoneType, QRhiShaderResourceBindings, int, int)
  @overload(NoneType, QRhiShaderResourceBindings, int, NoneType)
  @overload(NoneType, NoneType, int, int)
  @overload(NoneType, NoneType, int, NoneType)
  def setShaderResources(
      self,
      cb: Optional[QRhiCommandBuffer],
      srb: Optional[QRhiShaderResourceBindings],
      dynamicOffsetCount: int,
      dynamicOffsets: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setShaderResources(QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    QRhiCommandBuffer::DynamicOffset *dynamicOffsets)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setShaderResources

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dynamicOffsetCount : int
      Passed on as it is.

    dynamicOffsets : Optional[int]
      The address of a 'QRhiCommandBuffer::DynamicOffset', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QRhiGles2::setShaderResources(QRhiCommandBuffer *cb,
    #      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    #      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
    ritual = (
        'ritual_ZN9QRhiGles218setShaderResourcesEP17QRhiCommandBufferP26QRh'
        'iShaderResourceBindingsiPKSt4pairIijE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles218setShaderResourcesEP17QRhiCommandBuffer'
          'P26QRhiShaderResourceBindingsiPKSt4pairIijE')
    self.uglySide.call(
        ritual,
        self._addressOf(cb), self._addressOf(srb), dynamicOffsetCount,
        dynamicOffsets,
    )

  @overload(
      QRhiCommandBuffer, int, int, int, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      QRhiCommandBuffer, int, int, int, NoneType, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      QRhiCommandBuffer, int, int, NoneType, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      QRhiCommandBuffer, int, int, NoneType, NoneType, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, int, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, int, NoneType, int, QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, NoneType, QRhiBuffer, int,
      QRhiCommandBuffer.IndexFormat,
  )
  @overload(
      NoneType, int, int, NoneType, NoneType, int,
      QRhiCommandBuffer.IndexFormat,
  )
  def setVertexInput(
      self,
      cb: Optional[QRhiCommandBuffer],
      startBinding: int,
      bindingCount: int,
      bindings: Optional[int],
      indexBuf: Optional[QRhiBuffer],
      indexOffset: int,
      indexFormat: QRhiCommandBuffer.IndexFormat,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setVertexInput(QRhiCommandBuffer *cb, int
    startBinding, int bindingCount, const QRhiCommandBuffer::VertexInput
    *bindings, QRhiBuffer *indexBuf, quint32 indexOffset,
    QRhiCommandBuffer::IndexFormat indexFormat)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setVertexInput

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    startBinding : int
      Passed on as it is.

    bindingCount : int
      Passed on as it is.

    bindings : Optional[int]
      The address of a 'QRhiCommandBuffer::VertexInput', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    indexBuf : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indexOffset : int
      Passed on as it is.

    indexFormat : QRhiCommandBuffer.IndexFormat
      Passed on as its number.
    """
    #  void QRhiGles2::setVertexInput(QRhiCommandBuffer *cb, int
    #      startBinding, int bindingCount, const
    #      QRhiCommandBuffer::VertexInput *bindings, QRhiBuffer *indexBuf,
    #      quint32 indexOffset, QRhiCommandBuffer::IndexFormat indexFormat)
    ritual = (
        'ritual_ZN9QRhiGles214setVertexInputEP17QRhiCommandBufferiiPKSt4pai'
        'rIP10QRhiBufferjES4_jNS0_11IndexFormatE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles214setVertexInputEP17QRhiCommandBufferiiPK'
          'St4pairIP10QRhiBufferjES4_jNS0_11IndexFormatE')
    self.uglySide.call(
        ritual,
        self._addressOf(cb), startBinding, bindingCount, bindings,
        self._addressOf(indexBuf), indexOffset, indexFormat.value,
    )

  @overload(QRhiCommandBuffer, QRhiViewport)
  @overload(NoneType, QRhiViewport)
  def setViewport(
      self,
      cb: Optional[QRhiCommandBuffer],
      viewport: QRhiViewport,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setViewport(QRhiCommandBuffer *cb, const
    QRhiViewport &viewport)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setViewport

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewport : QRhiViewport
      Passed on as a value: Qt reads the C++ QRhiViewport, which stays
      Python's own.
    """
    #  void QRhiGles2::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
    #      &viewport)
    ritual = (
        'ritual_ZN9QRhiGles211setViewportEP17QRhiCommandBufferRK12QRhiViewp'
        'ort')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles211setViewportEP17QRhiCommandBufferRK12QRh'
          'iViewport')
    self.uglySide.call(ritual, self._addressOf(cb), self._valueOf(viewport))

  @overload(QRhiCommandBuffer, QRhiScissor)
  @overload(NoneType, QRhiScissor)
  def setScissor(
      self,
      cb: Optional[QRhiCommandBuffer],
      scissor: QRhiScissor,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setScissor(QRhiCommandBuffer *cb, const
    QRhiScissor &scissor)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setScissor

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scissor : QRhiScissor
      Passed on as a value: Qt reads the C++ QRhiScissor, which stays
      Python's own.
    """
    #  void QRhiGles2::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
    #      &scissor)
    ritual = (
        'ritual_ZN9QRhiGles210setScissorEP17QRhiCommandBufferRK11QRhiScisso'
        'r')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles210setScissorEP17QRhiCommandBufferRK11QRhi'
          'Scissor')
    self.uglySide.call(ritual, self._addressOf(cb), self._valueOf(scissor))

  @overload(QRhiCommandBuffer, QColor)
  @overload(NoneType, QColor)
  def setBlendConstants(
      self,
      cb: Optional[QRhiCommandBuffer],
      c: QColor,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setBlendConstants(QRhiCommandBuffer *cb,
    const QColor &c)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setBlendConstants

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QRhiGles2::setBlendConstants(QRhiCommandBuffer *cb, const QColor
    #      &c)
    ritual = (
        'ritual_ZN9QRhiGles217setBlendConstantsEP17QRhiCommandBufferRK6QCol'
        'or')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles217setBlendConstantsEP17QRhiCommandBufferR'
          'K6QColor')
    self.uglySide.call(ritual, self._addressOf(cb), self._valueOf(c))

  @overload(QRhiCommandBuffer, int)
  @overload(NoneType, int)
  def setStencilRef(
      self,
      cb: Optional[QRhiCommandBuffer],
      refValue: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setStencilRef(QRhiCommandBuffer *cb, quint32
    refValue)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setStencilRef

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    refValue : int
      Passed on as it is.
    """
    #  void QRhiGles2::setStencilRef(QRhiCommandBuffer *cb, quint32 refValue)
    ritual = 'ritual_ZN9QRhiGles213setStencilRefEP17QRhiCommandBufferj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles213setStencilRefEP17QRhiCommandBufferj'
    self.uglySide.call(ritual, self._addressOf(cb), refValue)

  @overload(QRhiCommandBuffer, QSize)
  @overload(NoneType, QSize)
  def setShadingRate(
      self,
      cb: Optional[QRhiCommandBuffer],
      coarsePixelSize: QSize,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setShadingRate(QRhiCommandBuffer *cb, const
    QSize &coarsePixelSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setShadingRate

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coarsePixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QRhiGles2::setShadingRate(QRhiCommandBuffer *cb, const QSize
    #      &coarsePixelSize)
    ritual = (
        'ritual_ZN9QRhiGles214setShadingRateEP17QRhiCommandBufferRK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles214setShadingRateEP17QRhiCommandBufferRK5Q'
          'Size')
    self.uglySide.call(
        ritual, self._addressOf(cb), self._valueOf(coarsePixelSize),
    )

  @overload(QRhiCommandBuffer, QRhiComputePipeline)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiComputePipeline)
  @overload(NoneType, NoneType)
  def setComputePipeline(
      self,
      cb: Optional[QRhiCommandBuffer],
      ps: Optional[QRhiComputePipeline],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setComputePipeline(QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#setComputePipeline

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QRhiComputePipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::setComputePipeline(QRhiCommandBuffer *cb,
    #      QRhiComputePipeline *ps)
    ritual = (
        'ritual_ZN9QRhiGles218setComputePipelineEP17QRhiCommandBufferP19QRh'
        'iComputePipeline')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles218setComputePipelineEP17QRhiCommandBuffer'
          'P19QRhiComputePipeline')
    self.uglySide.call(ritual, self._addressOf(cb), self._addressOf(ps))

  @overload(QRhiNativeHandles)
  @overload(NoneType)
  def setQueueSubmitParams(
      self,
      params: Optional[QRhiNativeHandles],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::setQueueSubmitParams(QRhiNativeHandles
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#setQueueSubmitParams

    Parameters
    ----------

    params : Optional[QRhiNativeHandles]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::setQueueSubmitParams(QRhiNativeHandles *params)
    ritual = 'ritual_ZN9QRhiGles220setQueueSubmitParamsEP17QRhiNativeHandles'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles220setQueueSubmitParamsEP17QRhiNativeHandl'
          'es')
    self.uglySide.call(ritual, self._addressOf(params))

  @overload(QByteArray)
  def setPipelineCacheData(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiGles2::setPipelineCacheData(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#setPipelineCacheData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiGles2::setPipelineCacheData(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN9QRhiGles220setPipelineCacheDataERK10QByteArray',
        self._valueOf(data),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QRhiGles2::QRhiGles2(QRhiGles2InitParams *params,
    QRhiGles2NativeHandles *importDevice)': leans on 'QRHI_LOG_INFO()', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QRhiGles2.__init__' has no cute function yet. Qt's "
        "'QRhiGles2::QRhiGles2(QRhiGles2InitParams *params, "
        "QRhiGles2NativeHandles *importDevice)': leans on "
        "'QRHI_LOG_INFO()', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  @overload(QRhi.Flags)
  def create(self, flags: QRhi.Flags) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::create(QRhi::Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#create

    Parameters
    ----------

    flags : QRhi.Flags
      Passed on as its number.
    """
    #  bool QRhiGles2::create(QRhi::Flags flags)
    return self.uglySide.call(
        'ritual_ZN9QRhiGles26createE6QFlagsIN4QRhi4FlagEE', flags.value,
    )

  def destroy(self) -> None:
    """
    Calls Qt's 'void QRhiGles2::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#destroy
    """
    #  void QRhiGles2::destroy()
    ritual = 'ritual_ZN9QRhiGles27destroyEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles27destroyEv'
    self.uglySide.call(ritual)

  def createGraphicsPipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Calls Qt's 'QRhiGraphicsPipeline *QRhiGles2::createGraphicsPipeline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#createGraphicsPipeline

    Returns
    -------

    Optional[QRhiGraphicsPipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiGraphicsPipeline *QRhiGles2::createGraphicsPipeline()
    address = self.uglySide.call(
        'ritual_ZN9QRhiGles222createGraphicsPipelineEv',
    )
    from . import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  def createComputePipeline(self) -> Optional[QRhiComputePipeline]:
    """
    Calls Qt's 'QRhiComputePipeline *QRhiGles2::createComputePipeline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#createComputePipeline

    Returns
    -------

    Optional[QRhiComputePipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiComputePipeline *QRhiGles2::createComputePipeline()
    address = self.uglySide.call(
        'ritual_ZN9QRhiGles221createComputePipelineEv',
    )
    from . import QRhiComputePipeline
    return QRhiComputePipeline._cuteAt(address)

  def createShaderResourceBindings(
      self,
  ) -> Optional[QRhiShaderResourceBindings]:
    """
    Calls Qt's 'QRhiShaderResourceBindings
    *QRhiGles2::createShaderResourceBindings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#createShaderResourceBindings

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShaderResourceBindings *QRhiGles2::createShaderResourceBindings()
    ritual = 'ritual_ZN9QRhiGles228createShaderResourceBindingsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles228createShaderResourceBindingsEv'
    address = self.uglySide.call(ritual)
    from . import QRhiShaderResourceBindings
    return QRhiShaderResourceBindings._cuteAt(address)

  @overload(QRhiBuffer.Type, QRhiBuffer.UsageFlags, int)
  def createBuffer(
      self,
      type: QRhiBuffer.Type,
      usage: QRhiBuffer.UsageFlags,
      size: int,
  ) -> Optional[QRhiBuffer]:
    """
    Calls Qt's 'QRhiBuffer *QRhiGles2::createBuffer(QRhiBuffer::Type type,
    QRhiBuffer::UsageFlags usage, quint32 size)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#createBuffer

    Parameters
    ----------

    type : QRhiBuffer.Type
      Passed on as its number.

    usage : QRhiBuffer.UsageFlags
      Passed on as its number.

    size : int
      Passed on as it is.

    Returns
    -------

    Optional[QRhiBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiBuffer *QRhiGles2::createBuffer(QRhiBuffer::Type type,
    #      QRhiBuffer::UsageFlags usage, quint32 size)
    ritual = (
        'ritual_ZN9QRhiGles212createBufferEN10QRhiBuffer4TypeE6QFlagsINS0_9'
        'UsageFlagEEj')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles212createBufferEN10QRhiBuffer4TypeE6QFlags'
          'INS0_9UsageFlagEEj')
    address = self.uglySide.call(ritual, type.value, usage.value, size)
    return QRhiBuffer._cuteAt(address)

  @overload(
      QRhiRenderBuffer.Type, QSize, int, QRhiRenderBuffer.Flags,
      QRhiTexture.Format,
  )
  def createRenderBuffer(
      self,
      type: QRhiRenderBuffer.Type,
      pixelSize: QSize,
      sampleCount: int,
      flags: QRhiRenderBuffer.Flags,
      backingFormatHint: QRhiTexture.Format,
  ) -> Optional[QRhiRenderBuffer]:
    """
    Calls Qt's 'QRhiRenderBuffer
    *QRhiGles2::createRenderBuffer(QRhiRenderBuffer::Type type, const QSize
    &pixelSize, int sampleCount, QRhiRenderBuffer::Flags flags,
    QRhiTexture::Format backingFormatHint)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#createRenderBuffer

    Parameters
    ----------

    type : QRhiRenderBuffer.Type
      Passed on as its number.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    sampleCount : int
      Passed on as it is.

    flags : QRhiRenderBuffer.Flags
      Passed on as its number.

    backingFormatHint : QRhiTexture.Format
      Passed on as its number.

    Returns
    -------

    Optional[QRhiRenderBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiRenderBuffer *QRhiGles2::createRenderBuffer(QRhiRenderBuffer::Type
    #      type, const QSize &pixelSize, int sampleCount,
    #      QRhiRenderBuffer::Flags flags, QRhiTexture::Format
    #      backingFormatHint)
    address = self.uglySide.call(
        'ritual_ZN9QRhiGles218createRenderBufferEN16QRhiRenderBuffer4TypeER'
        'K5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE',
        type.value, self._valueOf(pixelSize), sampleCount, flags.value,
        backingFormatHint.value,
    )
    return QRhiRenderBuffer._cuteAt(address)

  @overload(QRhiTexture.Format, QSize, int, int, int, QRhiTexture.Flags)
  def createTexture(
      self,
      format: QRhiTexture.Format,
      pixelSize: QSize,
      depth: int,
      arraySize: int,
      sampleCount: int,
      flags: QRhiTexture.Flags,
  ) -> Optional[QRhiTexture]:
    """
    Calls Qt's 'QRhiTexture *QRhiGles2::createTexture(QRhiTexture::Format
    format, const QSize &pixelSize, int depth, int arraySize, int
    sampleCount, QRhiTexture::Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#createTexture

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    depth : int
      Passed on as it is.

    arraySize : int
      Passed on as it is.

    sampleCount : int
      Passed on as it is.

    flags : QRhiTexture.Flags
      Passed on as its number.

    Returns
    -------

    Optional[QRhiTexture]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTexture *QRhiGles2::createTexture(QRhiTexture::Format format,
    #      const QSize &pixelSize, int depth, int arraySize, int sampleCount,
    #      QRhiTexture::Flags flags)
    address = self.uglySide.call(
        'ritual_ZN9QRhiGles213createTextureEN11QRhiTexture6FormatERK5QSizei'
        'ii6QFlagsINS0_4FlagEE',
        format.value, self._valueOf(pixelSize), depth, arraySize,
        sampleCount, flags.value,
    )
    return QRhiTexture._cuteAt(address)

  @overload(
      QRhiSampler.Filter, QRhiSampler.Filter, QRhiSampler.Filter,
      QRhiSampler.AddressMode, QRhiSampler.AddressMode,
      QRhiSampler.AddressMode,
  )
  def createSampler(
      self,
      magFilter: QRhiSampler.Filter,
      minFilter: QRhiSampler.Filter,
      mipmapMode: QRhiSampler.Filter,
      u: QRhiSampler.AddressMode,
      v: QRhiSampler.AddressMode,
      w: QRhiSampler.AddressMode,
  ) -> Optional[QRhiSampler]:
    """
    Calls Qt's 'QRhiSampler *QRhiGles2::createSampler(QRhiSampler::Filter
    magFilter, QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#createSampler

    Parameters
    ----------

    magFilter : QRhiSampler.Filter
      Passed on as its number.

    minFilter : QRhiSampler.Filter
      Passed on as its number.

    mipmapMode : QRhiSampler.Filter
      Passed on as its number.

    u : QRhiSampler.AddressMode
      Passed on as its number.

    v : QRhiSampler.AddressMode
      Passed on as its number.

    w : QRhiSampler.AddressMode
      Passed on as its number.

    Returns
    -------

    Optional[QRhiSampler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiSampler *QRhiGles2::createSampler(QRhiSampler::Filter magFilter,
    #      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
    #      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
    #      QRhiSampler::AddressMode w)
    ritual = (
        'ritual_ZN9QRhiGles213createSamplerEN11QRhiSampler6FilterES1_S1_NS0'
        '_11AddressModeES2_S2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles213createSamplerEN11QRhiSampler6FilterES1_'
          'S1_NS0_11AddressModeES2_S2_')
    address = self.uglySide.call(
        ritual,
        magFilter.value, minFilter.value, mipmapMode.value, u.value, v.value,
        w.value,
    )
    return QRhiSampler._cuteAt(address)

  @overload(
      QRhiTextureRenderTargetDescription, QRhiTextureRenderTarget.Flags,
  )
  def createTextureRenderTarget(
      self,
      desc: QRhiTextureRenderTargetDescription,
      flags: QRhiTextureRenderTarget.Flags,
  ) -> Optional[QRhiTextureRenderTarget]:
    """
    Calls Qt's 'QRhiTextureRenderTarget
    *QRhiGles2::createTextureRenderTarget(const
    QRhiTextureRenderTargetDescription &desc, QRhiTextureRenderTarget::Flags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#createTextureRenderTarget

    Parameters
    ----------

    desc : QRhiTextureRenderTargetDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureRenderTargetDescription, which stays Python's own.

    flags : QRhiTextureRenderTarget.Flags
      Passed on as its number.

    Returns
    -------

    Optional[QRhiTextureRenderTarget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiTextureRenderTarget *QRhiGles2::createTextureRenderTarget(const
    #      QRhiTextureRenderTargetDescription &desc,
    #      QRhiTextureRenderTarget::Flags flags)
    ritual = (
        'ritual_ZN9QRhiGles225createTextureRenderTargetERK34QRhiTextureRend'
        'erTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles225createTextureRenderTargetERK34QRhiTextu'
          'reRenderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4Flag'
          'EE')
    address = self.uglySide.call(ritual, self._valueOf(desc), flags.value)
    return QRhiTextureRenderTarget._cuteAt(address)

  def createShadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Calls Qt's 'QRhiShadingRateMap *QRhiGles2::createShadingRateMap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#createShadingRateMap

    Returns
    -------

    Optional[QRhiShadingRateMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShadingRateMap *QRhiGles2::createShadingRateMap()
    ritual = 'ritual_ZN9QRhiGles220createShadingRateMapEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles220createShadingRateMapEv'
    address = self.uglySide.call(ritual)
    from . import QRhiShadingRateMap
    return QRhiShadingRateMap._cuteAt(address)

  def createSwapChain(self) -> Optional[QRhiSwapChain]:
    """
    Calls Qt's 'QRhiSwapChain *QRhiGles2::createSwapChain()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#createSwapChain

    Returns
    -------

    Optional[QRhiSwapChain]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiSwapChain *QRhiGles2::createSwapChain()
    ritual = 'ritual_ZN9QRhiGles215createSwapChainEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles215createSwapChainEv'
    address = self.uglySide.call(ritual)
    from . import QRhiSwapChain
    return QRhiSwapChain._cuteAt(address)

  @overload(QRhiSwapChain, QRhi.EndFrameFlags)
  @overload(NoneType, QRhi.EndFrameFlags)
  def endFrame(
      self,
      swapChain: Optional[QRhiSwapChain],
      flags: QRhi.EndFrameFlags,
  ) -> QRhi.FrameOpResult:
    """
    Calls Qt's 'QRhi::FrameOpResult QRhiGles2::endFrame(QRhiSwapChain
    *swapChain, QRhi::EndFrameFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#endFrame

    Parameters
    ----------

    swapChain : Optional[QRhiSwapChain]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QRhi.EndFrameFlags
      Passed on as its number.

    Returns
    -------

    QRhi.FrameOpResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.FrameOpResult(number)' gives.
    """
    #  QRhi::FrameOpResult QRhiGles2::endFrame(QRhiSwapChain *swapChain,
    #      QRhi::EndFrameFlags flags)
    ritual = (
        'ritual_ZN9QRhiGles28endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12EndFr'
        'ameFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles28endFrameEP13QRhiSwapChain6QFlagsIN4QRhi1'
          '2EndFrameFlagEE')
    return QRhi.FrameOpResult(self.uglySide.call(
        ritual, self._addressOf(swapChain), flags.value,
    ))

  @overload(QRhi.EndFrameFlags)
  def endOffscreenFrame(
      self,
      flags: QRhi.EndFrameFlags,
  ) -> QRhi.FrameOpResult:
    """
    Calls Qt's 'QRhi::FrameOpResult
    QRhiGles2::endOffscreenFrame(QRhi::EndFrameFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#endOffscreenFrame

    Parameters
    ----------

    flags : QRhi.EndFrameFlags
      Passed on as its number.

    Returns
    -------

    QRhi.FrameOpResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.FrameOpResult(number)' gives.
    """
    #  QRhi::FrameOpResult QRhiGles2::endOffscreenFrame(QRhi::EndFrameFlags
    #      flags)
    ritual = (
        'ritual_ZN9QRhiGles217endOffscreenFrameE6QFlagsIN4QRhi12EndFrameFla'
        'gEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles217endOffscreenFrameE6QFlagsIN4QRhi12EndFr'
          'ameFlagEE')
    return QRhi.FrameOpResult(self.uglySide.call(ritual, flags.value))

  def finish(self) -> QRhi.FrameOpResult:
    """
    Calls Qt's 'QRhi::FrameOpResult QRhiGles2::finish()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#finish

    Returns
    -------

    QRhi.FrameOpResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.FrameOpResult(number)' gives.
    """
    #  QRhi::FrameOpResult QRhiGles2::finish()
    ritual = 'ritual_ZN9QRhiGles26finishEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles26finishEv'
    return QRhi.FrameOpResult(self.uglySide.call(ritual))

  @overload(QRhiCommandBuffer, QRhiResourceUpdateBatch)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def resourceUpdate(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::resourceUpdate(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#resourceUpdate

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::resourceUpdate(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    ritual = (
        'ritual_ZN9QRhiGles214resourceUpdateEP17QRhiCommandBufferP23QRhiRes'
        'ourceUpdateBatch')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles214resourceUpdateEP17QRhiCommandBufferP23Q'
          'RhiResourceUpdateBatch')
    self.uglySide.call(
        ritual, self._addressOf(cb), self._addressOf(resourceUpdates),
    )

  @overload(
      QRhiCommandBuffer, QRhiRenderTarget, QColor,
      QRhiDepthStencilClearValue, QRhiResourceUpdateBatch,
      QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      QRhiCommandBuffer, QRhiRenderTarget, QColor,
      QRhiDepthStencilClearValue, NoneType, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      QRhiCommandBuffer, NoneType, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      QRhiCommandBuffer, NoneType, QColor, QRhiDepthStencilClearValue,
      NoneType, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, QRhiRenderTarget, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, QRhiRenderTarget, QColor, QRhiDepthStencilClearValue,
      NoneType, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, NoneType, QColor, QRhiDepthStencilClearValue,
      QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(
      NoneType, NoneType, QColor, QRhiDepthStencilClearValue, NoneType,
      QRhiCommandBuffer.BeginPassFlags,
  )
  def beginPass(
      self,
      cb: Optional[QRhiCommandBuffer],
      rt: Optional[QRhiRenderTarget],
      colorClearValue: QColor,
      depthStencilClearValue: QRhiDepthStencilClearValue,
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
      flags: QRhiCommandBuffer.BeginPassFlags,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::beginPass(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, const QColor &colorClearValue, const
    QRhiDepthStencilClearValue &depthStencilClearValue,
    QRhiResourceUpdateBatch *resourceUpdates,
    QRhiCommandBuffer::BeginPassFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#beginPass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rt : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    colorClearValue : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    depthStencilClearValue : QRhiDepthStencilClearValue
      Passed on as a value: Qt reads the C++ QRhiDepthStencilClearValue,
      which stays Python's own.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QRhiCommandBuffer.BeginPassFlags
      Passed on as its number.
    """
    #  void QRhiGles2::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget *rt,
    #      const QColor &colorClearValue, const QRhiDepthStencilClearValue
    #      &depthStencilClearValue, QRhiResourceUpdateBatch *resourceUpdates,
    #      QRhiCommandBuffer::BeginPassFlags flags)
    ritual = (
        'ritual_ZN9QRhiGles29beginPassEP17QRhiCommandBufferP16QRhiRenderTar'
        'getRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateBat'
        'ch6QFlagsINS0_13BeginPassFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles29beginPassEP17QRhiCommandBufferP16QRhiRen'
          'derTargetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceU'
          'pdateBatch6QFlagsINS0_13BeginPassFlagEE')
    self.uglySide.call(
        ritual,
        self._addressOf(cb), self._addressOf(rt),
        self._valueOf(colorClearValue),
        self._valueOf(depthStencilClearValue),
        self._addressOf(resourceUpdates), flags.value,
    )

  @overload(QRhiCommandBuffer, QRhiResourceUpdateBatch)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def endPass(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::endPass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#endPass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::endPass(QRhiCommandBuffer *cb, QRhiResourceUpdateBatch
    #      *resourceUpdates)
    ritual = (
        'ritual_ZN9QRhiGles27endPassEP17QRhiCommandBufferP23QRhiResourceUpd'
        'ateBatch')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles27endPassEP17QRhiCommandBufferP23QRhiResou'
          'rceUpdateBatch')
    self.uglySide.call(
        ritual, self._addressOf(cb), self._addressOf(resourceUpdates),
    )

  @overload(QRhiCommandBuffer, int, int, int, int)
  @overload(NoneType, int, int, int, int)
  def draw(
      self,
      cb: Optional[QRhiCommandBuffer],
      vertexCount: int,
      instanceCount: int,
      firstVertex: int,
      firstInstance: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::draw(QRhiCommandBuffer *cb, quint32
    vertexCount, quint32 instanceCount, quint32 firstVertex, quint32
    firstInstance)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#draw

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    vertexCount : int
      Passed on as it is.

    instanceCount : int
      Passed on as it is.

    firstVertex : int
      Passed on as it is.

    firstInstance : int
      Passed on as it is.
    """
    #  void QRhiGles2::draw(QRhiCommandBuffer *cb, quint32 vertexCount,
    #      quint32 instanceCount, quint32 firstVertex, quint32 firstInstance)
    ritual = 'ritual_ZN9QRhiGles24drawEP17QRhiCommandBufferjjjj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles24drawEP17QRhiCommandBufferjjjj'
    self.uglySide.call(
        ritual,
        self._addressOf(cb), vertexCount, instanceCount, firstVertex,
        firstInstance,
    )

  @overload(QRhiCommandBuffer, int, int, int, int, int)
  @overload(NoneType, int, int, int, int, int)
  def drawIndexed(
      self,
      cb: Optional[QRhiCommandBuffer],
      indexCount: int,
      instanceCount: int,
      firstIndex: int,
      vertexOffset: int,
      firstInstance: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::drawIndexed(QRhiCommandBuffer *cb, quint32
    indexCount, quint32 instanceCount, quint32 firstIndex, qint32
    vertexOffset, quint32 firstInstance)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#drawIndexed

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indexCount : int
      Passed on as it is.

    instanceCount : int
      Passed on as it is.

    firstIndex : int
      Passed on as it is.

    vertexOffset : int
      Passed on as it is.

    firstInstance : int
      Passed on as it is.
    """
    #  void QRhiGles2::drawIndexed(QRhiCommandBuffer *cb, quint32 indexCount,
    #      quint32 instanceCount, quint32 firstIndex, qint32 vertexOffset,
    #      quint32 firstInstance)
    ritual = 'ritual_ZN9QRhiGles211drawIndexedEP17QRhiCommandBufferjjjij'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles211drawIndexedEP17QRhiCommandBufferjjjij')
    self.uglySide.call(
        ritual,
        self._addressOf(cb), indexCount, instanceCount, firstIndex,
        vertexOffset, firstInstance,
    )

  @overload(QRhiCommandBuffer, QRhiBuffer, int, int, int)
  @overload(QRhiCommandBuffer, NoneType, int, int, int)
  @overload(NoneType, QRhiBuffer, int, int, int)
  @overload(NoneType, NoneType, int, int, int)
  def drawIndirect(
      self,
      cb: Optional[QRhiCommandBuffer],
      indirectBuffer: Optional[QRhiBuffer],
      indirectBufferOffset: int,
      drawCount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::drawIndirect(QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer, quint32 indirectBufferOffset, quint32
    drawCount, quint32 stride)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#drawIndirect

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indirectBuffer : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indirectBufferOffset : int
      Passed on as it is.

    drawCount : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """
    #  void QRhiGles2::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
    #      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
    #      quint32 stride)
    ritual = (
        'ritual_ZN9QRhiGles212drawIndirectEP17QRhiCommandBufferP10QRhiBuffe'
        'rjjj')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles212drawIndirectEP17QRhiCommandBufferP10QRh'
          'iBufferjjj')
    self.uglySide.call(
        ritual,
        self._addressOf(cb), self._addressOf(indirectBuffer),
        indirectBufferOffset, drawCount, stride,
    )

  @overload(QRhiCommandBuffer, QRhiBuffer, int, int, int)
  @overload(QRhiCommandBuffer, NoneType, int, int, int)
  @overload(NoneType, QRhiBuffer, int, int, int)
  @overload(NoneType, NoneType, int, int, int)
  def drawIndexedIndirect(
      self,
      cb: Optional[QRhiCommandBuffer],
      indirectBuffer: Optional[QRhiBuffer],
      indirectBufferOffset: int,
      drawCount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::drawIndexedIndirect(QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer, quint32 indirectBufferOffset, quint32
    drawCount, quint32 stride)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#drawIndexedIndirect

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indirectBuffer : Optional[QRhiBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    indirectBufferOffset : int
      Passed on as it is.

    drawCount : int
      Passed on as it is.

    stride : int
      Passed on as it is.
    """
    #  void QRhiGles2::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
    #      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
    #      quint32 stride)
    ritual = (
        'ritual_ZN9QRhiGles219drawIndexedIndirectEP17QRhiCommandBufferP10QR'
        'hiBufferjjj')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles219drawIndexedIndirectEP17QRhiCommandBuffe'
          'rP10QRhiBufferjjj')
    self.uglySide.call(
        ritual,
        self._addressOf(cb), self._addressOf(indirectBuffer),
        indirectBufferOffset, drawCount, stride,
    )

  @overload(QRhiCommandBuffer, QByteArray)
  @overload(NoneType, QByteArray)
  def debugMarkBegin(
      self,
      cb: Optional[QRhiCommandBuffer],
      name: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::debugMarkBegin(QRhiCommandBuffer *cb, const
    QByteArray &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#debugMarkBegin

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiGles2::debugMarkBegin(QRhiCommandBuffer *cb, const QByteArray
    #      &name)
    ritual = (
        'ritual_ZN9QRhiGles214debugMarkBeginEP17QRhiCommandBufferRK10QByteA'
        'rray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles214debugMarkBeginEP17QRhiCommandBufferRK10'
          'QByteArray')
    self.uglySide.call(ritual, self._addressOf(cb), self._valueOf(name))

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def debugMarkEnd(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void QRhiGles2::debugMarkEnd(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#debugMarkEnd

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::debugMarkEnd(QRhiCommandBuffer *cb)
    ritual = 'ritual_ZN9QRhiGles212debugMarkEndEP17QRhiCommandBuffer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles212debugMarkEndEP17QRhiCommandBuffer'
    self.uglySide.call(ritual, self._addressOf(cb))

  @overload(QRhiCommandBuffer, QByteArray)
  @overload(NoneType, QByteArray)
  def debugMarkMsg(
      self,
      cb: Optional[QRhiCommandBuffer],
      msg: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::debugMarkMsg(QRhiCommandBuffer *cb, const
    QByteArray &msg)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#debugMarkMsg

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    msg : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiGles2::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
    #      &msg)
    ritual = (
        'ritual_ZN9QRhiGles212debugMarkMsgEP17QRhiCommandBufferRK10QByteArr'
        'ay')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles212debugMarkMsgEP17QRhiCommandBufferRK10QB'
          'yteArray')
    self.uglySide.call(ritual, self._addressOf(cb), self._valueOf(msg))

  @overload(
      QRhiCommandBuffer, QRhiResourceUpdateBatch,
      QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(QRhiCommandBuffer, NoneType, QRhiCommandBuffer.BeginPassFlags)
  @overload(
      NoneType, QRhiResourceUpdateBatch, QRhiCommandBuffer.BeginPassFlags,
  )
  @overload(NoneType, NoneType, QRhiCommandBuffer.BeginPassFlags)
  def beginComputePass(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
      flags: QRhiCommandBuffer.BeginPassFlags,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::beginComputePass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    QRhiCommandBuffer::BeginPassFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#beginComputePass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QRhiCommandBuffer.BeginPassFlags
      Passed on as its number.
    """
    #  void QRhiGles2::beginComputePass(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates,
    #      QRhiCommandBuffer::BeginPassFlags flags)
    ritual = (
        'ritual_ZN9QRhiGles216beginComputePassEP17QRhiCommandBufferP23QRhiR'
        'esourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles216beginComputePassEP17QRhiCommandBufferP2'
          '3QRhiResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE')
    self.uglySide.call(
        ritual,
        self._addressOf(cb), self._addressOf(resourceUpdates), flags.value,
    )

  @overload(QRhiCommandBuffer, QRhiResourceUpdateBatch)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def endComputePass(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::endComputePass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#endComputePass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::endComputePass(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    ritual = (
        'ritual_ZN9QRhiGles214endComputePassEP17QRhiCommandBufferP23QRhiRes'
        'ourceUpdateBatch')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles214endComputePassEP17QRhiCommandBufferP23Q'
          'RhiResourceUpdateBatch')
    self.uglySide.call(
        ritual, self._addressOf(cb), self._addressOf(resourceUpdates),
    )

  @overload(QRhiCommandBuffer, int, int, int)
  @overload(NoneType, int, int, int)
  def dispatch(
      self,
      cb: Optional[QRhiCommandBuffer],
      x: int,
      y: int,
      z: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::dispatch(QRhiCommandBuffer *cb, int x, int y,
    int z)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#dispatch

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    z : int
      Passed on as it is.
    """
    #  void QRhiGles2::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
    ritual = 'ritual_ZN9QRhiGles28dispatchEP17QRhiCommandBufferiii'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles28dispatchEP17QRhiCommandBufferiii'
    self.uglySide.call(ritual, self._addressOf(cb), x, y, z)

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def nativeHandles(
      self,
      cb: Optional[QRhiCommandBuffer],
  ) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles
    *QRhiGles2::nativeHandles(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#nativeHandles

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiNativeHandles *QRhiGles2::nativeHandles(QRhiCommandBuffer
    #      *cb)
    ritual = 'ritual_ZN9QRhiGles213nativeHandlesEP17QRhiCommandBuffer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles213nativeHandlesEP17QRhiCommandBuffer'
    address = self.uglySide.call(ritual, self._addressOf(cb))
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)

  @overload()
  def nativeHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles *QRhiGles2::nativeHandles()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#nativeHandles

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiNativeHandles *QRhiGles2::nativeHandles()
    ritual = 'ritual_ZN9QRhiGles213nativeHandlesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles213nativeHandlesEv'
    address = self.uglySide.call(ritual)
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def beginExternal(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void QRhiGles2::beginExternal(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#beginExternal

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::beginExternal(QRhiCommandBuffer *cb)
    ritual = 'ritual_ZN9QRhiGles213beginExternalEP17QRhiCommandBuffer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles213beginExternalEP17QRhiCommandBuffer'
    self.uglySide.call(ritual, self._addressOf(cb))

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def endExternal(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void QRhiGles2::endExternal(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#endExternal

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::endExternal(QRhiCommandBuffer *cb)
    ritual = 'ritual_ZN9QRhiGles211endExternalEP17QRhiCommandBuffer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles211endExternalEP17QRhiCommandBuffer'
    self.uglySide.call(ritual, self._addressOf(cb))

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def lastCompletedGpuTime(self, cb: Optional[QRhiCommandBuffer]) -> float:
    """
    Calls Qt's 'double QRhiGles2::lastCompletedGpuTime(QRhiCommandBuffer
    *cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#lastCompletedGpuTime

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  double QRhiGles2::lastCompletedGpuTime(QRhiCommandBuffer *cb)
    ritual = 'ritual_ZN9QRhiGles220lastCompletedGpuTimeEP17QRhiCommandBuffer'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles220lastCompletedGpuTimeEP17QRhiCommandBuff'
          'er')
    return self.uglySide.call(ritual, self._addressOf(cb))

  def statistics(self) -> QRhiStats:
    """
    Calls Qt's 'QRhiStats QRhiGles2::statistics()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#statistics

    Returns
    -------

    QRhiStats
      A new cute QRhiStats around the copy Qt gave back. Python owns it.
    """
    #  QRhiStats QRhiGles2::statistics()
    ritual = 'ritual_ZN9QRhiGles210statisticsEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles210statisticsEv'
    address = self.uglySide.call(ritual)
    from . import QRhiStats
    return QRhiStats._cuteOwning(address)

  def makeThreadLocalNativeContextCurrent(self) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::makeThreadLocalNativeContextCurrent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#makeThreadLocalNativeContextCurrent
    """
    #  bool QRhiGles2::makeThreadLocalNativeContextCurrent()
    ritual = 'ritual_ZN9QRhiGles235makeThreadLocalNativeContextCurrentEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN9QRhiGles235makeThreadLocalNativeContextCurrentEv')
    return self.uglySide.call(ritual)

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QRhiGles2::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#releaseCachedResources
    """
    #  void QRhiGles2::releaseCachedResources()
    ritual = 'ritual_ZN9QRhiGles222releaseCachedResourcesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles222releaseCachedResourcesEv'
    self.uglySide.call(ritual)

  def pipelineCacheData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhiGles2::pipelineCacheData()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#pipelineCacheData

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRhiGles2::pipelineCacheData()
    ritual = 'ritual_ZN9QRhiGles217pipelineCacheDataEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9QRhiGles217pipelineCacheDataEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def executeDeferredReleases(self) -> None:
    """
    Calls Qt's 'void QRhiGles2::executeDeferredReleases()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#executeDeferredReleases
    """
    #  void QRhiGles2::executeDeferredReleases()
    self.uglySide.call('ritual_ZN9QRhiGles223executeDeferredReleasesEv')

  @overload(QGles2CommandBuffer, QGles2Buffer, QGles2Buffer.Access)
  @overload(QGles2CommandBuffer, NoneType, QGles2Buffer.Access)
  @overload(NoneType, QGles2Buffer, QGles2Buffer.Access)
  @overload(NoneType, NoneType, QGles2Buffer.Access)
  def trackedBufferBarrier(
      self,
      cbD: Optional[QGles2CommandBuffer],
      bufD: Optional[QGles2Buffer],
      access: QGles2Buffer.Access,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::trackedBufferBarrier(QGles2CommandBuffer
    *cbD, QGles2Buffer *bufD, QGles2Buffer::Access access)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#trackedBufferBarrier

    Parameters
    ----------

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bufD : Optional[QGles2Buffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    access : QGles2Buffer.Access
      Passed on as its number.
    """
    #  void QRhiGles2::trackedBufferBarrier(QGles2CommandBuffer *cbD,
    #      QGles2Buffer *bufD, QGles2Buffer::Access access)
    self.uglySide.call(
        'ritual_ZN9QRhiGles220trackedBufferBarrierEP19QGles2CommandBufferP1'
        '2QGles2BufferNS2_6AccessE',
        self._addressOf(cbD), self._addressOf(bufD), access.value,
    )

  @overload(QGles2CommandBuffer, QGles2Texture, QGles2Texture.Access)
  @overload(QGles2CommandBuffer, NoneType, QGles2Texture.Access)
  @overload(NoneType, QGles2Texture, QGles2Texture.Access)
  @overload(NoneType, NoneType, QGles2Texture.Access)
  def trackedImageBarrier(
      self,
      cbD: Optional[QGles2CommandBuffer],
      texD: Optional[QGles2Texture],
      access: QGles2Texture.Access,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::trackedImageBarrier(QGles2CommandBuffer *cbD,
    QGles2Texture *texD, QGles2Texture::Access access)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#trackedImageBarrier

    Parameters
    ----------

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    texD : Optional[QGles2Texture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    access : QGles2Texture.Access
      Passed on as its number.
    """
    #  void QRhiGles2::trackedImageBarrier(QGles2CommandBuffer *cbD,
    #      QGles2Texture *texD, QGles2Texture::Access access)
    self.uglySide.call(
        'ritual_ZN9QRhiGles219trackedImageBarrierEP19QGles2CommandBufferP13'
        'QGles2TextureNS2_6AccessE',
        self._addressOf(cbD), self._addressOf(texD), access.value,
    )

  @overload(
      QGles2Texture, QGles2CommandBuffer, int, int,
      QRhiTextureSubresourceUploadDescription,
  )
  @overload(
      QGles2Texture, NoneType, int, int,
      QRhiTextureSubresourceUploadDescription,
  )
  @overload(
      NoneType, QGles2CommandBuffer, int, int,
      QRhiTextureSubresourceUploadDescription,
  )
  @overload(
      NoneType, NoneType, int, int, QRhiTextureSubresourceUploadDescription,
  )
  def enqueueSubresUpload(
      self,
      texD: Optional[QGles2Texture],
      cbD: Optional[QGles2CommandBuffer],
      layer: int,
      level: int,
      subresDesc: QRhiTextureSubresourceUploadDescription,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::enqueueSubresUpload(QGles2Texture *texD,
    QGles2CommandBuffer *cbD, int layer, int level, const
    QRhiTextureSubresourceUploadDescription &subresDesc)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#enqueueSubresUpload

    Parameters
    ----------

    texD : Optional[QGles2Texture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layer : int
      Passed on as it is.

    level : int
      Passed on as it is.

    subresDesc : QRhiTextureSubresourceUploadDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureSubresourceUploadDescription, which stays Python's own.
    """
    #  void QRhiGles2::enqueueSubresUpload(QGles2Texture *texD,
    #      QGles2CommandBuffer *cbD, int layer, int level, const
    #      QRhiTextureSubresourceUploadDescription &subresDesc)
    self.uglySide.call(
        'ritual_ZN9QRhiGles219enqueueSubresUploadEP13QGles2TextureP19QGles2'
        'CommandBufferiiRK39QRhiTextureSubresourceUploadDescription',
        self._addressOf(texD), self._addressOf(cbD), layer, level,
        self._valueOf(subresDesc),
    )

  @overload(QRhiCommandBuffer, QRhiResourceUpdateBatch)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiResourceUpdateBatch)
  @overload(NoneType, NoneType)
  def enqueueResourceUpdates(
      self,
      cb: Optional[QRhiCommandBuffer],
      resourceUpdates: Optional[QRhiResourceUpdateBatch],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::enqueueResourceUpdates(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#enqueueResourceUpdates

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::enqueueResourceUpdates(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    self.uglySide.call(
        'ritual_ZN9QRhiGles222enqueueResourceUpdatesEP17QRhiCommandBufferP2'
        '3QRhiResourceUpdateBatch',
        self._addressOf(cb), self._addressOf(resourceUpdates),
    )

  @overload(
      QRhiPassResourceTracker, QGles2Buffer,
      QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  @overload(
      QRhiPassResourceTracker, NoneType,
      QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  @overload(
      NoneType, QGles2Buffer, QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  @overload(
      NoneType, NoneType, QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  def trackedRegisterBuffer(
      self,
      passResTracker: Optional[QRhiPassResourceTracker],
      bufD: Optional[QGles2Buffer],
      access: QRhiPassResourceTracker.BufferAccess,
      stage: QRhiPassResourceTracker.BufferStage,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::trackedRegisterBuffer(QRhiPassResourceTracker
    *passResTracker, QGles2Buffer *bufD,
    QRhiPassResourceTracker::BufferAccess access,
    QRhiPassResourceTracker::BufferStage stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#trackedRegisterBuffer

    Parameters
    ----------

    passResTracker : Optional[QRhiPassResourceTracker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bufD : Optional[QGles2Buffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    access : QRhiPassResourceTracker.BufferAccess
      Passed on as its number.

    stage : QRhiPassResourceTracker.BufferStage
      Passed on as its number.
    """
    #  void QRhiGles2::trackedRegisterBuffer(QRhiPassResourceTracker
    #      *passResTracker, QGles2Buffer *bufD,
    #      QRhiPassResourceTracker::BufferAccess access,
    #      QRhiPassResourceTracker::BufferStage stage)
    self.uglySide.call(
        'ritual_ZN9QRhiGles221trackedRegisterBufferEP23QRhiPassResourceTrac'
        'kerP12QGles2BufferNS0_12BufferAccessENS0_11BufferStageE',
        self._addressOf(passResTracker), self._addressOf(bufD), access.value,
        stage.value,
    )

  @overload(
      QRhiPassResourceTracker, QGles2Texture,
      QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  @overload(
      QRhiPassResourceTracker, NoneType,
      QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  @overload(
      NoneType, QGles2Texture, QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  @overload(
      NoneType, NoneType, QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  def trackedRegisterTexture(
      self,
      passResTracker: Optional[QRhiPassResourceTracker],
      texD: Optional[QGles2Texture],
      access: QRhiPassResourceTracker.TextureAccess,
      stage: QRhiPassResourceTracker.TextureStage,
  ) -> None:
    """
    Calls Qt's 'void
    QRhiGles2::trackedRegisterTexture(QRhiPassResourceTracker
    *passResTracker, QGles2Texture *texD,
    QRhiPassResourceTracker::TextureAccess access,
    QRhiPassResourceTracker::TextureStage stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#trackedRegisterTexture

    Parameters
    ----------

    passResTracker : Optional[QRhiPassResourceTracker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    texD : Optional[QGles2Texture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    access : QRhiPassResourceTracker.TextureAccess
      Passed on as its number.

    stage : QRhiPassResourceTracker.TextureStage
      Passed on as its number.
    """
    #  void QRhiGles2::trackedRegisterTexture(QRhiPassResourceTracker
    #      *passResTracker, QGles2Texture *texD,
    #      QRhiPassResourceTracker::TextureAccess access,
    #      QRhiPassResourceTracker::TextureStage stage)
    self.uglySide.call(
        'ritual_ZN9QRhiGles222trackedRegisterTextureEP23QRhiPassResourceTra'
        'ckerP13QGles2TextureNS0_13TextureAccessENS0_12TextureStageE',
        self._addressOf(passResTracker), self._addressOf(texD), access.value,
        stage.value,
    )

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def executeCommandBuffer(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void QRhiGles2::executeCommandBuffer(QRhiCommandBuffer *cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#executeCommandBuffer

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::executeCommandBuffer(QRhiCommandBuffer *cb)
    self.uglySide.call(
        'ritual_ZN9QRhiGles220executeCommandBufferEP17QRhiCommandBuffer',
        self._addressOf(cb),
    )

  @overload(QGles2CommandBuffer, QGles2GraphicsPipeline)
  @overload(QGles2CommandBuffer, NoneType)
  @overload(NoneType, QGles2GraphicsPipeline)
  @overload(NoneType, NoneType)
  def executeBindGraphicsPipeline(
      self,
      cbD: Optional[QGles2CommandBuffer],
      psD: Optional[QGles2GraphicsPipeline],
  ) -> None:
    """
    Calls Qt's 'void
    QRhiGles2::executeBindGraphicsPipeline(QGles2CommandBuffer *cbD,
    QGles2GraphicsPipeline *psD)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#executeBindGraphicsPipeline

    Parameters
    ----------

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    psD : Optional[QGles2GraphicsPipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::executeBindGraphicsPipeline(QGles2CommandBuffer *cbD,
    #      QGles2GraphicsPipeline *psD)
    self.uglySide.call(
        'ritual_ZN9QRhiGles227executeBindGraphicsPipelineEP19QGles2CommandB'
        'ufferP22QGles2GraphicsPipeline',
        self._addressOf(cbD), self._addressOf(psD),
    )

  @overload(
      QGles2CommandBuffer, QGles2Texture, QGles2Sampler, object, int, int,
  )
  @overload(QGles2CommandBuffer, QGles2Texture, NoneType, object, int, int)
  @overload(QGles2CommandBuffer, NoneType, QGles2Sampler, object, int, int)
  @overload(QGles2CommandBuffer, NoneType, NoneType, object, int, int)
  @overload(NoneType, QGles2Texture, QGles2Sampler, object, int, int)
  @overload(NoneType, QGles2Texture, NoneType, object, int, int)
  @overload(NoneType, NoneType, QGles2Sampler, object, int, int)
  @overload(NoneType, NoneType, NoneType, object, int, int)
  def bindCombinedSampler(
      self,
      cbD: Optional[QGles2CommandBuffer],
      texD: Optional[QGles2Texture],
      samplerD: Optional[QGles2Sampler],
      ps: object,
      psGeneration: int,
      glslLocation: int,
  ) -> Tuple[int, bool]:
    """
    Calls Qt's 'void QRhiGles2::bindCombinedSampler(QGles2CommandBuffer *cbD,
    QGles2Texture *texD, QGles2Sampler *samplerD, void *ps, uint
    psGeneration, int glslLocation, int *texUnit, bool
    *activeTexUnitAltered)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#bindCombinedSampler

    Parameters
    ----------

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    texD : Optional[QGles2Texture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    samplerD : Optional[QGles2Sampler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    psGeneration : int
      Passed on as it is.

    glslLocation : int
      Passed on as it is.

    Returns
    -------

    Tuple[int, bool]
      What Qt left in 'texUnit' and 'activeTexUnitAltered', in that order.
    """
    #  void QRhiGles2::bindCombinedSampler(QGles2CommandBuffer *cbD,
    #      QGles2Texture *texD, QGles2Sampler *samplerD, void *ps, uint
    #      psGeneration, int glslLocation, int *texUnit, bool
    #      *activeTexUnitAltered)
    ps = self._memoryOf(ps, None, True)
    texUnit = ctypes.c_int()
    activeTexUnitAltered = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN9QRhiGles219bindCombinedSamplerEP19QGles2CommandBufferP13'
        'QGles2TextureP13QGles2SamplerPvjiPiPb',
        self._addressOf(cbD), self._addressOf(texD),
        self._addressOf(samplerD), ps[0], psGeneration, glslLocation,
        ctypes.addressof(texUnit), ctypes.addressof(activeTexUnitAltered),
    )
    return texUnit.value, activeTexUnitAltered.value

  @overload(
      QGles2CommandBuffer, QRhiGraphicsPipeline, QRhiComputePipeline,
      QRhiShaderResourceBindings, object, int,
  )
  @overload(
      QGles2CommandBuffer, QRhiGraphicsPipeline, QRhiComputePipeline,
      NoneType, object, int,
  )
  @overload(
      QGles2CommandBuffer, QRhiGraphicsPipeline, NoneType,
      QRhiShaderResourceBindings, object, int,
  )
  @overload(
      QGles2CommandBuffer, QRhiGraphicsPipeline, NoneType, NoneType, object,
      int,
  )
  @overload(
      QGles2CommandBuffer, NoneType, QRhiComputePipeline,
      QRhiShaderResourceBindings, object, int,
  )
  @overload(
      QGles2CommandBuffer, NoneType, QRhiComputePipeline, NoneType, object,
      int,
  )
  @overload(
      QGles2CommandBuffer, NoneType, NoneType, QRhiShaderResourceBindings,
      object, int,
  )
  @overload(QGles2CommandBuffer, NoneType, NoneType, NoneType, object, int)
  @overload(
      NoneType, QRhiGraphicsPipeline, QRhiComputePipeline,
      QRhiShaderResourceBindings, object, int,
  )
  @overload(
      NoneType, QRhiGraphicsPipeline, QRhiComputePipeline, NoneType, object,
      int,
  )
  @overload(
      NoneType, QRhiGraphicsPipeline, NoneType, QRhiShaderResourceBindings,
      object, int,
  )
  @overload(NoneType, QRhiGraphicsPipeline, NoneType, NoneType, object, int)
  @overload(
      NoneType, NoneType, QRhiComputePipeline, QRhiShaderResourceBindings,
      object, int,
  )
  @overload(NoneType, NoneType, QRhiComputePipeline, NoneType, object, int)
  @overload(
      NoneType, NoneType, NoneType, QRhiShaderResourceBindings, object, int,
  )
  @overload(NoneType, NoneType, NoneType, NoneType, object, int)
  def bindShaderResources(
      self,
      cbD: Optional[QGles2CommandBuffer],
      maybeGraphicsPs: Optional[QRhiGraphicsPipeline],
      maybeComputePs: Optional[QRhiComputePipeline],
      srb: Optional[QRhiShaderResourceBindings],
      dynOfsPairs: object,
      dynOfsCount: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::bindShaderResources(QGles2CommandBuffer *cbD,
    QRhiGraphicsPipeline *maybeGraphicsPs, QRhiComputePipeline
    *maybeComputePs, QRhiShaderResourceBindings *srb, const uint
    *dynOfsPairs, int dynOfsCount)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#bindShaderResources

    Parameters
    ----------

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    maybeGraphicsPs : Optional[QRhiGraphicsPipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    maybeComputePs : Optional[QRhiComputePipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    srb : Optional[QRhiShaderResourceBindings]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dynOfsPairs : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    dynOfsCount : int
      Passed on as it is.
    """
    #  void QRhiGles2::bindShaderResources(QGles2CommandBuffer *cbD,
    #      QRhiGraphicsPipeline *maybeGraphicsPs, QRhiComputePipeline
    #      *maybeComputePs, QRhiShaderResourceBindings *srb, const uint
    #      *dynOfsPairs, int dynOfsCount)
    dynOfsPairs = self._memoryOf(dynOfsPairs, ctypes.c_uint, False)
    self.uglySide.call(
        'ritual_ZN9QRhiGles219bindShaderResourcesEP19QGles2CommandBufferP20'
        'QRhiGraphicsPipelineP19QRhiComputePipelineP26QRhiShaderResourceBin'
        'dingsPKji',
        self._addressOf(cbD), self._addressOf(maybeGraphicsPs),
        self._addressOf(maybeComputePs), self._addressOf(srb),
        dynOfsPairs[0], dynOfsCount,
    )

  @overload(QRhiRenderTarget, QGles2CommandBuffer)
  @overload(QRhiRenderTarget, NoneType)
  @overload(NoneType, QGles2CommandBuffer)
  @overload(NoneType, NoneType)
  def enqueueBindFramebuffer(
      self,
      rt: Optional[QRhiRenderTarget],
      cbD: Optional[QGles2CommandBuffer],
  ) -> Tuple[Optional[QGles2RenderTargetData], bool, bool]:
    """
    Calls Qt's 'QGles2RenderTargetData
    *QRhiGles2::enqueueBindFramebuffer(QRhiRenderTarget *rt,
    QGles2CommandBuffer *cbD, bool *wantsColorClear, bool *wantsDsClear)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#enqueueBindFramebuffer

    Parameters
    ----------

    rt : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Tuple[Optional[QGles2RenderTargetData], bool, bool]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'wantsColorClear' and 'wantsDsClear'.
    """
    #  QGles2RenderTargetData
    #      *QRhiGles2::enqueueBindFramebuffer(QRhiRenderTarget *rt,
    #      QGles2CommandBuffer *cbD, bool *wantsColorClear, bool
    #      *wantsDsClear)
    wantsColorClear = ctypes.c_bool()
    wantsDsClear = ctypes.c_bool()
    address = self.uglySide.call(
        'ritual_ZN9QRhiGles222enqueueBindFramebufferEP16QRhiRenderTargetP19'
        'QGles2CommandBufferPbS4_',
        self._addressOf(rt), self._addressOf(cbD),
        ctypes.addressof(wantsColorClear), ctypes.addressof(wantsDsClear),
    )
    from . import QGles2RenderTargetData
    given = QGles2RenderTargetData._cuteAt(address)
    return given, wantsColorClear.value, wantsDsClear.value

  @overload(QGles2CommandBuffer)
  @overload(NoneType)
  def enqueueBarriersForPass(
      self,
      cbD: Optional[QGles2CommandBuffer],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::enqueueBarriersForPass(QGles2CommandBuffer
    *cbD)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#enqueueBarriersForPass

    Parameters
    ----------

    cbD : Optional[QGles2CommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiGles2::enqueueBarriersForPass(QGles2CommandBuffer *cbD)
    self.uglySide.call(
        'ritual_ZN9QRhiGles222enqueueBarriersForPassEP19QGles2CommandBuffer',
        self._addressOf(cbD),
    )

  @overload(QRhiShaderStage, QShaderVersion, QShaderVersion)
  @overload(QRhiShaderStage, QShaderVersion, NoneType)
  @overload(QRhiShaderStage, NoneType, QShaderVersion)
  @overload(QRhiShaderStage, NoneType, NoneType)
  def shaderSource(
      self,
      shaderStage: QRhiShaderStage,
      shaderVersion: Optional[QShaderVersion],
      commonVersion: Optional[QShaderVersion],
  ) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhiGles2::shaderSource(const QRhiShaderStage
    &shaderStage, QShaderVersion *shaderVersion,
    std::optional<QShaderVersion> commonVersion)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#shaderSource

    Parameters
    ----------

    shaderStage : QRhiShaderStage
      Passed on as a value: Qt reads the C++ QRhiShaderStage, which stays
      Python's own.

    shaderVersion : Optional[QShaderVersion]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    commonVersion : Optional[QShaderVersion]
      Passed on as a value: Qt reads the C++ QShaderVersion, which stays
      Python's own. None is passed on as no value.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRhiGles2::shaderSource(const QRhiShaderStage &shaderStage,
    #      QShaderVersion *shaderVersion, std::optional<QShaderVersion>
    #      commonVersion)
    address = self.uglySide.call(
        'ritual_ZN9QRhiGles212shaderSourceERK15QRhiShaderStageP14QShaderVer'
        'sionSt8optionalIS3_E',
        self._valueOf(shaderStage), self._addressOf(shaderVersion), None if
        commonVersion is None else self._valueOf(commonVersion),
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(int, QRhiShaderStage, QShaderVersion, QShaderVersion)
  @overload(int, QRhiShaderStage, QShaderVersion, NoneType)
  @overload(int, QRhiShaderStage, NoneType, QShaderVersion)
  @overload(int, QRhiShaderStage, NoneType, NoneType)
  def compileShader(
      self,
      program: int,
      shaderStage: QRhiShaderStage,
      shaderVersion: Optional[QShaderVersion],
      commonVersion: Optional[QShaderVersion],
  ) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::compileShader(GLuint program, const
    QRhiShaderStage &shaderStage, QShaderVersion *shaderVersion,
    std::optional<QShaderVersion> commonVersion)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#compileShader

    Parameters
    ----------

    program : int
      Passed on as it is.

    shaderStage : QRhiShaderStage
      Passed on as a value: Qt reads the C++ QRhiShaderStage, which stays
      Python's own.

    shaderVersion : Optional[QShaderVersion]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    commonVersion : Optional[QShaderVersion]
      Passed on as a value: Qt reads the C++ QShaderVersion, which stays
      Python's own. None is passed on as no value.
    """
    #  bool QRhiGles2::compileShader(GLuint program, const QRhiShaderStage
    #      &shaderStage, QShaderVersion *shaderVersion,
    #      std::optional<QShaderVersion> commonVersion)
    return self.uglySide.call(
        'ritual_ZN9QRhiGles213compileShaderEjRK15QRhiShaderStageP14QShaderV'
        'ersionSt8optionalIS3_E',
        program, self._valueOf(shaderStage), self._addressOf(shaderVersion),
        None if commonVersion is None else self._valueOf(commonVersion),
    )

  @overload(int)
  def linkProgram(self, program: int) -> bool:
    """
    Calls Qt's 'bool QRhiGles2::linkProgram(GLuint program)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#linkProgram

    Parameters
    ----------

    program : int
      Passed on as it is.
    """
    #  bool QRhiGles2::linkProgram(GLuint program)
    return self.uglySide.call('ritual_ZN9QRhiGles211linkProgramEj', program)

  @overload(
      QShaderDescription.BlockVariable, QByteArray, int, int, int, int, int,
  )
  @overload(
      QShaderDescription.BlockVariable, QByteArray, int, int, int, int,
      NoneType,
  )
  @overload(
      QShaderDescription.BlockVariable, QByteArray, int, int, int, NoneType,
      int,
  )
  @overload(
      QShaderDescription.BlockVariable, QByteArray, int, int, int, NoneType,
      NoneType,
  )
  def registerUniformIfActive(
      self,
      var: QShaderDescription.BlockVariable,
      namePrefix: QByteArray,
      binding: int,
      baseOffset: int,
      program: int,
      activeUniformLocations: Optional[int],
      dst: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::registerUniformIfActive(const
    QShaderDescription::BlockVariable &var, const QByteArray &namePrefix, int
    binding, int baseOffset, GLuint program, ActiveUniformLocationTracker
    *activeUniformLocations, QGles2UniformDescriptionVector *dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#registerUniformIfActive

    Parameters
    ----------

    var : QShaderDescription.BlockVariable
      Passed on as a value: Qt reads the C++
      QShaderDescription::BlockVariable, which stays Python's own.

    namePrefix : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    binding : int
      Passed on as it is.

    baseOffset : int
      Passed on as it is.

    program : int
      Passed on as it is.

    activeUniformLocations : Optional[int]
      The address of a 'QRhiGles2::ActiveUniformLocationTracker', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    dst : Optional[int]
      The address of a 'QGles2UniformDescriptionVector', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QRhiGles2::registerUniformIfActive(const
    #      QShaderDescription::BlockVariable &var, const QByteArray
    #      &namePrefix, int binding, int baseOffset, GLuint program,
    #      ActiveUniformLocationTracker *activeUniformLocations,
    #      QGles2UniformDescriptionVector *dst)
    self.uglySide.call(
        'ritual_ZN9QRhiGles223registerUniformIfActiveERKN18QShaderDescripti'
        'on13BlockVariableERK10QByteArrayiijP17QDuplicateTrackerIiLm32EEP15'
        'QVarLengthArrayI24QGles2UniformDescriptionLx8EE',
        self._valueOf(var), self._valueOf(namePrefix), binding, baseOffset,
        program, activeUniformLocations, dst,
    )

  @overload(int, QShaderDescription.UniformBlock, int, int)
  @overload(int, QShaderDescription.UniformBlock, int, NoneType)
  @overload(int, QShaderDescription.UniformBlock, NoneType, int)
  @overload(int, QShaderDescription.UniformBlock, NoneType, NoneType)
  def gatherUniforms(
      self,
      program: int,
      ub: QShaderDescription.UniformBlock,
      activeUniformLocations: Optional[int],
      dst: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::gatherUniforms(GLuint program, const
    QShaderDescription::UniformBlock &ub, ActiveUniformLocationTracker
    *activeUniformLocations, QGles2UniformDescriptionVector *dst)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#gatherUniforms

    Parameters
    ----------

    program : int
      Passed on as it is.

    ub : QShaderDescription.UniformBlock
      Passed on as a value: Qt reads the C++
      QShaderDescription::UniformBlock, which stays Python's own.

    activeUniformLocations : Optional[int]
      The address of a 'QRhiGles2::ActiveUniformLocationTracker', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    dst : Optional[int]
      The address of a 'QGles2UniformDescriptionVector', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QRhiGles2::gatherUniforms(GLuint program, const
    #      QShaderDescription::UniformBlock &ub, ActiveUniformLocationTracker
    #      *activeUniformLocations, QGles2UniformDescriptionVector *dst)
    self.uglySide.call(
        'ritual_ZN9QRhiGles214gatherUniformsEjRKN18QShaderDescription12Unif'
        'ormBlockEP17QDuplicateTrackerIiLm32EEP15QVarLengthArrayI24QGles2Un'
        'iformDescriptionLx8EE',
        program, self._valueOf(ub), activeUniformLocations, dst,
    )

  @overload(int, QShaderDescription.InOutVariable, int)
  @overload(int, QShaderDescription.InOutVariable, NoneType)
  def gatherSamplers(
      self,
      program: int,
      v: QShaderDescription.InOutVariable,
      dst: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::gatherSamplers(GLuint program, const
    QShaderDescription::InOutVariable &v, QGles2SamplerDescriptionVector
    *dst)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhigles2.html#gatherSamplers

    Parameters
    ----------

    program : int
      Passed on as it is.

    v : QShaderDescription.InOutVariable
      Passed on as a value: Qt reads the C++
      QShaderDescription::InOutVariable, which stays Python's own.

    dst : Optional[int]
      The address of a 'QGles2SamplerDescriptionVector', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QRhiGles2::gatherSamplers(GLuint program, const
    #      QShaderDescription::InOutVariable &v,
    #      QGles2SamplerDescriptionVector *dst)
    self.uglySide.call(
        'ritual_ZN9QRhiGles214gatherSamplersEjRKN18QShaderDescription13InOu'
        'tVariableEP15QVarLengthArrayI24QGles2SamplerDescriptionLx4EE',
        program, self._valueOf(v), dst,
    )

  @overload(int, QShader.SeparateToCombinedImageSamplerMapping, int)
  @overload(int, QShader.SeparateToCombinedImageSamplerMapping, NoneType)
  def gatherGeneratedSamplers(
      self,
      program: int,
      mapping: QShader.SeparateToCombinedImageSamplerMapping,
      dst: Optional[int],
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::gatherGeneratedSamplers(GLuint program, const
    QShader::SeparateToCombinedImageSamplerMapping &mapping,
    QGles2SamplerDescriptionVector *dst)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#gatherGeneratedSamplers

    Parameters
    ----------

    program : int
      Passed on as it is.

    mapping : QShader.SeparateToCombinedImageSamplerMapping
      Passed on as a value: Qt reads the C++
      QShader::SeparateToCombinedImageSamplerMapping, which stays Python's
      own.

    dst : Optional[int]
      The address of a 'QGles2SamplerDescriptionVector', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QRhiGles2::gatherGeneratedSamplers(GLuint program, const
    #      QShader::SeparateToCombinedImageSamplerMapping &mapping,
    #      QGles2SamplerDescriptionVector *dst)
    self.uglySide.call(
        'ritual_ZN9QRhiGles223gatherGeneratedSamplersEjRKN7QShader37Separat'
        'eToCombinedImageSamplerMappingEP15QVarLengthArrayI24QGles2SamplerD'
        'escriptionLx4EE',
        program, self._valueOf(mapping), dst,
    )

  @overload(QShaderDescription, QShaderDescription)
  def sanityCheckVertexFragmentInterface(
      self,
      vsDesc: QShaderDescription,
      fsDesc: QShaderDescription,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::sanityCheckVertexFragmentInterface(const
    QShaderDescription &vsDesc, const QShaderDescription &fsDesc)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#sanityCheckVertexFragmentInterface

    Parameters
    ----------

    vsDesc : QShaderDescription
      Passed on as a value: Qt reads the C++ QShaderDescription, which stays
      Python's own.

    fsDesc : QShaderDescription
      Passed on as a value: Qt reads the C++ QShaderDescription, which stays
      Python's own.
    """
    #  void QRhiGles2::sanityCheckVertexFragmentInterface(const
    #      QShaderDescription &vsDesc, const QShaderDescription &fsDesc)
    self.uglySide.call(
        'ritual_ZN9QRhiGles234sanityCheckVertexFragmentInterfaceERK18QShade'
        'rDescriptionS2_',
        self._valueOf(vsDesc), self._valueOf(fsDesc),
    )

  @overload(int, QByteArray)
  @overload(int, QByteArray, bool)
  def trySaveToPipelineCache(
      self,
      program: int,
      cacheKey: QByteArray,
      force: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QRhiGles2::trySaveToPipelineCache(GLuint program, const
    QByteArray &cacheKey, bool force)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhigles2.html#trySaveToPipelineCache

    Parameters
    ----------

    program : int
      Passed on as it is.

    cacheKey : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    force : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QRhiGles2::trySaveToPipelineCache(GLuint program, const
    #      QByteArray &cacheKey, bool force)
    self.uglySide.call(
        'ritual_ZN9QRhiGles222trySaveToPipelineCacheEjRK10QByteArrayb',
        program, self._valueOf(cacheKey), force,
    )

  @staticmethod
  def tryLoadFromDiskOrPipelineCache(*__, **_) -> Never:
    """
    - Qt's 'ProgramCacheResult
      QRhiGles2::tryLoadFromDiskOrPipelineCache(const QList<QRhiShaderStage>
      &stages, GLuint program, const
      QVector<QShaderDescription::InOutVariable> &inputVars, QByteArray
      *cacheKey, std::optional<QShaderVersion> commonVersion)': cannot be
      called and cannot be called through the meta-object and cannot be
      copied: no header file has its code, Qt's source does not mark it or
      its class for use from outside Qt or writes it 'inline' or nowhere, and
      it is no signal, slot or invokable function giving back nothing, of a
      class built on QObject, and Qt's source has no code for it that could
      be told from the rest.
    - Qt's 'ProgramCacheResult
      QRhiGles2::tryLoadFromDiskOrPipelineCache(const QRhiShaderStage
      *stages, int stageCount, GLuint program, const
      QVector<QShaderDescription::InOutVariable> &inputVars, QByteArray
      *cacheKey, std::optional<QShaderVersion> commonVersion)': Qt's library
      has no name for it, and its code in Qt's source does not compile apart
      from its file: use of undeclared identifier 'qrhi_programBinaryCache'.
    """
    raise NotImplementedError(
        "'QRhiGles2.tryLoadFromDiskOrPipelineCache' has no cute function "
        "yet. Qt's 'ProgramCacheResult "
        "QRhiGles2::tryLoadFromDiskOrPipelineCache(const "
        "QList<QRhiShaderStage> &stages, GLuint program, const "
        "QVector<QShaderDescription::InOutVariable> &inputVars, QByteArray "
        "*cacheKey, std::optional<QShaderVersion> commonVersion)': cannot "
        "be called and cannot be called through the meta-object and cannot "
        "be copied: no header file has its code, Qt's source does not mark "
        "it or its class for use from outside Qt or writes it 'inline' or "
        "nowhere, and it is no signal, slot or invokable function giving "
        "back nothing, of a class built on QObject, and Qt's source has no "
        "code for it that could be told from the rest. Qt's "
        "'ProgramCacheResult "
        "QRhiGles2::tryLoadFromDiskOrPipelineCache(const QRhiShaderStage "
        "*stages, int stageCount, GLuint program, const "
        "QVector<QShaderDescription::InOutVariable> &inputVars, QByteArray "
        "*cacheKey, std::optional<QShaderVersion> commonVersion)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qrhi_programBinaryCache'.")

  @staticmethod
  def trySaveToDiskCache(*__, **_) -> Never:
    """
    Qt's 'void QRhiGles2::trySaveToDiskCache(GLuint program, const QByteArray
    &cacheKey)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'qrhi_programBinaryCache'.
    """
    raise NotImplementedError(
        "'QRhiGles2.trySaveToDiskCache' has no cute function yet. Qt's "
        "'void QRhiGles2::trySaveToDiskCache(GLuint program, const "
        "QByteArray &cacheKey)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'qrhi_programBinaryCache'.")
