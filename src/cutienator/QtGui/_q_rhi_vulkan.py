"""
QRhiVulkan binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QRhiVulkan to be private: it declares the class in a header it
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
from . import QRhi, QRhiBuffer, QRhiCommandBuffer, QRhiImplementation
from . import QRhiPassResourceTracker, QRhiRenderBuffer, QRhiSampler
from . import QRhiTexture, QRhiTextureRenderTarget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QSize
  from . import QColor, QMatrix4x4, QRhiAdapter, QRhiComputePipeline
  from . import QRhiDepthStencilClearValue, QRhiDriverInfo
  from . import QRhiGraphicsPipeline, QRhiNativeHandles, QRhiRenderTarget
  from . import QRhiResourceUpdateBatch, QRhiScissor
  from . import QRhiShaderResourceBindings, QRhiShadingRateMap, QRhiStats
  from . import QRhiSwapChain, QRhiTextureRenderTargetDescription
  from . import QRhiTextureSubresourceUploadDescription, QRhiViewport
  from . import QVkBuffer, QVkCommandBuffer, QVkRenderBuffer, QVkTexture
  from . import QVkTextureRenderTarget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QColor = WAIT['QColor']
  QRhiComputePipeline = WAIT['QRhiComputePipeline']
  QRhiDepthStencilClearValue = WAIT['QRhiDepthStencilClearValue']
  QRhiGraphicsPipeline = WAIT['QRhiGraphicsPipeline']
  QRhiNativeHandles = WAIT['QRhiNativeHandles']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QRhiScissor = WAIT['QRhiScissor']
  QRhiShaderResourceBindings = WAIT['QRhiShaderResourceBindings']
  QRhiSwapChain = WAIT['QRhiSwapChain']
  QRhiTextureRenderTargetDescription = WAIT['QRhiTextureRenderTargetDescription']
  QRhiTextureSubresourceUploadDescription = WAIT['QRhiTextureSubresourceUploadDescription']
  QRhiViewport = WAIT['QRhiViewport']
  QSize = WAIT['QSize']
  QVkBuffer = WAIT['QVkBuffer']
  QVkCommandBuffer = WAIT['QVkCommandBuffer']
  QVkRenderBuffer = WAIT['QVkRenderBuffer']
  QVkTexture = WAIT['QVkTexture']
  QVkTextureRenderTarget = WAIT['QVkTextureRenderTarget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRhiVulkan(QRhiImplementation):
  """
  The cute side of Qt's QRhiVulkan: a plain Python object standing in front
  of one C++ QRhiVulkan.

  It is built on the cute 'QRhiImplementation', as Qt's QRhiVulkan is built
  on Qt's QRhiImplementation, and has everything that class has.

  C++ hands a QRhiVulkan around as a copy, so every C++ QRhiVulkan behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRhiVulkan that has a ritual and that Python can
  call so far, 69 names in all: 'create', 'destroy',
  'enumerateAdaptersBeforeCreate', 'createGraphicsPipeline',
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
  'setPipelineCacheData', 'prepareUploadSubres',
  'enqueueTransitionPassResources', 'trackedRegisterBuffer',
  'trackedRegisterTexture', 'activateTextureRenderTarget',
  'trackedBufferBarrier', 'depthStencilExplicitBarrier',
  'elapsedSecondsFromTimestamp', 'printDeviceLossErrorInfo'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's QRhiVulkan that Python can read are
  attributes, 43 in all: 'inst', 'maybeWindow', 'requestedDeviceExtensions',
  'importedDevice', 'physDev', 'dev', 'gfxQueueFamilyIdx', 'gfxQueueIdx',
  'gfxQueue', 'timestampValidBits', 'importedAllocator', 'allocator', 'f',
  'df', 'rhiFlags', 'ubufAlign', 'texbufAlign', 'deviceLost',
  'releaseCachedResourcesCalledBeforeFrameStart',
  'vkSetDebugUtilsObjectNameEXT', 'vkCmdBeginDebugUtilsLabelEXT',
  'vkCmdEndDebugUtilsLabelEXT', 'vkCmdInsertDebugUtilsLabelEXT',
  'vkCreateSwapchainKHR', 'vkDestroySwapchainKHR', 'vkGetSwapchainImagesKHR',
  'vkAcquireNextImageKHR', 'vkQueuePresentKHR',
  'vkGetPhysicalDeviceSurfaceCapabilitiesKHR',
  'vkGetPhysicalDeviceSurfaceFormatsKHR',
  'vkGetPhysicalDeviceSurfacePresentModesKHR', 'vkCreateRenderPass2KHR',
  'vkGetDeviceFaultInfoEXT', 'pipelineCache', 'timestampQueryPool',
  'timestampQueryPoolMap', 'clipCorrectMatrix', 'currentSwapChain',
  'swapchains', 'nativeHandlesStruct', 'driverInfoStruct', 'releaseQueue',
  'vkCmdSetFragmentShadingRateKHR'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRhi::FrameOpResult QRhiVulkan::beginFrame(QRhiSwapChain
    *swapChain, QRhi::BeginFrameFlags flags)': names the enum
    'QRhi::BeginFrameFlag', whose class cannot be named here.
  - Qt's 'QRhi::FrameOpResult
    QRhiVulkan::beginOffscreenFrame(QRhiCommandBuffer **cb,
    QRhi::BeginFrameFlags flags)': names the enum 'QRhi::BeginFrameFlag',
    whose class cannot be named here.
  - Qt's 'VkDeviceSize QRhiVulkan::subresUploadByteSize(const
    QRhiTextureSubresourceUploadDescription &subresDesc) const': gives a type
    Python has no way to take yet.
  - Qt's 'void QRhiVulkan::setObjectName(uint64_t object, VkObjectType type,
    const QByteArray &name, int slot)': takes a type Python has no way to
    hand over yet.
  - Qt's 'void QRhiVulkan::trackedImageBarrier(QVkCommandBuffer *cbD,
    QVkTexture *texD, VkImageLayout layout, VkAccessFlags access,
    VkPipelineStageFlags stage)': takes a type Python has no way to hand over
    yet.
  - Qt's 'void QRhiVulkan::subresourceBarrier(QVkCommandBuffer *cbD, VkImage
    image, VkImageLayout oldLayout, VkImageLayout newLayout, VkAccessFlags
    srcAccess, VkAccessFlags dstAccess, VkPipelineStageFlags srcStage,
    VkPipelineStageFlags dstStage, int startLayer, int layerCount, int
    startLevel, int levelCount)': takes a type Python has no way to hand over
    yet.
  - Qt's 'void QRhiVulkan::printExtraErrorInfo(VkResult err)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QRhiVulkan::~QRhiVulkan()': the destructor: Python removes its C++
    QRhiVulkan by it, and has no other use for it.
  - Qt's 'writes the data member VkPhysicalDevice QRhiVulkan::physDev': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkDevice QRhiVulkan::dev': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkQueue QRhiVulkan::gfxQueue': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QVkAllocator QRhiVulkan::allocator': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QVulkanFunctions * QRhiVulkan::f': a data
    member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QVulkanDeviceFunctions * QRhiVulkan::df': a
    data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkSetDebugUtilsObjectNameEXT
    QRhiVulkan::vkSetDebugUtilsObjectNameEXT': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkCmdBeginDebugUtilsLabelEXT
    QRhiVulkan::vkCmdBeginDebugUtilsLabelEXT': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkCmdEndDebugUtilsLabelEXT
    QRhiVulkan::vkCmdEndDebugUtilsLabelEXT': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkCmdInsertDebugUtilsLabelEXT
    QRhiVulkan::vkCmdInsertDebugUtilsLabelEXT': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkCreateSwapchainKHR
    QRhiVulkan::vkCreateSwapchainKHR': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member PFN_vkDestroySwapchainKHR
    QRhiVulkan::vkDestroySwapchainKHR': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member PFN_vkGetSwapchainImagesKHR
    QRhiVulkan::vkGetSwapchainImagesKHR': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member PFN_vkAcquireNextImageKHR
    QRhiVulkan::vkAcquireNextImageKHR': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member PFN_vkQueuePresentKHR
    QRhiVulkan::vkQueuePresentKHR': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member
    PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    QRhiVulkan::vkGetPhysicalDeviceSurfaceCapabilitiesKHR': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
    QRhiVulkan::vkGetPhysicalDeviceSurfaceFormatsKHR': a data member of a
    type Python has no way to hand over yet.
  - Qt's 'writes the data member
    PFN_vkGetPhysicalDeviceSurfacePresentModesKHR
    QRhiVulkan::vkGetPhysicalDeviceSurfacePresentModesKHR': a data member of
    a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkCreateRenderPass2KHR
    QRhiVulkan::vkCreateRenderPass2KHR': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member PFN_vkGetDeviceFaultInfoEXT
    QRhiVulkan::vkGetDeviceFaultInfoEXT': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member VkPipelineCache QRhiVulkan::pipelineCache':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member VkQueryPool QRhiVulkan::timestampQueryPool':
    a data member of a type Python has no way to hand over yet.
  - Qt's 'writes the data member PFN_vkCmdSetFragmentShadingRateKHR
    QRhiVulkan::vkCmdSetFragmentShadingRateKHR': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  30 of the 108 functions Qt declares: 27 Qt's library has no name for it,
  and its code in Qt's source does not compile apart from its file; 3 leans
  on 'QRhiVulkan.

  What to expect
  --------------

  - The C++ QRhiVulkan is created at the first use, not by 'QRhiVulkan(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRhiVulkan back gives a copy the ritual made for
    Python, in a new cute QRhiVulkan.
  - Each name of Qt's QRhiVulkan that has no cute function yet, '__init__',
    'allocateDescriptorSet', 'chooseTransientImageMemType',
    'createDefaultRenderPass', 'createDescriptorPool',
    'createOffscreenRenderPass', 'createShader', 'createTransientImage',
    'effectiveSampleCountBits', 'endAndEnqueueSecondaryCommandBuffer',
    'endAndSubmitPrimaryCommandBuffer', 'enqueueResourceUpdates',
    'ensureCommandPoolForNewFrame', 'ensurePipelineCache',
    'executeBufferHostWritesForSlot', 'executeDeferredReleases',
    'finishActiveReadbacks', 'optimalDepthStencilFormat', 'prepareNewFrame',
    'printExtraErrorInfo', 'recordPrimaryCommandBuffer',
    'recordTransitionPassResources', 'recreateSwapChain',
    'releaseSwapChainResources', 'setAllocationName', 'setDefaultScissor',
    'setObjectName', 'startPrimaryCommandBuffer',
    'startSecondaryCommandBuffer', 'subresUploadByteSize',
    'subresourceBarrier', 'trackedImageBarrier',
    'updateShaderResourceBindings', 'waitCommandCompletion', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QRhiVulkan, each a class in here as in C++.

  class BufferReadback(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiVulkan::BufferReadback: a plain Python object
    standing in front of one C++ QRhiVulkan::BufferReadback.

    C++ hands a QRhiVulkan::BufferReadback around as a copy, so every C++
    QRhiVulkan::BufferReadback behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRhiVulkan::BufferReadback yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiVulkan::BufferReadback that Python can read are attributes, 5 in all:
    'activeFrameSlot', 'result', 'byteSize', 'stagingBuf', 'stagingAlloc';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiVulkan::BufferReadback::~BufferReadback()': the destructor:
      Python removes its C++ QRhiVulkan::BufferReadback by it, and has no
      other use for it.
    - Qt's 'writes the data member VkBuffer
      QRhiVulkan::BufferReadback::stagingBuf': a data member of a type Python
      has no way to hand over yet.
    - Qt's 'writes the data member QVkAlloc
      QRhiVulkan::BufferReadback::stagingAlloc': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QRhiVulkan::BufferReadback is created at the first use, not by
      'QRhiVulkan::BufferReadback(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiVulkan::BufferReadback back gives a copy the
      ritual made for Python, in a new cute QRhiVulkan::BufferReadback.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiVulkan::BufferReadback'

    #  Qt's '~QRhiVulkan::BufferReadback()'. Naming it makes this a value
    #  class: Python owns every C++ QRhiVulkan::BufferReadback behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QRhiVulkan14BufferReadbackD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiVulkan::BufferReadback, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    activeFrameSlot = Field()
    result = Field()
    byteSize = Field()
    stagingBuf = Field()
    stagingAlloc = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @activeFrameSlot.GET
    def _getActiveFrameSlot(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiVulkan::BufferReadback::activeFrameSlot'.
      """
      #  reads the data member int
      #      QRhiVulkan::BufferReadback::activeFrameSlot
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan14BufferReadback15activeFrameSlot',
      )

    @result.GET
    def _getResult(self) -> Optional[QRhiReadbackResult]:
      """
      Reads Qt's data member 'QRhiReadbackResult *
      QRhiVulkan::BufferReadback::result'.
      """
      #  reads the data member QRhiReadbackResult *
      #      QRhiVulkan::BufferReadback::result
      address = self.uglySide.call(
          'ritual_get_10QRhiVulkan14BufferReadback6result',
      )
      from . import QRhiReadbackResult
      return QRhiReadbackResult._cuteAt(address)

    @byteSize.GET
    def _getByteSize(self) -> int:
      """
      Reads Qt's data member 'quint32 QRhiVulkan::BufferReadback::byteSize'.
      """
      #  reads the data member quint32 QRhiVulkan::BufferReadback::byteSize
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan14BufferReadback8byteSize',
      )

    @stagingBuf.GET
    def _getStagingBuf(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkBuffer
      QRhiVulkan::BufferReadback::stagingBuf'.
      """
      #  reads the data member VkBuffer
      #      QRhiVulkan::BufferReadback::stagingBuf
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan14BufferReadback10stagingBuf',
      )

    @stagingAlloc.GET
    def _getStagingAlloc(self) -> Optional[int]:
      """
      Reads Qt's data member 'QVkAlloc
      QRhiVulkan::BufferReadback::stagingAlloc'.
      """
      #  reads the data member QVkAlloc
      #      QRhiVulkan::BufferReadback::stagingAlloc
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan14BufferReadback12stagingAlloc',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @activeFrameSlot.SET
    def _setActiveFrameSlot(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiVulkan::BufferReadback::activeFrameSlot'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('activeFrameSlot', value, int)
      #  writes the data member int
      #      QRhiVulkan::BufferReadback::activeFrameSlot
      self.uglySide.call(
          'ritual_set_10QRhiVulkan14BufferReadback15activeFrameSlot', value,
      )

    @result.SET
    def _setResult(self, value: QRhiReadbackResult) -> None:
      """
      Writes Qt's data member 'QRhiReadbackResult *
      QRhiVulkan::BufferReadback::result'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QRhiReadbackResult
      if not isinstance(value, (QRhiReadbackResult, NoneType)):
        raise TypeException('result', value, QRhiReadbackResult, NoneType)
      #  writes the data member QRhiReadbackResult *
      #      QRhiVulkan::BufferReadback::result
      self.uglySide.call(
          'ritual_set_10QRhiVulkan14BufferReadback6result',
          self._addressOf(value),
      )

    @byteSize.SET
    def _setByteSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QRhiVulkan::BufferReadback::byteSize'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteSize', value, int)
      #  writes the data member quint32 QRhiVulkan::BufferReadback::byteSize
      self.uglySide.call(
          'ritual_set_10QRhiVulkan14BufferReadback8byteSize', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> BufferReadback:
      """
      Gives a new QRhiVulkan::BufferReadback made by Qt's copy constructor: a
      C++ QRhiVulkan::BufferReadback of its own, which Python owns, holding
      what this one holds.
      """
      return QRhiVulkan.BufferReadback(self)

    def __deepcopy__(self, memo: dict) -> BufferReadback:
      """As '__copy__': C++ copies a QRhiVulkan::BufferReadback whole."""
      return QRhiVulkan.BufferReadback(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::BufferReadback::BufferReadback()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-bufferreadback.html#BufferReadback
      """
      #  QRhiVulkan::BufferReadback::BufferReadback()
      self._noteCreation(QRhiVulkan.BufferReadback, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QRhiVulkan14BufferReadbackC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QRhiVulkan.BufferReadback) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::BufferReadback::BufferReadback(const
      QRhiVulkan::BufferReadback &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-bufferreadback.html#BufferReadback

      Parameters
      ----------

      other : QRhiVulkan.BufferReadback
        Passed on as a value: Qt reads the C++ QRhiVulkan::BufferReadback,
        which stays Python's own.
      """
      #  QRhiVulkan::BufferReadback::BufferReadback(const
      #      QRhiVulkan::BufferReadback &other)
      self._noteCreation(QRhiVulkan.BufferReadback, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QRhiVulkan14BufferReadbackC1ERKS0_',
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

  class DeferredReleaseEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiVulkan::DeferredReleaseEntry: a plain Python
    object standing in front of one C++ QRhiVulkan::DeferredReleaseEntry.

    C++ hands a QRhiVulkan::DeferredReleaseEntry around as a copy, so every
    C++ QRhiVulkan::DeferredReleaseEntry behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QRhiVulkan::DeferredReleaseEntry yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiVulkan::DeferredReleaseEntry that Python can read are attributes, 2
    in all: 'type', 'lastActiveFrameSlot'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiVulkan::DeferredReleaseEntry::~DeferredReleaseEntry()': the
      destructor: Python removes its C++ QRhiVulkan::DeferredReleaseEntry by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QRhiVulkan::DeferredReleaseEntry is created at the first use,
      not by 'QRhiVulkan::DeferredReleaseEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiVulkan::DeferredReleaseEntry back gives a copy
      the ritual made for Python, in a new cute
      QRhiVulkan::DeferredReleaseEntry.
    """

    #  The enums Qt writes inside QRhiVulkan::DeferredReleaseEntry, each a
    #  class in here as in C++, and the names Qt has for the combinations of
    #  its flags enums.

    class Type(CuteNum):
      """
      The enum 'QRhiVulkan::DeferredReleaseEntry::Type' of Qt, with the 10
      names Qt gives in it.
      """

      Pipeline = Kee[int](0)
      ShaderResourceBindings = Kee[int](1)
      Buffer = Kee[int](2)
      RenderBuffer = Kee[int](3)
      Texture = Kee[int](4)
      Sampler = Kee[int](5)
      TextureRenderTarget = Kee[int](6)
      RenderPass = Kee[int](7)
      StagingBuffer = Kee[int](8)
      SecondaryCommandBuffer = Kee[int](9)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiVulkan::DeferredReleaseEntry'

    #  Qt's '~QRhiVulkan::DeferredReleaseEntry()'. Naming it makes this a
    #  value class: Python owns every C++ QRhiVulkan::DeferredReleaseEntry
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QRhiVulkan20DeferredReleaseEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiVulkan::DeferredReleaseEntry, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    type = Field()
    lastActiveFrameSlot = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QRhiVulkan::DeferredReleaseEntry::Type
      QRhiVulkan::DeferredReleaseEntry::type'.
      """
      #  reads the data member Type QRhiVulkan::DeferredReleaseEntry::type
      return QRhiVulkan.DeferredReleaseEntry.Type(self.uglySide.call(
          'ritual_get_10QRhiVulkan20DeferredReleaseEntry4type',
      ))

    @lastActiveFrameSlot.GET
    def _getLastActiveFrameSlot(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiVulkan::DeferredReleaseEntry::lastActiveFrameSlot'.
      """
      #  reads the data member int
      #      QRhiVulkan::DeferredReleaseEntry::lastActiveFrameSlot
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan20DeferredReleaseEntry19lastActiveFrameSl'
          'ot',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QRhiVulkan::DeferredReleaseEntry::Type
      QRhiVulkan::DeferredReleaseEntry::type'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiVulkan.DeferredReleaseEntry.Type):
        raise TypeException(
            'type', value, QRhiVulkan.DeferredReleaseEntry.Type)
      #  writes the data member Type QRhiVulkan::DeferredReleaseEntry::type
      self.uglySide.call(
          'ritual_set_10QRhiVulkan20DeferredReleaseEntry4type', value.value,
      )

    @lastActiveFrameSlot.SET
    def _setLastActiveFrameSlot(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiVulkan::DeferredReleaseEntry::lastActiveFrameSlot'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('lastActiveFrameSlot', value, int)
      #  writes the data member int
      #      QRhiVulkan::DeferredReleaseEntry::lastActiveFrameSlot
      self.uglySide.call(
          'ritual_set_10QRhiVulkan20DeferredReleaseEntry19lastActiveFrameSl'
          'ot',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DeferredReleaseEntry:
      """
      Gives a new QRhiVulkan::DeferredReleaseEntry made by Qt's copy
      constructor: a C++ QRhiVulkan::DeferredReleaseEntry of its own, which
      Python owns, holding what this one holds.
      """
      return QRhiVulkan.DeferredReleaseEntry(self)

    def __deepcopy__(self, memo: dict) -> DeferredReleaseEntry:
      """As '__copy__': C++ copies a QRhiVulkan::DeferredReleaseEntry whole."""
      return QRhiVulkan.DeferredReleaseEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::DeferredReleaseEntry::DeferredReleaseEntry()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-deferredreleaseentry.html
      """
      #  QRhiVulkan::DeferredReleaseEntry::DeferredReleaseEntry()
      self._noteCreation(
          QRhiVulkan.DeferredReleaseEntry, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QRhiVulkan20DeferredReleaseEntryC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiVulkan.DeferredReleaseEntry) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::DeferredReleaseEntry::DeferredReleaseEntry(const
      QRhiVulkan::DeferredReleaseEntry &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-deferredreleaseentry.html

      Parameters
      ----------

      other : QRhiVulkan.DeferredReleaseEntry
        Passed on as a value: Qt reads the C++
        QRhiVulkan::DeferredReleaseEntry, which stays Python's own.
      """
      #  QRhiVulkan::DeferredReleaseEntry::DeferredReleaseEntry(const
      #      QRhiVulkan::DeferredReleaseEntry &other)
      self._noteCreation(
          QRhiVulkan.DeferredReleaseEntry, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QRhiVulkan20DeferredReleaseEntryC1ERKS0_',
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

  #  Qt's 'QList<QRhiVulkan::DeferredReleaseEntry>': the list of
  #  QRhiVulkan::DeferredReleaseEntry, which 'QList[DeferredReleaseEntry]'
  #  gives. It is made here, so that there is one as soon as there can be a
  #  QRhiVulkan::DeferredReleaseEntry.
  QList.createSpecialization(
      DeferredReleaseEntry, 'value',
      make='ritual_list_make_QRhiVulkan__DeferredReleaseEntry',
      add='ritual_list_add_QRhiVulkan__DeferredReleaseEntry',
      size='ritual_list_size_QRhiVulkan__DeferredReleaseEntry',
      at='ritual_list_at_QRhiVulkan__DeferredReleaseEntry',
      drop='ritual_list_drop_QRhiVulkan__DeferredReleaseEntry',
  )

  class DescriptorPoolData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiVulkan::DescriptorPoolData: a plain Python
    object standing in front of one C++ QRhiVulkan::DescriptorPoolData.

    C++ hands a QRhiVulkan::DescriptorPoolData around as a copy, so every C++
    QRhiVulkan::DescriptorPoolData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRhiVulkan::DescriptorPoolData yet. It can be made
    from Python, in 3 ways; see '__init__'. The data members of Qt's
    QRhiVulkan::DescriptorPoolData that Python can read are attributes, 3 in
    all: 'pool', 'refCount', 'allocedDescSets'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiVulkan::DescriptorPoolData::~DescriptorPoolData()': the
      destructor: Python removes its C++ QRhiVulkan::DescriptorPoolData by
      it, and has no other use for it.
    - Qt's 'writes the data member VkDescriptorPool
      QRhiVulkan::DescriptorPoolData::pool': a data member of a type Python
      has no way to hand over yet.

    What to expect
    --------------

    - The C++ QRhiVulkan::DescriptorPoolData is created at the first use, not
      by 'QRhiVulkan::DescriptorPoolData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiVulkan::DescriptorPoolData back gives a copy
      the ritual made for Python, in a new cute
      QRhiVulkan::DescriptorPoolData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiVulkan::DescriptorPoolData'

    #  Qt's '~QRhiVulkan::DescriptorPoolData()'. Naming it makes this a value
    #  class: Python owns every C++ QRhiVulkan::DescriptorPoolData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QRhiVulkan18DescriptorPoolDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiVulkan::DescriptorPoolData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    pool = Field()
    refCount = Field()
    allocedDescSets = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @pool.GET
    def _getPool(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkDescriptorPool
      QRhiVulkan::DescriptorPoolData::pool'.
      """
      #  reads the data member VkDescriptorPool
      #      QRhiVulkan::DescriptorPoolData::pool
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan18DescriptorPoolData4pool',
      )

    @refCount.GET
    def _getRefCount(self) -> int:
      """
      Reads Qt's data member 'int QRhiVulkan::DescriptorPoolData::refCount'.
      """
      #  reads the data member int QRhiVulkan::DescriptorPoolData::refCount
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan18DescriptorPoolData8refCount',
      )

    @allocedDescSets.GET
    def _getAllocedDescSets(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiVulkan::DescriptorPoolData::allocedDescSets'.
      """
      #  reads the data member int
      #      QRhiVulkan::DescriptorPoolData::allocedDescSets
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan18DescriptorPoolData15allocedDescSets',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @refCount.SET
    def _setRefCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int QRhiVulkan::DescriptorPoolData::refCount'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('refCount', value, int)
      #  writes the data member int QRhiVulkan::DescriptorPoolData::refCount
      self.uglySide.call(
          'ritual_set_10QRhiVulkan18DescriptorPoolData8refCount', value,
      )

    @allocedDescSets.SET
    def _setAllocedDescSets(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiVulkan::DescriptorPoolData::allocedDescSets'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('allocedDescSets', value, int)
      #  writes the data member int
      #      QRhiVulkan::DescriptorPoolData::allocedDescSets
      self.uglySide.call(
          'ritual_set_10QRhiVulkan18DescriptorPoolData15allocedDescSets',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DescriptorPoolData:
      """
      Gives a new QRhiVulkan::DescriptorPoolData made by Qt's copy
      constructor: a C++ QRhiVulkan::DescriptorPoolData of its own, which
      Python owns, holding what this one holds.
      """
      return QRhiVulkan.DescriptorPoolData(self)

    def __deepcopy__(self, memo: dict) -> DescriptorPoolData:
      """As '__copy__': C++ copies a QRhiVulkan::DescriptorPoolData whole."""
      return QRhiVulkan.DescriptorPoolData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::DescriptorPoolData::DescriptorPoolData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-descriptorpooldata.html
      """
      #  QRhiVulkan::DescriptorPoolData::DescriptorPoolData()
      self._noteCreation(
          QRhiVulkan.DescriptorPoolData, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QRhiVulkan18DescriptorPoolDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiVulkan.DescriptorPoolData) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::DescriptorPoolData::DescriptorPoolData(const
      QRhiVulkan::DescriptorPoolData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-descriptorpooldata.html

      Parameters
      ----------

      other : QRhiVulkan.DescriptorPoolData
        Passed on as a value: Qt reads the C++
        QRhiVulkan::DescriptorPoolData, which stays Python's own.
      """
      #  QRhiVulkan::DescriptorPoolData::DescriptorPoolData(const
      #      QRhiVulkan::DescriptorPoolData &other)
      self._noteCreation(
          QRhiVulkan.DescriptorPoolData, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QRhiVulkan18DescriptorPoolDataC1ERKS0_',
              self._valueOf(other),
          ))

    @overload(int)
    @overload(NoneType)
    def __init__(self, pool_: Optional[int]) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::DescriptorPoolData::DescriptorPoolData(VkDescriptorPool
      pool_)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-descriptorpooldata.html

      Parameters
      ----------

      pool_ : Optional[int]
        The address of a 'struct VkDescriptorPool_T', which no cute class
        stands for, as a number: an int, passed on as it is. None is passed
        on as no address.
      """
      #  QRhiVulkan::DescriptorPoolData::DescriptorPoolData(VkDescriptorPool
      #      pool_)
      self._noteCreation(
          QRhiVulkan.DescriptorPoolData, lambda: Rituals.callFrom(
              'QtGui',
              'ritual_ZN10QRhiVulkan18DescriptorPoolDataC1EP18VkDescriptorP'
              'ool_T',
              pool_,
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

  class OffscreenFrame(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiVulkan::OffscreenFrame: a plain Python object
    standing in front of one C++ QRhiVulkan::OffscreenFrame.

    C++ hands a QRhiVulkan::OffscreenFrame around as a copy, so every C++
    QRhiVulkan::OffscreenFrame behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRhiVulkan::OffscreenFrame yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiVulkan::OffscreenFrame that Python can read are attributes, 1 in all:
    'active'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiVulkan::OffscreenFrame::~OffscreenFrame()': the destructor:
      Python removes its C++ QRhiVulkan::OffscreenFrame by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QRhiVulkan::OffscreenFrame is created at the first use, not by
      'QRhiVulkan::OffscreenFrame(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiVulkan::OffscreenFrame back gives a copy the
      ritual made for Python, in a new cute QRhiVulkan::OffscreenFrame.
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
    __qt_class__ = 'QRhiVulkan::OffscreenFrame'

    #  What C++ makes a QRhiVulkan::OffscreenFrame of, unasked, where a
    #  QRhiVulkan::OffscreenFrame is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QRhiVulkan::OffscreenFrame is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QRhiImplementation',)

    #  Qt's '~QRhiVulkan::OffscreenFrame()'. Naming it makes this a value
    #  class: Python owns every C++ QRhiVulkan::OffscreenFrame behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QRhiVulkan14OffscreenFrameD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiVulkan::OffscreenFrame, each read and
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
      Reads Qt's data member 'bool QRhiVulkan::OffscreenFrame::active'.
      """
      #  reads the data member bool QRhiVulkan::OffscreenFrame::active
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan14OffscreenFrame6active',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @active.SET
    def _setActive(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QRhiVulkan::OffscreenFrame::active'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('active', value, bool)
      #  writes the data member bool QRhiVulkan::OffscreenFrame::active
      self.uglySide.call(
          'ritual_set_10QRhiVulkan14OffscreenFrame6active', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> OffscreenFrame:
      """
      Gives a new QRhiVulkan::OffscreenFrame made by Qt's copy constructor: a
      C++ QRhiVulkan::OffscreenFrame of its own, which Python owns, holding
      what this one holds.
      """
      return QRhiVulkan.OffscreenFrame(self)

    def __deepcopy__(self, memo: dict) -> OffscreenFrame:
      """As '__copy__': C++ copies a QRhiVulkan::OffscreenFrame whole."""
      return QRhiVulkan.OffscreenFrame(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QRhiImplementation)
    @overload(NoneType)
    def __init__(self, rhi: Optional[QRhiImplementation]) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::OffscreenFrame::OffscreenFrame(QRhiImplementation *rhi)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-offscreenframe.html#OffscreenFrame

      Parameters
      ----------

      rhi : Optional[QRhiImplementation]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QRhiVulkan::OffscreenFrame::OffscreenFrame(QRhiImplementation *rhi)
      self._noteCreation(QRhiVulkan.OffscreenFrame, lambda: Rituals.callFrom(
          'QtGui',
          'ritual_ZN10QRhiVulkan14OffscreenFrameC1EP18QRhiImplementation',
          self._addressOf(rhi),
      ))

    @overload(THIS)
    def __init__(self, other: QRhiVulkan.OffscreenFrame) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::OffscreenFrame::OffscreenFrame(const
      QRhiVulkan::OffscreenFrame &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-offscreenframe.html#OffscreenFrame

      Parameters
      ----------

      other : QRhiVulkan.OffscreenFrame
        Passed on as a value: Qt reads the C++ QRhiVulkan::OffscreenFrame,
        which stays Python's own.
      """
      #  QRhiVulkan::OffscreenFrame::OffscreenFrame(const
      #      QRhiVulkan::OffscreenFrame &other)
      self._noteCreation(QRhiVulkan.OffscreenFrame, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN10QRhiVulkan14OffscreenFrameC1ERKS0_',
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

  class TextureReadback(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QRhiVulkan::TextureReadback: a plain Python object
    standing in front of one C++ QRhiVulkan::TextureReadback.

    C++ hands a QRhiVulkan::TextureReadback around as a copy, so every C++
    QRhiVulkan::TextureReadback behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QRhiVulkan::TextureReadback yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QRhiVulkan::TextureReadback that Python can read are attributes, 8 in
    all: 'activeFrameSlot', 'desc', 'result', 'stagingBuf', 'stagingAlloc',
    'byteSize', 'rect', 'format'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QRhiVulkan::TextureReadback::~TextureReadback()': the destructor:
      Python removes its C++ QRhiVulkan::TextureReadback by it, and has no
      other use for it.
    - Qt's 'writes the data member VkBuffer
      QRhiVulkan::TextureReadback::stagingBuf': a data member of a type
      Python has no way to hand over yet.
    - Qt's 'writes the data member QVkAlloc
      QRhiVulkan::TextureReadback::stagingAlloc': a data member of a type
      Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QRhiVulkan::TextureReadback is created at the first use, not by
      'QRhiVulkan::TextureReadback(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QRhiVulkan::TextureReadback back gives a copy the
      ritual made for Python, in a new cute QRhiVulkan::TextureReadback.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QRhiVulkan::TextureReadback'

    #  Qt's '~QRhiVulkan::TextureReadback()'. Naming it makes this a value
    #  class: Python owns every C++ QRhiVulkan::TextureReadback behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QRhiVulkan15TextureReadbackD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QRhiVulkan::TextureReadback, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    activeFrameSlot = Field()
    desc = Field()
    result = Field()
    stagingBuf = Field()
    stagingAlloc = Field()
    byteSize = Field()
    rect = Field()
    format = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @activeFrameSlot.GET
    def _getActiveFrameSlot(self) -> int:
      """
      Reads Qt's data member 'int
      QRhiVulkan::TextureReadback::activeFrameSlot'.
      """
      #  reads the data member int
      #      QRhiVulkan::TextureReadback::activeFrameSlot
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback15activeFrameSlot',
      )

    @desc.GET
    def _getDesc(self) -> QRhiReadbackDescription:
      """
      Reads Qt's data member 'QRhiReadbackDescription
      QRhiVulkan::TextureReadback::desc' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QRhiVulkan::TextureReadback. It keeps this object alive while it is
      held.
      """
      #  reads the data member QRhiReadbackDescription
      #      QRhiVulkan::TextureReadback::desc
      address = self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback4desc',
      )
      from . import QRhiReadbackDescription
      return QRhiReadbackDescription._cuteInside(address, self)

    @result.GET
    def _getResult(self) -> Optional[QRhiReadbackResult]:
      """
      Reads Qt's data member 'QRhiReadbackResult *
      QRhiVulkan::TextureReadback::result'.
      """
      #  reads the data member QRhiReadbackResult *
      #      QRhiVulkan::TextureReadback::result
      address = self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback6result',
      )
      from . import QRhiReadbackResult
      return QRhiReadbackResult._cuteAt(address)

    @stagingBuf.GET
    def _getStagingBuf(self) -> Optional[int]:
      """
      Reads Qt's data member 'VkBuffer
      QRhiVulkan::TextureReadback::stagingBuf'.
      """
      #  reads the data member VkBuffer
      #      QRhiVulkan::TextureReadback::stagingBuf
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback10stagingBuf',
      )

    @stagingAlloc.GET
    def _getStagingAlloc(self) -> Optional[int]:
      """
      Reads Qt's data member 'QVkAlloc
      QRhiVulkan::TextureReadback::stagingAlloc'.
      """
      #  reads the data member QVkAlloc
      #      QRhiVulkan::TextureReadback::stagingAlloc
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback12stagingAlloc',
      )

    @byteSize.GET
    def _getByteSize(self) -> int:
      """
      Reads Qt's data member 'quint32 QRhiVulkan::TextureReadback::byteSize'.
      """
      #  reads the data member quint32 QRhiVulkan::TextureReadback::byteSize
      return self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback8byteSize',
      )

    @rect.GET
    def _getRect(self) -> QRect:
      """
      Reads Qt's data member 'QRect QRhiVulkan::TextureReadback::rect' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QRhiVulkan::TextureReadback. It keeps this
      object alive while it is held.
      """
      #  reads the data member QRect QRhiVulkan::TextureReadback::rect
      address = self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback4rect',
      )
      from ..QtCore import QRect
      return QRect._cuteInside(address, self)

    @format.GET
    def _getFormat(self) -> QRhiTexture.Format:
      """
      Reads Qt's data member 'QRhiTexture::Format
      QRhiVulkan::TextureReadback::format'.
      """
      #  reads the data member QRhiTexture::Format
      #      QRhiVulkan::TextureReadback::format
      return QRhiTexture.Format(self.uglySide.call(
          'ritual_get_10QRhiVulkan15TextureReadback6format',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @activeFrameSlot.SET
    def _setActiveFrameSlot(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QRhiVulkan::TextureReadback::activeFrameSlot'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('activeFrameSlot', value, int)
      #  writes the data member int
      #      QRhiVulkan::TextureReadback::activeFrameSlot
      self.uglySide.call(
          'ritual_set_10QRhiVulkan15TextureReadback15activeFrameSlot', value,
      )

    @desc.SET
    def _setDesc(self, value: QRhiReadbackDescription) -> None:
      """
      Writes Qt's data member 'QRhiReadbackDescription
      QRhiVulkan::TextureReadback::desc'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      from . import QRhiReadbackDescription
      if not isinstance(value, QRhiReadbackDescription):
        raise TypeException('desc', value, QRhiReadbackDescription)
      #  writes the data member QRhiReadbackDescription
      #      QRhiVulkan::TextureReadback::desc
      self.uglySide.call(
          'ritual_set_10QRhiVulkan15TextureReadback4desc',
          self._valueOf(value),
      )

    @result.SET
    def _setResult(self, value: QRhiReadbackResult) -> None:
      """
      Writes Qt's data member 'QRhiReadbackResult *
      QRhiVulkan::TextureReadback::result'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QRhiReadbackResult
      if not isinstance(value, (QRhiReadbackResult, NoneType)):
        raise TypeException('result', value, QRhiReadbackResult, NoneType)
      #  writes the data member QRhiReadbackResult *
      #      QRhiVulkan::TextureReadback::result
      self.uglySide.call(
          'ritual_set_10QRhiVulkan15TextureReadback6result',
          self._addressOf(value),
      )

    @byteSize.SET
    def _setByteSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32
      QRhiVulkan::TextureReadback::byteSize'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteSize', value, int)
      #  writes the data member quint32 QRhiVulkan::TextureReadback::byteSize
      self.uglySide.call(
          'ritual_set_10QRhiVulkan15TextureReadback8byteSize', value,
      )

    @rect.SET
    def _setRect(self, value: QRect) -> None:
      """
      Writes Qt's data member 'QRect QRhiVulkan::TextureReadback::rect'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QRect
      if not isinstance(value, QRect):
        raise TypeException('rect', value, QRect)
      #  writes the data member QRect QRhiVulkan::TextureReadback::rect
      self.uglySide.call(
          'ritual_set_10QRhiVulkan15TextureReadback4rect',
          self._valueOf(value),
      )

    @format.SET
    def _setFormat(self, value: QRhiTexture.Format) -> None:
      """
      Writes Qt's data member 'QRhiTexture::Format
      QRhiVulkan::TextureReadback::format'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QRhiTexture.Format):
        raise TypeException('format', value, QRhiTexture.Format)
      #  writes the data member QRhiTexture::Format
      #      QRhiVulkan::TextureReadback::format
      self.uglySide.call(
          'ritual_set_10QRhiVulkan15TextureReadback6format', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TextureReadback:
      """
      Gives a new QRhiVulkan::TextureReadback made by Qt's copy constructor:
      a C++ QRhiVulkan::TextureReadback of its own, which Python owns,
      holding what this one holds.
      """
      return QRhiVulkan.TextureReadback(self)

    def __deepcopy__(self, memo: dict) -> TextureReadback:
      """As '__copy__': C++ copies a QRhiVulkan::TextureReadback whole."""
      return QRhiVulkan.TextureReadback(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::TextureReadback::TextureReadback()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-texturereadback.html#TextureReadback
      """
      #  QRhiVulkan::TextureReadback::TextureReadback()
      self._noteCreation(
          QRhiVulkan.TextureReadback, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QRhiVulkan15TextureReadbackC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QRhiVulkan.TextureReadback) -> None:
      """
      Notes what was given, for Qt's
      'QRhiVulkan::TextureReadback::TextureReadback(const
      QRhiVulkan::TextureReadback &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qrhivulkan-texturereadback.html#TextureReadback

      Parameters
      ----------

      other : QRhiVulkan.TextureReadback
        Passed on as a value: Qt reads the C++ QRhiVulkan::TextureReadback,
        which stays Python's own.
      """
      #  QRhiVulkan::TextureReadback::TextureReadback(const
      #      QRhiVulkan::TextureReadback &other)
      self._noteCreation(
          QRhiVulkan.TextureReadback, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QRhiVulkan15TextureReadbackC1ERKS0_',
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
  __qt_class__ = 'QRhiVulkan'

  #  A C++ QRhiVulkan Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRhiVulkan'

  #  Qt's '~QRhiVulkan()'. Naming it makes this a value class: Python owns
  #  every C++ QRhiVulkan behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QRhiVulkanD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRhiVulkan, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  inst = Field()
  maybeWindow = Field()
  requestedDeviceExtensions = Field()
  importedDevice = Field()
  physDev = Field()
  dev = Field()
  gfxQueueFamilyIdx = Field()
  gfxQueueIdx = Field()
  gfxQueue = Field()
  timestampValidBits = Field()
  importedAllocator = Field()
  allocator = Field()
  f = Field()
  df = Field()
  rhiFlags = Field()
  ubufAlign = Field()
  texbufAlign = Field()
  deviceLost = Field()
  releaseCachedResourcesCalledBeforeFrameStart = Field()
  vkSetDebugUtilsObjectNameEXT = Field()
  vkCmdBeginDebugUtilsLabelEXT = Field()
  vkCmdEndDebugUtilsLabelEXT = Field()
  vkCmdInsertDebugUtilsLabelEXT = Field()
  vkCreateSwapchainKHR = Field()
  vkDestroySwapchainKHR = Field()
  vkGetSwapchainImagesKHR = Field()
  vkAcquireNextImageKHR = Field()
  vkQueuePresentKHR = Field()
  vkGetPhysicalDeviceSurfaceCapabilitiesKHR = Field()
  vkGetPhysicalDeviceSurfaceFormatsKHR = Field()
  vkGetPhysicalDeviceSurfacePresentModesKHR = Field()
  vkCreateRenderPass2KHR = Field()
  vkGetDeviceFaultInfoEXT = Field()
  pipelineCache = Field()
  timestampQueryPool = Field()
  timestampQueryPoolMap = Field()
  clipCorrectMatrix = Field()
  currentSwapChain = Field()
  swapchains = Field()
  nativeHandlesStruct = Field()
  driverInfoStruct = Field()
  releaseQueue = Field()
  vkCmdSetFragmentShadingRateKHR = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inst.GET
  def _getInst(self) -> Optional[QVulkanInstance]:
    """
    Reads Qt's data member 'QVulkanInstance * QRhiVulkan::inst'.
    """
    #  reads the data member QVulkanInstance * QRhiVulkan::inst
    address = self.uglySide.call('ritual_get_10QRhiVulkan4inst')
    from . import QVulkanInstance
    return QVulkanInstance._cuteAt(address)

  @maybeWindow.GET
  def _getMaybeWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QRhiVulkan::maybeWindow'.
    """
    #  reads the data member QWindow * QRhiVulkan::maybeWindow
    address = self.uglySide.call('ritual_get_10QRhiVulkan11maybeWindow')
    from . import QWindow
    return QWindow._cuteAt(address)

  @requestedDeviceExtensions.GET
  def _getRequestedDeviceExtensions(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QByteArrayList
    QRhiVulkan::requestedDeviceExtensions' in place: what it gives stands for
    the member itself, and a change made through it changes this QRhiVulkan.
    It keeps this object alive while it is held.
    """
    #  reads the data member QByteArrayList
    #      QRhiVulkan::requestedDeviceExtensions
    address = self.uglySide.call(
        'ritual_get_10QRhiVulkan25requestedDeviceExtensions',
    )
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  @importedDevice.GET
  def _getImportedDevice(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiVulkan::importedDevice'.
    """
    #  reads the data member bool QRhiVulkan::importedDevice
    return self.uglySide.call('ritual_get_10QRhiVulkan14importedDevice')

  @physDev.GET
  def _getPhysDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkPhysicalDevice QRhiVulkan::physDev'.
    """
    #  reads the data member VkPhysicalDevice QRhiVulkan::physDev
    return self.uglySide.call('ritual_get_10QRhiVulkan7physDev')

  @dev.GET
  def _getDev(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkDevice QRhiVulkan::dev'.
    """
    #  reads the data member VkDevice QRhiVulkan::dev
    return self.uglySide.call('ritual_get_10QRhiVulkan3dev')

  @gfxQueueFamilyIdx.GET
  def _getGfxQueueFamilyIdx(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiVulkan::gfxQueueFamilyIdx'.
    """
    #  reads the data member quint32 QRhiVulkan::gfxQueueFamilyIdx
    return self.uglySide.call('ritual_get_10QRhiVulkan17gfxQueueFamilyIdx')

  @gfxQueueIdx.GET
  def _getGfxQueueIdx(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiVulkan::gfxQueueIdx'.
    """
    #  reads the data member quint32 QRhiVulkan::gfxQueueIdx
    return self.uglySide.call('ritual_get_10QRhiVulkan11gfxQueueIdx')

  @gfxQueue.GET
  def _getGfxQueue(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkQueue QRhiVulkan::gfxQueue'.
    """
    #  reads the data member VkQueue QRhiVulkan::gfxQueue
    return self.uglySide.call('ritual_get_10QRhiVulkan8gfxQueue')

  @timestampValidBits.GET
  def _getTimestampValidBits(self) -> int:
    """
    Reads Qt's data member 'quint32 QRhiVulkan::timestampValidBits'.
    """
    #  reads the data member quint32 QRhiVulkan::timestampValidBits
    return self.uglySide.call('ritual_get_10QRhiVulkan18timestampValidBits')

  @importedAllocator.GET
  def _getImportedAllocator(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiVulkan::importedAllocator'.
    """
    #  reads the data member bool QRhiVulkan::importedAllocator
    return self.uglySide.call('ritual_get_10QRhiVulkan17importedAllocator')

  @allocator.GET
  def _getAllocator(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVkAllocator QRhiVulkan::allocator'.
    """
    #  reads the data member QVkAllocator QRhiVulkan::allocator
    return self.uglySide.call('ritual_get_10QRhiVulkan9allocator')

  @f.GET
  def _getF(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVulkanFunctions * QRhiVulkan::f'.
    """
    #  reads the data member QVulkanFunctions * QRhiVulkan::f
    return self.uglySide.call('ritual_get_10QRhiVulkan1f')

  @df.GET
  def _getDf(self) -> Optional[int]:
    """
    Reads Qt's data member 'QVulkanDeviceFunctions * QRhiVulkan::df'.
    """
    #  reads the data member QVulkanDeviceFunctions * QRhiVulkan::df
    return self.uglySide.call('ritual_get_10QRhiVulkan2df')

  @rhiFlags.GET
  def _getRhiFlags(self) -> QRhi.Flags:
    """
    Reads Qt's data member 'QRhi::Flags QRhiVulkan::rhiFlags'.
    """
    #  reads the data member QRhi::Flags QRhiVulkan::rhiFlags
    return QRhi.Flags(self.uglySide.call('ritual_get_10QRhiVulkan8rhiFlags'))

  @ubufAlign.GET
  def _getUbufAlign(self) -> int:
    """
    Reads Qt's data member 'VkDeviceSize QRhiVulkan::ubufAlign'.
    """
    #  reads the data member VkDeviceSize QRhiVulkan::ubufAlign
    return self.uglySide.call('ritual_get_10QRhiVulkan9ubufAlign')

  @texbufAlign.GET
  def _getTexbufAlign(self) -> int:
    """
    Reads Qt's data member 'VkDeviceSize QRhiVulkan::texbufAlign'.
    """
    #  reads the data member VkDeviceSize QRhiVulkan::texbufAlign
    return self.uglySide.call('ritual_get_10QRhiVulkan11texbufAlign')

  @deviceLost.GET
  def _getDeviceLost(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiVulkan::deviceLost'.
    """
    #  reads the data member bool QRhiVulkan::deviceLost
    return self.uglySide.call('ritual_get_10QRhiVulkan10deviceLost')

  @releaseCachedResourcesCalledBeforeFrameStart.GET
  def _getReleaseCachedResourcesCalledBeforeFrameStart(self) -> bool:
    """
    Reads Qt's data member 'bool
    QRhiVulkan::releaseCachedResourcesCalledBeforeFrameStart'.
    """
    #  reads the data member bool
    #      QRhiVulkan::releaseCachedResourcesCalledBeforeFrameStart
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan44releaseCachedResourcesCalledBeforeFrameSt'
        'art',
    )

  @vkSetDebugUtilsObjectNameEXT.GET
  def _getVkSetDebugUtilsObjectNameEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkSetDebugUtilsObjectNameEXT
    QRhiVulkan::vkSetDebugUtilsObjectNameEXT'.
    """
    #  reads the data member PFN_vkSetDebugUtilsObjectNameEXT
    #      QRhiVulkan::vkSetDebugUtilsObjectNameEXT
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan28vkSetDebugUtilsObjectNameEXT',
    )

  @vkCmdBeginDebugUtilsLabelEXT.GET
  def _getVkCmdBeginDebugUtilsLabelEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCmdBeginDebugUtilsLabelEXT
    QRhiVulkan::vkCmdBeginDebugUtilsLabelEXT'.
    """
    #  reads the data member PFN_vkCmdBeginDebugUtilsLabelEXT
    #      QRhiVulkan::vkCmdBeginDebugUtilsLabelEXT
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan28vkCmdBeginDebugUtilsLabelEXT',
    )

  @vkCmdEndDebugUtilsLabelEXT.GET
  def _getVkCmdEndDebugUtilsLabelEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCmdEndDebugUtilsLabelEXT
    QRhiVulkan::vkCmdEndDebugUtilsLabelEXT'.
    """
    #  reads the data member PFN_vkCmdEndDebugUtilsLabelEXT
    #      QRhiVulkan::vkCmdEndDebugUtilsLabelEXT
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan26vkCmdEndDebugUtilsLabelEXT',
    )

  @vkCmdInsertDebugUtilsLabelEXT.GET
  def _getVkCmdInsertDebugUtilsLabelEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCmdInsertDebugUtilsLabelEXT
    QRhiVulkan::vkCmdInsertDebugUtilsLabelEXT'.
    """
    #  reads the data member PFN_vkCmdInsertDebugUtilsLabelEXT
    #      QRhiVulkan::vkCmdInsertDebugUtilsLabelEXT
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan29vkCmdInsertDebugUtilsLabelEXT',
    )

  @vkCreateSwapchainKHR.GET
  def _getVkCreateSwapchainKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCreateSwapchainKHR
    QRhiVulkan::vkCreateSwapchainKHR'.
    """
    #  reads the data member PFN_vkCreateSwapchainKHR
    #      QRhiVulkan::vkCreateSwapchainKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan20vkCreateSwapchainKHR',
    )

  @vkDestroySwapchainKHR.GET
  def _getVkDestroySwapchainKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkDestroySwapchainKHR
    QRhiVulkan::vkDestroySwapchainKHR'.
    """
    #  reads the data member PFN_vkDestroySwapchainKHR
    #      QRhiVulkan::vkDestroySwapchainKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan21vkDestroySwapchainKHR',
    )

  @vkGetSwapchainImagesKHR.GET
  def _getVkGetSwapchainImagesKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetSwapchainImagesKHR
    QRhiVulkan::vkGetSwapchainImagesKHR'.
    """
    #  reads the data member PFN_vkGetSwapchainImagesKHR
    #      QRhiVulkan::vkGetSwapchainImagesKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan23vkGetSwapchainImagesKHR',
    )

  @vkAcquireNextImageKHR.GET
  def _getVkAcquireNextImageKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkAcquireNextImageKHR
    QRhiVulkan::vkAcquireNextImageKHR'.
    """
    #  reads the data member PFN_vkAcquireNextImageKHR
    #      QRhiVulkan::vkAcquireNextImageKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan21vkAcquireNextImageKHR',
    )

  @vkQueuePresentKHR.GET
  def _getVkQueuePresentKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkQueuePresentKHR
    QRhiVulkan::vkQueuePresentKHR'.
    """
    #  reads the data member PFN_vkQueuePresentKHR
    #      QRhiVulkan::vkQueuePresentKHR
    return self.uglySide.call('ritual_get_10QRhiVulkan17vkQueuePresentKHR')

  @vkGetPhysicalDeviceSurfaceCapabilitiesKHR.GET
  def _getVkGetPhysicalDeviceSurfaceCapabilitiesKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    QRhiVulkan::vkGetPhysicalDeviceSurfaceCapabilitiesKHR'.
    """
    #  reads the data member PFN_vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    #      QRhiVulkan::vkGetPhysicalDeviceSurfaceCapabilitiesKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan41vkGetPhysicalDeviceSurfaceCapabilitiesKHR',
    )

  @vkGetPhysicalDeviceSurfaceFormatsKHR.GET
  def _getVkGetPhysicalDeviceSurfaceFormatsKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
    QRhiVulkan::vkGetPhysicalDeviceSurfaceFormatsKHR'.
    """
    #  reads the data member PFN_vkGetPhysicalDeviceSurfaceFormatsKHR
    #      QRhiVulkan::vkGetPhysicalDeviceSurfaceFormatsKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan36vkGetPhysicalDeviceSurfaceFormatsKHR',
    )

  @vkGetPhysicalDeviceSurfacePresentModesKHR.GET
  def _getVkGetPhysicalDeviceSurfacePresentModesKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetPhysicalDeviceSurfacePresentModesKHR
    QRhiVulkan::vkGetPhysicalDeviceSurfacePresentModesKHR'.
    """
    #  reads the data member PFN_vkGetPhysicalDeviceSurfacePresentModesKHR
    #      QRhiVulkan::vkGetPhysicalDeviceSurfacePresentModesKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan41vkGetPhysicalDeviceSurfacePresentModesKHR',
    )

  @vkCreateRenderPass2KHR.GET
  def _getVkCreateRenderPass2KHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCreateRenderPass2KHR
    QRhiVulkan::vkCreateRenderPass2KHR'.
    """
    #  reads the data member PFN_vkCreateRenderPass2KHR
    #      QRhiVulkan::vkCreateRenderPass2KHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan22vkCreateRenderPass2KHR',
    )

  @vkGetDeviceFaultInfoEXT.GET
  def _getVkGetDeviceFaultInfoEXT(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkGetDeviceFaultInfoEXT
    QRhiVulkan::vkGetDeviceFaultInfoEXT'.
    """
    #  reads the data member PFN_vkGetDeviceFaultInfoEXT
    #      QRhiVulkan::vkGetDeviceFaultInfoEXT
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan23vkGetDeviceFaultInfoEXT',
    )

  @pipelineCache.GET
  def _getPipelineCache(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkPipelineCache QRhiVulkan::pipelineCache'.
    """
    #  reads the data member VkPipelineCache QRhiVulkan::pipelineCache
    return self.uglySide.call('ritual_get_10QRhiVulkan13pipelineCache')

  @timestampQueryPool.GET
  def _getTimestampQueryPool(self) -> Optional[int]:
    """
    Reads Qt's data member 'VkQueryPool QRhiVulkan::timestampQueryPool'.
    """
    #  reads the data member VkQueryPool QRhiVulkan::timestampQueryPool
    return self.uglySide.call('ritual_get_10QRhiVulkan18timestampQueryPool')

  @timestampQueryPoolMap.GET
  def _getTimestampQueryPoolMap(self) -> QBitArray:
    """
    Reads Qt's data member 'QBitArray QRhiVulkan::timestampQueryPoolMap' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiVulkan. It keeps this object alive while it
    is held.
    """
    #  reads the data member QBitArray QRhiVulkan::timestampQueryPoolMap
    address = self.uglySide.call(
        'ritual_get_10QRhiVulkan21timestampQueryPoolMap',
    )
    from ..QtCore import QBitArray
    return QBitArray._cuteInside(address, self)

  @clipCorrectMatrix.GET
  def _getClipCorrectMatrix(self) -> QMatrix4x4:
    """
    Reads Qt's data member 'QMatrix4x4 QRhiVulkan::clipCorrectMatrix' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiVulkan. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMatrix4x4 QRhiVulkan::clipCorrectMatrix
    address = self.uglySide.call(
        'ritual_get_10QRhiVulkan17clipCorrectMatrix',
    )
    from . import QMatrix4x4
    return QMatrix4x4._cuteInside(address, self)

  @currentSwapChain.GET
  def _getCurrentSwapChain(self) -> Optional[QVkSwapChain]:
    """
    Reads Qt's data member 'QVkSwapChain * QRhiVulkan::currentSwapChain'.
    """
    #  reads the data member QVkSwapChain * QRhiVulkan::currentSwapChain
    address = self.uglySide.call('ritual_get_10QRhiVulkan16currentSwapChain')
    from . import QVkSwapChain
    return QVkSwapChain._cuteAt(address)

  @swapchains.GET
  def _getSwapchains(self) -> QSet[QVkSwapChain]:
    """
    Reads Qt's data member 'QSet<QVkSwapChain *> QRhiVulkan::swapchains' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiVulkan. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSet<QVkSwapChain *> QRhiVulkan::swapchains
    address = self.uglySide.call('ritual_get_10QRhiVulkan10swapchains')
    from . import QVkSwapChain
    return QSet[QVkSwapChain]._cuteInside(address, self)

  @nativeHandlesStruct.GET
  def _getNativeHandlesStruct(self) -> QRhiVulkanNativeHandles:
    """
    Reads Qt's data member 'QRhiVulkanNativeHandles
    QRhiVulkan::nativeHandlesStruct' in place: what it gives stands for the
    member itself, and a change made through it changes this QRhiVulkan. It
    keeps this object alive while it is held.
    """
    #  reads the data member QRhiVulkanNativeHandles
    #      QRhiVulkan::nativeHandlesStruct
    address = self.uglySide.call(
        'ritual_get_10QRhiVulkan19nativeHandlesStruct',
    )
    from . import QRhiVulkanNativeHandles
    return QRhiVulkanNativeHandles._cuteInside(address, self)

  @driverInfoStruct.GET
  def _getDriverInfoStruct(self) -> QRhiDriverInfo:
    """
    Reads Qt's data member 'QRhiDriverInfo QRhiVulkan::driverInfoStruct' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRhiVulkan. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRhiDriverInfo QRhiVulkan::driverInfoStruct
    address = self.uglySide.call('ritual_get_10QRhiVulkan16driverInfoStruct')
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteInside(address, self)

  @releaseQueue.GET
  def _getReleaseQueue(self) -> QList[DeferredReleaseEntry]:
    """
    Reads Qt's data member 'QList<QRhiVulkan::DeferredReleaseEntry>
    QRhiVulkan::releaseQueue' in place: what it gives stands for the member
    itself, and a change made through it changes this QRhiVulkan. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<DeferredReleaseEntry>
    #      QRhiVulkan::releaseQueue
    address = self.uglySide.call('ritual_get_10QRhiVulkan12releaseQueue')
    return QList[QRhiVulkan.DeferredReleaseEntry]._cuteInside(address, self)

  @vkCmdSetFragmentShadingRateKHR.GET
  def _getVkCmdSetFragmentShadingRateKHR(self) -> Optional[int]:
    """
    Reads Qt's data member 'PFN_vkCmdSetFragmentShadingRateKHR
    QRhiVulkan::vkCmdSetFragmentShadingRateKHR'.
    """
    #  reads the data member PFN_vkCmdSetFragmentShadingRateKHR
    #      QRhiVulkan::vkCmdSetFragmentShadingRateKHR
    return self.uglySide.call(
        'ritual_get_10QRhiVulkan30vkCmdSetFragmentShadingRateKHR',
    )

  @overload(QRhiNativeHandles)
  @overload(NoneType)
  def enumerateAdaptersBeforeCreate(
      self,
      nativeHandles: Optional[QRhiNativeHandles],
  ) -> QList[QRhiAdapter]:
    """
    Calls Qt's 'QRhi::AdapterList
    QRhiVulkan::enumerateAdaptersBeforeCreate(QRhiNativeHandles
    *nativeHandles) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#enumerateAdaptersBeforeCreate

    Parameters
    ----------

    nativeHandles : Optional[QRhiNativeHandles]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QRhiAdapter]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QRhi::AdapterList
    #      QRhiVulkan::enumerateAdaptersBeforeCreate(QRhiNativeHandles
    #      *nativeHandles) const
    address = self.uglySide.call(
        'ritual_ZNK10QRhiVulkan29enumerateAdaptersBeforeCreateEP17QRhiNativ'
        'eHandles',
        self._addressOf(nativeHandles),
    )
    from . import QRhiAdapter
    return QList[QRhiAdapter]._cuteOwning(address)

  def supportedSampleCounts(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QRhiVulkan::supportedSampleCounts() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#supportedSampleCounts

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QRhiVulkan::supportedSampleCounts() const
    address = self.uglySide.call(
        'ritual_ZNK10QRhiVulkan21supportedSampleCountsEv',
    )
    return QList[int]._cuteOwning(address)

  @overload(int)
  def supportedShadingRates(self, sampleCount: int) -> QList[QSize]:
    """
    Calls Qt's 'QList<QSize> QRhiVulkan::supportedShadingRates(int
    sampleCount) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#supportedShadingRates

    Parameters
    ----------

    sampleCount : int
      Passed on as it is.

    Returns
    -------

    QList[QSize]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QSize> QRhiVulkan::supportedShadingRates(int sampleCount) const
    address = self.uglySide.call(
        'ritual_ZNK10QRhiVulkan21supportedShadingRatesEi', sampleCount,
    )
    from ..QtCore import QSize
    return QList[QSize]._cuteOwning(address)

  def ubufAlignment(self) -> int:
    """
    Calls Qt's 'int QRhiVulkan::ubufAlignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#ubufAlignment
    """
    #  int QRhiVulkan::ubufAlignment() const
    ritual = 'ritual_ZNK10QRhiVulkan13ubufAlignmentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiVulkan13ubufAlignmentEv'
    return self.uglySide.call(ritual)

  def isYUpInFramebuffer(self) -> bool:
    """
    Calls Qt's 'bool QRhiVulkan::isYUpInFramebuffer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#isYUpInFramebuffer
    """
    #  bool QRhiVulkan::isYUpInFramebuffer() const
    ritual = 'ritual_ZNK10QRhiVulkan18isYUpInFramebufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiVulkan18isYUpInFramebufferEv'
    return self.uglySide.call(ritual)

  def isYUpInNDC(self) -> bool:
    """
    Calls Qt's 'bool QRhiVulkan::isYUpInNDC() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#isYUpInNDC
    """
    #  bool QRhiVulkan::isYUpInNDC() const
    ritual = 'ritual_ZNK10QRhiVulkan10isYUpInNDCEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiVulkan10isYUpInNDCEv'
    return self.uglySide.call(ritual)

  def isClipDepthZeroToOne(self) -> bool:
    """
    Calls Qt's 'bool QRhiVulkan::isClipDepthZeroToOne() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#isClipDepthZeroToOne
    """
    #  bool QRhiVulkan::isClipDepthZeroToOne() const
    ritual = 'ritual_ZNK10QRhiVulkan20isClipDepthZeroToOneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiVulkan20isClipDepthZeroToOneEv'
    return self.uglySide.call(ritual)

  def clipSpaceCorrMatrix(self) -> QMatrix4x4:
    """
    Calls Qt's 'QMatrix4x4 QRhiVulkan::clipSpaceCorrMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#clipSpaceCorrMatrix

    Returns
    -------

    QMatrix4x4
      A new cute QMatrix4x4 around the copy Qt gave back. Python owns it.
    """
    #  QMatrix4x4 QRhiVulkan::clipSpaceCorrMatrix() const
    ritual = 'ritual_ZNK10QRhiVulkan19clipSpaceCorrMatrixEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiVulkan19clipSpaceCorrMatrixEv'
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
    Calls Qt's 'bool QRhiVulkan::isTextureFormatSupported(QRhiTexture::Format
    format, QRhiTexture::Flags flags) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#isTextureFormatSupported

    Parameters
    ----------

    format : QRhiTexture.Format
      Passed on as its number.

    flags : QRhiTexture.Flags
      Passed on as its number.
    """
    #  bool QRhiVulkan::isTextureFormatSupported(QRhiTexture::Format format,
    #      QRhiTexture::Flags flags) const
    return self.uglySide.call(
        'ritual_ZNK10QRhiVulkan24isTextureFormatSupportedEN11QRhiTexture6Fo'
        'rmatE6QFlagsINS0_4FlagEE',
        format.value, flags.value,
    )

  @overload(QRhi.Feature)
  def isFeatureSupported(self, feature: QRhi.Feature) -> bool:
    """
    Calls Qt's 'bool QRhiVulkan::isFeatureSupported(QRhi::Feature feature)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#isFeatureSupported

    Parameters
    ----------

    feature : QRhi.Feature
      Passed on as its number.
    """
    #  bool QRhiVulkan::isFeatureSupported(QRhi::Feature feature) const
    ritual = 'ritual_ZNK10QRhiVulkan18isFeatureSupportedEN4QRhi7FeatureE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10QRhiVulkan18isFeatureSupportedEN4QRhi7FeatureE')
    return self.uglySide.call(ritual, feature.value)

  @overload(QRhi.ResourceLimit)
  def resourceLimit(self, limit: QRhi.ResourceLimit) -> int:
    """
    Calls Qt's 'int QRhiVulkan::resourceLimit(QRhi::ResourceLimit limit)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#resourceLimit

    Parameters
    ----------

    limit : QRhi.ResourceLimit
      Passed on as its number.
    """
    #  int QRhiVulkan::resourceLimit(QRhi::ResourceLimit limit) const
    ritual = 'ritual_ZNK10QRhiVulkan13resourceLimitEN4QRhi13ResourceLimitE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK10QRhiVulkan13resourceLimitEN4QRhi13ResourceLimitE')
    return self.uglySide.call(ritual, limit.value)

  def driverInfo(self) -> QRhiDriverInfo:
    """
    Calls Qt's 'QRhiDriverInfo QRhiVulkan::driverInfo() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#driverInfo

    Returns
    -------

    QRhiDriverInfo
      A new cute QRhiDriverInfo around the copy Qt gave back. Python owns it.
    """
    #  QRhiDriverInfo QRhiVulkan::driverInfo() const
    ritual = 'ritual_ZNK10QRhiVulkan10driverInfoEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiVulkan10driverInfoEv'
    address = self.uglySide.call(ritual)
    from . import QRhiDriverInfo
    return QRhiDriverInfo._cuteOwning(address)

  def isDeviceLost(self) -> bool:
    """
    Calls Qt's 'bool QRhiVulkan::isDeviceLost() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#isDeviceLost
    """
    #  bool QRhiVulkan::isDeviceLost() const
    ritual = 'ritual_ZNK10QRhiVulkan12isDeviceLostEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK10QRhiVulkan12isDeviceLostEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @inst.SET
  def _setInst(self, value: QVulkanInstance) -> None:
    """
    Writes Qt's data member 'QVulkanInstance * QRhiVulkan::inst'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QVulkanInstance
    if not isinstance(value, (QVulkanInstance, NoneType)):
      raise TypeException('inst', value, QVulkanInstance, NoneType)
    #  writes the data member QVulkanInstance * QRhiVulkan::inst
    self.uglySide.call(
        'ritual_set_10QRhiVulkan4inst', self._addressOf(value),
    )

  @maybeWindow.SET
  def _setMaybeWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QRhiVulkan::maybeWindow'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QWindow
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('maybeWindow', value, QWindow, NoneType)
    #  writes the data member QWindow * QRhiVulkan::maybeWindow
    self.uglySide.call(
        'ritual_set_10QRhiVulkan11maybeWindow', self._addressOf(value),
    )

  @requestedDeviceExtensions.SET
  def _setRequestedDeviceExtensions(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QByteArrayList
    QRhiVulkan::requestedDeviceExtensions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException(
          'requestedDeviceExtensions', value, QList[QByteArray])
    #  writes the data member QByteArrayList
    #      QRhiVulkan::requestedDeviceExtensions
    self.uglySide.call(
        'ritual_set_10QRhiVulkan25requestedDeviceExtensions',
        self._valueOf(value),
    )

  @importedDevice.SET
  def _setImportedDevice(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiVulkan::importedDevice'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('importedDevice', value, bool)
    #  writes the data member bool QRhiVulkan::importedDevice
    self.uglySide.call('ritual_set_10QRhiVulkan14importedDevice', value)

  @gfxQueueFamilyIdx.SET
  def _setGfxQueueFamilyIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiVulkan::gfxQueueFamilyIdx'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gfxQueueFamilyIdx', value, int)
    #  writes the data member quint32 QRhiVulkan::gfxQueueFamilyIdx
    self.uglySide.call('ritual_set_10QRhiVulkan17gfxQueueFamilyIdx', value)

  @gfxQueueIdx.SET
  def _setGfxQueueIdx(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiVulkan::gfxQueueIdx'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('gfxQueueIdx', value, int)
    #  writes the data member quint32 QRhiVulkan::gfxQueueIdx
    self.uglySide.call('ritual_set_10QRhiVulkan11gfxQueueIdx', value)

  @timestampValidBits.SET
  def _setTimestampValidBits(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QRhiVulkan::timestampValidBits'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timestampValidBits', value, int)
    #  writes the data member quint32 QRhiVulkan::timestampValidBits
    self.uglySide.call('ritual_set_10QRhiVulkan18timestampValidBits', value)

  @importedAllocator.SET
  def _setImportedAllocator(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiVulkan::importedAllocator'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('importedAllocator', value, bool)
    #  writes the data member bool QRhiVulkan::importedAllocator
    self.uglySide.call('ritual_set_10QRhiVulkan17importedAllocator', value)

  @rhiFlags.SET
  def _setRhiFlags(self, value: QRhi.Flags) -> None:
    """
    Writes Qt's data member 'QRhi::Flags QRhiVulkan::rhiFlags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QRhi.Flags):
      raise TypeException('rhiFlags', value, QRhi.Flags)
    #  writes the data member QRhi::Flags QRhiVulkan::rhiFlags
    self.uglySide.call('ritual_set_10QRhiVulkan8rhiFlags', value.value)

  @ubufAlign.SET
  def _setUbufAlign(self, value: int) -> None:
    """
    Writes Qt's data member 'VkDeviceSize QRhiVulkan::ubufAlign'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ubufAlign', value, int)
    #  writes the data member VkDeviceSize QRhiVulkan::ubufAlign
    self.uglySide.call('ritual_set_10QRhiVulkan9ubufAlign', value)

  @texbufAlign.SET
  def _setTexbufAlign(self, value: int) -> None:
    """
    Writes Qt's data member 'VkDeviceSize QRhiVulkan::texbufAlign'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('texbufAlign', value, int)
    #  writes the data member VkDeviceSize QRhiVulkan::texbufAlign
    self.uglySide.call('ritual_set_10QRhiVulkan11texbufAlign', value)

  @deviceLost.SET
  def _setDeviceLost(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiVulkan::deviceLost'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('deviceLost', value, bool)
    #  writes the data member bool QRhiVulkan::deviceLost
    self.uglySide.call('ritual_set_10QRhiVulkan10deviceLost', value)

  @releaseCachedResourcesCalledBeforeFrameStart.SET
  def _setReleaseCachedResourcesCalledBeforeFrameStart(
      self,
      value: bool,
  ) -> None:
    """
    Writes Qt's data member 'bool
    QRhiVulkan::releaseCachedResourcesCalledBeforeFrameStart'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException(
          'releaseCachedResourcesCalledBeforeFrameStart', value, bool)
    #  writes the data member bool
    #      QRhiVulkan::releaseCachedResourcesCalledBeforeFrameStart
    self.uglySide.call(
        'ritual_set_10QRhiVulkan44releaseCachedResourcesCalledBeforeFrameSt'
        'art',
        value,
    )

  @timestampQueryPoolMap.SET
  def _setTimestampQueryPoolMap(self, value: QBitArray) -> None:
    """
    Writes Qt's data member 'QBitArray QRhiVulkan::timestampQueryPoolMap'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QBitArray
    if not isinstance(value, QBitArray):
      raise TypeException('timestampQueryPoolMap', value, QBitArray)
    #  writes the data member QBitArray QRhiVulkan::timestampQueryPoolMap
    self.uglySide.call(
        'ritual_set_10QRhiVulkan21timestampQueryPoolMap',
        self._valueOf(value),
    )

  @clipCorrectMatrix.SET
  def _setClipCorrectMatrix(self, value: QMatrix4x4) -> None:
    """
    Writes Qt's data member 'QMatrix4x4 QRhiVulkan::clipCorrectMatrix'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMatrix4x4
    if not isinstance(value, QMatrix4x4):
      raise TypeException('clipCorrectMatrix', value, QMatrix4x4)
    #  writes the data member QMatrix4x4 QRhiVulkan::clipCorrectMatrix
    self.uglySide.call(
        'ritual_set_10QRhiVulkan17clipCorrectMatrix', self._valueOf(value),
    )

  @currentSwapChain.SET
  def _setCurrentSwapChain(self, value: QVkSwapChain) -> None:
    """
    Writes Qt's data member 'QVkSwapChain * QRhiVulkan::currentSwapChain'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVkSwapChain
    if not isinstance(value, (QVkSwapChain, NoneType)):
      raise TypeException('currentSwapChain', value, QVkSwapChain, NoneType)
    #  writes the data member QVkSwapChain * QRhiVulkan::currentSwapChain
    self.uglySide.call(
        'ritual_set_10QRhiVulkan16currentSwapChain', self._addressOf(value),
    )

  @swapchains.SET
  def _setSwapchains(self, value: QSet[QVkSwapChain]) -> None:
    """
    Writes Qt's data member 'QSet<QVkSwapChain *> QRhiVulkan::swapchains'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVkSwapChain
    if isinstance(value, (list, tuple)):
      value = QSet[QVkSwapChain](value)
    if not isinstance(value, QSet[QVkSwapChain]):
      raise TypeException('swapchains', value, QSet[QVkSwapChain])
    #  writes the data member QSet<QVkSwapChain *> QRhiVulkan::swapchains
    self.uglySide.call(
        'ritual_set_10QRhiVulkan10swapchains', self._valueOf(value),
    )

  @nativeHandlesStruct.SET
  def _setNativeHandlesStruct(self, value: QRhiVulkanNativeHandles) -> None:
    """
    Writes Qt's data member 'QRhiVulkanNativeHandles
    QRhiVulkan::nativeHandlesStruct'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QRhiVulkanNativeHandles
    if not isinstance(value, QRhiVulkanNativeHandles):
      raise TypeException(
          'nativeHandlesStruct', value, QRhiVulkanNativeHandles)
    #  writes the data member QRhiVulkanNativeHandles
    #      QRhiVulkan::nativeHandlesStruct
    self.uglySide.call(
        'ritual_set_10QRhiVulkan19nativeHandlesStruct', self._valueOf(value),
    )

  @driverInfoStruct.SET
  def _setDriverInfoStruct(self, value: QRhiDriverInfo) -> None:
    """
    Writes Qt's data member 'QRhiDriverInfo QRhiVulkan::driverInfoStruct'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRhiDriverInfo
    if not isinstance(value, QRhiDriverInfo):
      raise TypeException('driverInfoStruct', value, QRhiDriverInfo)
    #  writes the data member QRhiDriverInfo QRhiVulkan::driverInfoStruct
    self.uglySide.call(
        'ritual_set_10QRhiVulkan16driverInfoStruct', self._valueOf(value),
    )

  @releaseQueue.SET
  def _setReleaseQueue(self, value: QList[DeferredReleaseEntry]) -> None:
    """
    Writes Qt's data member 'QList<QRhiVulkan::DeferredReleaseEntry>
    QRhiVulkan::releaseQueue'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QRhiVulkan.DeferredReleaseEntry](value)
    if not isinstance(value, QList[QRhiVulkan.DeferredReleaseEntry]):
      raise TypeException(
          'releaseQueue', value, QList[QRhiVulkan.DeferredReleaseEntry])
    #  writes the data member QList<DeferredReleaseEntry>
    #      QRhiVulkan::releaseQueue
    self.uglySide.call(
        'ritual_set_10QRhiVulkan12releaseQueue', self._valueOf(value),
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
    Calls Qt's 'void QRhiVulkan::setGraphicsPipeline(QRhiCommandBuffer *cb,
    QRhiGraphicsPipeline *ps)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#setGraphicsPipeline

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QRhiGraphicsPipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::setGraphicsPipeline(QRhiCommandBuffer *cb,
    #      QRhiGraphicsPipeline *ps)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan19setGraphicsPipelineEP17QRhiCommandBufferP20'
        'QRhiGraphicsPipeline',
        self._addressOf(cb), self._addressOf(ps),
    )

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
    Calls Qt's 'void QRhiVulkan::setShaderResources(QRhiCommandBuffer *cb,
    QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    QRhiCommandBuffer::DynamicOffset *dynamicOffsets)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setShaderResources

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
    #  void QRhiVulkan::setShaderResources(QRhiCommandBuffer *cb,
    #      QRhiShaderResourceBindings *srb, int dynamicOffsetCount, const
    #      QRhiCommandBuffer::DynamicOffset *dynamicOffsets)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan18setShaderResourcesEP17QRhiCommandBufferP26Q'
        'RhiShaderResourceBindingsiPKSt4pairIijE',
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
    Calls Qt's 'void QRhiVulkan::setVertexInput(QRhiCommandBuffer *cb, int
    startBinding, int bindingCount, const QRhiCommandBuffer::VertexInput
    *bindings, QRhiBuffer *indexBuf, quint32 indexOffset,
    QRhiCommandBuffer::IndexFormat indexFormat)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setVertexInput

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
    #  void QRhiVulkan::setVertexInput(QRhiCommandBuffer *cb, int
    #      startBinding, int bindingCount, const
    #      QRhiCommandBuffer::VertexInput *bindings, QRhiBuffer *indexBuf,
    #      quint32 indexOffset, QRhiCommandBuffer::IndexFormat indexFormat)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan14setVertexInputEP17QRhiCommandBufferiiPKSt4p'
        'airIP10QRhiBufferjES4_jNS0_11IndexFormatE',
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
    Calls Qt's 'void QRhiVulkan::setViewport(QRhiCommandBuffer *cb, const
    QRhiViewport &viewport)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setViewport

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewport : QRhiViewport
      Passed on as a value: Qt reads the C++ QRhiViewport, which stays
      Python's own.
    """
    #  void QRhiVulkan::setViewport(QRhiCommandBuffer *cb, const QRhiViewport
    #      &viewport)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan11setViewportEP17QRhiCommandBufferRK12QRhiVie'
        'wport',
        self._addressOf(cb), self._valueOf(viewport),
    )

  @overload(QRhiCommandBuffer, QRhiScissor)
  @overload(NoneType, QRhiScissor)
  def setScissor(
      self,
      cb: Optional[QRhiCommandBuffer],
      scissor: QRhiScissor,
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::setScissor(QRhiCommandBuffer *cb, const
    QRhiScissor &scissor)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setScissor

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    scissor : QRhiScissor
      Passed on as a value: Qt reads the C++ QRhiScissor, which stays
      Python's own.
    """
    #  void QRhiVulkan::setScissor(QRhiCommandBuffer *cb, const QRhiScissor
    #      &scissor)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan10setScissorEP17QRhiCommandBufferRK11QRhiScis'
        'sor',
        self._addressOf(cb), self._valueOf(scissor),
    )

  @overload(QRhiCommandBuffer, QColor)
  @overload(NoneType, QColor)
  def setBlendConstants(
      self,
      cb: Optional[QRhiCommandBuffer],
      c: QColor,
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::setBlendConstants(QRhiCommandBuffer *cb,
    const QColor &c)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setBlendConstants

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QRhiVulkan::setBlendConstants(QRhiCommandBuffer *cb, const QColor
    #      &c)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan17setBlendConstantsEP17QRhiCommandBufferRK6QC'
        'olor',
        self._addressOf(cb), self._valueOf(c),
    )

  @overload(QRhiCommandBuffer, int)
  @overload(NoneType, int)
  def setStencilRef(
      self,
      cb: Optional[QRhiCommandBuffer],
      refValue: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::setStencilRef(QRhiCommandBuffer *cb, quint32
    refValue)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setStencilRef

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    refValue : int
      Passed on as it is.
    """
    #  void QRhiVulkan::setStencilRef(QRhiCommandBuffer *cb, quint32
    #      refValue)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan13setStencilRefEP17QRhiCommandBufferj',
        self._addressOf(cb), refValue,
    )

  @overload(QRhiCommandBuffer, QSize)
  @overload(NoneType, QSize)
  def setShadingRate(
      self,
      cb: Optional[QRhiCommandBuffer],
      coarsePixelSize: QSize,
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::setShadingRate(QRhiCommandBuffer *cb, const
    QSize &coarsePixelSize)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setShadingRate

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    coarsePixelSize : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QRhiVulkan::setShadingRate(QRhiCommandBuffer *cb, const QSize
    #      &coarsePixelSize)
    ritual = (
        'ritual_ZN10QRhiVulkan14setShadingRateEP17QRhiCommandBufferRK5QSize')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiVulkan14setShadingRateEP17QRhiCommandBufferRK'
          '5QSize')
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
    Calls Qt's 'void QRhiVulkan::setComputePipeline(QRhiCommandBuffer *cb,
    QRhiComputePipeline *ps)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#setComputePipeline

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ps : Optional[QRhiComputePipeline]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::setComputePipeline(QRhiCommandBuffer *cb,
    #      QRhiComputePipeline *ps)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan18setComputePipelineEP17QRhiCommandBufferP19Q'
        'RhiComputePipeline',
        self._addressOf(cb), self._addressOf(ps),
    )

  @overload(QRhiNativeHandles)
  @overload(NoneType)
  def setQueueSubmitParams(
      self,
      params: Optional[QRhiNativeHandles],
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::setQueueSubmitParams(QRhiNativeHandles
    *params)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#setQueueSubmitParams

    Parameters
    ----------

    params : Optional[QRhiNativeHandles]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::setQueueSubmitParams(QRhiNativeHandles *params)
    ritual = (
        'ritual_ZN10QRhiVulkan20setQueueSubmitParamsEP17QRhiNativeHandles')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiVulkan20setQueueSubmitParamsEP17QRhiNativeHan'
          'dles')
    self.uglySide.call(ritual, self._addressOf(params))

  @overload(QByteArray)
  def setPipelineCacheData(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiVulkan::setPipelineCacheData(const QByteArray
    &data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#setPipelineCacheData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiVulkan::setPipelineCacheData(const QByteArray &data)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan20setPipelineCacheDataERK10QByteArray',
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
    - Qt's 'QRhiVulkan::QRhiVulkan(QRhiVulkanInitParams *params,
      QRhiVulkanNativeHandles *importParams)': leans on
      'QRhiVulkan::beginFrame(QRhiSwapChain*, QFlags<QRhi::BeginFrameFlag>)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    - Qt's 'QRhiVulkan::QRhiVulkan(const QRhiVulkan &other)': leans on
      'QRhiVulkan::beginFrame(QRhiSwapChain*, QFlags<QRhi::BeginFrameFlag>)',
      which Qt's source does not mark for use from outside Qt and has no code
      for that could be taken.
    """
    raise NotImplementedError(
        "'QRhiVulkan.__init__' has no cute function yet. Qt's "
        "'QRhiVulkan::QRhiVulkan(QRhiVulkanInitParams *params, "
        "QRhiVulkanNativeHandles *importParams)': leans on "
        "'QRhiVulkan::beginFrame(QRhiSwapChain*, "
        "QFlags<QRhi::BeginFrameFlag>)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken. "
        "Qt's 'QRhiVulkan::QRhiVulkan(const QRhiVulkan &other)': leans on "
        "'QRhiVulkan::beginFrame(QRhiSwapChain*, "
        "QFlags<QRhi::BeginFrameFlag>)', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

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
    Calls Qt's 'bool QRhiVulkan::create(QRhi::Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#create

    Parameters
    ----------

    flags : QRhi.Flags
      Passed on as its number.
    """
    #  bool QRhiVulkan::create(QRhi::Flags flags)
    return self.uglySide.call(
        'ritual_ZN10QRhiVulkan6createE6QFlagsIN4QRhi4FlagEE', flags.value,
    )

  def destroy(self) -> None:
    """
    Calls Qt's 'void QRhiVulkan::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#destroy
    """
    #  void QRhiVulkan::destroy()
    self.uglySide.call('ritual_ZN10QRhiVulkan7destroyEv')

  def createGraphicsPipeline(self) -> Optional[QRhiGraphicsPipeline]:
    """
    Calls Qt's 'QRhiGraphicsPipeline *QRhiVulkan::createGraphicsPipeline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#createGraphicsPipeline

    Returns
    -------

    Optional[QRhiGraphicsPipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiGraphicsPipeline *QRhiVulkan::createGraphicsPipeline()
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan22createGraphicsPipelineEv',
    )
    from . import QRhiGraphicsPipeline
    return QRhiGraphicsPipeline._cuteAt(address)

  def createComputePipeline(self) -> Optional[QRhiComputePipeline]:
    """
    Calls Qt's 'QRhiComputePipeline *QRhiVulkan::createComputePipeline()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#createComputePipeline

    Returns
    -------

    Optional[QRhiComputePipeline]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiComputePipeline *QRhiVulkan::createComputePipeline()
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan21createComputePipelineEv',
    )
    from . import QRhiComputePipeline
    return QRhiComputePipeline._cuteAt(address)

  def createShaderResourceBindings(
      self,
  ) -> Optional[QRhiShaderResourceBindings]:
    """
    Calls Qt's 'QRhiShaderResourceBindings
    *QRhiVulkan::createShaderResourceBindings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#createShaderResourceBindings

    Returns
    -------

    Optional[QRhiShaderResourceBindings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShaderResourceBindings *QRhiVulkan::createShaderResourceBindings()
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan28createShaderResourceBindingsEv',
    )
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
    Calls Qt's 'QRhiBuffer *QRhiVulkan::createBuffer(QRhiBuffer::Type type,
    QRhiBuffer::UsageFlags usage, quint32 size)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#createBuffer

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
    #  QRhiBuffer *QRhiVulkan::createBuffer(QRhiBuffer::Type type,
    #      QRhiBuffer::UsageFlags usage, quint32 size)
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan12createBufferEN10QRhiBuffer4TypeE6QFlagsINS0'
        '_9UsageFlagEEj',
        type.value, usage.value, size,
    )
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
    *QRhiVulkan::createRenderBuffer(QRhiRenderBuffer::Type type, const QSize
    &pixelSize, int sampleCount, QRhiRenderBuffer::Flags flags,
    QRhiTexture::Format backingFormatHint)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#createRenderBuffer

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
    #  QRhiRenderBuffer
    #      *QRhiVulkan::createRenderBuffer(QRhiRenderBuffer::Type type, const
    #      QSize &pixelSize, int sampleCount, QRhiRenderBuffer::Flags flags,
    #      QRhiTexture::Format backingFormatHint)
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan18createRenderBufferEN16QRhiRenderBuffer4Type'
        'ERK5QSizei6QFlagsINS0_4FlagEEN11QRhiTexture6FormatE',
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
    Calls Qt's 'QRhiTexture *QRhiVulkan::createTexture(QRhiTexture::Format
    format, const QSize &pixelSize, int depth, int arraySize, int
    sampleCount, QRhiTexture::Flags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#createTexture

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
    #  QRhiTexture *QRhiVulkan::createTexture(QRhiTexture::Format format,
    #      const QSize &pixelSize, int depth, int arraySize, int sampleCount,
    #      QRhiTexture::Flags flags)
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan13createTextureEN11QRhiTexture6FormatERK5QSiz'
        'eiii6QFlagsINS0_4FlagEE',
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
    Calls Qt's 'QRhiSampler *QRhiVulkan::createSampler(QRhiSampler::Filter
    magFilter, QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
    QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
    QRhiSampler::AddressMode w)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#createSampler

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
    #  QRhiSampler *QRhiVulkan::createSampler(QRhiSampler::Filter magFilter,
    #      QRhiSampler::Filter minFilter, QRhiSampler::Filter mipmapMode,
    #      QRhiSampler::AddressMode u, QRhiSampler::AddressMode v,
    #      QRhiSampler::AddressMode w)
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan13createSamplerEN11QRhiSampler6FilterES1_S1_N'
        'S0_11AddressModeES2_S2_',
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
    *QRhiVulkan::createTextureRenderTarget(const
    QRhiTextureRenderTargetDescription &desc, QRhiTextureRenderTarget::Flags
    flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#createTextureRenderTarget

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
    #  QRhiTextureRenderTarget *QRhiVulkan::createTextureRenderTarget(const
    #      QRhiTextureRenderTargetDescription &desc,
    #      QRhiTextureRenderTarget::Flags flags)
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan25createTextureRenderTargetERK34QRhiTextureRe'
        'nderTargetDescription6QFlagsIN23QRhiTextureRenderTarget4FlagEE',
        self._valueOf(desc), flags.value,
    )
    return QRhiTextureRenderTarget._cuteAt(address)

  def createShadingRateMap(self) -> Optional[QRhiShadingRateMap]:
    """
    Calls Qt's 'QRhiShadingRateMap *QRhiVulkan::createShadingRateMap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#createShadingRateMap

    Returns
    -------

    Optional[QRhiShadingRateMap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiShadingRateMap *QRhiVulkan::createShadingRateMap()
    ritual = 'ritual_ZN10QRhiVulkan20createShadingRateMapEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QRhiVulkan20createShadingRateMapEv'
    address = self.uglySide.call(ritual)
    from . import QRhiShadingRateMap
    return QRhiShadingRateMap._cuteAt(address)

  def createSwapChain(self) -> Optional[QRhiSwapChain]:
    """
    Calls Qt's 'QRhiSwapChain *QRhiVulkan::createSwapChain()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#createSwapChain

    Returns
    -------

    Optional[QRhiSwapChain]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRhiSwapChain *QRhiVulkan::createSwapChain()
    address = self.uglySide.call('ritual_ZN10QRhiVulkan15createSwapChainEv')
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
    Calls Qt's 'QRhi::FrameOpResult QRhiVulkan::endFrame(QRhiSwapChain
    *swapChain, QRhi::EndFrameFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#endFrame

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
    #  QRhi::FrameOpResult QRhiVulkan::endFrame(QRhiSwapChain *swapChain,
    #      QRhi::EndFrameFlags flags)
    return QRhi.FrameOpResult(self.uglySide.call(
        'ritual_ZN10QRhiVulkan8endFrameEP13QRhiSwapChain6QFlagsIN4QRhi12End'
        'FrameFlagEE',
        self._addressOf(swapChain), flags.value,
    ))

  @overload(QRhi.EndFrameFlags)
  def endOffscreenFrame(
      self,
      flags: QRhi.EndFrameFlags,
  ) -> QRhi.FrameOpResult:
    """
    Calls Qt's 'QRhi::FrameOpResult
    QRhiVulkan::endOffscreenFrame(QRhi::EndFrameFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#endOffscreenFrame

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
    #  QRhi::FrameOpResult QRhiVulkan::endOffscreenFrame(QRhi::EndFrameFlags
    #      flags)
    return QRhi.FrameOpResult(self.uglySide.call(
        'ritual_ZN10QRhiVulkan17endOffscreenFrameE6QFlagsIN4QRhi12EndFrameF'
        'lagEE',
        flags.value,
    ))

  def finish(self) -> QRhi.FrameOpResult:
    """
    Calls Qt's 'QRhi::FrameOpResult QRhiVulkan::finish()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#finish

    Returns
    -------

    QRhi.FrameOpResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QRhi.FrameOpResult(number)' gives.
    """
    #  QRhi::FrameOpResult QRhiVulkan::finish()
    return QRhi.FrameOpResult(self.uglySide.call(
        'ritual_ZN10QRhiVulkan6finishEv',
    ))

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
    Calls Qt's 'void QRhiVulkan::resourceUpdate(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#resourceUpdate

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::resourceUpdate(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan14resourceUpdateEP17QRhiCommandBufferP23QRhiR'
        'esourceUpdateBatch',
        self._addressOf(cb), self._addressOf(resourceUpdates),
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
    Calls Qt's 'void QRhiVulkan::beginPass(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, const QColor &colorClearValue, const
    QRhiDepthStencilClearValue &depthStencilClearValue,
    QRhiResourceUpdateBatch *resourceUpdates,
    QRhiCommandBuffer::BeginPassFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#beginPass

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
    #  void QRhiVulkan::beginPass(QRhiCommandBuffer *cb, QRhiRenderTarget
    #      *rt, const QColor &colorClearValue, const
    #      QRhiDepthStencilClearValue &depthStencilClearValue,
    #      QRhiResourceUpdateBatch *resourceUpdates,
    #      QRhiCommandBuffer::BeginPassFlags flags)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan9beginPassEP17QRhiCommandBufferP16QRhiRenderT'
        'argetRK6QColorRK26QRhiDepthStencilClearValueP23QRhiResourceUpdateB'
        'atch6QFlagsINS0_13BeginPassFlagEE',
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
    Calls Qt's 'void QRhiVulkan::endPass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#endPass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::endPass(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan7endPassEP17QRhiCommandBufferP23QRhiResourceU'
        'pdateBatch',
        self._addressOf(cb), self._addressOf(resourceUpdates),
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
    Calls Qt's 'void QRhiVulkan::draw(QRhiCommandBuffer *cb, quint32
    vertexCount, quint32 instanceCount, quint32 firstVertex, quint32
    firstInstance)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#draw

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
    #  void QRhiVulkan::draw(QRhiCommandBuffer *cb, quint32 vertexCount,
    #      quint32 instanceCount, quint32 firstVertex, quint32 firstInstance)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan4drawEP17QRhiCommandBufferjjjj',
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
    Calls Qt's 'void QRhiVulkan::drawIndexed(QRhiCommandBuffer *cb, quint32
    indexCount, quint32 instanceCount, quint32 firstIndex, qint32
    vertexOffset, quint32 firstInstance)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#drawIndexed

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
    #  void QRhiVulkan::drawIndexed(QRhiCommandBuffer *cb, quint32
    #      indexCount, quint32 instanceCount, quint32 firstIndex, qint32
    #      vertexOffset, quint32 firstInstance)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan11drawIndexedEP17QRhiCommandBufferjjjij',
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
    Calls Qt's 'void QRhiVulkan::drawIndirect(QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer, quint32 indirectBufferOffset, quint32
    drawCount, quint32 stride)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#drawIndirect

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
    #  void QRhiVulkan::drawIndirect(QRhiCommandBuffer *cb, QRhiBuffer
    #      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
    #      quint32 stride)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan12drawIndirectEP17QRhiCommandBufferP10QRhiBuf'
        'ferjjj',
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
    Calls Qt's 'void QRhiVulkan::drawIndexedIndirect(QRhiCommandBuffer *cb,
    QRhiBuffer *indirectBuffer, quint32 indirectBufferOffset, quint32
    drawCount, quint32 stride)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#drawIndexedIndirect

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
    #  void QRhiVulkan::drawIndexedIndirect(QRhiCommandBuffer *cb, QRhiBuffer
    #      *indirectBuffer, quint32 indirectBufferOffset, quint32 drawCount,
    #      quint32 stride)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan19drawIndexedIndirectEP17QRhiCommandBufferP10'
        'QRhiBufferjjj',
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
    Calls Qt's 'void QRhiVulkan::debugMarkBegin(QRhiCommandBuffer *cb, const
    QByteArray &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#debugMarkBegin

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiVulkan::debugMarkBegin(QRhiCommandBuffer *cb, const
    #      QByteArray &name)
    ritual = (
        'ritual_ZN10QRhiVulkan14debugMarkBeginEP17QRhiCommandBufferRK10QByt'
        'eArray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiVulkan14debugMarkBeginEP17QRhiCommandBufferRK'
          '10QByteArray')
    self.uglySide.call(ritual, self._addressOf(cb), self._valueOf(name))

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def debugMarkEnd(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void QRhiVulkan::debugMarkEnd(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#debugMarkEnd

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::debugMarkEnd(QRhiCommandBuffer *cb)
    ritual = 'ritual_ZN10QRhiVulkan12debugMarkEndEP17QRhiCommandBuffer'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QRhiVulkan12debugMarkEndEP17QRhiCommandBuffer'
    self.uglySide.call(ritual, self._addressOf(cb))

  @overload(QRhiCommandBuffer, QByteArray)
  @overload(NoneType, QByteArray)
  def debugMarkMsg(
      self,
      cb: Optional[QRhiCommandBuffer],
      msg: QByteArray,
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::debugMarkMsg(QRhiCommandBuffer *cb, const
    QByteArray &msg)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#debugMarkMsg

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    msg : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiVulkan::debugMarkMsg(QRhiCommandBuffer *cb, const QByteArray
    #      &msg)
    ritual = (
        'ritual_ZN10QRhiVulkan12debugMarkMsgEP17QRhiCommandBufferRK10QByteA'
        'rray')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiVulkan12debugMarkMsgEP17QRhiCommandBufferRK10'
          'QByteArray')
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
    Calls Qt's 'void QRhiVulkan::beginComputePass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates,
    QRhiCommandBuffer::BeginPassFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#beginComputePass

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
    #  void QRhiVulkan::beginComputePass(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates,
    #      QRhiCommandBuffer::BeginPassFlags flags)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan16beginComputePassEP17QRhiCommandBufferP23QRh'
        'iResourceUpdateBatch6QFlagsINS0_13BeginPassFlagEE',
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
    Calls Qt's 'void QRhiVulkan::endComputePass(QRhiCommandBuffer *cb,
    QRhiResourceUpdateBatch *resourceUpdates)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#endComputePass

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resourceUpdates : Optional[QRhiResourceUpdateBatch]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::endComputePass(QRhiCommandBuffer *cb,
    #      QRhiResourceUpdateBatch *resourceUpdates)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan14endComputePassEP17QRhiCommandBufferP23QRhiR'
        'esourceUpdateBatch',
        self._addressOf(cb), self._addressOf(resourceUpdates),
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
    Calls Qt's 'void QRhiVulkan::dispatch(QRhiCommandBuffer *cb, int x, int
    y, int z)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#dispatch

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
    #  void QRhiVulkan::dispatch(QRhiCommandBuffer *cb, int x, int y, int z)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan8dispatchEP17QRhiCommandBufferiii',
        self._addressOf(cb), x, y, z,
    )

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def nativeHandles(
      self,
      cb: Optional[QRhiCommandBuffer],
  ) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles
    *QRhiVulkan::nativeHandles(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#nativeHandles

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
    #  const QRhiNativeHandles *QRhiVulkan::nativeHandles(QRhiCommandBuffer
    #      *cb)
    ritual = 'ritual_ZN10QRhiVulkan13nativeHandlesEP17QRhiCommandBuffer'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiVulkan13nativeHandlesEP17QRhiCommandBuffer')
    address = self.uglySide.call(ritual, self._addressOf(cb))
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)

  @overload()
  def nativeHandles(self) -> Optional[QRhiNativeHandles]:
    """
    Calls Qt's 'const QRhiNativeHandles *QRhiVulkan::nativeHandles()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#nativeHandles

    Returns
    -------

    Optional[QRhiNativeHandles]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QRhiNativeHandles *QRhiVulkan::nativeHandles()
    ritual = 'ritual_ZN10QRhiVulkan13nativeHandlesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QRhiVulkan13nativeHandlesEv'
    address = self.uglySide.call(ritual)
    from . import QRhiNativeHandles
    return QRhiNativeHandles._cuteAt(address)

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def beginExternal(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void QRhiVulkan::beginExternal(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#beginExternal

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::beginExternal(QRhiCommandBuffer *cb)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan13beginExternalEP17QRhiCommandBuffer',
        self._addressOf(cb),
    )

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def endExternal(self, cb: Optional[QRhiCommandBuffer]) -> None:
    """
    Calls Qt's 'void QRhiVulkan::endExternal(QRhiCommandBuffer *cb)'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#endExternal

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::endExternal(QRhiCommandBuffer *cb)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan11endExternalEP17QRhiCommandBuffer',
        self._addressOf(cb),
    )

  @overload(QRhiCommandBuffer)
  @overload(NoneType)
  def lastCompletedGpuTime(self, cb: Optional[QRhiCommandBuffer]) -> float:
    """
    Calls Qt's 'double QRhiVulkan::lastCompletedGpuTime(QRhiCommandBuffer
    *cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#lastCompletedGpuTime

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  double QRhiVulkan::lastCompletedGpuTime(QRhiCommandBuffer *cb)
    ritual = (
        'ritual_ZN10QRhiVulkan20lastCompletedGpuTimeEP17QRhiCommandBuffer')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiVulkan20lastCompletedGpuTimeEP17QRhiCommandBu'
          'ffer')
    return self.uglySide.call(ritual, self._addressOf(cb))

  def statistics(self) -> QRhiStats:
    """
    Calls Qt's 'QRhiStats QRhiVulkan::statistics()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#statistics

    Returns
    -------

    QRhiStats
      A new cute QRhiStats around the copy Qt gave back. Python owns it.
    """
    #  QRhiStats QRhiVulkan::statistics()
    address = self.uglySide.call('ritual_ZN10QRhiVulkan10statisticsEv')
    from . import QRhiStats
    return QRhiStats._cuteOwning(address)

  def makeThreadLocalNativeContextCurrent(self) -> bool:
    """
    Calls Qt's 'bool QRhiVulkan::makeThreadLocalNativeContextCurrent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html
    """
    #  bool QRhiVulkan::makeThreadLocalNativeContextCurrent()
    ritual = 'ritual_ZN10QRhiVulkan35makeThreadLocalNativeContextCurrentEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10QRhiVulkan35makeThreadLocalNativeContextCurrentEv')
    return self.uglySide.call(ritual)

  def releaseCachedResources(self) -> None:
    """
    Calls Qt's 'void QRhiVulkan::releaseCachedResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#releaseCachedResources
    """
    #  void QRhiVulkan::releaseCachedResources()
    ritual = 'ritual_ZN10QRhiVulkan22releaseCachedResourcesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN10QRhiVulkan22releaseCachedResourcesEv'
    self.uglySide.call(ritual)

  def pipelineCacheData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhiVulkan::pipelineCacheData()'.

    Qt's own words: https://doc.qt.io/qt-6/qrhivulkan.html#pipelineCacheData

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QRhiVulkan::pipelineCacheData()
    address = self.uglySide.call(
        'ritual_ZN10QRhiVulkan17pipelineCacheDataEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  @overload(
      QVkTexture, int, int, QRhiTextureSubresourceUploadDescription, object,
      int,
  )
  @overload(
      QVkTexture, int, int, QRhiTextureSubresourceUploadDescription, object,
      NoneType,
  )
  @overload(
      NoneType, int, int, QRhiTextureSubresourceUploadDescription, object,
      int,
  )
  @overload(
      NoneType, int, int, QRhiTextureSubresourceUploadDescription, object,
      NoneType,
  )
  def prepareUploadSubres(
      self,
      texD: Optional[QVkTexture],
      layer: int,
      level: int,
      subresDesc: QRhiTextureSubresourceUploadDescription,
      mp: object,
      copyInfos: Optional[int],
  ) -> int:
    """
    Calls Qt's 'void QRhiVulkan::prepareUploadSubres(QVkTexture *texD, int
    layer, int level, const QRhiTextureSubresourceUploadDescription
    &subresDesc, size_t *curOfs, void *mp, BufferImageCopyList *copyInfos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#prepareUploadSubres

    Parameters
    ----------

    texD : Optional[QVkTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    layer : int
      Passed on as it is.

    level : int
      Passed on as it is.

    subresDesc : QRhiTextureSubresourceUploadDescription
      Passed on as a value: Qt reads the C++
      QRhiTextureSubresourceUploadDescription, which stays Python's own.

    mp : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    copyInfos : Optional[int]
      The address of a 'QRhiVulkan::BufferImageCopyList', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    int
      What Qt left in 'curOfs', in that order.
    """
    #  void QRhiVulkan::prepareUploadSubres(QVkTexture *texD, int layer, int
    #      level, const QRhiTextureSubresourceUploadDescription &subresDesc,
    #      size_t *curOfs, void *mp, BufferImageCopyList *copyInfos)
    mp = self._memoryOf(mp, None, True)
    curOfs = ctypes.c_size_t()
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan19prepareUploadSubresEP10QVkTextureiiRK39QRhi'
        'TextureSubresourceUploadDescriptionPmPvP15QVarLengthArrayI17VkBuff'
        'erImageCopyLx16EE',
        self._addressOf(texD), layer, level, self._valueOf(subresDesc),
        ctypes.addressof(curOfs), mp[0], copyInfos,
    )
    return curOfs.value

  @overload(QVkCommandBuffer)
  @overload(NoneType)
  def enqueueTransitionPassResources(
      self,
      cbD: Optional[QVkCommandBuffer],
  ) -> None:
    """
    Calls Qt's 'void
    QRhiVulkan::enqueueTransitionPassResources(QVkCommandBuffer *cbD)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#enqueueTransitionPassResources

    Parameters
    ----------

    cbD : Optional[QVkCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::enqueueTransitionPassResources(QVkCommandBuffer *cbD)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan30enqueueTransitionPassResourcesEP16QVkComman'
        'dBuffer',
        self._addressOf(cbD),
    )

  @overload(
      QRhiPassResourceTracker, QVkBuffer, int,
      QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  @overload(
      QRhiPassResourceTracker, NoneType, int,
      QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  @overload(
      NoneType, QVkBuffer, int, QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  @overload(
      NoneType, NoneType, int, QRhiPassResourceTracker.BufferAccess,
      QRhiPassResourceTracker.BufferStage,
  )
  def trackedRegisterBuffer(
      self,
      passResTracker: Optional[QRhiPassResourceTracker],
      bufD: Optional[QVkBuffer],
      slot: int,
      access: QRhiPassResourceTracker.BufferAccess,
      stage: QRhiPassResourceTracker.BufferStage,
  ) -> None:
    """
    Calls Qt's 'void
    QRhiVulkan::trackedRegisterBuffer(QRhiPassResourceTracker
    *passResTracker, QVkBuffer *bufD, int slot,
    QRhiPassResourceTracker::BufferAccess access,
    QRhiPassResourceTracker::BufferStage stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#trackedRegisterBuffer

    Parameters
    ----------

    passResTracker : Optional[QRhiPassResourceTracker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bufD : Optional[QVkBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : int
      Passed on as it is.

    access : QRhiPassResourceTracker.BufferAccess
      Passed on as its number.

    stage : QRhiPassResourceTracker.BufferStage
      Passed on as its number.
    """
    #  void QRhiVulkan::trackedRegisterBuffer(QRhiPassResourceTracker
    #      *passResTracker, QVkBuffer *bufD, int slot,
    #      QRhiPassResourceTracker::BufferAccess access,
    #      QRhiPassResourceTracker::BufferStage stage)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan21trackedRegisterBufferEP23QRhiPassResourceTr'
        'ackerP9QVkBufferiNS0_12BufferAccessENS0_11BufferStageE',
        self._addressOf(passResTracker), self._addressOf(bufD), slot,
        access.value, stage.value,
    )

  @overload(
      QRhiPassResourceTracker, QVkTexture,
      QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  @overload(
      QRhiPassResourceTracker, NoneType,
      QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  @overload(
      NoneType, QVkTexture, QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  @overload(
      NoneType, NoneType, QRhiPassResourceTracker.TextureAccess,
      QRhiPassResourceTracker.TextureStage,
  )
  def trackedRegisterTexture(
      self,
      passResTracker: Optional[QRhiPassResourceTracker],
      texD: Optional[QVkTexture],
      access: QRhiPassResourceTracker.TextureAccess,
      stage: QRhiPassResourceTracker.TextureStage,
  ) -> None:
    """
    Calls Qt's 'void
    QRhiVulkan::trackedRegisterTexture(QRhiPassResourceTracker
    *passResTracker, QVkTexture *texD, QRhiPassResourceTracker::TextureAccess
    access, QRhiPassResourceTracker::TextureStage stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#trackedRegisterTexture

    Parameters
    ----------

    passResTracker : Optional[QRhiPassResourceTracker]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    texD : Optional[QVkTexture]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    access : QRhiPassResourceTracker.TextureAccess
      Passed on as its number.

    stage : QRhiPassResourceTracker.TextureStage
      Passed on as its number.
    """
    #  void QRhiVulkan::trackedRegisterTexture(QRhiPassResourceTracker
    #      *passResTracker, QVkTexture *texD,
    #      QRhiPassResourceTracker::TextureAccess access,
    #      QRhiPassResourceTracker::TextureStage stage)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan22trackedRegisterTextureEP23QRhiPassResourceT'
        'rackerP10QVkTextureNS0_13TextureAccessENS0_12TextureStageE',
        self._addressOf(passResTracker), self._addressOf(texD), access.value,
        stage.value,
    )

  @overload(QVkCommandBuffer, QVkTextureRenderTarget)
  @overload(QVkCommandBuffer, NoneType)
  @overload(NoneType, QVkTextureRenderTarget)
  @overload(NoneType, NoneType)
  def activateTextureRenderTarget(
      self,
      cbD: Optional[QVkCommandBuffer],
      rtD: Optional[QVkTextureRenderTarget],
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::activateTextureRenderTarget(QVkCommandBuffer
    *cbD, QVkTextureRenderTarget *rtD)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#activateTextureRenderTarget

    Parameters
    ----------

    cbD : Optional[QVkCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rtD : Optional[QVkTextureRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::activateTextureRenderTarget(QVkCommandBuffer *cbD,
    #      QVkTextureRenderTarget *rtD)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan27activateTextureRenderTargetEP16QVkCommandBu'
        'fferP22QVkTextureRenderTarget',
        self._addressOf(cbD), self._addressOf(rtD),
    )

  @overload(QVkCommandBuffer, QVkBuffer, int, int, int)
  @overload(QVkCommandBuffer, NoneType, int, int, int)
  @overload(NoneType, QVkBuffer, int, int, int)
  @overload(NoneType, NoneType, int, int, int)
  def trackedBufferBarrier(
      self,
      cbD: Optional[QVkCommandBuffer],
      bufD: Optional[QVkBuffer],
      slot: int,
      access: int,
      stage: int,
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::trackedBufferBarrier(QVkCommandBuffer *cbD,
    QVkBuffer *bufD, int slot, VkAccessFlags access, VkPipelineStageFlags
    stage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#trackedBufferBarrier

    Parameters
    ----------

    cbD : Optional[QVkCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bufD : Optional[QVkBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slot : int
      Passed on as it is.

    access : int
      Passed on as it is.

    stage : int
      Passed on as it is.
    """
    #  void QRhiVulkan::trackedBufferBarrier(QVkCommandBuffer *cbD, QVkBuffer
    #      *bufD, int slot, VkAccessFlags access, VkPipelineStageFlags stage)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan20trackedBufferBarrierEP16QVkCommandBufferP9Q'
        'VkBufferijj',
        self._addressOf(cbD), self._addressOf(bufD), slot, access, stage,
    )

  @overload(QVkCommandBuffer, QVkRenderBuffer)
  @overload(QVkCommandBuffer, NoneType)
  @overload(NoneType, QVkRenderBuffer)
  @overload(NoneType, NoneType)
  def depthStencilExplicitBarrier(
      self,
      cbD: Optional[QVkCommandBuffer],
      rbD: Optional[QVkRenderBuffer],
  ) -> None:
    """
    Calls Qt's 'void QRhiVulkan::depthStencilExplicitBarrier(QVkCommandBuffer
    *cbD, QVkRenderBuffer *rbD)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#depthStencilExplicitBarrier

    Parameters
    ----------

    cbD : Optional[QVkCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rbD : Optional[QVkRenderBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRhiVulkan::depthStencilExplicitBarrier(QVkCommandBuffer *cbD,
    #      QVkRenderBuffer *rbD)
    self.uglySide.call(
        'ritual_ZN10QRhiVulkan27depthStencilExplicitBarrierEP16QVkCommandBu'
        'fferP15QVkRenderBuffer',
        self._addressOf(cbD), self._addressOf(rbD),
    )

  def elapsedSecondsFromTimestamp(self) -> Tuple[float, int, bool]:
    """
    Calls Qt's 'double QRhiVulkan::elapsedSecondsFromTimestamp(quint64
    *timestamp, bool *ok)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#elapsedSecondsFromTimestamp

    Returns
    -------

    Tuple[float, int, bool]
      What Qt gave back. Then what Qt left in 'timestamp' and 'ok'.
    """
    #  double QRhiVulkan::elapsedSecondsFromTimestamp(quint64 *timestamp,
    #      bool *ok)
    timestamp = ctypes.c_ulonglong()
    ok = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN10QRhiVulkan27elapsedSecondsFromTimestampEPyPb',
        ctypes.addressof(timestamp), ctypes.addressof(ok),
    )
    return given, timestamp.value, ok.value

  def printDeviceLossErrorInfo(self) -> None:
    """
    Calls Qt's 'void QRhiVulkan::printDeviceLossErrorInfo() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrhivulkan.html#printDeviceLossErrorInfo
    """
    #  void QRhiVulkan::printDeviceLossErrorInfo() const
    self.uglySide.call('ritual_ZNK10QRhiVulkan24printDeviceLossErrorInfoEv')

  @staticmethod
  def allocateDescriptorSet(*__, **_) -> Never:
    """
    Qt's 'bool QRhiVulkan::allocateDescriptorSet(VkDescriptorSetAllocateInfo
    *allocInfo, VkDescriptorSet *result, int *resultPoolIndex)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.allocateDescriptorSet' has no cute function yet. Qt's "
        "'bool "
        "QRhiVulkan::allocateDescriptorSet(VkDescriptorSetAllocateInfo "
        "*allocInfo, VkDescriptorSet *result, int *resultPoolIndex)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def chooseTransientImageMemType(*__, **_) -> Never:
    """
    Qt's 'uint32_t QRhiVulkan::chooseTransientImageMemType(VkImage img,
    uint32_t startIndex)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: member access into
    incomplete type 'QVulkanFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.chooseTransientImageMemType' has no cute function yet. "
        "Qt's 'uint32_t QRhiVulkan::chooseTransientImageMemType(VkImage "
        "img, uint32_t startIndex)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'QVulkanFunctions'.")

  @staticmethod
  def createDefaultRenderPass(*__, **_) -> Never:
    """
    Qt's 'bool QRhiVulkan::createDefaultRenderPass(QVkRenderPassDescriptor
    *rpD, bool hasDepthStencil, VkSampleCountFlagBits samples, VkFormat
    colorFormat, QRhiShadingRateMap *shadingRateMap)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.createDefaultRenderPass' has no cute function yet. "
        "Qt's 'bool "
        "QRhiVulkan::createDefaultRenderPass(QVkRenderPassDescriptor *rpD, "
        "bool hasDepthStencil, VkSampleCountFlagBits samples, VkFormat "
        "colorFormat, QRhiShadingRateMap *shadingRateMap)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def createDescriptorPool(*__, **_) -> Never:
    """
    Qt's 'VkResult QRhiVulkan::createDescriptorPool(VkDescriptorPool *pool)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.createDescriptorPool' has no cute function yet. Qt's "
        "'VkResult QRhiVulkan::createDescriptorPool(VkDescriptorPool "
        "*pool)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def createOffscreenRenderPass(*__, **_) -> Never:
    """
    Qt's 'bool QRhiVulkan::createOffscreenRenderPass(QVkRenderPassDescriptor
    *rpD, const QRhiColorAttachment *colorAttachmentsBegin, const
    QRhiColorAttachment *colorAttachmentsEnd, bool preserveColor, bool
    preserveDs, bool storeDs, QRhiRenderBuffer *depthStencilBuffer,
    QRhiTexture *depthTexture, QRhiTexture *depthResolveTexture, int
    depthLayer, QRhiShadingRateMap *shadingRateMap)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: member access into incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.createOffscreenRenderPass' has no cute function yet. "
        "Qt's 'bool "
        "QRhiVulkan::createOffscreenRenderPass(QVkRenderPassDescriptor "
        "*rpD, const QRhiColorAttachment *colorAttachmentsBegin, const "
        "QRhiColorAttachment *colorAttachmentsEnd, bool preserveColor, bool "
        "preserveDs, bool storeDs, QRhiRenderBuffer *depthStencilBuffer, "
        "QRhiTexture *depthTexture, QRhiTexture *depthResolveTexture, int "
        "depthLayer, QRhiShadingRateMap *shadingRateMap)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def createShader(*__, **_) -> Never:
    """
    Qt's 'VkShaderModule QRhiVulkan::createShader(const QByteArray &spirv)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.createShader' has no cute function yet. Qt's "
        "'VkShaderModule QRhiVulkan::createShader(const QByteArray "
        "&spirv)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def createTransientImage(*__, **_) -> Never:
    """
    Qt's 'bool QRhiVulkan::createTransientImage(VkFormat format, const QSize
    &pixelSize, VkImageUsageFlags usage, VkImageAspectFlags aspectMask,
    VkSampleCountFlagBits samples, VkDeviceMemory *mem, VkImage *images,
    VkImageView *views, int count)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: member access
    into incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.createTransientImage' has no cute function yet. Qt's "
        "'bool QRhiVulkan::createTransientImage(VkFormat format, const "
        "QSize &pixelSize, VkImageUsageFlags usage, VkImageAspectFlags "
        "aspectMask, VkSampleCountFlagBits samples, VkDeviceMemory *mem, "
        "VkImage *images, VkImageView *views, int count)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def effectiveSampleCountBits(*__, **_) -> Never:
    """
    Qt's 'VkSampleCountFlagBits QRhiVulkan::effectiveSampleCountBits(int
    sampleCount)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'qvk_sampleCounts'; did you mean 'sampleCount'?.
    """
    raise NotImplementedError(
        "'QRhiVulkan.effectiveSampleCountBits' has no cute function yet. "
        "Qt's 'VkSampleCountFlagBits "
        "QRhiVulkan::effectiveSampleCountBits(int sampleCount)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qvk_sampleCounts'; did you mean 'sampleCount'?.")

  @staticmethod
  def endAndEnqueueSecondaryCommandBuffer(*__, **_) -> Never:
    """
    Qt's 'void
    QRhiVulkan::endAndEnqueueSecondaryCommandBuffer(VkCommandBuffer cb,
    QVkCommandBuffer *cbD)': Qt's library has no name for it, and its code in
    Qt's source does not compile apart from its file: member access into
    incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.endAndEnqueueSecondaryCommandBuffer' has no cute "
        "function yet. Qt's 'void "
        "QRhiVulkan::endAndEnqueueSecondaryCommandBuffer(VkCommandBuffer "
        "cb, QVkCommandBuffer *cbD)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: "
        "member access into incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def endAndSubmitPrimaryCommandBuffer(*__, **_) -> Never:
    """
    Qt's 'QRhi::FrameOpResult
    QRhiVulkan::endAndSubmitPrimaryCommandBuffer(VkCommandBuffer cb, VkFence
    cmdFence, VkSemaphore *waitSem, VkSemaphore *signalSem)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.endAndSubmitPrimaryCommandBuffer' has no cute function "
        "yet. Qt's 'QRhi::FrameOpResult "
        "QRhiVulkan::endAndSubmitPrimaryCommandBuffer(VkCommandBuffer cb, "
        "VkFence cmdFence, VkSemaphore *waitSem, VkSemaphore *signalSem)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def enqueueResourceUpdates(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::enqueueResourceUpdates(QVkCommandBuffer *cbD,
    QRhiResourceUpdateBatch *resourceUpdates)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file:
    unknown type name 'VmaAllocationCreateInfo'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.enqueueResourceUpdates' has no cute function yet. Qt's "
        "'void QRhiVulkan::enqueueResourceUpdates(QVkCommandBuffer *cbD, "
        "QRhiResourceUpdateBatch *resourceUpdates)': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: unknown type name 'VmaAllocationCreateInfo'.")

  @staticmethod
  def ensureCommandPoolForNewFrame(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::ensureCommandPoolForNewFrame()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.ensureCommandPoolForNewFrame' has no cute function "
        "yet. Qt's 'void QRhiVulkan::ensureCommandPoolForNewFrame()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def ensurePipelineCache(*__, **_) -> Never:
    """
    Qt's 'bool QRhiVulkan::ensurePipelineCache(const void *initialData,
    size_t initialDataSize)': Qt's library has no name for it, and its code
    in Qt's source does not compile apart from its file: member access into
    incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.ensurePipelineCache' has no cute function yet. Qt's "
        "'bool QRhiVulkan::ensurePipelineCache(const void *initialData, "
        "size_t initialDataSize)': Qt's library has no name for it, and its "
        "code in Qt's source does not compile apart from its file: member "
        "access into incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def executeBufferHostWritesForSlot(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::executeBufferHostWritesForSlot(QVkBuffer *bufD,
    int slot)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name 'VmaAllocation'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.executeBufferHostWritesForSlot' has no cute function "
        "yet. Qt's 'void "
        "QRhiVulkan::executeBufferHostWritesForSlot(QVkBuffer *bufD, int "
        "slot)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: unknown type name "
        "'VmaAllocation'.")

  @staticmethod
  def executeDeferredReleases(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::executeDeferredReleases(bool forced)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.executeDeferredReleases' has no cute function yet. "
        "Qt's 'void QRhiVulkan::executeDeferredReleases(bool forced)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def finishActiveReadbacks(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::finishActiveReadbacks(bool forced)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'vmaCopyAllocationToMemory'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.finishActiveReadbacks' has no cute function yet. Qt's "
        "'void QRhiVulkan::finishActiveReadbacks(bool forced)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'vmaCopyAllocationToMemory'.")

  @staticmethod
  def optimalDepthStencilFormat(*__, **_) -> Never:
    """
    Qt's 'VkFormat QRhiVulkan::optimalDepthStencilFormat()': Qt's library has
    no name for it, and its code in Qt's source does not compile apart from
    its file: member access into incomplete type 'QVulkanFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.optimalDepthStencilFormat' has no cute function yet. "
        "Qt's 'VkFormat QRhiVulkan::optimalDepthStencilFormat()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QVulkanFunctions'.")

  @staticmethod
  def prepareNewFrame(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::prepareNewFrame(QRhiCommandBuffer *cb)': leans on
    'QRhiVulkan::finishActiveReadbacks(bool)', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRhiVulkan.prepareNewFrame' has no cute function yet. Qt's 'void "
        "QRhiVulkan::prepareNewFrame(QRhiCommandBuffer *cb)': leans on "
        "'QRhiVulkan::finishActiveReadbacks(bool)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def printExtraErrorInfo(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::printExtraErrorInfo(VkResult err)': takes a type
    Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QRhiVulkan.printExtraErrorInfo' has no cute function yet. Qt's "
        "'void QRhiVulkan::printExtraErrorInfo(VkResult err)': takes a type "
        "Python has no way to hand over yet.")

  @staticmethod
  def recordPrimaryCommandBuffer(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::recordPrimaryCommandBuffer(QVkCommandBuffer
    *cbD)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.recordPrimaryCommandBuffer' has no cute function yet. "
        "Qt's 'void QRhiVulkan::recordPrimaryCommandBuffer(QVkCommandBuffer "
        "*cbD)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def recordTransitionPassResources(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::recordTransitionPassResources(QVkCommandBuffer
    *cbD, const QRhiPassResourceTracker &tracker)': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    member access into incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.recordTransitionPassResources' has no cute function "
        "yet. Qt's 'void "
        "QRhiVulkan::recordTransitionPassResources(QVkCommandBuffer *cbD, "
        "const QRhiPassResourceTracker &tracker)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def recreateSwapChain(*__, **_) -> Never:
    """
    Qt's 'bool QRhiVulkan::recreateSwapChain(QRhiSwapChain *swapChain)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.recreateSwapChain' has no cute function yet. Qt's "
        "'bool QRhiVulkan::recreateSwapChain(QRhiSwapChain *swapChain)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: member access into incomplete "
        "type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def releaseSwapChainResources(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::releaseSwapChainResources(QRhiSwapChain
    *swapChain)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: member access into
    incomplete type 'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.releaseSwapChainResources' has no cute function yet. "
        "Qt's 'void QRhiVulkan::releaseSwapChainResources(QRhiSwapChain "
        "*swapChain)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: member access "
        "into incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def setAllocationName(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::setAllocationName(QVkAlloc allocation, const
    QByteArray &name, int slot)': Qt's library has no name for it, and its
    code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'toVmaAllocator'; did you mean 'toVmaAllocation'?.
    """
    raise NotImplementedError(
        "'QRhiVulkan.setAllocationName' has no cute function yet. Qt's "
        "'void QRhiVulkan::setAllocationName(QVkAlloc allocation, const "
        "QByteArray &name, int slot)': Qt's library has no name for it, and "
        "its code in Qt's source does not compile apart from its file: use "
        "of undeclared identifier 'toVmaAllocator'; did you mean "
        "'toVmaAllocation'?.")

  @staticmethod
  def setDefaultScissor(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::setDefaultScissor(QVkCommandBuffer *cbD)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.setDefaultScissor' has no cute function yet. Qt's "
        "'void QRhiVulkan::setDefaultScissor(QVkCommandBuffer *cbD)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def setObjectName(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::setObjectName(uint64_t object, VkObjectType type,
    const QByteArray &name, int slot)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'QRhiVulkan.setObjectName' has no cute function yet. Qt's 'void "
        "QRhiVulkan::setObjectName(uint64_t object, VkObjectType type, "
        "const QByteArray &name, int slot)': takes a type Python has no way "
        "to hand over yet.")

  @staticmethod
  def startPrimaryCommandBuffer(*__, **_) -> Never:
    """
    Qt's 'QRhi::FrameOpResult
    QRhiVulkan::startPrimaryCommandBuffer(VkCommandBuffer *cb)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.startPrimaryCommandBuffer' has no cute function yet. "
        "Qt's 'QRhi::FrameOpResult "
        "QRhiVulkan::startPrimaryCommandBuffer(VkCommandBuffer *cb)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: member access into incomplete type "
        "'QVulkanDeviceFunctions'.")

  @staticmethod
  def startSecondaryCommandBuffer(*__, **_) -> Never:
    """
    Qt's 'VkCommandBuffer
    QRhiVulkan::startSecondaryCommandBuffer(QVkRenderTargetData *rtD)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.startSecondaryCommandBuffer' has no cute function yet. "
        "Qt's 'VkCommandBuffer "
        "QRhiVulkan::startSecondaryCommandBuffer(QVkRenderTargetData "
        "*rtD)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def subresUploadByteSize(*__, **_) -> Never:
    """
    Qt's 'VkDeviceSize QRhiVulkan::subresUploadByteSize(const
    QRhiTextureSubresourceUploadDescription &subresDesc) const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QRhiVulkan.subresUploadByteSize' has no cute function yet. Qt's "
        "'VkDeviceSize QRhiVulkan::subresUploadByteSize(const "
        "QRhiTextureSubresourceUploadDescription &subresDesc) const': gives "
        "a type Python has no way to take yet.")

  @staticmethod
  def subresourceBarrier(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::subresourceBarrier(QVkCommandBuffer *cbD, VkImage
    image, VkImageLayout oldLayout, VkImageLayout newLayout, VkAccessFlags
    srcAccess, VkAccessFlags dstAccess, VkPipelineStageFlags srcStage,
    VkPipelineStageFlags dstStage, int startLayer, int layerCount, int
    startLevel, int levelCount)': takes a type Python has no way to hand over
    yet.
    """
    raise NotImplementedError(
        "'QRhiVulkan.subresourceBarrier' has no cute function yet. Qt's "
        "'void QRhiVulkan::subresourceBarrier(QVkCommandBuffer *cbD, "
        "VkImage image, VkImageLayout oldLayout, VkImageLayout newLayout, "
        "VkAccessFlags srcAccess, VkAccessFlags dstAccess, "
        "VkPipelineStageFlags srcStage, VkPipelineStageFlags dstStage, int "
        "startLayer, int layerCount, int startLevel, int levelCount)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def trackedImageBarrier(*__, **_) -> Never:
    """
    Qt's 'void QRhiVulkan::trackedImageBarrier(QVkCommandBuffer *cbD,
    QVkTexture *texD, VkImageLayout layout, VkAccessFlags access,
    VkPipelineStageFlags stage)': takes a type Python has no way to hand over
    yet.
    """
    raise NotImplementedError(
        "'QRhiVulkan.trackedImageBarrier' has no cute function yet. Qt's "
        "'void QRhiVulkan::trackedImageBarrier(QVkCommandBuffer *cbD, "
        "QVkTexture *texD, VkImageLayout layout, VkAccessFlags access, "
        "VkPipelineStageFlags stage)': takes a type Python has no way to "
        "hand over yet.")

  @staticmethod
  def updateShaderResourceBindings(*__, **_) -> Never:
    """
    Qt's 'void
    QRhiVulkan::updateShaderResourceBindings(QRhiShaderResourceBindings
    *srb)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.updateShaderResourceBindings' has no cute function "
        "yet. Qt's 'void "
        "QRhiVulkan::updateShaderResourceBindings(QRhiShaderResourceBindings"
        " *srb)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QVulkanDeviceFunctions'.")

  @staticmethod
  def waitCommandCompletion(*__, **_) -> Never:
    """
    Qt's 'QRhi::FrameOpResult QRhiVulkan::waitCommandCompletion(int
    frameSlot)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: member access into incomplete type
    'QVulkanDeviceFunctions'.
    """
    raise NotImplementedError(
        "'QRhiVulkan.waitCommandCompletion' has no cute function yet. Qt's "
        "'QRhi::FrameOpResult QRhiVulkan::waitCommandCompletion(int "
        "frameSlot)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: member access into "
        "incomplete type 'QVulkanDeviceFunctions'.")
