"""
QRhi binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-14, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhi in 'rhi/qrhi.h', a folder
#  of headers ClassGenerator writes no class file for.
from __future__ import annotations

import ctypes
import itertools
from collections.abc import Callable
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals, Ugly
from ..QtCore import QByteArray, QSize
from . import QRhiAdapter, QRhiBuffer, QRhiInitParams, QRhiNativeHandles
from . import QRhiRenderBuffer, QRhiSampler, QRhiTexture
from . import QRhiTextureRenderTarget, QRhiTextureRenderTargetDescription

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterator, List, Optional, Tuple

  from ..QtCore import QList, QThread
  from . import QMatrix4x4, QRhiCommandBuffer, QRhiComputePipeline
  from . import QRhiDriverInfo, QRhiGraphicsPipeline
  from . import QRhiResourceUpdateBatch, QRhiShaderResourceBindings
  from . import QRhiShadingRateMap, QRhiStats, QRhiSwapChainProxyData

#  The cute classes this file names and is not built on. Each is brought
#  in by the program that uses it, and a signature naming it waits until
#  then; see 'WAIT'.
QRhiSwapChain = WAIT['QRhiSwapChain']
QRhiVulkanQueueSubmitParams = WAIT['QRhiVulkanQueueSubmitParams']
QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object.
NoneType = type(None)


class QRhi(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhi: Qt's rendering layer, which draws by
  Vulkan, Metal, Direct 3D or OpenGL, whichever the computer has.

  An eldritch class: a program cannot make one by calling the class. Qt
  hands them out, as 'QQuickWindow::rhi()' and to a function it calls, as
  'QSGTexture.commitTextureOperations'. 'QRhi.create' is Qt's own way of
  making one: see 'QRhiVulkanInitParams', 'QRhiGles2InitParams' (OpenGL),
  'QRhiD3D11InitParams', 'QRhiD3D12InitParams' and 'QRhiMetalInitParams' for
  what each is made with. One of the Null backend draws nothing and needs
  no graphics card: 'QRhi.create(QRhi.Implementation.Null, None)'. Python
  removes a QRhi that 'create' made when its cute object goes, and never
  one Qt handed out. As Qt removes that, all that was asked of it ends with
  it: every use of the cute QRhi, of a texture or a pipeline of it and of a
  QSSGRhiContext made for it raises 'RuntimeError' from then on.

  What exists
  -----------

  'create', 'probe', 'enumerateAdapters', 'nativeHandles',
  'setQueueSubmitParams', 'backend', 'backendName', 'driverInfo',
  'statistics', 'thread', 'newBuffer',
  'newRenderBuffer', 'newTexture', 'newTextureArray',
  'newSampler', 'newShaderResourceBindings', 'newGraphicsPipeline',
  'newComputePipeline',
  'newShadingRateMap', 'newTextureRenderTarget', 'newSwapChain',
  'nextResourceUpdateBatch', 'beginFrame', 'endFrame',
  'beginOffscreenFrame', 'endOffscreenFrame',
  'isRecordingFrame', 'currentFrameSlot', 'finish',
  'supportedSampleCounts', 'supportedShadingRates', 'ubufAlignment',
  'ubufAligned', 'mipLevelsForSize', 'sizeForMipLevel', 'isYUpInFramebuffer',
  'isYUpInNDC', 'isClipDepthZeroToOne', 'clipSpaceCorrMatrix',
  'isTextureFormatSupported', 'isFeatureSupported', 'resourceLimit',
  'makeThreadLocalNativeContextCurrent', 'releaseCachedResources',
  'isDeviceLost', 'pipelineCacheData', 'setPipelineCacheData',
  'updateSwapChainProxyData', 'addCleanupCallback',
  'removeCleanupCallback', the constant 'MAX_MIP_LEVELS', and the enums
  'Implementation', 'Flag', 'FrameOpResult', 'Feature', 'BeginFrameFlag',
  'EndFrameFlag' and 'ResourceLimit'. With 'beginFrame' a program draws
  into a window, see 'QRhiSwapChain'; with 'beginOffscreenFrame' into a
  texture with no window at all, see 'QRhiTextureRenderTarget', or has the
  graphics card calculate, see 'QRhiComputePipeline'.

  Every function of Qt's QRhi is here.
  """

  class Implementation(CuteNum):
    """
    The enum 'QRhi::Implementation' of Qt, with the 6 names Qt gives in
    it.
    """

    Null = Kee[int](0)
    Vulkan = Kee[int](1)
    OpenGLES2 = Kee[int](2)
    D3D11 = Kee[int](3)
    Metal = Kee[int](4)
    D3D12 = Kee[int](5)

  class Flag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhi::Flag' of Qt, with the 5 names Qt gives in it. Qt
    names the type of its combinations 'QRhi::Flags'.
    """

    EnableDebugMarkers = 0x1
    PreferSoftwareRenderer = 0x2
    EnablePipelineCacheDataSave = 0x4
    EnableTimestamps = 0x8
    SuppressSmokeTestWarnings = 0x10

  Flags = Flag

  class FrameOpResult(CuteNum):
    """
    The enum 'QRhi::FrameOpResult' of Qt, with the 4 names Qt gives in it.
    """

    FrameOpSuccess = Kee[int](0)
    FrameOpError = Kee[int](1)
    FrameOpSwapChainOutOfDate = Kee[int](2)
    FrameOpDeviceLost = Kee[int](3)

  class Feature(CuteNum):
    """
    The enum 'QRhi::Feature' of Qt, with the 53 names Qt gives in it.
    """

    MultisampleTexture = Kee[int](1)
    MultisampleRenderBuffer = Kee[int](2)
    DebugMarkers = Kee[int](3)
    Timestamps = Kee[int](4)
    Instancing = Kee[int](5)
    CustomInstanceStepRate = Kee[int](6)
    PrimitiveRestart = Kee[int](7)
    NonDynamicUniformBuffers = Kee[int](8)
    NonFourAlignedEffectiveIndexBufferOffset = Kee[int](9)
    NPOTTextureRepeat = Kee[int](10)
    RedOrAlpha8IsRed = Kee[int](11)
    ElementIndexUint = Kee[int](12)
    Compute = Kee[int](13)
    WideLines = Kee[int](14)
    VertexShaderPointSize = Kee[int](15)
    BaseVertex = Kee[int](16)
    BaseInstance = Kee[int](17)
    TriangleFanTopology = Kee[int](18)
    ReadBackNonUniformBuffer = Kee[int](19)
    ReadBackNonBaseMipLevel = Kee[int](20)
    TexelFetch = Kee[int](21)
    RenderToNonBaseMipLevel = Kee[int](22)
    IntAttributes = Kee[int](23)
    ScreenSpaceDerivatives = Kee[int](24)
    ReadBackAnyTextureFormat = Kee[int](25)
    PipelineCacheDataLoadSave = Kee[int](26)
    ImageDataStride = Kee[int](27)
    RenderBufferImport = Kee[int](28)
    ThreeDimensionalTextures = Kee[int](29)
    RenderTo3DTextureSlice = Kee[int](30)
    TextureArrays = Kee[int](31)
    Tessellation = Kee[int](32)
    GeometryShader = Kee[int](33)
    TextureArrayRange = Kee[int](34)
    NonFillPolygonMode = Kee[int](35)
    OneDimensionalTextures = Kee[int](36)
    OneDimensionalTextureMipmaps = Kee[int](37)
    HalfAttributes = Kee[int](38)
    RenderToOneDimensionalTexture = Kee[int](39)
    ThreeDimensionalTextureMipmaps = Kee[int](40)
    MultiView = Kee[int](41)
    TextureViewFormat = Kee[int](42)
    ResolveDepthStencil = Kee[int](43)
    VariableRateShading = Kee[int](44)
    VariableRateShadingMap = Kee[int](45)
    VariableRateShadingMapWithTexture = Kee[int](46)
    PerRenderTargetBlending = Kee[int](47)
    SampleVariables = Kee[int](48)
    InstanceIndexIncludesBaseInstance = Kee[int](49)
    DepthClamp = Kee[int](50)
    DrawIndirect = Kee[int](51)
    DrawIndirectMulti = Kee[int](52)
    ShaderDrawParameters = Kee[int](53)

  class BeginFrameFlag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhi::BeginFrameFlag' of Qt. Qt gives no name in it so
    far, so its one value is 'NULL', no flag. Qt names the type of its
    combinations 'QRhi::BeginFrameFlags'.
    """

  BeginFrameFlags = BeginFrameFlag

  class EndFrameFlag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QRhi::EndFrameFlag' of Qt, with the 1 name Qt gives in
    it. Qt names the type of its combinations 'QRhi::EndFrameFlags'.
    """

    SkipPresent = 0x1

  EndFrameFlags = EndFrameFlag

  class ResourceLimit(CuteNum):
    """
    The enum 'QRhi::ResourceLimit' of Qt, with the 15 names Qt gives in
    it.
    """

    TextureSizeMin = Kee[int](1)
    TextureSizeMax = Kee[int](2)
    MaxColorAttachments = Kee[int](3)
    FramesInFlight = Kee[int](4)
    MaxAsyncReadbackFrames = Kee[int](5)
    MaxThreadGroupsPerDimension = Kee[int](6)
    MaxThreadsPerThreadGroup = Kee[int](7)
    MaxThreadGroupX = Kee[int](8)
    MaxThreadGroupY = Kee[int](9)
    MaxThreadGroupZ = Kee[int](10)
    TextureArraySizeMax = Kee[int](11)
    MaxUniformBufferRange = Kee[int](12)
    MaxVertexInputs = Kee[int](13)
    MaxVertexOutputs = Kee[int](14)
    ShadingRateImageTileSize = Kee[int](15)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhi'

  #  A program may use a QRhi and may not make one by calling the class:
  #  Qt's constructor of it is closed, and 'QRhi.create' is Qt's way. So
  #  calling the class raises 'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt's 'static constexpr int QRhi::MAX_MIP_LEVELS'.
  MAX_MIP_LEVELS = 16

  #  Fallback Variables

  #  Private Variables
  #  Whether the QRhi made the OpenGL context it draws with itself, and
  #  'create' made the QRhi: the context then goes with it, so its cute
  #  object keeps this one alive; see 'QRhiGles2NativeHandles'.
  __own_context__: bool = False

  #  The Ugly of each QSSGRhiContext of the program that gave a texture or a
  #  sampler: held here, as others name those by their addresses alone, and
  #  removed before the QRhi. See '_keepContext'.
  __kept_contexts__: Optional[List[Any]] = None
  #  The same for each QRhi of Qt's own, by its address, as Qt goes on with
  #  one whose cute object is gone.
  __contexts_by_rhi__: Dict[int, List[Any]] = dict()
  #  Whether Qt tells of the end of the QRhi by now; see '_watch'.
  __end_watched__: bool = False
  #  What is said of the end, where a function of the program brought it.
  __end_reason__: Optional[str] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def backend(self) -> Implementation:
    """Calls Qt's 'Implementation QRhi::backend() const'."""
    #  Implementation QRhi::backend() const
    return QRhi.Implementation(self.uglySide.call(
        'ritual_cute_rhi_backend',
    ))

  def driverInfo(self) -> QRhiDriverInfo:
    """
    Calls Qt's 'QRhiDriverInfo QRhi::driverInfo() const': which graphics
    card this QRhi draws with.

    Returns
    -------

    QRhiDriverInfo
      A new cute QRhiDriverInfo around the copy Qt gave back. Python owns
      it.
    """
    #  QRhiDriverInfo QRhi::driverInfo() const
    address = self.uglySide.call('ritual_cute_rhi_get_driver_info')
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteOwning(address)

  def statistics(self) -> QRhiStats:
    """
    Calls Qt's 'QRhiStats QRhi::statistics() const': how long Qt took to
    make the pipelines of this QRhi, and how much memory its buffers and
    textures take, where the graphics API tells.

    Returns
    -------

    QRhiStats
      A new cute QRhiStats around the copy Qt gave back, as of now. Python
      owns it.
    """
    #  QRhiStats QRhi::statistics() const
    address = self.uglySide.call('ritual_cute_rhi_statistics')
    from . import QRhiStats
    return QRhiStats._cuteOwning(address)

  def nativeHandles(self) -> QRhiNativeHandles:
    """
    Calls Qt's 'const QRhiNativeHandles *QRhi::nativeHandles()': what this
    QRhi draws with, as the graphics API itself knows it. With OpenGL,
    'rhi.nativeHandles().context' is the OpenGL context; with every other,
    'rhi.nativeHandles().dev' is the device.

    Returns
    -------

    QRhiNativeHandles
      Of the class of this QRhi's graphics API: a cute
      QRhiVulkanNativeHandles, QRhiGles2NativeHandles,
      QRhiD3D11NativeHandles, QRhiD3D12NativeHandles or
      QRhiMetalNativeHandles; with the Null backend a
      QRhiNullNativeHandles. It stands for the struct inside this QRhi,
      keeps this cute object alive while it is held, and is for reading
      alone, as in C++.
    """
    #  const QRhiNativeHandles *QRhi::nativeHandles()
    _, handlesClass, _ = QRhi._structsOf(self.backend())
    address = self.uglySide.call('ritual_cute_rhi_get_native_handles')
    return handlesClass._cuteInside(address, self)

  def thread(self) -> Optional[QThread]:
    """
    Calls Qt's 'QThread *QRhi::thread() const'.

    Returns
    -------

    Optional[QThread]
      The cute QThread standing for the thread the QRhi was made on, or
      None.
    """
    #  QThread *QRhi::thread() const
    address = self.uglySide.call('ritual_cute_rhi_thread')
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  def isRecordingFrame(self) -> bool:
    """Calls Qt's 'bool QRhi::isRecordingFrame() const'."""
    #  bool QRhi::isRecordingFrame() const
    return self.uglySide.call('ritual_cute_rhi_is_recording_frame')

  def currentFrameSlot(self) -> int:
    """Calls Qt's 'int QRhi::currentFrameSlot() const'."""
    #  int QRhi::currentFrameSlot() const
    return self.uglySide.call('ritual_cute_rhi_current_frame_slot')

  def ubufAlignment(self) -> int:
    """Calls Qt's 'int QRhi::ubufAlignment() const'."""
    #  int QRhi::ubufAlignment() const
    return self.uglySide.call('ritual_cute_rhi_ubuf_alignment')

  def isYUpInFramebuffer(self) -> bool:
    """Calls Qt's 'bool QRhi::isYUpInFramebuffer() const'."""
    #  bool QRhi::isYUpInFramebuffer() const
    return self.uglySide.call('ritual_cute_rhi_is_y_up_in_framebuffer')

  def isYUpInNDC(self) -> bool:
    """Calls Qt's 'bool QRhi::isYUpInNDC() const'."""
    #  bool QRhi::isYUpInNDC() const
    return self.uglySide.call('ritual_cute_rhi_is_y_up_in_ndc')

  def isClipDepthZeroToOne(self) -> bool:
    """Calls Qt's 'bool QRhi::isClipDepthZeroToOne() const'."""
    #  bool QRhi::isClipDepthZeroToOne() const
    return self.uglySide.call('ritual_cute_rhi_is_clip_depth_zero_to_one')

  def isDeviceLost(self) -> bool:
    """Calls Qt's 'bool QRhi::isDeviceLost() const'."""
    #  bool QRhi::isDeviceLost() const
    return self.uglySide.call('ritual_cute_rhi_is_device_lost')

  def supportedSampleCounts(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QRhi::supportedSampleCounts() const'.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QRhi::supportedSampleCounts() const
    address = self.uglySide.call('ritual_cute_rhi_supported_sample_counts')
    from ..QtCore import QList
    return QList[int]._cuteOwning(address)

  def clipSpaceCorrMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QRhi::clipSpaceCorrMatrix() const'.

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QRhi::clipSpaceCorrMatrix() const
    address = self.uglySide.call('ritual_cute_rhi_clip_space_corr_matrix')
    from . import QMatrix4x4
    return QMatrix4x4._cuteOwning(address)

  def pipelineCacheData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhi::pipelineCacheData()'.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRhi::pipelineCacheData()
    address = self.uglySide.call('ritual_cute_rhi_pipeline_cache_data')
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray)
  def setPipelineCacheData(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QRhi::setPipelineCacheData(const QByteArray &data)'.

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own.
    """
    #  void QRhi::setPipelineCacheData(const QByteArray &data)
    self.uglySide.call(
        'ritual_cute_rhi_set_pipeline_cache_data', self._valueOf(data))

  @overload(QRhiVulkanQueueSubmitParams)
  @overload(NoneType)
  def setQueueSubmitParams(
      self, params: Optional[QRhiVulkanQueueSubmitParams]) -> None:
    """
    Calls Qt's 'void QRhi::setQueueSubmitParams(QRhiNativeHandles
    *params)': says what the next work handed to the graphics card waits
    for and signals, for a program that has it do work of its own. The next
    'endFrame', 'endOffscreenFrame' or 'finish' heeds it, and none after
    that. Only Vulkan knows of it: with every other graphics API Qt does
    nothing here.

    Parameters
    ----------

    params : Optional[QRhiVulkanQueueSubmitParams]
      Passed on as the address of its C++ object, which Qt reads before it
      returns and never again: it stays Python's own. With None Qt does
      nothing; what was set before goes when one with no semaphores is set.
    """
    #  void QRhi::setQueueSubmitParams(QRhiNativeHandles *params)
    self.uglySide.call(
        'ritual_cute_rhi_set_queue_submit_params',
        self._lentAddressOf(params))

  def _keepContext(self, ugly: Any) -> None:
    """
    Holds the C++ object of a QSSGRhiContext of the program until this QRhi
    goes, before which it is removed. A QRhi 'create' made goes with this
    cute object, which holds it. Qt removes one of its own, as that of a
    window, whether the program still names it or not: it is held by the
    address of that one, and let go of by '_endAt'.

    Parameters
    ----------

    ugly : Ugly
      That of the context, or of what the context is a part of.
    """
    if self.uglySide.isOwned():
      kept = self.__kept_contexts__
      if kept is None:
        self.__kept_contexts__ = kept = []
    else:
      self._watch(True)
      kept = QRhi.__contexts_by_rhi__.setdefault(
          self.uglySide.getAddress(), [])
    if not any(one is ugly for one in kept):
      kept.append(ugly)

  def _noteContext(self, context: Any) -> None:
    """Notes a context a program made for this QRhi, as a QSSGRhiContext: it
    ends with the QRhi, and so does what it gives. Python owns its C++
    object, which is removed before the QRhi; see '_endAt'."""
    context.__members_read__ = []
    self._noteMember(context)

  def _startStanding(self) -> None:
    """What this QRhi gives ends with it; see '_watch'."""
    self.__members_read__ = []
    self._watch()

  def _watch(self, anyThread: bool = False) -> bool:
    """
    Has Qt tell of the end of this QRhi, by a cleanup function of its own
    that runs after all others; see '_endAt'. Asked again it does nothing.

    Parameters
    ----------

    anyThread : bool
      Whether to do so on another thread than that of the QRhi as well,
      where Qt may be adding a cleanup function of its own at the same time:
      only as the program adds one there itself.

    Returns
    -------

    bool
      False on another thread, where nothing was done.
    """
    if not self.__end_watched__:
      self.__end_watched__ = self.uglySide.call(
          'ritual_cute_rhi_watch',
          ctypes.cast(QRhi._cuteRhiEnd(), ctypes.c_void_p).value, anyThread)
    return self.__end_watched__

  @staticmethod
  def _endAt(address: int) -> None:
    """
    Ends what belongs to a QRhi, as Qt has run the last of its cleanup
    functions and is about to remove it: the C++ object of each context of
    the program is removed, while the QRhi is still there, and every use of
    the cute QRhi and of what it gave raises 'RuntimeError' from here on.

    Parameters
    ----------

    address : int
      Where the QRhi is.
    """
    side = Ugly.sideAt(address)
    ending = QRhi.__contexts_by_rhi__.pop(address, [])
    reason = 'Qt has removed the QRhi, and all that belongs to it'
    if side is not None:
      reason = side.__end_reason__ or reason
      members = [one() for one in side.__members_read__ or ()]
      ending.extend(
          one.uglySide for one in members
          if one is not None and one.uglySide.isOwned())
    for ugly in ending:
      if not ugly.isEmptied():
        ugly.removeNow(reason)
    if side is not None:
      side._endLoan(reason)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  @overload(Implementation, QRhiInitParams)
  @overload(Implementation, QRhiInitParams, Flags)
  @overload(Implementation, QRhiInitParams, Flags, QRhiNativeHandles)
  @overload(Implementation, QRhiInitParams, Flags, NoneType)
  @overload(Implementation, NoneType)
  @overload(Implementation, NoneType, Flags)
  @overload(Implementation, NoneType, Flags, QRhiNativeHandles)
  @overload(Implementation, NoneType, Flags, NoneType)
  @overload(
      Implementation, QRhiInitParams, Flags, QRhiNativeHandles, QRhiAdapter)
  @overload(
      Implementation, QRhiInitParams, Flags, QRhiNativeHandles, NoneType)
  @overload(Implementation, QRhiInitParams, Flags, NoneType, QRhiAdapter)
  @overload(Implementation, QRhiInitParams, Flags, NoneType, NoneType)
  @overload(Implementation, NoneType, Flags, QRhiNativeHandles, QRhiAdapter)
  @overload(Implementation, NoneType, Flags, QRhiNativeHandles, NoneType)
  @overload(Implementation, NoneType, Flags, NoneType, QRhiAdapter)
  @overload(Implementation, NoneType, Flags, NoneType, NoneType)
  def create(
      impl: Implementation,
      params: Optional[QRhiInitParams],
      flags: Optional[Flags] = None,
      importDevice: Optional[QRhiNativeHandles] = None,
      adapter: Optional[QRhiAdapter] = None,
  ) -> Optional[QRhi]:
    """
    Calls Qt's 'static QRhi *QRhi::create(Implementation impl,
    QRhiInitParams *params, Flags flags, QRhiNativeHandles *importDevice,
    QRhiAdapter *adapter)', and with no adapter Qt's form without one:
    makes a QRhi. One that draws by OpenGL, which 'QRhiGles2InitParams'
    tells more about, as the class of each other graphics API does:

      params = QRhiGles2InitParams()
      params.fallbackSurface = QRhiGles2InitParams.newFallbackSurface()
      rhi = QRhi.create(QRhi.Implementation.OpenGLES2, params)

    And one of the Null backend, which draws nothing and needs no graphics
    card: 'QRhi.create(QRhi.Implementation.Null, None)'.

    Parameters
    ----------

    impl : Implementation
      The backend, as 'Implementation.Vulkan'. One the computer has not
      gives no QRhi, with a warning of Qt.

    params : Optional[QRhiInitParams]
      The parameters of that backend, as a 'QRhiVulkanInitParams' for
      'Implementation.Vulkan'. Passed on as the address of its C++ object,
      which Qt reads before it returns and never again: it stays Python's
      own. None for Metal and the Null backend alone, whose parameters hold
      nothing.

    flags : Flags
      Passed on as its number. May be left out, as in Qt: no flag then.

    importDevice : Optional[QRhiNativeHandles]
      What to draw with in the place of something the QRhi makes itself:
      with OpenGL, a 'QRhiGles2NativeHandles' naming the OpenGL context;
      with Vulkan, a 'QRhiVulkanNativeHandles' naming the device.
      Passed on as 'params' is. None is passed on as no object, which is
      what is meant where it is left out, as in Qt.

    adapter : Optional[QRhiAdapter]
      The graphics card to draw with, one 'enumerateAdapters' gave. Passed
      on as 'params' is. None, or left out, leaves the choice to Qt. With
      both an 'importDevice' and an adapter Qt warns, as the device is on a
      card already.

    Returns
    -------

    Optional[QRhi]
      A new cute QRhi, which Python owns and removes when the cute object
      goes. None when Qt made none, as where the computer has no such
      graphics API. It is used on the thread it was made on alone, as in C++.
      Python keeps the surface, the window, the contexts and the
      QVulkanInstance it was made with until it is gone. Let go of on another
      thread, one that draws by OpenGL is removed by the loop of events of
      its own thread, and stays where that thread is over: Qt would end the
      program.

    Raises
    ------

    TypeException
      'params' or 'importDevice' is not that of the backend 'impl' names:
      Qt would read it as such all the same.

    ValueError
      The parameters name no 'fallbackSurface', which OpenGL needs, or no
      'inst', which Vulkan needs; or 'adapter' was asked of another backend
      or of another QVulkanInstance.

    RuntimeError
      Qt has removed the surface, the window or a context that is named.
    """
    #  static QRhi *QRhi::create(Implementation impl, QRhiInitParams
    #      *params, Flags flags, QRhiNativeHandles *importDevice,
    #      QRhiAdapter *adapter)
    named = QRhi._keptFor(impl, params, importDevice)
    if adapter is not None:
      if not isinstance(adapter, QRhiAdapter):
        raise TypeException('adapter', adapter, QRhiAdapter)
      adapter._checkFor(impl, params)
    kept, drop, numbers = QRhi._cuteRhiKept()
    held = next(numbers)
    kept[held] = named
    address = None
    try:
      address = Rituals.callFrom(
          'QtGui', 'ritual_cute_rhi_create',
          CuteMixin._namedNumber('impl', impl),
          CuteMixin._lentAddressOf(params),
          0 if flags is None else CuteMixin._namedNumber('flags', flags),
          CuteMixin._lentAddressOf(importDevice),
          CuteMixin._lentAddressOf(adapter),
          ctypes.cast(drop, ctypes.c_void_p).value, held)
    finally:
      if not address:
        #  No QRhi was made, so nothing is kept for it.
        kept.pop(held, None)
    if not address:
      return None
    rhi = QRhi._cuteAnew(address)
    if importDevice is None or not importDevice._keptForRhi():
      rhi.__own_context__ = True
    rhi.uglySide.setDeleteRitual('ritual_cute_rhi_drop')
    return rhi

  def _madeOne(self, wanted: type, address: int) -> Any:
    """Gives the new cute object around a resource Qt made for the program,
    which says when it goes, by 'deleteLater()'. It holds this cute QRhi, so
    a QRhi Python made outlives it."""
    made = wanted._cuteAnew(address)
    made.__of_program__ = True
    return made

  @staticmethod
  @overload(Implementation, QRhiInitParams)
  @overload(Implementation, NoneType)
  def probe(impl: Implementation, params: Optional[QRhiInitParams]) -> bool:
    """
    Calls Qt's 'static bool QRhi::probe(Implementation impl, QRhiInitParams
    *params)': whether 'create' can be expected to make a QRhi of these. Qt
    makes one and removes it again to find out.

    Parameters
    ----------

    impl : Implementation
      The backend, as for 'create'.

    params : Optional[QRhiInitParams]
      The parameters of that backend, as for 'create', which raises what
      this raises.
    """
    #  static bool QRhi::probe(Implementation impl, QRhiInitParams *params)
    #  Called for what it refuses: Qt keeps nothing here.
    QRhi._keptFor(impl, params, None)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_probe',
        CuteMixin._namedNumber('impl', impl),
        CuteMixin._lentAddressOf(params))

  @staticmethod
  @overload(Implementation, QRhiInitParams)
  @overload(Implementation, QRhiInitParams, QRhiNativeHandles)
  @overload(Implementation, QRhiInitParams, NoneType)
  @overload(Implementation, NoneType)
  @overload(Implementation, NoneType, QRhiNativeHandles)
  @overload(Implementation, NoneType, NoneType)
  def enumerateAdapters(
      impl: Implementation,
      params: Optional[QRhiInitParams],
      nativeHandles: Optional[QRhiNativeHandles] = None,
  ) -> List[QRhiAdapter]:
    """
    Calls Qt's 'static AdapterList QRhi::enumerateAdapters(Implementation
    impl, QRhiInitParams *params, QRhiNativeHandles *nativeHandles)': the
    graphics cards a QRhi of a backend can draw with, for 'create' to be
    handed one; see 'QRhiAdapter'.

    Parameters
    ----------

    impl : Implementation
      The backend, as for 'create'. Vulkan and Direct 3D can be asked;
      every other gives an empty list.

    params : Optional[QRhiInitParams]
      The parameters of that backend, as for 'create'. With Vulkan Qt asks
      their 'inst', and it has to be there; nothing else is read.

    nativeHandles : Optional[QRhiNativeHandles]
      The handles of that backend, to ask for one graphics card alone: with
      Vulkan a QRhiVulkanNativeHandles whose 'physDev' is set, with Direct
      3D one whose 'adapterLuidLow' and 'adapterLuidHigh' are. The list
      holds that card, or nothing. None, or left out, asks for them all.

    Returns
    -------

    List[QRhiAdapter]
      A list of Python of new cute QRhiAdapter objects. Python owns each,
      and removes it when its cute object goes.

    Raises
    ------

    TypeException
      'params' or 'nativeHandles' is not that of the backend 'impl' names.

    ValueError
      With Vulkan, the parameters name no 'inst', or one whose 'create()'
      did not give True: Qt would end the program.
    """
    #  static AdapterList QRhi::enumerateAdapters(Implementation impl,
    #      QRhiInitParams *params, QRhiNativeHandles *nativeHandles)
    QRhi._checkStructs(impl, params, 'nativeHandles', nativeHandles)
    if params is not None:
      params._checkForAdapters()
    instance = None
    if impl is QRhi.Implementation.Vulkan:
      instance = params.inst
    found = Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_enumerate_adapters',
        CuteMixin._namedNumber('impl', impl),
        CuteMixin._lentAddressOf(params),
        CuteMixin._lentAddressOf(nativeHandles))
    out = []
    try:
      count = Rituals.callFrom(
          'QtGui', 'ritual_cute_rhi_adapters_count', found)
      for index in range(count):
        address = Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_adapters_at', found, index)
        out.append(QRhiAdapter._cuteAsked(address, impl, instance))
    finally:
      Rituals.callFrom('QtGui', 'ritual_cute_rhi_adapters_drop', found)
    return out

  @staticmethod
  def _structsOf(
      impl: Implementation,
  ) -> Tuple[type, type, Optional[type]]:
    """
    Gives the three classes of a backend: that of its parameters, that of
    what a QRhi of it draws with, and that of what its QRhiCommandBuffer
    records into, which is None where there is nothing of the sort. Each is
    brought in by whoever asks for it.
    """
    if impl is QRhi.Implementation.Null:
      from . import QRhiNullInitParams, QRhiNullNativeHandles
      return (QRhiNullInitParams, QRhiNullNativeHandles, None)
    if impl is QRhi.Implementation.Vulkan:
      from . import QRhiVulkanCommandBufferNativeHandles
      from . import QRhiVulkanInitParams, QRhiVulkanNativeHandles
      return (
          QRhiVulkanInitParams, QRhiVulkanNativeHandles,
          QRhiVulkanCommandBufferNativeHandles)
    if impl is QRhi.Implementation.OpenGLES2:
      from . import QRhiGles2InitParams, QRhiGles2NativeHandles
      return (QRhiGles2InitParams, QRhiGles2NativeHandles, None)
    if impl is QRhi.Implementation.D3D11:
      from . import QRhiD3D11InitParams, QRhiD3D11NativeHandles
      return (QRhiD3D11InitParams, QRhiD3D11NativeHandles, None)
    if impl is QRhi.Implementation.Metal:
      from . import QRhiMetalCommandBufferNativeHandles
      from . import QRhiMetalInitParams, QRhiMetalNativeHandles
      return (
          QRhiMetalInitParams, QRhiMetalNativeHandles,
          QRhiMetalCommandBufferNativeHandles)
    from . import QRhiD3D12CommandBufferNativeHandles
    from . import QRhiD3D12InitParams, QRhiD3D12NativeHandles
    return (
        QRhiD3D12InitParams, QRhiD3D12NativeHandles,
        QRhiD3D12CommandBufferNativeHandles)

  @staticmethod
  def _checkStructs(
      impl: Implementation,
      params: Optional[QRhiInitParams],
      name: str,
      handles: Optional[QRhiNativeHandles],
  ) -> None:
    """
    Looks whether some parameters and handles are those of a backend, as Qt
    reads them as such without looking.

    Parameters
    ----------

    impl : Implementation
      The backend.

    params : Optional[QRhiInitParams]
      What was handed over as 'params'. None stands for the parameters that
      hold nothing, those of Metal and the Null backend, and Qt reads none.

    name : str
      What the function asking calls the handles.

    handles : Optional[QRhiNativeHandles]
      What was handed over as the handles, or None for none.

    Raises
    ------

    TypeException
      One of them is not.
    """
    paramsClass, handlesClass, _ = QRhi._structsOf(impl)
    empty = (QRhi.Implementation.Null, QRhi.Implementation.Metal)
    if params is not None or not any(impl is one for one in empty):
      if not isinstance(params, paramsClass):
        raise TypeException('params', params, paramsClass)
    if handles is not None and not isinstance(handles, handlesClass):
      raise TypeException(name, handles, handlesClass)

  @staticmethod
  def _keptFor(
      impl: Implementation,
      params: Optional[QRhiInitParams],
      importDevice: Optional[QRhiNativeHandles],
  ) -> Tuple[Any, ...]:
    """
    Looks whether 'params' and 'importDevice' are those of a backend, and
    gives the cute objects a QRhi made of them goes on using. Raises what
    'create' says it raises.
    """
    QRhi._checkStructs(impl, params, 'importDevice', importDevice)
    named = (one for one in (params, importDevice) if one is not None)
    return (*(kept for one in named for kept in one._keptForRhi()),)

  @overload()
  def backendName(self) -> str:
    """Calls Qt's 'const char *QRhi::backendName() const'."""
    #  const char *QRhi::backendName() const
    chars = self.uglySide.call('ritual_cute_rhi_backend_name')
    return ctypes.string_at(chars).decode()

  @staticmethod
  @overload(Implementation)
  def backendName(impl: Implementation) -> str:
    """Calls Qt's 'static const char *QRhi::backendName(Implementation
    impl)': 'QRhi.backendName(QRhi.Implementation.Vulkan)'."""
    #  static const char *QRhi::backendName(Implementation impl)
    chars = Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_backend_name_of',
        CuteMixin._namedNumber('impl', impl))
    return ctypes.string_at(chars).decode()

  @overload(QRhiTexture.Format, QSize)
  @overload(QRhiTexture.Format, QSize, int)
  @overload(QRhiTexture.Format, QSize, int, QRhiTexture.Flags)
  def newTexture(
      self,
      format: QRhiTexture.Format,
      pixelSize: QSize,
      sampleCount: int = 1,
      flags: Optional[QRhiTexture.Flags] = None,
  ) -> QRhiTexture:
    """
    Calls Qt's 'QRhiTexture *QRhi::newTexture(QRhiTexture::Format format,
    const QSize &pixelSize, int sampleCount, QRhiTexture::Flags flags)'.
    The texture has nothing on the graphics card until its 'create()'.

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number. One Qt has no name for, as
      'QRhiTexture.Format(999)', is refused with 'ValueError', here and in
      every function that takes such a member: Qt does something undefined
      with it.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.

    sampleCount : int
      May be left out, as in Qt: it is then 1.

    flags : QRhiTexture.Flags
      Passed on as its number. May be left out, as in Qt: no flag then. With
      'TextureArray' it has no layers yet: 'setArraySize' says how many
      before 'create()', or 'newTextureArray' makes it.

    Returns
    -------

    QRhiTexture
      A new cute QRhiTexture around the texture Qt made. As in C++, the
      program says when it goes, with 'deleteLater()'. It holds this
      cute QRhi, so a QRhi Python made outlives it.
    """
    #  QRhiTexture *QRhi::newTexture(QRhiTexture::Format format, const
    #      QSize &pixelSize, int sampleCount, QRhiTexture::Flags flags)
    address = self.uglySide.call(
        'ritual_cute_rhi_new_texture', self._namedNumber('format', format),
        self._valueOf(pixelSize), sampleCount,
        0 if flags is None else self._namedNumber('flags', flags))
    return self._madeOne(QRhiTexture, address)

  @overload(QRhiTexture.Format, int, int, int)
  @overload(QRhiTexture.Format, int, int, int, int)
  @overload(QRhiTexture.Format, int, int, int, int, QRhiTexture.Flags)
  def newTexture(
      self,
      format: QRhiTexture.Format,
      width: int,
      height: int,
      depth: int,
      sampleCount: int = 1,
      flags: Optional[QRhiTexture.Flags] = None,
  ) -> QRhiTexture:
    """
    Calls Qt's 'QRhiTexture *QRhi::newTexture(QRhiTexture::Format format,
    int width, int height, int depth, int sampleCount, QRhiTexture::Flags
    flags)'; see the form taking a QSize.
    """
    #  QRhiTexture *QRhi::newTexture(QRhiTexture::Format format, int width,
    #      int height, int depth, int sampleCount, QRhiTexture::Flags flags)
    address = self.uglySide.call(
        'ritual_cute_rhi_new_texture_3d',
        self._namedNumber('format', format), width, height,
        depth, sampleCount,
        0 if flags is None else self._namedNumber('flags', flags))
    return self._madeOne(QRhiTexture, address)

  @overload(QRhiTexture.Format, int, QSize)
  @overload(QRhiTexture.Format, int, QSize, int)
  @overload(QRhiTexture.Format, int, QSize, int, QRhiTexture.Flags)
  def newTextureArray(
      self,
      format: QRhiTexture.Format,
      arraySize: int,
      pixelSize: QSize,
      sampleCount: int = 1,
      flags: Optional[QRhiTexture.Flags] = None,
  ) -> QRhiTexture:
    """
    Calls Qt's 'QRhiTexture *QRhi::newTextureArray(QRhiTexture::Format
    format, int arraySize, const QSize &pixelSize, int sampleCount,
    QRhiTexture::Flags flags)'; see 'newTexture'.
    """
    #  QRhiTexture *QRhi::newTextureArray(QRhiTexture::Format format, int
    #      arraySize, const QSize &pixelSize, int sampleCount,
    #      QRhiTexture::Flags flags)
    address = self.uglySide.call(
        'ritual_cute_rhi_new_texture_array',
        self._namedNumber('format', format), arraySize,
        self._valueOf(pixelSize), sampleCount,
        0 if flags is None else self._namedNumber('flags', flags))
    return self._madeOne(QRhiTexture, address)

  @overload(QRhiBuffer.Type, QRhiBuffer.UsageFlags, int)
  def newBuffer(
      self,
      type: QRhiBuffer.Type,
      usage: QRhiBuffer.UsageFlags,
      size: int,
  ) -> QRhiBuffer:
    """
    Calls Qt's 'QRhiBuffer *QRhi::newBuffer(QRhiBuffer::Type type,
    QRhiBuffer::UsageFlags usage, quint32 size)'. The buffer has nothing
    on the graphics card until its 'create()'.

    Parameters
    ----------

    type : QRhiBuffer.Type
      Passed on as its number.

    usage : QRhiBuffer.UsageFlags
      Passed on as its number.

    size : int
      The number of bytes, passed on as it is.

    Returns
    -------

    QRhiBuffer
      A new cute QRhiBuffer around the buffer Qt made. As in C++, the
      program says when it goes, with 'deleteLater()'. It holds this
      cute QRhi, so a QRhi Python made outlives it.
    """
    #  QRhiBuffer *QRhi::newBuffer(QRhiBuffer::Type type,
    #      QRhiBuffer::UsageFlags usage, quint32 size)
    address = self.uglySide.call(
        'ritual_cute_rhi_new_buffer', self._namedNumber('type', type),
        self._namedNumber('usage', usage), size)
    return self._madeOne(QRhiBuffer, address)

  @overload(QRhiRenderBuffer.Type, QSize)
  @overload(QRhiRenderBuffer.Type, QSize, int)
  @overload(QRhiRenderBuffer.Type, QSize, int, QRhiRenderBuffer.Flags)
  @overload(
      QRhiRenderBuffer.Type, QSize, int, QRhiRenderBuffer.Flags,
      QRhiTexture.Format)
  def newRenderBuffer(
      self,
      type: QRhiRenderBuffer.Type,
      pixelSize: QSize,
      sampleCount: int = 1,
      flags: Optional[QRhiRenderBuffer.Flags] = None,
      backingFormatHint: Optional[QRhiTexture.Format] = None,
  ) -> QRhiRenderBuffer:
    """
    Calls Qt's 'QRhiRenderBuffer *QRhi::newRenderBuffer(
    QRhiRenderBuffer::Type type, const QSize &pixelSize, int sampleCount,
    QRhiRenderBuffer::Flags flags, QRhiTexture::Format
    backingFormatHint)'. The render buffer has nothing on the graphics
    card until its 'create()'.

    Parameters
    ----------

    type : QRhiRenderBuffer.Type
      Passed on as its number: whether it holds depth and stencil, or
      colors.

    pixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's
      own.

    sampleCount : int
      How many samples each point has. May be left out, as in Qt: it is
      then 1.

    flags : QRhiRenderBuffer.Flags
      Passed on as its number. May be left out, as in Qt: no flag then.

    backingFormatHint : QRhiTexture.Format
      The format colors are to have, as that of the texture they are
      brought down to one sample in. Passed on as its number. May be left
      out, as in Qt: it is then 'QRhiTexture.Format.UnknownFormat', and
      Qt picks one.

    Returns
    -------

    QRhiRenderBuffer
      A new cute QRhiRenderBuffer around the render buffer Qt made. As in
      C++, the program says when it goes, with 'deleteLater()'. It holds
      this cute QRhi, so a QRhi Python made outlives it.
    """
    #  QRhiRenderBuffer *QRhi::newRenderBuffer(QRhiRenderBuffer::Type type,
    #      const QSize &pixelSize, int sampleCount, QRhiRenderBuffer::Flags
    #      flags, QRhiTexture::Format backingFormatHint)
    hint = backingFormatHint
    if hint is None:
      hint = QRhiTexture.Format.UnknownFormat
    address = self.uglySide.call(
        'ritual_cute_rhi_new_render_buffer', self._namedNumber('type', type),
        self._valueOf(pixelSize), sampleCount,
        0 if flags is None else self._namedNumber('flags', flags),
        self._namedNumber('backingFormatHint', hint))
    return self._madeOne(QRhiRenderBuffer, address)

  @overload(
      QRhiSampler.Filter, QRhiSampler.Filter, QRhiSampler.Filter,
      QRhiSampler.AddressMode, QRhiSampler.AddressMode)
  @overload(
      QRhiSampler.Filter, QRhiSampler.Filter, QRhiSampler.Filter,
      QRhiSampler.AddressMode, QRhiSampler.AddressMode,
      QRhiSampler.AddressMode)
  def newSampler(
      self,
      magFilter: QRhiSampler.Filter,
      minFilter: QRhiSampler.Filter,
      mipmapMode: QRhiSampler.Filter,
      addressU: QRhiSampler.AddressMode,
      addressV: QRhiSampler.AddressMode,
      addressW: QRhiSampler.AddressMode = QRhiSampler.AddressMode.Repeat,
  ) -> QRhiSampler:
    """
    Calls Qt's 'QRhiSampler *QRhi::newSampler(QRhiSampler::Filter
    magFilter, QRhiSampler::Filter minFilter, QRhiSampler::Filter
    mipmapMode, QRhiSampler::AddressMode addressU,
    QRhiSampler::AddressMode addressV, QRhiSampler::AddressMode
    addressW)'. The sampler has nothing on the graphics card until its
    'create()'. Each argument is passed on as its number; 'addressW' may
    be left out, as in Qt: it is then QRhiSampler.AddressMode.Repeat.

    Returns
    -------

    QRhiSampler
      A new cute QRhiSampler around the sampler Qt made. As in C++, the
      program says when it goes, with 'deleteLater()'. It holds this
      cute QRhi, so a QRhi Python made outlives it.

    Raises
    ------

    ValueError
      Qt has no name for one of them, as 'QRhiSampler.Filter(7)', or
      'magFilter' or 'minFilter' is 'Filter.NULL', which Qt has for
      'mipmapMode' alone.
    """
    #  QRhiSampler *QRhi::newSampler(QRhiSampler::Filter magFilter,
    #      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
    #      QRhiSampler::AddressMode addressU, QRhiSampler::AddressMode
    #      addressV, QRhiSampler::AddressMode addressW)
    QRhiSampler._checkFilter('magFilter', magFilter)
    QRhiSampler._checkFilter('minFilter', minFilter)
    address = self.uglySide.call(
        'ritual_cute_rhi_new_sampler',
        self._namedNumber('magFilter', magFilter),
        self._namedNumber('minFilter', minFilter),
        self._namedNumber('mipmapMode', mipmapMode),
        self._namedNumber('addressU', addressU),
        self._namedNumber('addressV', addressV),
        self._namedNumber('addressW', addressW))
    return self._madeOne(QRhiSampler, address)

  def newShaderResourceBindings(self) -> QRhiShaderResourceBindings:
    """
    Calls Qt's 'QRhiShaderResourceBindings
    *QRhi::newShaderResourceBindings()'. The object has no bindings, and
    nothing on the graphics card until its 'create()'.

    Returns
    -------

    QRhiShaderResourceBindings
      A new cute QRhiShaderResourceBindings around the object Qt made.
      As in C++, the program says when it goes, with 'deleteLater()'. It
      holds this cute QRhi, so a QRhi Python made outlives it.
    """
    #  QRhiShaderResourceBindings *QRhi::newShaderResourceBindings()
    address = self.uglySide.call(
        'ritual_cute_rhi_new_shader_resource_bindings')
    from . import QRhiShaderResourceBindings
    return self._madeOne(QRhiShaderResourceBindings, address)

  def newGraphicsPipeline(self) -> QRhiGraphicsPipeline:
    """
    Calls Qt's 'QRhiGraphicsPipeline *QRhi::newGraphicsPipeline()'. The
    pipeline holds nothing yet; see 'QRhiGraphicsPipeline' for what it
    takes before its 'create()'.

    Returns
    -------

    QRhiGraphicsPipeline
      A new cute QRhiGraphicsPipeline around the pipeline Qt made. As in
      C++, the program says when it goes, with 'deleteLater()'. It holds
      this cute QRhi, so a QRhi Python made outlives it.
    """
    #  QRhiGraphicsPipeline *QRhi::newGraphicsPipeline()
    address = self.uglySide.call('ritual_cute_rhi_new_graphics_pipeline')
    from . import QRhiGraphicsPipeline
    return self._madeOne(QRhiGraphicsPipeline, address)

  def newComputePipeline(self) -> QRhiComputePipeline:
    """
    Calls Qt's 'QRhiComputePipeline *QRhi::newComputePipeline()': what has
    the graphics card calculate and draw nothing. The pipeline holds
    nothing yet; see 'QRhiComputePipeline' for what it takes before its
    'create()'. It is of use where 'isFeatureSupported(Feature.Compute)'
    answers True.

    Returns
    -------

    QRhiComputePipeline
      A new cute QRhiComputePipeline around the pipeline Qt made. As in
      C++, the program says when it goes, with 'deleteLater()'. It holds
      this cute QRhi, so a QRhi Python made outlives it.
    """
    #  QRhiComputePipeline *QRhi::newComputePipeline()
    address = self.uglySide.call('ritual_cute_rhi_new_compute_pipeline')
    from . import QRhiComputePipeline
    return self._madeOne(QRhiComputePipeline, address)

  def newShadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Calls Qt's 'QRhiShadingRateMap *QRhi::newShadingRateMap()'. The map
    holds nothing until its 'createFrom'.

    Returns
    -------

    Optional[QRhiShadingRateMap]
      A new cute QRhiShadingRateMap around the map Qt made, or None where
      Qt has none, as with the Null backend. As in C++, the program says
      when it goes, with 'deleteLater()'. It holds this cute QRhi, so a
      QRhi Python made outlives it.
    """
    #  QRhiShadingRateMap *QRhi::newShadingRateMap()
    address = self.uglySide.call('ritual_cute_rhi_new_shading_rate_map')
    if address is None:
      return None
    from . import QRhiShadingRateMap
    return self._madeOne(QRhiShadingRateMap, address)

  @overload(QRhiTextureRenderTargetDescription)
  @overload(
      QRhiTextureRenderTargetDescription, QRhiTextureRenderTarget.Flags)
  def newTextureRenderTarget(
      self,
      desc: QRhiTextureRenderTargetDescription,
      flags: Optional[QRhiTextureRenderTarget.Flags] = None,
  ) -> QRhiTextureRenderTarget:
    """
    Calls Qt's 'QRhiTextureRenderTarget *QRhi::newTextureRenderTarget(
    const QRhiTextureRenderTargetDescription &desc,
    QRhiTextureRenderTarget::Flags flags)': what a pass draws into a
    texture by. It has nothing on the graphics card until its 'create()';
    see 'QRhiTextureRenderTarget' for what it takes before that.

    Parameters
    ----------

    desc : QRhiTextureRenderTargetDescription
      Passed on as a value: the target keeps a copy of the C++ object,
      which stays Python's own.

    flags : QRhiTextureRenderTarget.Flags
      Passed on as its number. May be left out, as in Qt: no flag then,
      and each pass begins by clearing what it draws into.

    Returns
    -------

    QRhiTextureRenderTarget
      A new cute QRhiTextureRenderTarget around the target Qt made. As in
      C++, the program says when it goes, with 'deleteLater()'. It holds
      this cute QRhi, so a QRhi Python made outlives it.

    Raises
    ------

    ValueError
      A color attachment of 'desc' has neither a texture nor a render
      buffer. Nothing reaches C++ then.

    RuntimeError
      A texture or a render buffer 'desc' names was removed.
    """
    #  QRhiTextureRenderTarget *QRhi::newTextureRenderTarget(const
    #      QRhiTextureRenderTargetDescription &desc,
    #      QRhiTextureRenderTarget::Flags flags)
    desc._checkAttached()
    desc._lookAtHanded()
    address = self.uglySide.call(
        'ritual_cute_rhi_new_texture_render_target', self._valueOf(desc),
        0 if flags is None else self._namedNumber('flags', flags))
    target = self._madeOne(QRhiTextureRenderTarget, address)
    target._noteHanded(description=desc.__handed_in__)
    return target

  def newSwapChain(self) -> QRhiSwapChain:
    """
    Calls Qt's 'QRhiSwapChain *QRhi::newSwapChain()': what a program draws
    into a window by. It has no window and no pictures yet; see
    'QRhiSwapChain' for what it takes before its 'createOrResize()'.

    Returns
    -------

    QRhiSwapChain
      A new cute QRhiSwapChain around the swap chain Qt made. As in C++,
      the program says when it goes, with 'deleteLater()', and before its
      window does. It holds this cute QRhi, so a QRhi Python made outlives
      it.
    """
    #  QRhiSwapChain *QRhi::newSwapChain()
    address = self.uglySide.call('ritual_cute_rhi_new_swap_chain')
    from . import QRhiSwapChain
    return self._madeOne(QRhiSwapChain, address)

  def nextResourceUpdateBatch(self) -> QRhiResourceUpdateBatch:
    """
    Calls Qt's 'QRhiResourceUpdateBatch *QRhi::nextResourceUpdateBatch()'.

    Returns
    -------

    QRhiResourceUpdateBatch
      The cute QRhiResourceUpdateBatch standing for the batch Qt gave,
      one of the QRhi's own. It holds this cute QRhi.
    """
    #  QRhiResourceUpdateBatch *QRhi::nextResourceUpdateBatch()
    address = self.uglySide.call(
        'ritual_cute_rhi_next_resource_update_batch')
    from . import QRhiResourceUpdateBatch
    batch = QRhiResourceUpdateBatch._cuteAt(address)
    if batch.__kept_rhi__ is not self:
      batch.__kept_rhi__ = self
      self._noteMember(batch)
    #  Qt hands the same few batches out again and again. What this one was
    #  asked to read back before was run, and is none of its new use.
    batch.__asked_readbacks__ = ()
    batch.__reads_swap_chain__ = False
    batch.__used_resources__ = []
    return batch

  @overload(QRhiSwapChain)
  @overload(QRhiSwapChain, BeginFrameFlags)
  def beginFrame(
      self,
      swapChain: QRhiSwapChain,
      flags: Optional[BeginFrameFlags] = None,
  ) -> FrameOpResult:
    """
    Calls Qt's 'FrameOpResult QRhi::beginFrame(QRhiSwapChain *swapChain,
    BeginFrameFlags flags)': begins the next picture of a window. What is
    drawn is written into 'swapChain.currentFrameCommandBuffer()', pass by
    pass, and 'endFrame(swapChain)' hands it to the graphics card and shows
    it.

    Parameters
    ----------

    swapChain : QRhiSwapChain
      Passed on as the address of its C++ object. Its 'createOrResize()'
      has to have answered True. None is refused, with
      'DispatchException'.

    flags : BeginFrameFlags
      Passed on as its number. May be left out, as in Qt: no flag then.
      Qt has none so far.

    Returns
    -------

    FrameOpResult
      'FrameOpSuccess' where the frame was begun.
      'FrameOpSwapChainOutOfDate' where the window has changed: the
      program calls 'swapChain.createOrResize()' and begins again.
      'FrameOpDeviceLost' where the graphics card is gone: all the QRhi
      made, and the QRhi, are made anew. Inside a frame that is still open
      Qt warns and goes on with that frame, and says 'FrameOpSuccess'.
    """
    #  FrameOpResult QRhi::beginFrame(QRhiSwapChain *swapChain,
    #      BeginFrameFlags flags)
    return QRhi.FrameOpResult(self.uglySide.call(
        'ritual_cute_rhi_begin_frame', self._addressOf(swapChain),
        0 if flags is None else self._namedNumber('flags', flags)))

  @overload(QRhiSwapChain)
  @overload(QRhiSwapChain, EndFrameFlags)
  def endFrame(
      self,
      swapChain: QRhiSwapChain,
      flags: Optional[EndFrameFlags] = None,
  ) -> FrameOpResult:
    """
    Calls Qt's 'FrameOpResult QRhi::endFrame(QRhiSwapChain *swapChain,
    EndFrameFlags flags)': ends the frame 'beginFrame(swapChain)' began,
    hands it to the graphics card and has the window show it. Qt does not
    wait: what the frame was to read back is written some frames later; see
    'QRhiReadbackResult'. What was to go by 'deleteLater()' within the
    frame goes now.

    Parameters
    ----------

    swapChain : QRhiSwapChain
      Passed on as the address of its C++ object: the one the frame was
      begun with. None is refused, with 'DispatchException'.

    flags : EndFrameFlags
      Passed on as its number: 'EndFrameFlag.SkipPresent' has the window
      go on showing what it shows. May be left out, as in Qt: no flag
      then.

    Returns
    -------

    FrameOpResult
      As of 'beginFrame'.
    """
    #  FrameOpResult QRhi::endFrame(QRhiSwapChain *swapChain, EndFrameFlags
    #      flags)
    return QRhi.FrameOpResult(self.uglySide.call(
        'ritual_cute_rhi_end_frame', self._addressOf(swapChain),
        0 if flags is None else self._namedNumber('flags', flags)))

  @overload()
  @overload(BeginFrameFlags)
  def beginOffscreenFrame(
      self,
      flags: Optional[BeginFrameFlags] = None,
  ) -> Tuple[FrameOpResult, Optional[QRhiCommandBuffer]]:
    """
    Calls Qt's 'FrameOpResult QRhi::beginOffscreenFrame(QRhiCommandBuffer
    **cb, BeginFrameFlags flags)': begins a frame that draws into textures
    alone, with no window. What is drawn is written into the command
    buffer it gives, pass by pass, and 'endOffscreenFrame()' hands it to
    the graphics card.

    Parameters
    ----------

    flags : BeginFrameFlags
      Passed on as its number. May be left out, as in Qt: no flag then.
      Qt has none so far.

    Returns
    -------

    Tuple[FrameOpResult, Optional[QRhiCommandBuffer]]
      Whether the frame was begun, and the cute QRhiCommandBuffer of the
      frame, where C++ writes its address to 'cb': 'result, cb =
      rhi.beginOffscreenFrame()'. None stands for the command buffer
      where Qt gave none: where the frame was not begun, and inside a
      frame that is still open, at which Qt warns and goes on with that
      frame. The command buffer is Qt's, the same one for many frames,
      and good until 'endOffscreenFrame()'. It holds this cute QRhi.
    """
    #  FrameOpResult QRhi::beginOffscreenFrame(QRhiCommandBuffer **cb,
    #      BeginFrameFlags flags)
    place = ctypes.c_void_p()
    result = QRhi.FrameOpResult(self.uglySide.call(
        'ritual_cute_rhi_begin_offscreen_frame', ctypes.addressof(place),
        0 if flags is None else self._namedNumber('flags', flags)))
    from . import QRhiCommandBuffer
    cb = QRhiCommandBuffer._cuteAt(place.value)
    if cb is not None:
      #  A frame with no window: it is the command buffer of no swap chain,
      #  wherever one was before.
      cb.__kept_swap_chain__ = None
    return result, cb

  @overload()
  @overload(EndFrameFlags)
  def endOffscreenFrame(
      self,
      flags: Optional[EndFrameFlags] = None,
  ) -> FrameOpResult:
    """
    Calls Qt's 'FrameOpResult QRhi::endOffscreenFrame(EndFrameFlags
    flags)': ends the frame 'beginOffscreenFrame()' began, and hands it to
    the graphics card. Where the frame was to read something back, Qt
    waits for it: the QRhiReadbackResult is written when this returns.
    What was to go by 'deleteLater()' within the frame goes now.

    Parameters
    ----------

    flags : EndFrameFlags
      Passed on as its number. May be left out, as in Qt: no flag then.
      Qt has no use for it here.
    """
    #  FrameOpResult QRhi::endOffscreenFrame(EndFrameFlags flags)
    return QRhi.FrameOpResult(self.uglySide.call(
        'ritual_cute_rhi_end_offscreen_frame',
        0 if flags is None else self._namedNumber('flags', flags)))

  def finish(self) -> FrameOpResult:
    """Calls Qt's 'QRhi::FrameOpResult QRhi::finish()'."""
    #  QRhi::FrameOpResult QRhi::finish()
    return QRhi.FrameOpResult(self.uglySide.call('ritual_cute_rhi_finish'))

  @overload(int)
  def ubufAligned(self, v: int) -> int:
    """Calls Qt's 'int QRhi::ubufAligned(int v) const'."""
    #  int QRhi::ubufAligned(int v) const
    return self.uglySide.call('ritual_cute_rhi_ubuf_aligned', v)

  @staticmethod
  @overload(QSize)
  def mipLevelsForSize(size: QSize) -> int:
    """Calls Qt's 'static int QRhi::mipLevelsForSize(const QSize
    &size)'."""
    #  static int QRhi::mipLevelsForSize(const QSize &size)
    return Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_mip_levels_for_size',
        CuteMixin._valueOf(size))

  @staticmethod
  @overload(int, QSize)
  def sizeForMipLevel(mipLevel: int, baseLevelSize: QSize) -> QSize:
    """
    Calls Qt's 'static QSize QRhi::sizeForMipLevel(int mipLevel, const
    QSize &baseLevelSize)'.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  static QSize QRhi::sizeForMipLevel(int mipLevel, const QSize
    #      &baseLevelSize)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_size_for_mip_level', mipLevel,
        CuteMixin._valueOf(baseLevelSize))
    return QSize._cuteOwning(address)

  @overload(QRhiTexture.Format)
  @overload(QRhiTexture.Format, QRhiTexture.Flags)
  def isTextureFormatSupported(
      self,
      format: QRhiTexture.Format,
      flags: Optional[QRhiTexture.Flags] = None,
  ) -> bool:
    """Calls Qt's 'bool QRhi::isTextureFormatSupported(QRhiTexture::Format
    format, QRhiTexture::Flags flags) const'; 'flags' may be left out, as
    in Qt."""
    #  bool QRhi::isTextureFormatSupported(QRhiTexture::Format format,
    #      QRhiTexture::Flags flags) const
    return self.uglySide.call(
        'ritual_cute_rhi_is_texture_format_supported',
        self._namedNumber('format', format),
        0 if flags is None else self._namedNumber('flags', flags))

  @overload(Feature)
  def isFeatureSupported(self, feature: Feature) -> bool:
    """Calls Qt's 'bool QRhi::isFeatureSupported(QRhi::Feature feature)
    const'."""
    #  bool QRhi::isFeatureSupported(QRhi::Feature feature) const
    return self.uglySide.call(
        'ritual_cute_rhi_is_feature_supported',
        self._namedNumber('feature', feature))

  @overload(ResourceLimit)
  def resourceLimit(self, limit: ResourceLimit) -> int:
    """Calls Qt's 'int QRhi::resourceLimit(ResourceLimit limit) const'."""
    #  int QRhi::resourceLimit(ResourceLimit limit) const
    return self.uglySide.call(
        'ritual_cute_rhi_resource_limit', self._namedNumber('limit', limit))

  @overload(int)
  def supportedShadingRates(self, sampleCount: int) -> QList[QSize]:
    """
    Calls Qt's 'QList<QSize> QRhi::supportedShadingRates(int sampleCount)
    const': the rates a program may shade at with that many samples, each
    a QSize of pixels shaded as one. 1 by 1 is always among them.

    Returns
    -------

    QList[QSize]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSize> QRhi::supportedShadingRates(int sampleCount) const
    address = self.uglySide.call(
        'ritual_cute_rhi_supported_shading_rates', sampleCount)
    from ..QtCore import QList
    return QList[QSize]._cuteOwning(address)

  @staticmethod
  @overload(Implementation, QWindow)
  def updateSwapChainProxyData(
      impl: Implementation,
      window: QWindow,
  ) -> QRhiSwapChainProxyData:
    """
    Calls Qt's 'static QRhiSwapChainProxyData
    QRhi::updateSwapChainProxyData(Implementation impl, QWindow *window)':
    asks the window, on the main thread, what a swap chain used on another
    thread needs of it and may not ask there.
    'swapChain.setProxyData(data)' takes it. A program that draws on the
    main thread needs none.

    Parameters
    ----------

    impl : Implementation
      The backend of the QRhi, 'rhi.backend()', passed on as its number.

    window : QWindow
      Passed on as the address of its C++ object. None is refused, with
      'DispatchException'.

    Returns
    -------

    QRhiSwapChainProxyData
      A new cute QRhiSwapChainProxyData around the copy Qt gave back, which
      holds something with Metal alone. Python owns it.
    """
    #  static QRhiSwapChainProxyData QRhi::updateSwapChainProxyData(
    #      Implementation impl, QWindow *window)
    address = Rituals.callFrom(
        'QtGui', 'ritual_cute_rhi_update_swap_chain_proxy_data',
        CuteMixin._namedNumber('impl', impl), CuteMixin._addressOf(window))
    from . import QRhiSwapChainProxyData
    return QRhiSwapChainProxyData._cuteOwning(address)

  def makeThreadLocalNativeContextCurrent(self) -> bool:
    """Calls Qt's 'bool QRhi::makeThreadLocalNativeContextCurrent()'."""
    #  bool QRhi::makeThreadLocalNativeContextCurrent()
    return self.uglySide.call(
        'ritual_cute_rhi_make_thread_local_native_context_current')

  def releaseCachedResources(self) -> None:
    """Calls Qt's 'void QRhi::releaseCachedResources()'."""
    #  void QRhi::releaseCachedResources()
    self.uglySide.call('ritual_cute_rhi_release_cached_resources')

  @overload(object)
  def addCleanupCallback(self, callback: Callable) -> None:
    """
    Calls Qt's 'void QRhi::addCleanupCallback(const CleanupCallback
    &callback)': Qt calls 'callback' as the QRhi is removed, while what
    the QRhi made on the graphics card is still there, so that a program
    lets go of its buffers, textures and the like in time.

    Parameters
    ----------

    callback : Callable
      Any function of Python taking one argument: Qt's function of C++,
      'std::function<void(QRhi *)>'. It is called with the cute QRhi.

    What to expect
    --------------

    - The function is called once, in the thread that removes the QRhi,
      with the cute QRhi the program holds; where the program holds none
      any more, with a new one standing for the QRhi. As in C++, the
      QRhi is good inside the function alone: Qt removes it right after.
    - Python holds the function until Qt lets go of it, which is after
      the call. A function added without a key cannot be taken out
      again, as in Qt.
    - A QRhi that 'QRhi.create' made goes when its cute object goes. A
      function that holds that cute object, or a buffer or a texture of
      it, keeps the QRhi from going, and is then never called. Such a
      QRhi still there as Python ends is not removed either.
    - What the function raises is kept and raised where Python next
      comes back from Qt; see 'Rituals.keepException'. While an
      exception is kept, no further function is called.

    Raises
    ------

    TypeException
      'callback' cannot be called.

    RuntimeError
      Qt has begun to call the cleanup functions of this QRhi: a function
      cannot add another one then.
    """
    #  void QRhi::addCleanupCallback(const CleanupCallback &callback)
    if not callable(callback):
      raise TypeException('callback', callback, Callable)
    self._addCleanup('ritual_cute_rhi_add_cleanup_callback', callback)

  @overload(object, object)
  def addCleanupCallback(self, key: object, callback: Callable) -> None:
    """
    Calls Qt's 'void QRhi::addCleanupCallback(const void *key, const
    CleanupCallback &callback)'; see the form taking the function alone.
    Qt holds one function under a key: one added under a key that has a
    function takes its place, and Python lets go of the one before;
    'removeCleanupCallback(key)' takes the function out again.

    Parameters
    ----------

    key : object
      What Qt tells the functions apart by: an address, at which Qt
      reads nothing. An int from 0 to the largest address, as
      'id(thing)'; None, no address, which is a key as any other, and
      the same key as 0; or memory Python does not copy, as bytes or a
      bytearray, for the address where it begins.

    callback : Callable
      Any function of Python taking one argument, called with the cute
      QRhi.

    Raises
    ------

    TypeException
      'callback' cannot be called.

    TypeError
      'key' is none of those.

    OverflowError
      'key' is an int below 0 or above the largest address.

    RuntimeError
      Qt has begun to call the cleanup functions of this QRhi, and this is
      not inside one that was added without a key.
    """
    #  void QRhi::addCleanupCallback(const void *key, const
    #      CleanupCallback &callback)
    if not callable(callback):
      raise TypeException('callback', callback, Callable)
    self._addCleanup(
        'ritual_cute_rhi_add_keyed_cleanup_callback', callback,
        QRhi._cleanupKeyOf(key))

  def _addCleanup(
      self, ritualName: str, callback: Callable, *key: Any) -> None:
    """What both forms of 'addCleanupCallback' do: the ritual is the one of
    the form, and takes the address of the key where the form has one."""
    self._watch(True)
    waiting, call, drop, numbers = QRhi._cuteRhiCleanup()
    held = next(numbers)
    waiting[held] = callback
    try:
      added = self.uglySide.call(
          ritualName, *key, ctypes.cast(call, ctypes.c_void_p).value,
          ctypes.cast(drop, ctypes.c_void_p).value, held)
    except NotImplementedError:
      #  No ritual here: Qt took nothing, and never lets go of it.
      waiting.pop(held, None)
      raise
    if not added:
      waiting.pop(held, None)
      raise QRhi._cleanupUnderWay('addCleanupCallback')

  @staticmethod
  def _cleanupUnderWay(name: str) -> RuntimeError:
    """Gives the error of a function that changes the cleanup functions of a
    QRhi while Qt walks them."""
    infoSpec = """'QRhi.%s' was called while Qt calls the cleanup functions
    of this QRhi, to remove it: Qt walks the list the call would change. A
    function added without a key may add one with a key, and take one out;
    nothing else changes them from there on."""
    return RuntimeError(' '.join((infoSpec % name).split()))

  @overload(object)
  def removeCleanupCallback(self, key: object) -> None:
    """
    Calls Qt's 'void QRhi::removeCleanupCallback(const void *key)': Qt
    lets go of the function added under 'key' without calling it, and
    Python lets go of it too. Nothing happens where no function is held
    under 'key'.

    Parameters
    ----------

    key : object
      The key the function was added under; see 'addCleanupCallback'.

    Raises
    ------

    TypeError
      'key' is no key; see 'addCleanupCallback'.

    OverflowError
      'key' is an int below 0 or above the largest address.

    RuntimeError
      As of the form of 'addCleanupCallback' that takes a key.
    """
    #  void QRhi::removeCleanupCallback(const void *key)
    if not self.uglySide.call(
        'ritual_cute_rhi_remove_cleanup_callback', QRhi._cleanupKeyOf(key)):
      raise QRhi._cleanupUnderWay('removeCleanupCallback')

  @staticmethod
  def _cleanupKeyOf(key: object) -> Optional[int]:
    """
    Gives the address Qt takes as the key of a cleanup function; see
    'addCleanupCallback'.

    Raises
    ------

    TypeError
      'key' is no int, not None and no memory Python does not copy.

    OverflowError
      'key' is an int below 0 or above the largest address.
    """
    if key is None:
      return None
    if isinstance(key, int) and not isinstance(key, bool):
      top = 2 ** (8 * ctypes.sizeof(ctypes.c_void_p)) - 1
      if not 0 <= key <= top:
        infoSpec = """The key of a cleanup function is an address, a
        whole number from 0 to %d, and was handed %d."""
        raise OverflowError(' '.join((infoSpec % (top, key)).split()))
      return key
    try:
      view = memoryview(key)
    except TypeError:
      view = None
    #  Memory that cannot be written and is not bytes would be copied for
    #  the call, and the copy lies elsewhere each time: no key.
    if view is None or (view.readonly and not isinstance(key, bytes)):
      infoSpec = """The key of a cleanup function is an int, None, or
      memory Python does not copy, as bytes or a bytearray, and was
      handed a '%s'."""
      raise TypeError(' '.join((infoSpec % type(key).__name__).split()))
    return CuteMixin._memoryOf(key, None, False)[0]

  @staticmethod
  def _cuteRhiKept() -> Tuple[Dict[int, Tuple[Any, ...]], Any, Iterator]:
    """
    Gives what the QRhi 'create' made go on using, made once and kept by
    the module, as C++ holds only addresses: the cute objects, for each
    QRhi that is not gone yet, by its number; the function of C the ritual
    removing a QRhi calls with that number once it is gone, on whatever
    thread; and the numbers to come. A QRhi holding them itself would let
    go of them in an order Python picks, perhaps before it is removed.
    """
    state = globals().get('__kept_objects__', None)
    if state is None:
      kept = dict()

      def drop(held: int) -> None:
        """Lets go of what a QRhi used that is gone."""
        kept.pop(held, None)

      state = (
          kept, ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__kept_objects__', state)
    return state

  @staticmethod
  def _cuteRhiEnd() -> Any:
    """
    Gives the function of C Qt calls as it has run the cleanup functions of
    a QRhi, made once and kept by the module, as C++ holds only its address;
    see '_endAt'.
    """
    ended = globals().get('__ended_function__', None)
    if ended is None:

      def end(address: int) -> None:
        """Ends what belongs to a QRhi, for Qt."""
        try:
          QRhi._endAt(address)
        except BaseException as exception:
          Rituals.keepException(exception)

      #  Of two threads asking at once, the second takes what the first
      #  made.
      made = ctypes.CFUNCTYPE(None, ctypes.c_void_p)(end)
      ended = globals().setdefault('__ended_function__', made)
    return ended

  @staticmethod
  def _cuteRhiCleanup() -> Tuple[Dict[int, Callable], Any, Any, Iterator]:
    """
    Gives what the cleanup functions of every QRhi go through, made once
    and kept by the module, as C++ holds only addresses: the functions Qt
    still holds, each by the number Qt hands back with it; the two
    functions of C every one of them is added with, which Qt calls as a
    QRhi is removed and as it lets go of a function; and the numbers to
    come.
    """
    state = globals().get('__cleanup_functions__', None)
    if state is None:
      waiting = dict()

      def call(held: int, address: int) -> None:
        """Hands a QRhi Qt is removing to one of its functions, for
        Qt."""
        if Rituals.hasKeptException():
          return
        try:
          waiting[held](QRhi._cuteAt(address))
        except BaseException as exception:
          Rituals.keepException(exception)

      def drop(held: int) -> None:
        """Lets go of a function Qt is done with."""
        waiting.pop(held, None)

      state = (
          waiting,
          ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)(call),
          ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__cleanup_functions__', state)
    return state
