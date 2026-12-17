"""
QVulkanDeviceFunctions binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-17, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QVulkanDeviceFunctions in
#  'QtGui/qvulkanfunctions.h', which a tool of Qt's writes as Qt is built.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import MetaCute
from ._vulkan_calls import VulkanCalls

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None for no handle.
NoneType = type(None)


class QVulkanDeviceFunctions(VulkanCalls, metaclass=MetaCute):
  """
  The cute side of Qt's QVulkanDeviceFunctions: the functions of Vulkan that
  work on one device: those that make buffers, pictures and pipelines, and
  those that draw. 'QVulkanInstance.deviceFunctions(device)' gives it, as in
  a QVulkanWindowRenderer:

    functions = window.vulkanInstance().deviceFunctions(window.device())
    result, buffer = functions.vkCreateBuffer(window.device(), info, None)
    ...
    functions.vkCmdDraw(window.currentCommandBuffer(), 3, 1, 0, 0)

  An eldritch class: a program cannot make one, and Qt hands them out.

  What exists
  -----------

  All 204 functions Qt declares in it:

  - Vulkan 1.0, 120 functions. 'vkDestroyDevice', 'vkGetDeviceQueue',
    'vkQueueSubmit', 'vkQueueWaitIdle', 'vkDeviceWaitIdle',
    'vkAllocateMemory', 'vkFreeMemory', 'vkMapMemory', 'vkUnmapMemory',
    'vkFlushMappedMemoryRanges', 'vkInvalidateMappedMemoryRanges',
    'vkGetDeviceMemoryCommitment', 'vkGetBufferMemoryRequirements',
    'vkBindBufferMemory', 'vkGetImageMemoryRequirements',
    'vkBindImageMemory', 'vkGetImageSparseMemoryRequirements',
    'vkQueueBindSparse', 'vkCreateFence', 'vkDestroyFence', 'vkResetFences',
    'vkGetFenceStatus', 'vkWaitForFences', 'vkCreateSemaphore',
    'vkDestroySemaphore', 'vkCreateEvent', 'vkDestroyEvent',
    'vkGetEventStatus', 'vkSetEvent', 'vkResetEvent', 'vkCreateQueryPool',
    'vkDestroyQueryPool', 'vkGetQueryPoolResults', 'vkCreateBuffer',
    'vkDestroyBuffer', 'vkCreateBufferView', 'vkDestroyBufferView',
    'vkCreateImage', 'vkDestroyImage', 'vkGetImageSubresourceLayout',
    'vkCreateImageView', 'vkDestroyImageView', 'vkCreateShaderModule',
    'vkDestroyShaderModule', 'vkCreatePipelineCache',
    'vkDestroyPipelineCache', 'vkGetPipelineCacheData',
    'vkMergePipelineCaches', 'vkCreateGraphicsPipelines',
    'vkCreateComputePipelines', 'vkDestroyPipeline',
    'vkCreatePipelineLayout', 'vkDestroyPipelineLayout', 'vkCreateSampler',
    'vkDestroySampler', 'vkCreateDescriptorSetLayout',
    'vkDestroyDescriptorSetLayout', 'vkCreateDescriptorPool',
    'vkDestroyDescriptorPool', 'vkResetDescriptorPool',
    'vkAllocateDescriptorSets', 'vkFreeDescriptorSets',
    'vkUpdateDescriptorSets', 'vkCreateFramebuffer', 'vkDestroyFramebuffer',
    'vkCreateRenderPass', 'vkDestroyRenderPass',
    'vkGetRenderAreaGranularity', 'vkCreateCommandPool',
    'vkDestroyCommandPool', 'vkResetCommandPool', 'vkAllocateCommandBuffers',
    'vkFreeCommandBuffers', 'vkBeginCommandBuffer', 'vkEndCommandBuffer',
    'vkResetCommandBuffer', 'vkCmdBindPipeline', 'vkCmdSetViewport',
    'vkCmdSetScissor', 'vkCmdSetLineWidth', 'vkCmdSetDepthBias',
    'vkCmdSetBlendConstants', 'vkCmdSetDepthBounds',
    'vkCmdSetStencilCompareMask', 'vkCmdSetStencilWriteMask',
    'vkCmdSetStencilReference', 'vkCmdBindDescriptorSets',
    'vkCmdBindIndexBuffer', 'vkCmdBindVertexBuffers', 'vkCmdDraw',
    'vkCmdDrawIndexed', 'vkCmdDrawIndirect', 'vkCmdDrawIndexedIndirect',
    'vkCmdDispatch', 'vkCmdDispatchIndirect', 'vkCmdCopyBuffer',
    'vkCmdCopyImage', 'vkCmdBlitImage', 'vkCmdCopyBufferToImage',
    'vkCmdCopyImageToBuffer', 'vkCmdUpdateBuffer', 'vkCmdFillBuffer',
    'vkCmdClearColorImage', 'vkCmdClearDepthStencilImage',
    'vkCmdClearAttachments', 'vkCmdResolveImage', 'vkCmdSetEvent',
    'vkCmdResetEvent', 'vkCmdWaitEvents', 'vkCmdPipelineBarrier',
    'vkCmdBeginQuery', 'vkCmdEndQuery', 'vkCmdResetQueryPool',
    'vkCmdWriteTimestamp', 'vkCmdCopyQueryPoolResults', 'vkCmdPushConstants',
    'vkCmdBeginRenderPass', 'vkCmdNextSubpass', 'vkCmdEndRenderPass',
    'vkCmdExecuteCommands'.
  - Vulkan 1.1, 16 functions. 'vkTrimCommandPool',
    'vkGetDeviceGroupPeerMemoryFeatures', 'vkBindBufferMemory2',
    'vkBindImageMemory2', 'vkCmdSetDeviceMask', 'vkCmdDispatchBase',
    'vkCreateDescriptorUpdateTemplate', 'vkDestroyDescriptorUpdateTemplate',
    'vkUpdateDescriptorSetWithTemplate', 'vkGetBufferMemoryRequirements2',
    'vkGetImageMemoryRequirements2', 'vkGetImageSparseMemoryRequirements2',
    'vkCreateSamplerYcbcrConversion', 'vkDestroySamplerYcbcrConversion',
    'vkGetDeviceQueue2', 'vkGetDescriptorSetLayoutSupport'.
  - Vulkan 1.2, 13 functions. 'vkResetQueryPool', 'vkCreateRenderPass2',
    'vkCmdBeginRenderPass2', 'vkCmdNextSubpass2', 'vkCmdEndRenderPass2',
    'vkGetSemaphoreCounterValue', 'vkWaitSemaphores', 'vkSignalSemaphore',
    'vkCmdDrawIndirectCount', 'vkCmdDrawIndexedIndirectCount',
    'vkGetBufferOpaqueCaptureAddress', 'vkGetBufferDeviceAddress',
    'vkGetDeviceMemoryOpaqueCaptureAddress'.
  - Vulkan 1.3, 36 functions. 'vkGetDeviceBufferMemoryRequirements',
    'vkGetDeviceImageMemoryRequirements',
    'vkGetDeviceImageSparseMemoryRequirements', 'vkCmdSetCullMode',
    'vkCmdSetFrontFace', 'vkCmdSetPrimitiveTopology',
    'vkCmdSetViewportWithCount', 'vkCmdSetScissorWithCount',
    'vkCmdBindVertexBuffers2', 'vkCmdSetDepthTestEnable',
    'vkCmdSetDepthWriteEnable', 'vkCmdSetDepthCompareOp',
    'vkCmdSetDepthBoundsTestEnable', 'vkCmdSetStencilTestEnable',
    'vkCmdSetStencilOp', 'vkCmdSetRasterizerDiscardEnable',
    'vkCmdSetDepthBiasEnable', 'vkCmdSetPrimitiveRestartEnable',
    'vkCreatePrivateDataSlot', 'vkDestroyPrivateDataSlot',
    'vkSetPrivateData', 'vkGetPrivateData', 'vkCmdCopyBuffer2',
    'vkCmdCopyImage2', 'vkCmdBlitImage2', 'vkCmdCopyBufferToImage2',
    'vkCmdCopyImageToBuffer2', 'vkCmdResolveImage2', 'vkCmdSetEvent2',
    'vkCmdResetEvent2', 'vkCmdWaitEvents2', 'vkCmdPipelineBarrier2',
    'vkQueueSubmit2', 'vkCmdWriteTimestamp2', 'vkCmdBeginRendering',
    'vkCmdEndRendering'.
  - Vulkan 1.4, 19 functions. 'vkGetRenderingAreaGranularity',
    'vkCmdPushDescriptorSet', 'vkCmdPushDescriptorSetWithTemplate',
    'vkCmdSetLineStipple', 'vkCmdBindIndexBuffer2', 'vkCopyMemoryToImage',
    'vkCopyImageToMemory', 'vkCopyImageToImage', 'vkTransitionImageLayout',
    'vkGetImageSubresourceLayout2', 'vkGetDeviceImageSubresourceLayout',
    'vkMapMemory2', 'vkUnmapMemory2', 'vkCmdBindDescriptorSets2',
    'vkCmdPushConstants2', 'vkCmdPushDescriptorSet2',
    'vkCmdPushDescriptorSetWithTemplate2',
    'vkCmdSetRenderingAttachmentLocations',
    'vkCmdSetRenderingInputAttachmentIndices'.

  What to expect
  --------------

  - It goes with its QVulkanInstance, which it holds. After
    'resetDeviceFunctions' for its device, after 'vkDestroyDevice' of it, and
    after 'destroy' or another 'create' of the QVulkanInstance, every call
    raises 'RuntimeError'.
  - Qt itself removes the one for the device of a QRhi or of a QVulkanWindow
    with that device, and tells nobody: as in C++, ask for it again in
    'initResources', and use none after 'releaseResources'.
  - It is for the one device alone: another in its place raises
    'ValueError'.
  - A handle of Vulkan is its whole number, 0 for 'VK_NULL_HANDLE'. A
    VkResult is its number, 0 for 'VK_SUCCESS', and nothing is raised for one
    that tells of a failure.
  - A single handle or number that Vulkan gives through an address comes back
    beside the result: 'result, buffer = functions.vkCreateBuffer(device,
    info, None)', and alone where there is no result: 'queue =
    functions.vkGetDeviceQueue(device, 0, 0)'.
  - cutienator has no class for a struct of Vulkan. One is memory: a
    structure of 'ctypes' a program declares as Vulkan does, or bytes, or an
    address as an int. A struct or an array Vulkan writes goes into memory
    the program hands over, as a structure of 'ctypes' or a bytearray.
  - An array of handles or numbers Vulkan reads may be a list: 'functions.
    vkCmdBindVertexBuffers(commands, 0, 1, [buffer], [0])'.
  - What Vulkan does not look at is looked at first. 'ValueError' is raised
    for a handle of 0, for None in the place of memory that is wanted, and
    for a memory that is too short. What lies at an address given as an int,
    what a struct holds and whether a handle is still good cannot be known: a
    wrong one ends the program, as in C++.
  - A function the driver has not, as it came with a later version of Vulkan,
    raises 'NotImplementedError'. So does one the Qt of this machine was
    built without.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVulkanDeviceFunctions'
  #  A program may use a QVulkanDeviceFunctions and may not make one: an
  #  instance makes one for each device. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables
  #  The device the functions are for, as its number; see
  #  'QVulkanInstance._cuteFunctions'.
  __vulkan_device__: int = 0

  #  Public Variables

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findVulkan(self, name: str) -> Optional[int]:
    """Gives the address of the function of a name, as 'vkGetDeviceProcAddr'
    finds it for the device, which is how Qt found each of these; None where
    there is none."""
    functions = self.__held_inside__.functions()
    return functions.vkGetDeviceProcAddr(self.__vulkan_device__, name)

  def _checkCall(self, name: str, **handles: int) -> None:
    """
    As 'VulkanCalls._checkCall', and looks whether the device is the one the
    functions are for.

    Parameters
    ----------

    name : str
      The name of the function.

    **handles : int
      Each handle the function reads without a look.

    Raises
    ------

    ValueError
      The device is another one.
    """
    super()._checkCall(name, **handles)
    device = handles.get('device', self.__vulkan_device__)
    if device != self.__vulkan_device__:
      infoSpec = """These functions are those of the device %d, and '%s' was
      given %d: 'QVulkanInstance.deviceFunctions(%d)' gives those of that
      one."""
      info = infoSpec % (self.__vulkan_device__, name, device, device)
      raise ValueError(' '.join(info.split()))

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

  @overload(int, object)
  @overload(NoneType, object)
  def vkDestroyDevice(
      self,
      device: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyDevice(VkDevice device,
    const VkAllocationCallbacks *pAllocator)'.

    The functions go with the device: 'resetDeviceFunctions' of the
    QVulkanInstance, which Qt asks a program to call after it, is called for
    it, and each later use of this object raises RuntimeError.

    Vulkan's own words: the page 'vkDestroyDevice.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : Optional[int]
      The handle of a VkDevice, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyDevice(VkDevice device, const VkAllocationCallbacks
    #      *pAllocator)
    self._checkCall(
        'vkDestroyDevice', device=device or self.__vulkan_device__)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyDevice',
        device or 0, pAllocator[0],
    )
    if device:
      self.__held_inside__.resetDeviceFunctions(device)

  @overload(int, int, int)
  def vkGetDeviceQueue(
      self,
      device: int,
      queueFamilyIndex: int,
      queueIndex: int,
  ) -> int:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkGetDeviceQueue(VkDevice
    device, uint32_t queueFamilyIndex, uint32_t queueIndex, VkQueue
    *pQueue)'.

    Vulkan's own words: the page 'vkGetDeviceQueue.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    queueFamilyIndex : int
      Passed on as it is, a uint32_t.

    queueIndex : int
      Passed on as it is, a uint32_t.

    Returns
    -------

    int
      The handle of the VkQueue, as its number, 0 where there is none.
    """
    #  void vkGetDeviceQueue(VkDevice device, uint32_t queueFamilyIndex,
    #      uint32_t queueIndex, VkQueue *pQueue)
    self._checkCall('vkGetDeviceQueue', device=device)
    pQueue = ctypes.c_uint64()
    self.uglySide.call(
        'ritual_cute_vkGetDeviceQueue',
        device, queueFamilyIndex, queueIndex, ctypes.addressof(pQueue),
    )
    return pQueue.value

  @overload(int, int, object, int)
  @overload(int, int, object, NoneType)
  def vkQueueSubmit(
      self,
      queue: int,
      submitCount: int,
      pSubmits: object,
      fence: Optional[int],
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkQueueSubmit(VkQueue queue,
    uint32_t submitCount, const VkSubmitInfo *pSubmits, VkFence fence)'.

    Vulkan's own words: the page 'vkQueueSubmit.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    queue : int
      The handle of a VkQueue, as its number.

    submitCount : int
      Passed on as it is, a uint32_t.

    pSubmits : object
      Memory Vulkan reads: 'submitCount' VkSubmitInfo in a row, as bytes or
      an array of 'ctypes'; or its address as an int. None where
      'submitCount' is 0.

    fence : Optional[int]
      The handle of a VkFence, as its number; 0 or None for none.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkQueueSubmit(VkQueue queue, uint32_t submitCount, const
    #      VkSubmitInfo *pSubmits, VkFence fence)
    self._checkCall('vkQueueSubmit', queue=queue)
    pSubmits = self._readFrom(
        'pSubmits', pSubmits, 'VkSubmitInfo', submitCount)
    return self.uglySide.call(
        'ritual_cute_vkQueueSubmit',
        queue, submitCount, pSubmits[0], fence or 0,
    )

  @overload(int)
  def vkQueueWaitIdle(self, queue: int) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkQueueWaitIdle(VkQueue
    queue)'.

    Vulkan's own words: the page 'vkQueueWaitIdle.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    queue : int
      The handle of a VkQueue, as its number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkQueueWaitIdle(VkQueue queue)
    self._checkCall('vkQueueWaitIdle', queue=queue)
    return self.uglySide.call('ritual_cute_vkQueueWaitIdle', queue)

  @overload(int)
  def vkDeviceWaitIdle(self, device: int) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkDeviceWaitIdle(VkDevice
    device)'.

    Vulkan's own words: the page 'vkDeviceWaitIdle.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkDeviceWaitIdle(VkDevice device)
    self._checkCall('vkDeviceWaitIdle', device=device)
    return self.uglySide.call('ritual_cute_vkDeviceWaitIdle', device)

  @overload(int, object, object)
  def vkAllocateMemory(
      self,
      device: int,
      pAllocateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkAllocateMemory(VkDevice
    device, const VkMemoryAllocateInfo *pAllocateInfo, const
    VkAllocationCallbacks *pAllocator, VkDeviceMemory *pMemory)'.

    Vulkan's own words: the page 'vkAllocateMemory.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pAllocateInfo : object
      Memory Vulkan reads: a VkMemoryAllocateInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkDeviceMemory,
      as its number, 0 where there is none.
    """
    #  VkResult vkAllocateMemory(VkDevice device, const VkMemoryAllocateInfo
    #      *pAllocateInfo, const VkAllocationCallbacks *pAllocator,
    #      VkDeviceMemory *pMemory)
    self._checkCall('vkAllocateMemory', device=device)
    pAllocateInfo = self._readFrom(
        'pAllocateInfo', pAllocateInfo, 'VkMemoryAllocateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pMemory = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkAllocateMemory',
        device, pAllocateInfo[0], pAllocator[0], ctypes.addressof(pMemory),
    )
    return result, pMemory.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkFreeMemory(
      self,
      device: int,
      memory: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkFreeMemory(VkDevice device,
    VkDeviceMemory memory, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkFreeMemory.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    memory : Optional[int]
      The handle of a VkDeviceMemory, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkFreeMemory(VkDevice device, VkDeviceMemory memory, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkFreeMemory', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkFreeMemory',
        device, memory or 0, pAllocator[0],
    )

  @overload(int, int, int, int, int)
  def vkMapMemory(
      self,
      device: int,
      memory: int,
      offset: int,
      size: int,
      flags: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkMapMemory(VkDevice device,
    VkDeviceMemory memory, VkDeviceSize offset, VkDeviceSize size,
    VkMemoryMapFlags flags, void **ppData)'.

    The address is good until 'vkUnmapMemory': 'ctypes.memmove(address, data,
    len(data))' writes there, and 'ctypes.string_at(address, size)' reads.

    Vulkan's own words: the page 'vkMapMemory.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    memory : int
      The handle of a VkDeviceMemory, as its number.

    offset : int
      Passed on as it is, a VkDeviceSize.

    size : int
      Passed on as it is, a VkDeviceSize.

    flags : int
      The bits of VkMemoryMapFlags, as one whole number.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the address the memory is at, 0
      where there is none.
    """
    #  VkResult vkMapMemory(VkDevice device, VkDeviceMemory memory,
    #      VkDeviceSize offset, VkDeviceSize size, VkMemoryMapFlags flags,
    #      void **ppData)
    self._checkCall('vkMapMemory', device=device, memory=memory)
    ppData = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkMapMemory',
        device, memory, offset, size, flags, ctypes.addressof(ppData),
    )
    return result, ppData.value

  @overload(int, int)
  def vkUnmapMemory(self, device: int, memory: int) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkUnmapMemory(VkDevice device,
    VkDeviceMemory memory)'.

    Vulkan's own words: the page 'vkUnmapMemory.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    memory : int
      The handle of a VkDeviceMemory, as its number.
    """
    #  void vkUnmapMemory(VkDevice device, VkDeviceMemory memory)
    self._checkCall('vkUnmapMemory', device=device, memory=memory)
    self.uglySide.call('ritual_cute_vkUnmapMemory', device, memory)

  @overload(int, int, object)
  def vkFlushMappedMemoryRanges(
      self,
      device: int,
      memoryRangeCount: int,
      pMemoryRanges: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkFlushMappedMemoryRanges(VkDevice device,
    uint32_t memoryRangeCount, const VkMappedMemoryRange *pMemoryRanges)'.

    Vulkan's own words: the page 'vkFlushMappedMemoryRanges.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    memoryRangeCount : int
      Passed on as it is, a uint32_t.

    pMemoryRanges : object
      Memory Vulkan reads: 'memoryRangeCount' VkMappedMemoryRange in a row,
      as bytes or an array of 'ctypes'; or its address as an int. None where
      'memoryRangeCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkFlushMappedMemoryRanges(VkDevice device, uint32_t
    #      memoryRangeCount, const VkMappedMemoryRange *pMemoryRanges)
    self._checkCall('vkFlushMappedMemoryRanges', device=device)
    pMemoryRanges = self._readFrom(
        'pMemoryRanges', pMemoryRanges, 'VkMappedMemoryRange',
        memoryRangeCount)
    return self.uglySide.call(
        'ritual_cute_vkFlushMappedMemoryRanges',
        device, memoryRangeCount, pMemoryRanges[0],
    )

  @overload(int, int, object)
  def vkInvalidateMappedMemoryRanges(
      self,
      device: int,
      memoryRangeCount: int,
      pMemoryRanges: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkInvalidateMappedMemoryRanges(VkDevice device,
    uint32_t memoryRangeCount, const VkMappedMemoryRange *pMemoryRanges)'.

    Vulkan's own words: the page 'vkInvalidateMappedMemoryRanges.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    memoryRangeCount : int
      Passed on as it is, a uint32_t.

    pMemoryRanges : object
      Memory Vulkan reads: 'memoryRangeCount' VkMappedMemoryRange in a row,
      as bytes or an array of 'ctypes'; or its address as an int. None where
      'memoryRangeCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkInvalidateMappedMemoryRanges(VkDevice device, uint32_t
    #      memoryRangeCount, const VkMappedMemoryRange *pMemoryRanges)
    self._checkCall('vkInvalidateMappedMemoryRanges', device=device)
    pMemoryRanges = self._readFrom(
        'pMemoryRanges', pMemoryRanges, 'VkMappedMemoryRange',
        memoryRangeCount)
    return self.uglySide.call(
        'ritual_cute_vkInvalidateMappedMemoryRanges',
        device, memoryRangeCount, pMemoryRanges[0],
    )

  @overload(int, int)
  def vkGetDeviceMemoryCommitment(self, device: int, memory: int) -> int:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetDeviceMemoryCommitment(VkDevice device,
    VkDeviceMemory memory, VkDeviceSize *pCommittedMemoryInBytes)'.

    Vulkan's own words: the page 'vkGetDeviceMemoryCommitment.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    memory : int
      The handle of a VkDeviceMemory, as its number.

    Returns
    -------

    int
      What Vulkan writes to 'pCommittedMemoryInBytes', a whole number.
    """
    #  void vkGetDeviceMemoryCommitment(VkDevice device, VkDeviceMemory
    #      memory, VkDeviceSize *pCommittedMemoryInBytes)
    self._checkCall(
        'vkGetDeviceMemoryCommitment', device=device, memory=memory)
    pCommittedMemoryInBytes = ctypes.c_uint64()
    self.uglySide.call(
        'ritual_cute_vkGetDeviceMemoryCommitment',
        device, memory, ctypes.addressof(pCommittedMemoryInBytes),
    )
    return pCommittedMemoryInBytes.value

  @overload(int, int, object)
  def vkGetBufferMemoryRequirements(
      self,
      device: int,
      buffer: int,
      pMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetBufferMemoryRequirements(VkDevice device,
    VkBuffer buffer, VkMemoryRequirements *pMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetBufferMemoryRequirements.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    buffer : int
      The handle of a VkBuffer, as its number.

    pMemoryRequirements : object
      Memory Vulkan writes: a VkMemoryRequirements, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetBufferMemoryRequirements(VkDevice device, VkBuffer buffer,
    #      VkMemoryRequirements *pMemoryRequirements)
    self._checkCall(
        'vkGetBufferMemoryRequirements', device=device, buffer=buffer)
    pMemoryRequirements = self._writeTo(
        'pMemoryRequirements', pMemoryRequirements, 'VkMemoryRequirements')
    self.uglySide.call(
        'ritual_cute_vkGetBufferMemoryRequirements',
        device, buffer, pMemoryRequirements[0],
    )

  @overload(int, int, int, int)
  def vkBindBufferMemory(
      self,
      device: int,
      buffer: int,
      memory: int,
      memoryOffset: int,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkBindBufferMemory(VkDevice
    device, VkBuffer buffer, VkDeviceMemory memory, VkDeviceSize
    memoryOffset)'.

    Vulkan's own words: the page 'vkBindBufferMemory.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    buffer : int
      The handle of a VkBuffer, as its number.

    memory : int
      The handle of a VkDeviceMemory, as its number.

    memoryOffset : int
      Passed on as it is, a VkDeviceSize.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkBindBufferMemory(VkDevice device, VkBuffer buffer,
    #      VkDeviceMemory memory, VkDeviceSize memoryOffset)
    self._checkCall(
        'vkBindBufferMemory', device=device, buffer=buffer, memory=memory)
    return self.uglySide.call(
        'ritual_cute_vkBindBufferMemory',
        device, buffer, memory, memoryOffset,
    )

  @overload(int, int, object)
  def vkGetImageMemoryRequirements(
      self,
      device: int,
      image: int,
      pMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetImageMemoryRequirements(VkDevice device,
    VkImage image, VkMemoryRequirements *pMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetImageMemoryRequirements.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    image : int
      The handle of a VkImage, as its number.

    pMemoryRequirements : object
      Memory Vulkan writes: a VkMemoryRequirements, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetImageMemoryRequirements(VkDevice device, VkImage image,
    #      VkMemoryRequirements *pMemoryRequirements)
    self._checkCall(
        'vkGetImageMemoryRequirements', device=device, image=image)
    pMemoryRequirements = self._writeTo(
        'pMemoryRequirements', pMemoryRequirements, 'VkMemoryRequirements')
    self.uglySide.call(
        'ritual_cute_vkGetImageMemoryRequirements',
        device, image, pMemoryRequirements[0],
    )

  @overload(int, int, int, int)
  def vkBindImageMemory(
      self,
      device: int,
      image: int,
      memory: int,
      memoryOffset: int,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkBindImageMemory(VkDevice
    device, VkImage image, VkDeviceMemory memory, VkDeviceSize
    memoryOffset)'.

    Vulkan's own words: the page 'vkBindImageMemory.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    image : int
      The handle of a VkImage, as its number.

    memory : int
      The handle of a VkDeviceMemory, as its number.

    memoryOffset : int
      Passed on as it is, a VkDeviceSize.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkBindImageMemory(VkDevice device, VkImage image,
    #      VkDeviceMemory memory, VkDeviceSize memoryOffset)
    self._checkCall(
        'vkBindImageMemory', device=device, image=image, memory=memory)
    return self.uglySide.call(
        'ritual_cute_vkBindImageMemory',
        device, image, memory, memoryOffset,
    )

  @overload(int, int, object, object)
  def vkGetImageSparseMemoryRequirements(
      self,
      device: int,
      image: int,
      pSparseMemoryRequirementCount: object,
      pSparseMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetImageSparseMemoryRequirements(VkDevice
    device, VkImage image, uint32_t *pSparseMemoryRequirementCount,
    VkSparseImageMemoryRequirements *pSparseMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetImageSparseMemoryRequirements.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    image : int
      The handle of a VkImage, as its number.

    pSparseMemoryRequirementCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pSparseMemoryRequirements' is given, Vulkan reads here first how many
      fit there.

    pSparseMemoryRequirements : object
      Memory Vulkan writes: as many VkSparseImageMemoryRequirements in a row
      as 'pSparseMemoryRequirementCount' says, as an array of 'ctypes' or a
      bytearray, or its address as an int. None asks only how many there are.
    """
    #  void vkGetImageSparseMemoryRequirements(VkDevice device, VkImage
    #      image, uint32_t *pSparseMemoryRequirementCount,
    #      VkSparseImageMemoryRequirements *pSparseMemoryRequirements)
    self._checkCall(
        'vkGetImageSparseMemoryRequirements', device=device, image=image)
    pSparseMemoryRequirementCount = self._writeTo(
        'pSparseMemoryRequirementCount', pSparseMemoryRequirementCount,
        ctypes.c_uint32)
    count = self._countAt(
        pSparseMemoryRequirementCount, pSparseMemoryRequirements)
    pSparseMemoryRequirements = self._writeTo(
        'pSparseMemoryRequirements', pSparseMemoryRequirements,
        'VkSparseImageMemoryRequirements', count, True)
    self.uglySide.call(
        'ritual_cute_vkGetImageSparseMemoryRequirements',
        device, image, pSparseMemoryRequirementCount[0],
        pSparseMemoryRequirements[0],
    )

  @overload(int, int, object, int)
  @overload(int, int, object, NoneType)
  def vkQueueBindSparse(
      self,
      queue: int,
      bindInfoCount: int,
      pBindInfo: object,
      fence: Optional[int],
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkQueueBindSparse(VkQueue
    queue, uint32_t bindInfoCount, const VkBindSparseInfo *pBindInfo, VkFence
    fence)'.

    Vulkan's own words: the page 'vkQueueBindSparse.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    queue : int
      The handle of a VkQueue, as its number.

    bindInfoCount : int
      Passed on as it is, a uint32_t.

    pBindInfo : object
      Memory Vulkan reads: 'bindInfoCount' VkBindSparseInfo in a row, as
      bytes or an array of 'ctypes'; or its address as an int. None where
      'bindInfoCount' is 0.

    fence : Optional[int]
      The handle of a VkFence, as its number; 0 or None for none.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkQueueBindSparse(VkQueue queue, uint32_t bindInfoCount,
    #      const VkBindSparseInfo *pBindInfo, VkFence fence)
    self._checkCall('vkQueueBindSparse', queue=queue)
    pBindInfo = self._readFrom(
        'pBindInfo', pBindInfo, 'VkBindSparseInfo', bindInfoCount)
    return self.uglySide.call(
        'ritual_cute_vkQueueBindSparse',
        queue, bindInfoCount, pBindInfo[0], fence or 0,
    )

  @overload(int, object, object)
  def vkCreateFence(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateFence(VkDevice
    device, const VkFenceCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkFence *pFence)'.

    Vulkan's own words: the page 'vkCreateFence.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkFenceCreateInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkFence, as its
      number, 0 where there is none.
    """
    #  VkResult vkCreateFence(VkDevice device, const VkFenceCreateInfo
    #      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkFence
    #      *pFence)
    self._checkCall('vkCreateFence', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkFenceCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pFence = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateFence',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pFence),
    )
    return result, pFence.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyFence(
      self,
      device: int,
      fence: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyFence(VkDevice device,
    VkFence fence, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyFence.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    fence : Optional[int]
      The handle of a VkFence, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyFence(VkDevice device, VkFence fence, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyFence', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyFence',
        device, fence or 0, pAllocator[0],
    )

  @overload(int, int, object)
  def vkResetFences(
      self,
      device: int,
      fenceCount: int,
      pFences: object,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkResetFences(VkDevice
    device, uint32_t fenceCount, const VkFence *pFences)'.

    Vulkan's own words: the page 'vkResetFences.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    fenceCount : int
      Passed on as it is, a uint32_t.

    pFences : object
      Memory Vulkan reads: 'fenceCount' VkFence in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'fenceCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkResetFences(VkDevice device, uint32_t fenceCount, const
    #      VkFence *pFences)
    self._checkCall('vkResetFences', device=device)
    pFences = self._readFrom('pFences', pFences, ctypes.c_uint64, fenceCount)
    return self.uglySide.call(
        'ritual_cute_vkResetFences',
        device, fenceCount, pFences[0],
    )

  @overload(int, int)
  def vkGetFenceStatus(self, device: int, fence: int) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkGetFenceStatus(VkDevice
    device, VkFence fence)'.

    Vulkan's own words: the page 'vkGetFenceStatus.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    fence : int
      The handle of a VkFence, as its number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkGetFenceStatus(VkDevice device, VkFence fence)
    self._checkCall('vkGetFenceStatus', device=device, fence=fence)
    return self.uglySide.call('ritual_cute_vkGetFenceStatus', device, fence)

  @overload(int, int, object, bool, int)
  def vkWaitForFences(
      self,
      device: int,
      fenceCount: int,
      pFences: object,
      waitAll: bool,
      timeout: int,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkWaitForFences(VkDevice
    device, uint32_t fenceCount, const VkFence *pFences, VkBool32 waitAll,
    uint64_t timeout)'.

    Vulkan's own words: the page 'vkWaitForFences.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    fenceCount : int
      Passed on as it is, a uint32_t.

    pFences : object
      Memory Vulkan reads: 'fenceCount' VkFence in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'fenceCount' is 0.

    waitAll : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.

    timeout : int
      Passed on as it is, a uint64_t.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkWaitForFences(VkDevice device, uint32_t fenceCount, const
    #      VkFence *pFences, VkBool32 waitAll, uint64_t timeout)
    self._checkCall('vkWaitForFences', device=device)
    pFences = self._readFrom('pFences', pFences, ctypes.c_uint64, fenceCount)
    return self.uglySide.call(
        'ritual_cute_vkWaitForFences',
        device, fenceCount, pFences[0], waitAll, timeout,
    )

  @overload(int, object, object)
  def vkCreateSemaphore(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateSemaphore(VkDevice
    device, const VkSemaphoreCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkSemaphore *pSemaphore)'.

    Vulkan's own words: the page 'vkCreateSemaphore.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkSemaphoreCreateInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkSemaphore, as
      its number, 0 where there is none.
    """
    #  VkResult vkCreateSemaphore(VkDevice device, const
    #      VkSemaphoreCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkSemaphore *pSemaphore)
    self._checkCall('vkCreateSemaphore', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkSemaphoreCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pSemaphore = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateSemaphore',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pSemaphore),
    )
    return result, pSemaphore.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroySemaphore(
      self,
      device: int,
      semaphore: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroySemaphore(VkDevice
    device, VkSemaphore semaphore, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroySemaphore.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    semaphore : Optional[int]
      The handle of a VkSemaphore, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroySemaphore(VkDevice device, VkSemaphore semaphore, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroySemaphore', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroySemaphore',
        device, semaphore or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateEvent(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateEvent(VkDevice
    device, const VkEventCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkEvent *pEvent)'.

    Vulkan's own words: the page 'vkCreateEvent.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkEventCreateInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkEvent, as its
      number, 0 where there is none.
    """
    #  VkResult vkCreateEvent(VkDevice device, const VkEventCreateInfo
    #      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkEvent
    #      *pEvent)
    self._checkCall('vkCreateEvent', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkEventCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pEvent = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateEvent',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pEvent),
    )
    return result, pEvent.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyEvent(
      self,
      device: int,
      event: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyEvent(VkDevice device,
    VkEvent event, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyEvent.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    event : Optional[int]
      The handle of a VkEvent, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyEvent(VkDevice device, VkEvent event, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyEvent', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyEvent',
        device, event or 0, pAllocator[0],
    )

  @overload(int, int)
  def vkGetEventStatus(self, device: int, event: int) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkGetEventStatus(VkDevice
    device, VkEvent event)'.

    Vulkan's own words: the page 'vkGetEventStatus.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    event : int
      The handle of a VkEvent, as its number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkGetEventStatus(VkDevice device, VkEvent event)
    self._checkCall('vkGetEventStatus', device=device, event=event)
    return self.uglySide.call('ritual_cute_vkGetEventStatus', device, event)

  @overload(int, int)
  def vkSetEvent(self, device: int, event: int) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkSetEvent(VkDevice device,
    VkEvent event)'.

    Vulkan's own words: the page 'vkSetEvent.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    event : int
      The handle of a VkEvent, as its number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkSetEvent(VkDevice device, VkEvent event)
    self._checkCall('vkSetEvent', device=device, event=event)
    return self.uglySide.call('ritual_cute_vkSetEvent', device, event)

  @overload(int, int)
  def vkResetEvent(self, device: int, event: int) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkResetEvent(VkDevice
    device, VkEvent event)'.

    Vulkan's own words: the page 'vkResetEvent.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    event : int
      The handle of a VkEvent, as its number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkResetEvent(VkDevice device, VkEvent event)
    self._checkCall('vkResetEvent', device=device, event=event)
    return self.uglySide.call('ritual_cute_vkResetEvent', device, event)

  @overload(int, object, object)
  def vkCreateQueryPool(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateQueryPool(VkDevice
    device, const VkQueryPoolCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkQueryPool *pQueryPool)'.

    Vulkan's own words: the page 'vkCreateQueryPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkQueryPoolCreateInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkQueryPool, as
      its number, 0 where there is none.
    """
    #  VkResult vkCreateQueryPool(VkDevice device, const
    #      VkQueryPoolCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkQueryPool *pQueryPool)
    self._checkCall('vkCreateQueryPool', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkQueryPoolCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pQueryPool = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateQueryPool',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pQueryPool),
    )
    return result, pQueryPool.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyQueryPool(
      self,
      device: int,
      queryPool: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyQueryPool(VkDevice
    device, VkQueryPool queryPool, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyQueryPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    queryPool : Optional[int]
      The handle of a VkQueryPool, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyQueryPool(VkDevice device, VkQueryPool queryPool, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyQueryPool', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyQueryPool',
        device, queryPool or 0, pAllocator[0],
    )

  @overload(int, int, int, int, int, object, int, int)
  def vkGetQueryPoolResults(
      self,
      device: int,
      queryPool: int,
      firstQuery: int,
      queryCount: int,
      dataSize: int,
      pData: object,
      stride: int,
      flags: int,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkGetQueryPoolResults(VkDevice device,
    VkQueryPool queryPool, uint32_t firstQuery, uint32_t queryCount, size_t
    dataSize, void *pData, VkDeviceSize stride, VkQueryResultFlags flags)'.

    Vulkan's own words: the page 'vkGetQueryPoolResults.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    firstQuery : int
      Passed on as it is, a uint32_t.

    queryCount : int
      Passed on as it is, a uint32_t.

    dataSize : int
      Passed on as it is, a size_t.

    pData : object
      Memory Vulkan writes: 'dataSize' bytes, as an array of 'ctypes' or a
      bytearray, or its address as an int.

    stride : int
      Passed on as it is, a VkDeviceSize.

    flags : int
      The bits of VkQueryResultFlags, as one whole number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkGetQueryPoolResults(VkDevice device, VkQueryPool queryPool,
    #      uint32_t firstQuery, uint32_t queryCount, size_t dataSize, void
    #      *pData, VkDeviceSize stride, VkQueryResultFlags flags)
    self._checkCall(
        'vkGetQueryPoolResults', device=device, queryPool=queryPool)
    pData = self._writeTo('pData', pData, 'void', dataSize)
    return self.uglySide.call(
        'ritual_cute_vkGetQueryPoolResults',
        device, queryPool, firstQuery, queryCount, dataSize, pData[0],
        stride, flags,
    )

  @overload(int, object, object)
  def vkCreateBuffer(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateBuffer(VkDevice
    device, const VkBufferCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkBuffer *pBuffer)'.

    Vulkan's own words: the page 'vkCreateBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkBufferCreateInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkBuffer, as
      its number, 0 where there is none.
    """
    #  VkResult vkCreateBuffer(VkDevice device, const VkBufferCreateInfo
    #      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkBuffer
    #      *pBuffer)
    self._checkCall('vkCreateBuffer', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkBufferCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pBuffer = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateBuffer',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pBuffer),
    )
    return result, pBuffer.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyBuffer(
      self,
      device: int,
      buffer: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyBuffer(VkDevice device,
    VkBuffer buffer, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    buffer : Optional[int]
      The handle of a VkBuffer, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyBuffer(VkDevice device, VkBuffer buffer, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyBuffer', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyBuffer',
        device, buffer or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateBufferView(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateBufferView(VkDevice
    device, const VkBufferViewCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkBufferView *pView)'.

    Vulkan's own words: the page 'vkCreateBufferView.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkBufferViewCreateInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkBufferView,
      as its number, 0 where there is none.
    """
    #  VkResult vkCreateBufferView(VkDevice device, const
    #      VkBufferViewCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkBufferView *pView)
    self._checkCall('vkCreateBufferView', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkBufferViewCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pView = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateBufferView',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pView),
    )
    return result, pView.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyBufferView(
      self,
      device: int,
      bufferView: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyBufferView(VkDevice
    device, VkBufferView bufferView, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyBufferView.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    bufferView : Optional[int]
      The handle of a VkBufferView, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyBufferView(VkDevice device, VkBufferView bufferView,
    #      const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyBufferView', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyBufferView',
        device, bufferView or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateImage(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateImage(VkDevice
    device, const VkImageCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkImage *pImage)'.

    Vulkan's own words: the page 'vkCreateImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkImageCreateInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkImage, as its
      number, 0 where there is none.
    """
    #  VkResult vkCreateImage(VkDevice device, const VkImageCreateInfo
    #      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkImage
    #      *pImage)
    self._checkCall('vkCreateImage', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkImageCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pImage = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateImage',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pImage),
    )
    return result, pImage.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyImage(
      self,
      device: int,
      image: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyImage(VkDevice device,
    VkImage image, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    image : Optional[int]
      The handle of a VkImage, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyImage(VkDevice device, VkImage image, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyImage', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyImage',
        device, image or 0, pAllocator[0],
    )

  @overload(int, int, object, object)
  def vkGetImageSubresourceLayout(
      self,
      device: int,
      image: int,
      pSubresource: object,
      pLayout: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetImageSubresourceLayout(VkDevice device,
    VkImage image, const VkImageSubresource *pSubresource,
    VkSubresourceLayout *pLayout)'.

    Vulkan's own words: the page 'vkGetImageSubresourceLayout.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    image : int
      The handle of a VkImage, as its number.

    pSubresource : object
      Memory Vulkan reads: a VkImageSubresource, as bytes or a structure of
      'ctypes'; or its address as an int.

    pLayout : object
      Memory Vulkan writes: a VkSubresourceLayout, as a structure of 'ctypes'
      or a bytearray, or its address as an int.
    """
    #  void vkGetImageSubresourceLayout(VkDevice device, VkImage image, const
    #      VkImageSubresource *pSubresource, VkSubresourceLayout *pLayout)
    self._checkCall(
        'vkGetImageSubresourceLayout', device=device, image=image)
    pSubresource = self._readFrom(
        'pSubresource', pSubresource, 'VkImageSubresource')
    pLayout = self._writeTo('pLayout', pLayout, 'VkSubresourceLayout')
    self.uglySide.call(
        'ritual_cute_vkGetImageSubresourceLayout',
        device, image, pSubresource[0], pLayout[0],
    )

  @overload(int, object, object)
  def vkCreateImageView(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateImageView(VkDevice
    device, const VkImageViewCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkImageView *pView)'.

    Vulkan's own words: the page 'vkCreateImageView.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkImageViewCreateInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkImageView, as
      its number, 0 where there is none.
    """
    #  VkResult vkCreateImageView(VkDevice device, const
    #      VkImageViewCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkImageView *pView)
    self._checkCall('vkCreateImageView', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkImageViewCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pView = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateImageView',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pView),
    )
    return result, pView.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyImageView(
      self,
      device: int,
      imageView: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyImageView(VkDevice
    device, VkImageView imageView, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyImageView.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    imageView : Optional[int]
      The handle of a VkImageView, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyImageView(VkDevice device, VkImageView imageView, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyImageView', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyImageView',
        device, imageView or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateShaderModule(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreateShaderModule(VkDevice device, const
    VkShaderModuleCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkShaderModule *pShaderModule)'.

    Vulkan's own words: the page 'vkCreateShaderModule.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkShaderModuleCreateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkShaderModule,
      as its number, 0 where there is none.
    """
    #  VkResult vkCreateShaderModule(VkDevice device, const
    #      VkShaderModuleCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkShaderModule *pShaderModule)
    self._checkCall('vkCreateShaderModule', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkShaderModuleCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pShaderModule = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateShaderModule',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pShaderModule),
    )
    return result, pShaderModule.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyShaderModule(
      self,
      device: int,
      shaderModule: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyShaderModule(VkDevice
    device, VkShaderModule shaderModule, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyShaderModule.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    shaderModule : Optional[int]
      The handle of a VkShaderModule, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyShaderModule(VkDevice device, VkShaderModule
    #      shaderModule, const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyShaderModule', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyShaderModule',
        device, shaderModule or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreatePipelineCache(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreatePipelineCache(VkDevice device, const
    VkPipelineCacheCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkPipelineCache *pPipelineCache)'.

    Vulkan's own words: the page 'vkCreatePipelineCache.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkPipelineCacheCreateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the
      VkPipelineCache, as its number, 0 where there is none.
    """
    #  VkResult vkCreatePipelineCache(VkDevice device, const
    #      VkPipelineCacheCreateInfo *pCreateInfo, const
    #      VkAllocationCallbacks *pAllocator, VkPipelineCache
    #      *pPipelineCache)
    self._checkCall('vkCreatePipelineCache', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkPipelineCacheCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pPipelineCache = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreatePipelineCache',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pPipelineCache),
    )
    return result, pPipelineCache.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyPipelineCache(
      self,
      device: int,
      pipelineCache: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyPipelineCache(VkDevice
    device, VkPipelineCache pipelineCache, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyPipelineCache.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pipelineCache : Optional[int]
      The handle of a VkPipelineCache, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyPipelineCache(VkDevice device, VkPipelineCache
    #      pipelineCache, const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyPipelineCache', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyPipelineCache',
        device, pipelineCache or 0, pAllocator[0],
    )

  @overload(int, int, object, object)
  def vkGetPipelineCacheData(
      self,
      device: int,
      pipelineCache: int,
      pDataSize: object,
      pData: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkGetPipelineCacheData(VkDevice device,
    VkPipelineCache pipelineCache, size_t *pDataSize, void *pData)'.

    Vulkan's own words: the page 'vkGetPipelineCacheData.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pipelineCache : int
      The handle of a VkPipelineCache, as its number.

    pDataSize : object
      Memory Vulkan writes: a size_t, as 'ctypes.c_size_t()', or its address
      as an int. It gets how many bytes there are. Where 'pData' is given,
      Vulkan reads here first how many fit there.

    pData : object
      Memory Vulkan writes: as many as 'pDataSize' says, as an array of
      'ctypes' or a bytearray, or its address as an int. None asks only how
      many there are.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkGetPipelineCacheData(VkDevice device, VkPipelineCache
    #      pipelineCache, size_t *pDataSize, void *pData)
    self._checkCall(
        'vkGetPipelineCacheData', device=device, pipelineCache=pipelineCache)
    pDataSize = self._writeTo('pDataSize', pDataSize, ctypes.c_size_t)
    pData = self._writeTo(
        'pData', pData, 'void',
        self._countAt(pDataSize, pData, ctypes.c_size_t), True)
    return self.uglySide.call(
        'ritual_cute_vkGetPipelineCacheData',
        device, pipelineCache, pDataSize[0], pData[0],
    )

  @overload(int, int, int, object)
  def vkMergePipelineCaches(
      self,
      device: int,
      dstCache: int,
      srcCacheCount: int,
      pSrcCaches: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkMergePipelineCaches(VkDevice device,
    VkPipelineCache dstCache, uint32_t srcCacheCount, const VkPipelineCache
    *pSrcCaches)'.

    Vulkan's own words: the page 'vkMergePipelineCaches.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    dstCache : int
      The handle of a VkPipelineCache, as its number.

    srcCacheCount : int
      Passed on as it is, a uint32_t.

    pSrcCaches : object
      Memory Vulkan reads: 'srcCacheCount' VkPipelineCache in a row, as a
      list of numbers, or as bytes or an array of 'ctypes'; or its address as
      an int. None where 'srcCacheCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkMergePipelineCaches(VkDevice device, VkPipelineCache
    #      dstCache, uint32_t srcCacheCount, const VkPipelineCache
    #      *pSrcCaches)
    self._checkCall(
        'vkMergePipelineCaches', device=device, dstCache=dstCache)
    pSrcCaches = self._readFrom(
        'pSrcCaches', pSrcCaches, ctypes.c_uint64, srcCacheCount)
    return self.uglySide.call(
        'ritual_cute_vkMergePipelineCaches',
        device, dstCache, srcCacheCount, pSrcCaches[0],
    )

  @overload(int, int, int, object, object, object)
  @overload(int, NoneType, int, object, object, object)
  def vkCreateGraphicsPipelines(
      self,
      device: int,
      pipelineCache: Optional[int],
      createInfoCount: int,
      pCreateInfos: object,
      pAllocator: object,
      pPipelines: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreateGraphicsPipelines(VkDevice device,
    VkPipelineCache pipelineCache, uint32_t createInfoCount, const
    VkGraphicsPipelineCreateInfo *pCreateInfos, const VkAllocationCallbacks
    *pAllocator, VkPipeline *pPipelines)'.

    Vulkan's own words: the page 'vkCreateGraphicsPipelines.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pipelineCache : Optional[int]
      The handle of a VkPipelineCache, as its number; 0 or None for none.

    createInfoCount : int
      Passed on as it is, a uint32_t.

    pCreateInfos : object
      Memory Vulkan reads: 'createInfoCount' VkGraphicsPipelineCreateInfo in
      a row, as bytes or an array of 'ctypes'; or its address as an int. None
      where 'createInfoCount' is 0.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    pPipelines : object
      Memory Vulkan writes: 'createInfoCount' VkPipeline in a row, as an
      array of 'ctypes.c_uint64', or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkCreateGraphicsPipelines(VkDevice device, VkPipelineCache
    #      pipelineCache, uint32_t createInfoCount, const
    #      VkGraphicsPipelineCreateInfo *pCreateInfos, const
    #      VkAllocationCallbacks *pAllocator, VkPipeline *pPipelines)
    self._checkCall('vkCreateGraphicsPipelines', device=device)
    pCreateInfos = self._readFrom(
        'pCreateInfos', pCreateInfos, 'VkGraphicsPipelineCreateInfo',
        createInfoCount)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pPipelines = self._writeTo(
        'pPipelines', pPipelines, ctypes.c_uint64, createInfoCount)
    return self.uglySide.call(
        'ritual_cute_vkCreateGraphicsPipelines',
        device, pipelineCache or 0, createInfoCount, pCreateInfos[0],
        pAllocator[0], pPipelines[0],
    )

  @overload(int, int, int, object, object, object)
  @overload(int, NoneType, int, object, object, object)
  def vkCreateComputePipelines(
      self,
      device: int,
      pipelineCache: Optional[int],
      createInfoCount: int,
      pCreateInfos: object,
      pAllocator: object,
      pPipelines: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreateComputePipelines(VkDevice device,
    VkPipelineCache pipelineCache, uint32_t createInfoCount, const
    VkComputePipelineCreateInfo *pCreateInfos, const VkAllocationCallbacks
    *pAllocator, VkPipeline *pPipelines)'.

    Vulkan's own words: the page 'vkCreateComputePipelines.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pipelineCache : Optional[int]
      The handle of a VkPipelineCache, as its number; 0 or None for none.

    createInfoCount : int
      Passed on as it is, a uint32_t.

    pCreateInfos : object
      Memory Vulkan reads: 'createInfoCount' VkComputePipelineCreateInfo in a
      row, as bytes or an array of 'ctypes'; or its address as an int. None
      where 'createInfoCount' is 0.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    pPipelines : object
      Memory Vulkan writes: 'createInfoCount' VkPipeline in a row, as an
      array of 'ctypes.c_uint64', or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkCreateComputePipelines(VkDevice device, VkPipelineCache
    #      pipelineCache, uint32_t createInfoCount, const
    #      VkComputePipelineCreateInfo *pCreateInfos, const
    #      VkAllocationCallbacks *pAllocator, VkPipeline *pPipelines)
    self._checkCall('vkCreateComputePipelines', device=device)
    pCreateInfos = self._readFrom(
        'pCreateInfos', pCreateInfos, 'VkComputePipelineCreateInfo',
        createInfoCount)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pPipelines = self._writeTo(
        'pPipelines', pPipelines, ctypes.c_uint64, createInfoCount)
    return self.uglySide.call(
        'ritual_cute_vkCreateComputePipelines',
        device, pipelineCache or 0, createInfoCount, pCreateInfos[0],
        pAllocator[0], pPipelines[0],
    )

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyPipeline(
      self,
      device: int,
      pipeline: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyPipeline(VkDevice
    device, VkPipeline pipeline, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyPipeline.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pipeline : Optional[int]
      The handle of a VkPipeline, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyPipeline(VkDevice device, VkPipeline pipeline, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyPipeline', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyPipeline',
        device, pipeline or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreatePipelineLayout(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreatePipelineLayout(VkDevice device, const
    VkPipelineLayoutCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkPipelineLayout *pPipelineLayout)'.

    Vulkan's own words: the page 'vkCreatePipelineLayout.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkPipelineLayoutCreateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the
      VkPipelineLayout, as its number, 0 where there is none.
    """
    #  VkResult vkCreatePipelineLayout(VkDevice device, const
    #      VkPipelineLayoutCreateInfo *pCreateInfo, const
    #      VkAllocationCallbacks *pAllocator, VkPipelineLayout
    #      *pPipelineLayout)
    self._checkCall('vkCreatePipelineLayout', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkPipelineLayoutCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pPipelineLayout = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreatePipelineLayout',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pPipelineLayout),
    )
    return result, pPipelineLayout.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyPipelineLayout(
      self,
      device: int,
      pipelineLayout: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyPipelineLayout(VkDevice
    device, VkPipelineLayout pipelineLayout, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyPipelineLayout.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pipelineLayout : Optional[int]
      The handle of a VkPipelineLayout, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyPipelineLayout(VkDevice device, VkPipelineLayout
    #      pipelineLayout, const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyPipelineLayout', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyPipelineLayout',
        device, pipelineLayout or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateSampler(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateSampler(VkDevice
    device, const VkSamplerCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkSampler *pSampler)'.

    Vulkan's own words: the page 'vkCreateSampler.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkSamplerCreateInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkSampler, as
      its number, 0 where there is none.
    """
    #  VkResult vkCreateSampler(VkDevice device, const VkSamplerCreateInfo
    #      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkSampler
    #      *pSampler)
    self._checkCall('vkCreateSampler', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkSamplerCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pSampler = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateSampler',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pSampler),
    )
    return result, pSampler.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroySampler(
      self,
      device: int,
      sampler: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroySampler(VkDevice
    device, VkSampler sampler, const VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroySampler.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    sampler : Optional[int]
      The handle of a VkSampler, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroySampler(VkDevice device, VkSampler sampler, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroySampler', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroySampler',
        device, sampler or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateDescriptorSetLayout(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreateDescriptorSetLayout(VkDevice device,
    const VkDescriptorSetLayoutCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkDescriptorSetLayout *pSetLayout)'.

    Vulkan's own words: the page 'vkCreateDescriptorSetLayout.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkDescriptorSetLayoutCreateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the
      VkDescriptorSetLayout, as its number, 0 where there is none.
    """
    #  VkResult vkCreateDescriptorSetLayout(VkDevice device, const
    #      VkDescriptorSetLayoutCreateInfo *pCreateInfo, const
    #      VkAllocationCallbacks *pAllocator, VkDescriptorSetLayout
    #      *pSetLayout)
    self._checkCall('vkCreateDescriptorSetLayout', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkDescriptorSetLayoutCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pSetLayout = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateDescriptorSetLayout',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pSetLayout),
    )
    return result, pSetLayout.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyDescriptorSetLayout(
      self,
      device: int,
      descriptorSetLayout: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkDestroyDescriptorSetLayout(VkDevice device,
    VkDescriptorSetLayout descriptorSetLayout, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyDescriptorSetLayout.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    descriptorSetLayout : Optional[int]
      The handle of a VkDescriptorSetLayout, as its number; 0 or None for
      none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyDescriptorSetLayout(VkDevice device,
    #      VkDescriptorSetLayout descriptorSetLayout, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyDescriptorSetLayout', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyDescriptorSetLayout',
        device, descriptorSetLayout or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateDescriptorPool(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreateDescriptorPool(VkDevice device, const
    VkDescriptorPoolCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkDescriptorPool *pDescriptorPool)'.

    Vulkan's own words: the page 'vkCreateDescriptorPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkDescriptorPoolCreateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the
      VkDescriptorPool, as its number, 0 where there is none.
    """
    #  VkResult vkCreateDescriptorPool(VkDevice device, const
    #      VkDescriptorPoolCreateInfo *pCreateInfo, const
    #      VkAllocationCallbacks *pAllocator, VkDescriptorPool
    #      *pDescriptorPool)
    self._checkCall('vkCreateDescriptorPool', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkDescriptorPoolCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pDescriptorPool = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateDescriptorPool',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pDescriptorPool),
    )
    return result, pDescriptorPool.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyDescriptorPool(
      self,
      device: int,
      descriptorPool: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyDescriptorPool(VkDevice
    device, VkDescriptorPool descriptorPool, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyDescriptorPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    descriptorPool : Optional[int]
      The handle of a VkDescriptorPool, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyDescriptorPool(VkDevice device, VkDescriptorPool
    #      descriptorPool, const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyDescriptorPool', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyDescriptorPool',
        device, descriptorPool or 0, pAllocator[0],
    )

  @overload(int, int, int)
  def vkResetDescriptorPool(
      self,
      device: int,
      descriptorPool: int,
      flags: int,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkResetDescriptorPool(VkDevice device,
    VkDescriptorPool descriptorPool, VkDescriptorPoolResetFlags flags)'.

    Vulkan's own words: the page 'vkResetDescriptorPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    descriptorPool : int
      The handle of a VkDescriptorPool, as its number.

    flags : int
      The bits of VkDescriptorPoolResetFlags, as one whole number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkResetDescriptorPool(VkDevice device, VkDescriptorPool
    #      descriptorPool, VkDescriptorPoolResetFlags flags)
    self._checkCall(
        'vkResetDescriptorPool', device=device,
        descriptorPool=descriptorPool)
    return self.uglySide.call(
        'ritual_cute_vkResetDescriptorPool',
        device, descriptorPool, flags,
    )

  @overload(int, object, object)
  def vkAllocateDescriptorSets(
      self,
      device: int,
      pAllocateInfo: object,
      pDescriptorSets: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkAllocateDescriptorSets(VkDevice device, const
    VkDescriptorSetAllocateInfo *pAllocateInfo, VkDescriptorSet
    *pDescriptorSets)'.

    Vulkan's own words: the page 'vkAllocateDescriptorSets.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pAllocateInfo : object
      Memory Vulkan reads: a VkDescriptorSetAllocateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pDescriptorSets : object
      Memory Vulkan writes: as many VkDescriptorSet in a row as
      'descriptorSetCount' of the struct before says, as an array of
      'ctypes.c_uint64', or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkAllocateDescriptorSets(VkDevice device, const
    #      VkDescriptorSetAllocateInfo *pAllocateInfo, VkDescriptorSet
    #      *pDescriptorSets)
    self._checkCall('vkAllocateDescriptorSets', device=device)
    pAllocateInfo = self._readFrom(
        'pAllocateInfo', pAllocateInfo, 'VkDescriptorSetAllocateInfo')
    pDescriptorSets = self._writeTo(
        'pDescriptorSets', pDescriptorSets, ctypes.c_uint64)
    return self.uglySide.call(
        'ritual_cute_vkAllocateDescriptorSets',
        device, pAllocateInfo[0], pDescriptorSets[0],
    )

  @overload(int, int, int, object)
  def vkFreeDescriptorSets(
      self,
      device: int,
      descriptorPool: int,
      descriptorSetCount: int,
      pDescriptorSets: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkFreeDescriptorSets(VkDevice device,
    VkDescriptorPool descriptorPool, uint32_t descriptorSetCount, const
    VkDescriptorSet *pDescriptorSets)'.

    Vulkan's own words: the page 'vkFreeDescriptorSets.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    descriptorPool : int
      The handle of a VkDescriptorPool, as its number.

    descriptorSetCount : int
      Passed on as it is, a uint32_t.

    pDescriptorSets : object
      Memory Vulkan reads: 'descriptorSetCount' VkDescriptorSet in a row, as
      a list of numbers, or as bytes or an array of 'ctypes'; or its address
      as an int. None where 'descriptorSetCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkFreeDescriptorSets(VkDevice device, VkDescriptorPool
    #      descriptorPool, uint32_t descriptorSetCount, const VkDescriptorSet
    #      *pDescriptorSets)
    self._checkCall(
        'vkFreeDescriptorSets', device=device, descriptorPool=descriptorPool)
    pDescriptorSets = self._readFrom(
        'pDescriptorSets', pDescriptorSets, ctypes.c_uint64,
        descriptorSetCount)
    return self.uglySide.call(
        'ritual_cute_vkFreeDescriptorSets',
        device, descriptorPool, descriptorSetCount, pDescriptorSets[0],
    )

  @overload(int, int, object, int, object)
  def vkUpdateDescriptorSets(
      self,
      device: int,
      descriptorWriteCount: int,
      pDescriptorWrites: object,
      descriptorCopyCount: int,
      pDescriptorCopies: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkUpdateDescriptorSets(VkDevice
    device, uint32_t descriptorWriteCount, const VkWriteDescriptorSet
    *pDescriptorWrites, uint32_t descriptorCopyCount, const
    VkCopyDescriptorSet *pDescriptorCopies)'.

    Vulkan's own words: the page 'vkUpdateDescriptorSets.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    descriptorWriteCount : int
      Passed on as it is, a uint32_t.

    pDescriptorWrites : object
      Memory Vulkan reads: 'descriptorWriteCount' VkWriteDescriptorSet in a
      row, as bytes or an array of 'ctypes'; or its address as an int. None
      where 'descriptorWriteCount' is 0.

    descriptorCopyCount : int
      Passed on as it is, a uint32_t.

    pDescriptorCopies : object
      Memory Vulkan reads: 'descriptorCopyCount' VkCopyDescriptorSet in a
      row, as bytes or an array of 'ctypes'; or its address as an int. None
      where 'descriptorCopyCount' is 0.
    """
    #  void vkUpdateDescriptorSets(VkDevice device, uint32_t
    #      descriptorWriteCount, const VkWriteDescriptorSet
    #      *pDescriptorWrites, uint32_t descriptorCopyCount, const
    #      VkCopyDescriptorSet *pDescriptorCopies)
    self._checkCall('vkUpdateDescriptorSets', device=device)
    pDescriptorWrites = self._readFrom(
        'pDescriptorWrites', pDescriptorWrites, 'VkWriteDescriptorSet',
        descriptorWriteCount)
    pDescriptorCopies = self._readFrom(
        'pDescriptorCopies', pDescriptorCopies, 'VkCopyDescriptorSet',
        descriptorCopyCount)
    self.uglySide.call(
        'ritual_cute_vkUpdateDescriptorSets',
        device, descriptorWriteCount, pDescriptorWrites[0],
        descriptorCopyCount, pDescriptorCopies[0],
    )

  @overload(int, object, object)
  def vkCreateFramebuffer(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateFramebuffer(VkDevice
    device, const VkFramebufferCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkFramebuffer *pFramebuffer)'.

    Vulkan's own words: the page 'vkCreateFramebuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkFramebufferCreateInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkFramebuffer,
      as its number, 0 where there is none.
    """
    #  VkResult vkCreateFramebuffer(VkDevice device, const
    #      VkFramebufferCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkFramebuffer *pFramebuffer)
    self._checkCall('vkCreateFramebuffer', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkFramebufferCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pFramebuffer = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateFramebuffer',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pFramebuffer),
    )
    return result, pFramebuffer.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyFramebuffer(
      self,
      device: int,
      framebuffer: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyFramebuffer(VkDevice
    device, VkFramebuffer framebuffer, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyFramebuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    framebuffer : Optional[int]
      The handle of a VkFramebuffer, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyFramebuffer(VkDevice device, VkFramebuffer framebuffer,
    #      const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyFramebuffer', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyFramebuffer',
        device, framebuffer or 0, pAllocator[0],
    )

  @overload(int, object, object)
  def vkCreateRenderPass(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateRenderPass(VkDevice
    device, const VkRenderPassCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkRenderPass *pRenderPass)'.

    Vulkan's own words: the page 'vkCreateRenderPass.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkRenderPassCreateInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkRenderPass,
      as its number, 0 where there is none.
    """
    #  VkResult vkCreateRenderPass(VkDevice device, const
    #      VkRenderPassCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkRenderPass *pRenderPass)
    self._checkCall('vkCreateRenderPass', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkRenderPassCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pRenderPass = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateRenderPass',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pRenderPass),
    )
    return result, pRenderPass.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyRenderPass(
      self,
      device: int,
      renderPass: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyRenderPass(VkDevice
    device, VkRenderPass renderPass, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyRenderPass.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    renderPass : Optional[int]
      The handle of a VkRenderPass, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyRenderPass(VkDevice device, VkRenderPass renderPass,
    #      const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyRenderPass', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyRenderPass',
        device, renderPass or 0, pAllocator[0],
    )

  @overload(int, int, object)
  def vkGetRenderAreaGranularity(
      self,
      device: int,
      renderPass: int,
      pGranularity: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetRenderAreaGranularity(VkDevice device,
    VkRenderPass renderPass, VkExtent2D *pGranularity)'.

    Vulkan's own words: the page 'vkGetRenderAreaGranularity.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    renderPass : int
      The handle of a VkRenderPass, as its number.

    pGranularity : object
      Memory Vulkan writes: a VkExtent2D, as a structure of 'ctypes' or a
      bytearray, or its address as an int.
    """
    #  void vkGetRenderAreaGranularity(VkDevice device, VkRenderPass
    #      renderPass, VkExtent2D *pGranularity)
    self._checkCall(
        'vkGetRenderAreaGranularity', device=device, renderPass=renderPass)
    pGranularity = self._writeTo('pGranularity', pGranularity, 'VkExtent2D')
    self.uglySide.call(
        'ritual_cute_vkGetRenderAreaGranularity',
        device, renderPass, pGranularity[0],
    )

  @overload(int, object, object)
  def vkCreateCommandPool(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateCommandPool(VkDevice
    device, const VkCommandPoolCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkCommandPool *pCommandPool)'.

    Vulkan's own words: the page 'vkCreateCommandPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkCommandPoolCreateInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkCommandPool,
      as its number, 0 where there is none.
    """
    #  VkResult vkCreateCommandPool(VkDevice device, const
    #      VkCommandPoolCreateInfo *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkCommandPool *pCommandPool)
    self._checkCall('vkCreateCommandPool', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkCommandPoolCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pCommandPool = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateCommandPool',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pCommandPool),
    )
    return result, pCommandPool.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyCommandPool(
      self,
      device: int,
      commandPool: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkDestroyCommandPool(VkDevice
    device, VkCommandPool commandPool, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyCommandPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    commandPool : Optional[int]
      The handle of a VkCommandPool, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyCommandPool(VkDevice device, VkCommandPool commandPool,
    #      const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyCommandPool', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyCommandPool',
        device, commandPool or 0, pAllocator[0],
    )

  @overload(int, int, int)
  def vkResetCommandPool(
      self,
      device: int,
      commandPool: int,
      flags: int,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkResetCommandPool(VkDevice
    device, VkCommandPool commandPool, VkCommandPoolResetFlags flags)'.

    Vulkan's own words: the page 'vkResetCommandPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    commandPool : int
      The handle of a VkCommandPool, as its number.

    flags : int
      The bits of VkCommandPoolResetFlags, as one whole number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkResetCommandPool(VkDevice device, VkCommandPool
    #      commandPool, VkCommandPoolResetFlags flags)
    self._checkCall(
        'vkResetCommandPool', device=device, commandPool=commandPool)
    return self.uglySide.call(
        'ritual_cute_vkResetCommandPool',
        device, commandPool, flags,
    )

  @overload(int, object, object)
  def vkAllocateCommandBuffers(
      self,
      device: int,
      pAllocateInfo: object,
      pCommandBuffers: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkAllocateCommandBuffers(VkDevice device, const
    VkCommandBufferAllocateInfo *pAllocateInfo, VkCommandBuffer
    *pCommandBuffers)'.

    Vulkan's own words: the page 'vkAllocateCommandBuffers.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pAllocateInfo : object
      Memory Vulkan reads: a VkCommandBufferAllocateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pCommandBuffers : object
      Memory Vulkan writes: as many VkCommandBuffer in a row as
      'commandBufferCount' of the struct before says, as an array of
      'ctypes.c_void_p', or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkAllocateCommandBuffers(VkDevice device, const
    #      VkCommandBufferAllocateInfo *pAllocateInfo, VkCommandBuffer
    #      *pCommandBuffers)
    self._checkCall('vkAllocateCommandBuffers', device=device)
    pAllocateInfo = self._readFrom(
        'pAllocateInfo', pAllocateInfo, 'VkCommandBufferAllocateInfo')
    pCommandBuffers = self._writeTo(
        'pCommandBuffers', pCommandBuffers, ctypes.c_void_p)
    return self.uglySide.call(
        'ritual_cute_vkAllocateCommandBuffers',
        device, pAllocateInfo[0], pCommandBuffers[0],
    )

  @overload(int, int, int, object)
  def vkFreeCommandBuffers(
      self,
      device: int,
      commandPool: int,
      commandBufferCount: int,
      pCommandBuffers: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkFreeCommandBuffers(VkDevice
    device, VkCommandPool commandPool, uint32_t commandBufferCount, const
    VkCommandBuffer *pCommandBuffers)'.

    Vulkan's own words: the page 'vkFreeCommandBuffers.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    commandPool : int
      The handle of a VkCommandPool, as its number.

    commandBufferCount : int
      Passed on as it is, a uint32_t.

    pCommandBuffers : object
      Memory Vulkan reads: 'commandBufferCount' VkCommandBuffer in a row, as
      a list of numbers, or as bytes or an array of 'ctypes'; or its address
      as an int. None where 'commandBufferCount' is 0.
    """
    #  void vkFreeCommandBuffers(VkDevice device, VkCommandPool commandPool,
    #      uint32_t commandBufferCount, const VkCommandBuffer
    #      *pCommandBuffers)
    self._checkCall(
        'vkFreeCommandBuffers', device=device, commandPool=commandPool)
    pCommandBuffers = self._readFrom(
        'pCommandBuffers', pCommandBuffers, ctypes.c_void_p,
        commandBufferCount)
    self.uglySide.call(
        'ritual_cute_vkFreeCommandBuffers',
        device, commandPool, commandBufferCount, pCommandBuffers[0],
    )

  @overload(int, object)
  def vkBeginCommandBuffer(
      self,
      commandBuffer: int,
      pBeginInfo: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkBeginCommandBuffer(VkCommandBuffer
    commandBuffer, const VkCommandBufferBeginInfo *pBeginInfo)'.

    Vulkan's own words: the page 'vkBeginCommandBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pBeginInfo : object
      Memory Vulkan reads: a VkCommandBufferBeginInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkBeginCommandBuffer(VkCommandBuffer commandBuffer, const
    #      VkCommandBufferBeginInfo *pBeginInfo)
    self._checkCall('vkBeginCommandBuffer', commandBuffer=commandBuffer)
    pBeginInfo = self._readFrom(
        'pBeginInfo', pBeginInfo, 'VkCommandBufferBeginInfo')
    return self.uglySide.call(
        'ritual_cute_vkBeginCommandBuffer',
        commandBuffer, pBeginInfo[0],
    )

  @overload(int)
  def vkEndCommandBuffer(self, commandBuffer: int) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkEndCommandBuffer(VkCommandBuffer
    commandBuffer)'.

    Vulkan's own words: the page 'vkEndCommandBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkEndCommandBuffer(VkCommandBuffer commandBuffer)
    self._checkCall('vkEndCommandBuffer', commandBuffer=commandBuffer)
    return self.uglySide.call(
        'ritual_cute_vkEndCommandBuffer',
        commandBuffer,
    )

  @overload(int, int)
  def vkResetCommandBuffer(self, commandBuffer: int, flags: int) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkResetCommandBuffer(VkCommandBuffer
    commandBuffer, VkCommandBufferResetFlags flags)'.

    Vulkan's own words: the page 'vkResetCommandBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    flags : int
      The bits of VkCommandBufferResetFlags, as one whole number.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkResetCommandBuffer(VkCommandBuffer commandBuffer,
    #      VkCommandBufferResetFlags flags)
    self._checkCall('vkResetCommandBuffer', commandBuffer=commandBuffer)
    return self.uglySide.call(
        'ritual_cute_vkResetCommandBuffer',
        commandBuffer, flags,
    )

  @overload(int, int, int)
  def vkCmdBindPipeline(
      self,
      commandBuffer: int,
      pipelineBindPoint: int,
      pipeline: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBindPipeline(VkCommandBuffer commandBuffer,
    VkPipelineBindPoint pipelineBindPoint, VkPipeline pipeline)'.

    Vulkan's own words: the page 'vkCmdBindPipeline.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pipelineBindPoint : int
      The number of a VkPipelineBindPoint of Vulkan.

    pipeline : int
      The handle of a VkPipeline, as its number.
    """
    #  void vkCmdBindPipeline(VkCommandBuffer commandBuffer,
    #      VkPipelineBindPoint pipelineBindPoint, VkPipeline pipeline)
    self._checkCall(
        'vkCmdBindPipeline', commandBuffer=commandBuffer, pipeline=pipeline)
    self.uglySide.call(
        'ritual_cute_vkCmdBindPipeline',
        commandBuffer, pipelineBindPoint, pipeline,
    )

  @overload(int, int, int, object)
  def vkCmdSetViewport(
      self,
      commandBuffer: int,
      firstViewport: int,
      viewportCount: int,
      pViewports: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdSetViewport(VkCommandBuffer
    commandBuffer, uint32_t firstViewport, uint32_t viewportCount, const
    VkViewport *pViewports)'.

    Vulkan's own words: the page 'vkCmdSetViewport.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    firstViewport : int
      Passed on as it is, a uint32_t.

    viewportCount : int
      Passed on as it is, a uint32_t.

    pViewports : object
      Memory Vulkan reads: 'viewportCount' VkViewport in a row, as bytes or
      an array of 'ctypes'; or its address as an int. None where
      'viewportCount' is 0.
    """
    #  void vkCmdSetViewport(VkCommandBuffer commandBuffer, uint32_t
    #      firstViewport, uint32_t viewportCount, const VkViewport
    #      *pViewports)
    self._checkCall('vkCmdSetViewport', commandBuffer=commandBuffer)
    pViewports = self._readFrom(
        'pViewports', pViewports, 'VkViewport', viewportCount)
    self.uglySide.call(
        'ritual_cute_vkCmdSetViewport',
        commandBuffer, firstViewport, viewportCount, pViewports[0],
    )

  @overload(int, int, int, object)
  def vkCmdSetScissor(
      self,
      commandBuffer: int,
      firstScissor: int,
      scissorCount: int,
      pScissors: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdSetScissor(VkCommandBuffer
    commandBuffer, uint32_t firstScissor, uint32_t scissorCount, const
    VkRect2D *pScissors)'.

    Vulkan's own words: the page 'vkCmdSetScissor.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    firstScissor : int
      Passed on as it is, a uint32_t.

    scissorCount : int
      Passed on as it is, a uint32_t.

    pScissors : object
      Memory Vulkan reads: 'scissorCount' VkRect2D in a row, as bytes or an
      array of 'ctypes'; or its address as an int. None where 'scissorCount'
      is 0.
    """
    #  void vkCmdSetScissor(VkCommandBuffer commandBuffer, uint32_t
    #      firstScissor, uint32_t scissorCount, const VkRect2D *pScissors)
    self._checkCall('vkCmdSetScissor', commandBuffer=commandBuffer)
    pScissors = self._readFrom(
        'pScissors', pScissors, 'VkRect2D', scissorCount)
    self.uglySide.call(
        'ritual_cute_vkCmdSetScissor',
        commandBuffer, firstScissor, scissorCount, pScissors[0],
    )

  @overload(int, float)
  def vkCmdSetLineWidth(self, commandBuffer: int, lineWidth: float) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetLineWidth(VkCommandBuffer commandBuffer,
    float lineWidth)'.

    Vulkan's own words: the page 'vkCmdSetLineWidth.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    lineWidth : float
      Passed on as it is.
    """
    #  void vkCmdSetLineWidth(VkCommandBuffer commandBuffer, float lineWidth)
    self._checkCall('vkCmdSetLineWidth', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetLineWidth',
        commandBuffer, lineWidth,
    )

  @overload(int, float, float, float)
  def vkCmdSetDepthBias(
      self,
      commandBuffer: int,
      depthBiasConstantFactor: float,
      depthBiasClamp: float,
      depthBiasSlopeFactor: float,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDepthBias(VkCommandBuffer commandBuffer,
    float depthBiasConstantFactor, float depthBiasClamp, float
    depthBiasSlopeFactor)'.

    Vulkan's own words: the page 'vkCmdSetDepthBias.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    depthBiasConstantFactor : float
      Passed on as it is.

    depthBiasClamp : float
      Passed on as it is.

    depthBiasSlopeFactor : float
      Passed on as it is.
    """
    #  void vkCmdSetDepthBias(VkCommandBuffer commandBuffer, float
    #      depthBiasConstantFactor, float depthBiasClamp, float
    #      depthBiasSlopeFactor)
    self._checkCall('vkCmdSetDepthBias', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDepthBias',
        commandBuffer, depthBiasConstantFactor, depthBiasClamp,
        depthBiasSlopeFactor,
    )

  @overload(int, object)
  def vkCmdSetBlendConstants(
      self,
      commandBuffer: int,
      blendConstants: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetBlendConstants(VkCommandBuffer
    commandBuffer, const float blendConstants[4])'.

    Vulkan's own words: the page 'vkCmdSetBlendConstants.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    blendConstants : object
      Memory Vulkan reads: 4 float in a row, as a list of numbers, or as
      bytes or an array of 'ctypes'; or its address as an int.
    """
    #  void vkCmdSetBlendConstants(VkCommandBuffer commandBuffer, const float
    #      blendConstants[4])
    self._checkCall('vkCmdSetBlendConstants', commandBuffer=commandBuffer)
    blendConstants = self._readFrom(
        'blendConstants', blendConstants, ctypes.c_float, 4)
    self.uglySide.call(
        'ritual_cute_vkCmdSetBlendConstants',
        commandBuffer, blendConstants[0],
    )

  @overload(int, float, float)
  def vkCmdSetDepthBounds(
      self,
      commandBuffer: int,
      minDepthBounds: float,
      maxDepthBounds: float,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDepthBounds(VkCommandBuffer
    commandBuffer, float minDepthBounds, float maxDepthBounds)'.

    Vulkan's own words: the page 'vkCmdSetDepthBounds.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    minDepthBounds : float
      Passed on as it is.

    maxDepthBounds : float
      Passed on as it is.
    """
    #  void vkCmdSetDepthBounds(VkCommandBuffer commandBuffer, float
    #      minDepthBounds, float maxDepthBounds)
    self._checkCall('vkCmdSetDepthBounds', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDepthBounds',
        commandBuffer, minDepthBounds, maxDepthBounds,
    )

  @overload(int, int, int)
  def vkCmdSetStencilCompareMask(
      self,
      commandBuffer: int,
      faceMask: int,
      compareMask: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetStencilCompareMask(VkCommandBuffer
    commandBuffer, VkStencilFaceFlags faceMask, uint32_t compareMask)'.

    Vulkan's own words: the page 'vkCmdSetStencilCompareMask.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    faceMask : int
      The bits of VkStencilFaceFlags, as one whole number.

    compareMask : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdSetStencilCompareMask(VkCommandBuffer commandBuffer,
    #      VkStencilFaceFlags faceMask, uint32_t compareMask)
    self._checkCall(
        'vkCmdSetStencilCompareMask', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetStencilCompareMask',
        commandBuffer, faceMask, compareMask,
    )

  @overload(int, int, int)
  def vkCmdSetStencilWriteMask(
      self,
      commandBuffer: int,
      faceMask: int,
      writeMask: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetStencilWriteMask(VkCommandBuffer
    commandBuffer, VkStencilFaceFlags faceMask, uint32_t writeMask)'.

    Vulkan's own words: the page 'vkCmdSetStencilWriteMask.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    faceMask : int
      The bits of VkStencilFaceFlags, as one whole number.

    writeMask : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdSetStencilWriteMask(VkCommandBuffer commandBuffer,
    #      VkStencilFaceFlags faceMask, uint32_t writeMask)
    self._checkCall('vkCmdSetStencilWriteMask', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetStencilWriteMask',
        commandBuffer, faceMask, writeMask,
    )

  @overload(int, int, int)
  def vkCmdSetStencilReference(
      self,
      commandBuffer: int,
      faceMask: int,
      reference: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetStencilReference(VkCommandBuffer
    commandBuffer, VkStencilFaceFlags faceMask, uint32_t reference)'.

    Vulkan's own words: the page 'vkCmdSetStencilReference.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    faceMask : int
      The bits of VkStencilFaceFlags, as one whole number.

    reference : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdSetStencilReference(VkCommandBuffer commandBuffer,
    #      VkStencilFaceFlags faceMask, uint32_t reference)
    self._checkCall('vkCmdSetStencilReference', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetStencilReference',
        commandBuffer, faceMask, reference,
    )

  @overload(int, int, int, int, int, object, int, object)
  def vkCmdBindDescriptorSets(
      self,
      commandBuffer: int,
      pipelineBindPoint: int,
      layout: int,
      firstSet: int,
      descriptorSetCount: int,
      pDescriptorSets: object,
      dynamicOffsetCount: int,
      pDynamicOffsets: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBindDescriptorSets(VkCommandBuffer
    commandBuffer, VkPipelineBindPoint pipelineBindPoint, VkPipelineLayout
    layout, uint32_t firstSet, uint32_t descriptorSetCount, const
    VkDescriptorSet *pDescriptorSets, uint32_t dynamicOffsetCount, const
    uint32_t *pDynamicOffsets)'.

    Vulkan's own words: the page 'vkCmdBindDescriptorSets.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pipelineBindPoint : int
      The number of a VkPipelineBindPoint of Vulkan.

    layout : int
      The handle of a VkPipelineLayout, as its number.

    firstSet : int
      Passed on as it is, a uint32_t.

    descriptorSetCount : int
      Passed on as it is, a uint32_t.

    pDescriptorSets : object
      Memory Vulkan reads: 'descriptorSetCount' VkDescriptorSet in a row, as
      a list of numbers, or as bytes or an array of 'ctypes'; or its address
      as an int. None where 'descriptorSetCount' is 0.

    dynamicOffsetCount : int
      Passed on as it is, a uint32_t.

    pDynamicOffsets : object
      Memory Vulkan reads: 'dynamicOffsetCount' uint32_t in a row, as a list
      of numbers, or as bytes or an array of 'ctypes'; or its address as an
      int. None where 'dynamicOffsetCount' is 0.
    """
    #  void vkCmdBindDescriptorSets(VkCommandBuffer commandBuffer,
    #      VkPipelineBindPoint pipelineBindPoint, VkPipelineLayout layout,
    #      uint32_t firstSet, uint32_t descriptorSetCount, const
    #      VkDescriptorSet *pDescriptorSets, uint32_t dynamicOffsetCount,
    #      const uint32_t *pDynamicOffsets)
    self._checkCall(
        'vkCmdBindDescriptorSets', commandBuffer=commandBuffer,
        layout=layout)
    pDescriptorSets = self._readFrom(
        'pDescriptorSets', pDescriptorSets, ctypes.c_uint64,
        descriptorSetCount)
    pDynamicOffsets = self._readFrom(
        'pDynamicOffsets', pDynamicOffsets, ctypes.c_uint32,
        dynamicOffsetCount)
    self.uglySide.call(
        'ritual_cute_vkCmdBindDescriptorSets',
        commandBuffer, pipelineBindPoint, layout, firstSet,
        descriptorSetCount, pDescriptorSets[0], dynamicOffsetCount,
        pDynamicOffsets[0],
    )

  @overload(int, int, int, int)
  @overload(int, NoneType, int, int)
  def vkCmdBindIndexBuffer(
      self,
      commandBuffer: int,
      buffer: Optional[int],
      offset: int,
      indexType: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBindIndexBuffer(VkCommandBuffer
    commandBuffer, VkBuffer buffer, VkDeviceSize offset, VkIndexType
    indexType)'.

    Vulkan's own words: the page 'vkCmdBindIndexBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    buffer : Optional[int]
      The handle of a VkBuffer, as its number; 0 or None for none.

    offset : int
      Passed on as it is, a VkDeviceSize.

    indexType : int
      The number of a VkIndexType of Vulkan.
    """
    #  void vkCmdBindIndexBuffer(VkCommandBuffer commandBuffer, VkBuffer
    #      buffer, VkDeviceSize offset, VkIndexType indexType)
    self._checkCall('vkCmdBindIndexBuffer', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdBindIndexBuffer',
        commandBuffer, buffer or 0, offset, indexType,
    )

  @overload(int, int, int, object, object)
  def vkCmdBindVertexBuffers(
      self,
      commandBuffer: int,
      firstBinding: int,
      bindingCount: int,
      pBuffers: object,
      pOffsets: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBindVertexBuffers(VkCommandBuffer
    commandBuffer, uint32_t firstBinding, uint32_t bindingCount, const
    VkBuffer *pBuffers, const VkDeviceSize *pOffsets)'.

    Vulkan's own words: the page 'vkCmdBindVertexBuffers.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    firstBinding : int
      Passed on as it is, a uint32_t.

    bindingCount : int
      Passed on as it is, a uint32_t.

    pBuffers : object
      Memory Vulkan reads: 'bindingCount' VkBuffer in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'bindingCount' is 0.

    pOffsets : object
      Memory Vulkan reads: 'bindingCount' VkDeviceSize in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'bindingCount' is 0.
    """
    #  void vkCmdBindVertexBuffers(VkCommandBuffer commandBuffer, uint32_t
    #      firstBinding, uint32_t bindingCount, const VkBuffer *pBuffers,
    #      const VkDeviceSize *pOffsets)
    self._checkCall('vkCmdBindVertexBuffers', commandBuffer=commandBuffer)
    pBuffers = self._readFrom(
        'pBuffers', pBuffers, ctypes.c_uint64, bindingCount)
    pOffsets = self._readFrom(
        'pOffsets', pOffsets, ctypes.c_uint64, bindingCount)
    self.uglySide.call(
        'ritual_cute_vkCmdBindVertexBuffers',
        commandBuffer, firstBinding, bindingCount, pBuffers[0], pOffsets[0],
    )

  @overload(int, int, int, int, int)
  def vkCmdDraw(
      self,
      commandBuffer: int,
      vertexCount: int,
      instanceCount: int,
      firstVertex: int,
      firstInstance: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdDraw(VkCommandBuffer
    commandBuffer, uint32_t vertexCount, uint32_t instanceCount, uint32_t
    firstVertex, uint32_t firstInstance)'.

    Vulkan's own words: the page 'vkCmdDraw.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    vertexCount : int
      Passed on as it is, a uint32_t.

    instanceCount : int
      Passed on as it is, a uint32_t.

    firstVertex : int
      Passed on as it is, a uint32_t.

    firstInstance : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDraw(VkCommandBuffer commandBuffer, uint32_t vertexCount,
    #      uint32_t instanceCount, uint32_t firstVertex, uint32_t
    #      firstInstance)
    self._checkCall('vkCmdDraw', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDraw',
        commandBuffer, vertexCount, instanceCount, firstVertex,
        firstInstance,
    )

  @overload(int, int, int, int, int, int)
  def vkCmdDrawIndexed(
      self,
      commandBuffer: int,
      indexCount: int,
      instanceCount: int,
      firstIndex: int,
      vertexOffset: int,
      firstInstance: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdDrawIndexed(VkCommandBuffer
    commandBuffer, uint32_t indexCount, uint32_t instanceCount, uint32_t
    firstIndex, int32_t vertexOffset, uint32_t firstInstance)'.

    Vulkan's own words: the page 'vkCmdDrawIndexed.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    indexCount : int
      Passed on as it is, a uint32_t.

    instanceCount : int
      Passed on as it is, a uint32_t.

    firstIndex : int
      Passed on as it is, a uint32_t.

    vertexOffset : int
      Passed on as it is, a int32_t.

    firstInstance : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDrawIndexed(VkCommandBuffer commandBuffer, uint32_t
    #      indexCount, uint32_t instanceCount, uint32_t firstIndex, int32_t
    #      vertexOffset, uint32_t firstInstance)
    self._checkCall('vkCmdDrawIndexed', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDrawIndexed',
        commandBuffer, indexCount, instanceCount, firstIndex, vertexOffset,
        firstInstance,
    )

  @overload(int, int, int, int, int)
  def vkCmdDrawIndirect(
      self,
      commandBuffer: int,
      buffer: int,
      offset: int,
      drawCount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdDrawIndirect(VkCommandBuffer commandBuffer,
    VkBuffer buffer, VkDeviceSize offset, uint32_t drawCount, uint32_t
    stride)'.

    Vulkan's own words: the page 'vkCmdDrawIndirect.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    buffer : int
      The handle of a VkBuffer, as its number.

    offset : int
      Passed on as it is, a VkDeviceSize.

    drawCount : int
      Passed on as it is, a uint32_t.

    stride : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDrawIndirect(VkCommandBuffer commandBuffer, VkBuffer buffer,
    #      VkDeviceSize offset, uint32_t drawCount, uint32_t stride)
    self._checkCall(
        'vkCmdDrawIndirect', commandBuffer=commandBuffer, buffer=buffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDrawIndirect',
        commandBuffer, buffer, offset, drawCount, stride,
    )

  @overload(int, int, int, int, int)
  def vkCmdDrawIndexedIndirect(
      self,
      commandBuffer: int,
      buffer: int,
      offset: int,
      drawCount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdDrawIndexedIndirect(VkCommandBuffer
    commandBuffer, VkBuffer buffer, VkDeviceSize offset, uint32_t drawCount,
    uint32_t stride)'.

    Vulkan's own words: the page 'vkCmdDrawIndexedIndirect.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    buffer : int
      The handle of a VkBuffer, as its number.

    offset : int
      Passed on as it is, a VkDeviceSize.

    drawCount : int
      Passed on as it is, a uint32_t.

    stride : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDrawIndexedIndirect(VkCommandBuffer commandBuffer, VkBuffer
    #      buffer, VkDeviceSize offset, uint32_t drawCount, uint32_t stride)
    self._checkCall(
        'vkCmdDrawIndexedIndirect', commandBuffer=commandBuffer,
        buffer=buffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDrawIndexedIndirect',
        commandBuffer, buffer, offset, drawCount, stride,
    )

  @overload(int, int, int, int)
  def vkCmdDispatch(
      self,
      commandBuffer: int,
      groupCountX: int,
      groupCountY: int,
      groupCountZ: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdDispatch(VkCommandBuffer
    commandBuffer, uint32_t groupCountX, uint32_t groupCountY, uint32_t
    groupCountZ)'.

    Vulkan's own words: the page 'vkCmdDispatch.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    groupCountX : int
      Passed on as it is, a uint32_t.

    groupCountY : int
      Passed on as it is, a uint32_t.

    groupCountZ : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDispatch(VkCommandBuffer commandBuffer, uint32_t
    #      groupCountX, uint32_t groupCountY, uint32_t groupCountZ)
    self._checkCall('vkCmdDispatch', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDispatch',
        commandBuffer, groupCountX, groupCountY, groupCountZ,
    )

  @overload(int, int, int)
  def vkCmdDispatchIndirect(
      self,
      commandBuffer: int,
      buffer: int,
      offset: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdDispatchIndirect(VkCommandBuffer
    commandBuffer, VkBuffer buffer, VkDeviceSize offset)'.

    Vulkan's own words: the page 'vkCmdDispatchIndirect.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    buffer : int
      The handle of a VkBuffer, as its number.

    offset : int
      Passed on as it is, a VkDeviceSize.
    """
    #  void vkCmdDispatchIndirect(VkCommandBuffer commandBuffer, VkBuffer
    #      buffer, VkDeviceSize offset)
    self._checkCall(
        'vkCmdDispatchIndirect', commandBuffer=commandBuffer, buffer=buffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDispatchIndirect',
        commandBuffer, buffer, offset,
    )

  @overload(int, int, int, int, object)
  def vkCmdCopyBuffer(
      self,
      commandBuffer: int,
      srcBuffer: int,
      dstBuffer: int,
      regionCount: int,
      pRegions: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdCopyBuffer(VkCommandBuffer
    commandBuffer, VkBuffer srcBuffer, VkBuffer dstBuffer, uint32_t
    regionCount, const VkBufferCopy *pRegions)'.

    Vulkan's own words: the page 'vkCmdCopyBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    srcBuffer : int
      The handle of a VkBuffer, as its number.

    dstBuffer : int
      The handle of a VkBuffer, as its number.

    regionCount : int
      Passed on as it is, a uint32_t.

    pRegions : object
      Memory Vulkan reads: 'regionCount' VkBufferCopy in a row, as bytes or
      an array of 'ctypes'; or its address as an int. None where
      'regionCount' is 0.
    """
    #  void vkCmdCopyBuffer(VkCommandBuffer commandBuffer, VkBuffer
    #      srcBuffer, VkBuffer dstBuffer, uint32_t regionCount, const
    #      VkBufferCopy *pRegions)
    self._checkCall(
        'vkCmdCopyBuffer', commandBuffer=commandBuffer, srcBuffer=srcBuffer,
        dstBuffer=dstBuffer)
    pRegions = self._readFrom(
        'pRegions', pRegions, 'VkBufferCopy', regionCount)
    self.uglySide.call(
        'ritual_cute_vkCmdCopyBuffer',
        commandBuffer, srcBuffer, dstBuffer, regionCount, pRegions[0],
    )

  @overload(int, int, int, int, int, int, object)
  def vkCmdCopyImage(
      self,
      commandBuffer: int,
      srcImage: int,
      srcImageLayout: int,
      dstImage: int,
      dstImageLayout: int,
      regionCount: int,
      pRegions: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdCopyImage(VkCommandBuffer
    commandBuffer, VkImage srcImage, VkImageLayout srcImageLayout, VkImage
    dstImage, VkImageLayout dstImageLayout, uint32_t regionCount, const
    VkImageCopy *pRegions)'.

    Vulkan's own words: the page 'vkCmdCopyImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    srcImage : int
      The handle of a VkImage, as its number.

    srcImageLayout : int
      The number of a VkImageLayout of Vulkan.

    dstImage : int
      The handle of a VkImage, as its number.

    dstImageLayout : int
      The number of a VkImageLayout of Vulkan.

    regionCount : int
      Passed on as it is, a uint32_t.

    pRegions : object
      Memory Vulkan reads: 'regionCount' VkImageCopy in a row, as bytes or an
      array of 'ctypes'; or its address as an int. None where 'regionCount'
      is 0.
    """
    #  void vkCmdCopyImage(VkCommandBuffer commandBuffer, VkImage srcImage,
    #      VkImageLayout srcImageLayout, VkImage dstImage, VkImageLayout
    #      dstImageLayout, uint32_t regionCount, const VkImageCopy *pRegions)
    self._checkCall(
        'vkCmdCopyImage', commandBuffer=commandBuffer, srcImage=srcImage,
        dstImage=dstImage)
    pRegions = self._readFrom(
        'pRegions', pRegions, 'VkImageCopy', regionCount)
    self.uglySide.call(
        'ritual_cute_vkCmdCopyImage',
        commandBuffer, srcImage, srcImageLayout, dstImage, dstImageLayout,
        regionCount, pRegions[0],
    )

  @overload(int, int, int, int, int, int, object, int)
  def vkCmdBlitImage(
      self,
      commandBuffer: int,
      srcImage: int,
      srcImageLayout: int,
      dstImage: int,
      dstImageLayout: int,
      regionCount: int,
      pRegions: object,
      filter: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdBlitImage(VkCommandBuffer
    commandBuffer, VkImage srcImage, VkImageLayout srcImageLayout, VkImage
    dstImage, VkImageLayout dstImageLayout, uint32_t regionCount, const
    VkImageBlit *pRegions, VkFilter filter)'.

    Vulkan's own words: the page 'vkCmdBlitImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    srcImage : int
      The handle of a VkImage, as its number.

    srcImageLayout : int
      The number of a VkImageLayout of Vulkan.

    dstImage : int
      The handle of a VkImage, as its number.

    dstImageLayout : int
      The number of a VkImageLayout of Vulkan.

    regionCount : int
      Passed on as it is, a uint32_t.

    pRegions : object
      Memory Vulkan reads: 'regionCount' VkImageBlit in a row, as bytes or an
      array of 'ctypes'; or its address as an int. None where 'regionCount'
      is 0.

    filter : int
      The number of a VkFilter of Vulkan.
    """
    #  void vkCmdBlitImage(VkCommandBuffer commandBuffer, VkImage srcImage,
    #      VkImageLayout srcImageLayout, VkImage dstImage, VkImageLayout
    #      dstImageLayout, uint32_t regionCount, const VkImageBlit *pRegions,
    #      VkFilter filter)
    self._checkCall(
        'vkCmdBlitImage', commandBuffer=commandBuffer, srcImage=srcImage,
        dstImage=dstImage)
    pRegions = self._readFrom(
        'pRegions', pRegions, 'VkImageBlit', regionCount)
    self.uglySide.call(
        'ritual_cute_vkCmdBlitImage',
        commandBuffer, srcImage, srcImageLayout, dstImage, dstImageLayout,
        regionCount, pRegions[0], filter,
    )

  @overload(int, int, int, int, int, object)
  def vkCmdCopyBufferToImage(
      self,
      commandBuffer: int,
      srcBuffer: int,
      dstImage: int,
      dstImageLayout: int,
      regionCount: int,
      pRegions: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdCopyBufferToImage(VkCommandBuffer
    commandBuffer, VkBuffer srcBuffer, VkImage dstImage, VkImageLayout
    dstImageLayout, uint32_t regionCount, const VkBufferImageCopy
    *pRegions)'.

    Vulkan's own words: the page 'vkCmdCopyBufferToImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    srcBuffer : int
      The handle of a VkBuffer, as its number.

    dstImage : int
      The handle of a VkImage, as its number.

    dstImageLayout : int
      The number of a VkImageLayout of Vulkan.

    regionCount : int
      Passed on as it is, a uint32_t.

    pRegions : object
      Memory Vulkan reads: 'regionCount' VkBufferImageCopy in a row, as bytes
      or an array of 'ctypes'; or its address as an int. None where
      'regionCount' is 0.
    """
    #  void vkCmdCopyBufferToImage(VkCommandBuffer commandBuffer, VkBuffer
    #      srcBuffer, VkImage dstImage, VkImageLayout dstImageLayout,
    #      uint32_t regionCount, const VkBufferImageCopy *pRegions)
    self._checkCall(
        'vkCmdCopyBufferToImage', commandBuffer=commandBuffer,
        srcBuffer=srcBuffer, dstImage=dstImage)
    pRegions = self._readFrom(
        'pRegions', pRegions, 'VkBufferImageCopy', regionCount)
    self.uglySide.call(
        'ritual_cute_vkCmdCopyBufferToImage',
        commandBuffer, srcBuffer, dstImage, dstImageLayout, regionCount,
        pRegions[0],
    )

  @overload(int, int, int, int, int, object)
  def vkCmdCopyImageToBuffer(
      self,
      commandBuffer: int,
      srcImage: int,
      srcImageLayout: int,
      dstBuffer: int,
      regionCount: int,
      pRegions: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdCopyImageToBuffer(VkCommandBuffer
    commandBuffer, VkImage srcImage, VkImageLayout srcImageLayout, VkBuffer
    dstBuffer, uint32_t regionCount, const VkBufferImageCopy *pRegions)'.

    Vulkan's own words: the page 'vkCmdCopyImageToBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    srcImage : int
      The handle of a VkImage, as its number.

    srcImageLayout : int
      The number of a VkImageLayout of Vulkan.

    dstBuffer : int
      The handle of a VkBuffer, as its number.

    regionCount : int
      Passed on as it is, a uint32_t.

    pRegions : object
      Memory Vulkan reads: 'regionCount' VkBufferImageCopy in a row, as bytes
      or an array of 'ctypes'; or its address as an int. None where
      'regionCount' is 0.
    """
    #  void vkCmdCopyImageToBuffer(VkCommandBuffer commandBuffer, VkImage
    #      srcImage, VkImageLayout srcImageLayout, VkBuffer dstBuffer,
    #      uint32_t regionCount, const VkBufferImageCopy *pRegions)
    self._checkCall(
        'vkCmdCopyImageToBuffer', commandBuffer=commandBuffer,
        srcImage=srcImage, dstBuffer=dstBuffer)
    pRegions = self._readFrom(
        'pRegions', pRegions, 'VkBufferImageCopy', regionCount)
    self.uglySide.call(
        'ritual_cute_vkCmdCopyImageToBuffer',
        commandBuffer, srcImage, srcImageLayout, dstBuffer, regionCount,
        pRegions[0],
    )

  @overload(int, int, int, int, object)
  def vkCmdUpdateBuffer(
      self,
      commandBuffer: int,
      dstBuffer: int,
      dstOffset: int,
      dataSize: int,
      pData: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdUpdateBuffer(VkCommandBuffer commandBuffer,
    VkBuffer dstBuffer, VkDeviceSize dstOffset, VkDeviceSize dataSize, const
    void *pData)'.

    Vulkan's own words: the page 'vkCmdUpdateBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    dstBuffer : int
      The handle of a VkBuffer, as its number.

    dstOffset : int
      Passed on as it is, a VkDeviceSize.

    dataSize : int
      Passed on as it is, a VkDeviceSize.

    pData : object
      Memory Vulkan reads: 'dataSize' bytes; or its address as an int. None
      where 'dataSize' is 0.
    """
    #  void vkCmdUpdateBuffer(VkCommandBuffer commandBuffer, VkBuffer
    #      dstBuffer, VkDeviceSize dstOffset, VkDeviceSize dataSize, const
    #      void *pData)
    self._checkCall(
        'vkCmdUpdateBuffer', commandBuffer=commandBuffer,
        dstBuffer=dstBuffer)
    pData = self._readFrom('pData', pData, 'void', dataSize)
    self.uglySide.call(
        'ritual_cute_vkCmdUpdateBuffer',
        commandBuffer, dstBuffer, dstOffset, dataSize, pData[0],
    )

  @overload(int, int, int, int, int)
  def vkCmdFillBuffer(
      self,
      commandBuffer: int,
      dstBuffer: int,
      dstOffset: int,
      size: int,
      data: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdFillBuffer(VkCommandBuffer
    commandBuffer, VkBuffer dstBuffer, VkDeviceSize dstOffset, VkDeviceSize
    size, uint32_t data)'.

    Vulkan's own words: the page 'vkCmdFillBuffer.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    dstBuffer : int
      The handle of a VkBuffer, as its number.

    dstOffset : int
      Passed on as it is, a VkDeviceSize.

    size : int
      Passed on as it is, a VkDeviceSize.

    data : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdFillBuffer(VkCommandBuffer commandBuffer, VkBuffer
    #      dstBuffer, VkDeviceSize dstOffset, VkDeviceSize size, uint32_t
    #      data)
    self._checkCall(
        'vkCmdFillBuffer', commandBuffer=commandBuffer, dstBuffer=dstBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdFillBuffer',
        commandBuffer, dstBuffer, dstOffset, size, data,
    )

  @overload(int, int, int, object, int, object)
  def vkCmdClearColorImage(
      self,
      commandBuffer: int,
      image: int,
      imageLayout: int,
      pColor: object,
      rangeCount: int,
      pRanges: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdClearColorImage(VkCommandBuffer
    commandBuffer, VkImage image, VkImageLayout imageLayout, const
    VkClearColorValue *pColor, uint32_t rangeCount, const
    VkImageSubresourceRange *pRanges)'.

    Vulkan's own words: the page 'vkCmdClearColorImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    image : int
      The handle of a VkImage, as its number.

    imageLayout : int
      The number of a VkImageLayout of Vulkan.

    pColor : object
      Memory Vulkan reads: a VkClearColorValue, as bytes or a structure of
      'ctypes'; or its address as an int.

    rangeCount : int
      Passed on as it is, a uint32_t.

    pRanges : object
      Memory Vulkan reads: 'rangeCount' VkImageSubresourceRange in a row, as
      bytes or an array of 'ctypes'; or its address as an int. None where
      'rangeCount' is 0.
    """
    #  void vkCmdClearColorImage(VkCommandBuffer commandBuffer, VkImage
    #      image, VkImageLayout imageLayout, const VkClearColorValue *pColor,
    #      uint32_t rangeCount, const VkImageSubresourceRange *pRanges)
    self._checkCall(
        'vkCmdClearColorImage', commandBuffer=commandBuffer, image=image)
    pColor = self._readFrom('pColor', pColor, 'VkClearColorValue')
    pRanges = self._readFrom(
        'pRanges', pRanges, 'VkImageSubresourceRange', rangeCount)
    self.uglySide.call(
        'ritual_cute_vkCmdClearColorImage',
        commandBuffer, image, imageLayout, pColor[0], rangeCount, pRanges[0],
    )

  @overload(int, int, int, object, int, object)
  def vkCmdClearDepthStencilImage(
      self,
      commandBuffer: int,
      image: int,
      imageLayout: int,
      pDepthStencil: object,
      rangeCount: int,
      pRanges: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdClearDepthStencilImage(VkCommandBuffer
    commandBuffer, VkImage image, VkImageLayout imageLayout, const
    VkClearDepthStencilValue *pDepthStencil, uint32_t rangeCount, const
    VkImageSubresourceRange *pRanges)'.

    Vulkan's own words: the page 'vkCmdClearDepthStencilImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    image : int
      The handle of a VkImage, as its number.

    imageLayout : int
      The number of a VkImageLayout of Vulkan.

    pDepthStencil : object
      Memory Vulkan reads: a VkClearDepthStencilValue, as bytes or a
      structure of 'ctypes'; or its address as an int.

    rangeCount : int
      Passed on as it is, a uint32_t.

    pRanges : object
      Memory Vulkan reads: 'rangeCount' VkImageSubresourceRange in a row, as
      bytes or an array of 'ctypes'; or its address as an int. None where
      'rangeCount' is 0.
    """
    #  void vkCmdClearDepthStencilImage(VkCommandBuffer commandBuffer,
    #      VkImage image, VkImageLayout imageLayout, const
    #      VkClearDepthStencilValue *pDepthStencil, uint32_t rangeCount,
    #      const VkImageSubresourceRange *pRanges)
    self._checkCall(
        'vkCmdClearDepthStencilImage', commandBuffer=commandBuffer,
        image=image)
    pDepthStencil = self._readFrom(
        'pDepthStencil', pDepthStencil, 'VkClearDepthStencilValue')
    pRanges = self._readFrom(
        'pRanges', pRanges, 'VkImageSubresourceRange', rangeCount)
    self.uglySide.call(
        'ritual_cute_vkCmdClearDepthStencilImage',
        commandBuffer, image, imageLayout, pDepthStencil[0], rangeCount,
        pRanges[0],
    )

  @overload(int, int, object, int, object)
  def vkCmdClearAttachments(
      self,
      commandBuffer: int,
      attachmentCount: int,
      pAttachments: object,
      rectCount: int,
      pRects: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdClearAttachments(VkCommandBuffer
    commandBuffer, uint32_t attachmentCount, const VkClearAttachment
    *pAttachments, uint32_t rectCount, const VkClearRect *pRects)'.

    Vulkan's own words: the page 'vkCmdClearAttachments.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    attachmentCount : int
      Passed on as it is, a uint32_t.

    pAttachments : object
      Memory Vulkan reads: 'attachmentCount' VkClearAttachment in a row, as
      bytes or an array of 'ctypes'; or its address as an int. None where
      'attachmentCount' is 0.

    rectCount : int
      Passed on as it is, a uint32_t.

    pRects : object
      Memory Vulkan reads: 'rectCount' VkClearRect in a row, as bytes or an
      array of 'ctypes'; or its address as an int. None where 'rectCount' is
      0.
    """
    #  void vkCmdClearAttachments(VkCommandBuffer commandBuffer, uint32_t
    #      attachmentCount, const VkClearAttachment *pAttachments, uint32_t
    #      rectCount, const VkClearRect *pRects)
    self._checkCall('vkCmdClearAttachments', commandBuffer=commandBuffer)
    pAttachments = self._readFrom(
        'pAttachments', pAttachments, 'VkClearAttachment', attachmentCount)
    pRects = self._readFrom('pRects', pRects, 'VkClearRect', rectCount)
    self.uglySide.call(
        'ritual_cute_vkCmdClearAttachments',
        commandBuffer, attachmentCount, pAttachments[0], rectCount,
        pRects[0],
    )

  @overload(int, int, int, int, int, int, object)
  def vkCmdResolveImage(
      self,
      commandBuffer: int,
      srcImage: int,
      srcImageLayout: int,
      dstImage: int,
      dstImageLayout: int,
      regionCount: int,
      pRegions: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdResolveImage(VkCommandBuffer commandBuffer,
    VkImage srcImage, VkImageLayout srcImageLayout, VkImage dstImage,
    VkImageLayout dstImageLayout, uint32_t regionCount, const VkImageResolve
    *pRegions)'.

    Vulkan's own words: the page 'vkCmdResolveImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    srcImage : int
      The handle of a VkImage, as its number.

    srcImageLayout : int
      The number of a VkImageLayout of Vulkan.

    dstImage : int
      The handle of a VkImage, as its number.

    dstImageLayout : int
      The number of a VkImageLayout of Vulkan.

    regionCount : int
      Passed on as it is, a uint32_t.

    pRegions : object
      Memory Vulkan reads: 'regionCount' VkImageResolve in a row, as bytes or
      an array of 'ctypes'; or its address as an int. None where
      'regionCount' is 0.
    """
    #  void vkCmdResolveImage(VkCommandBuffer commandBuffer, VkImage
    #      srcImage, VkImageLayout srcImageLayout, VkImage dstImage,
    #      VkImageLayout dstImageLayout, uint32_t regionCount, const
    #      VkImageResolve *pRegions)
    self._checkCall(
        'vkCmdResolveImage', commandBuffer=commandBuffer, srcImage=srcImage,
        dstImage=dstImage)
    pRegions = self._readFrom(
        'pRegions', pRegions, 'VkImageResolve', regionCount)
    self.uglySide.call(
        'ritual_cute_vkCmdResolveImage',
        commandBuffer, srcImage, srcImageLayout, dstImage, dstImageLayout,
        regionCount, pRegions[0],
    )

  @overload(int, int, int)
  def vkCmdSetEvent(
      self,
      commandBuffer: int,
      event: int,
      stageMask: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdSetEvent(VkCommandBuffer
    commandBuffer, VkEvent event, VkPipelineStageFlags stageMask)'.

    Vulkan's own words: the page 'vkCmdSetEvent.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    event : int
      The handle of a VkEvent, as its number.

    stageMask : int
      The bits of VkPipelineStageFlags, as one whole number.
    """
    #  void vkCmdSetEvent(VkCommandBuffer commandBuffer, VkEvent event,
    #      VkPipelineStageFlags stageMask)
    self._checkCall(
        'vkCmdSetEvent', commandBuffer=commandBuffer, event=event)
    self.uglySide.call(
        'ritual_cute_vkCmdSetEvent',
        commandBuffer, event, stageMask,
    )

  @overload(int, int, int)
  def vkCmdResetEvent(
      self,
      commandBuffer: int,
      event: int,
      stageMask: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdResetEvent(VkCommandBuffer
    commandBuffer, VkEvent event, VkPipelineStageFlags stageMask)'.

    Vulkan's own words: the page 'vkCmdResetEvent.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    event : int
      The handle of a VkEvent, as its number.

    stageMask : int
      The bits of VkPipelineStageFlags, as one whole number.
    """
    #  void vkCmdResetEvent(VkCommandBuffer commandBuffer, VkEvent event,
    #      VkPipelineStageFlags stageMask)
    self._checkCall(
        'vkCmdResetEvent', commandBuffer=commandBuffer, event=event)
    self.uglySide.call(
        'ritual_cute_vkCmdResetEvent',
        commandBuffer, event, stageMask,
    )

  @overload(
      int, int, object, int, int, int, object, int, object, int, object
  )
  def vkCmdWaitEvents(
      self,
      commandBuffer: int,
      eventCount: int,
      pEvents: object,
      srcStageMask: int,
      dstStageMask: int,
      memoryBarrierCount: int,
      pMemoryBarriers: object,
      bufferMemoryBarrierCount: int,
      pBufferMemoryBarriers: object,
      imageMemoryBarrierCount: int,
      pImageMemoryBarriers: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdWaitEvents(VkCommandBuffer
    commandBuffer, uint32_t eventCount, const VkEvent *pEvents,
    VkPipelineStageFlags srcStageMask, VkPipelineStageFlags dstStageMask,
    uint32_t memoryBarrierCount, const VkMemoryBarrier *pMemoryBarriers,
    uint32_t bufferMemoryBarrierCount, const VkBufferMemoryBarrier
    *pBufferMemoryBarriers, uint32_t imageMemoryBarrierCount, const
    VkImageMemoryBarrier *pImageMemoryBarriers)'.

    Vulkan's own words: the page 'vkCmdWaitEvents.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    eventCount : int
      Passed on as it is, a uint32_t.

    pEvents : object
      Memory Vulkan reads: 'eventCount' VkEvent in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'eventCount' is 0.

    srcStageMask : int
      The bits of VkPipelineStageFlags, as one whole number.

    dstStageMask : int
      The bits of VkPipelineStageFlags, as one whole number.

    memoryBarrierCount : int
      Passed on as it is, a uint32_t.

    pMemoryBarriers : object
      Memory Vulkan reads: 'memoryBarrierCount' VkMemoryBarrier in a row, as
      bytes or an array of 'ctypes'; or its address as an int. None where
      'memoryBarrierCount' is 0.

    bufferMemoryBarrierCount : int
      Passed on as it is, a uint32_t.

    pBufferMemoryBarriers : object
      Memory Vulkan reads: 'bufferMemoryBarrierCount' VkBufferMemoryBarrier
      in a row, as bytes or an array of 'ctypes'; or its address as an int.
      None where 'bufferMemoryBarrierCount' is 0.

    imageMemoryBarrierCount : int
      Passed on as it is, a uint32_t.

    pImageMemoryBarriers : object
      Memory Vulkan reads: 'imageMemoryBarrierCount' VkImageMemoryBarrier in
      a row, as bytes or an array of 'ctypes'; or its address as an int. None
      where 'imageMemoryBarrierCount' is 0.
    """
    #  void vkCmdWaitEvents(VkCommandBuffer commandBuffer, uint32_t
    #      eventCount, const VkEvent *pEvents, VkPipelineStageFlags
    #      srcStageMask, VkPipelineStageFlags dstStageMask, uint32_t
    #      memoryBarrierCount, const VkMemoryBarrier *pMemoryBarriers,
    #      uint32_t bufferMemoryBarrierCount, const VkBufferMemoryBarrier
    #      *pBufferMemoryBarriers, uint32_t imageMemoryBarrierCount, const
    #      VkImageMemoryBarrier *pImageMemoryBarriers)
    self._checkCall('vkCmdWaitEvents', commandBuffer=commandBuffer)
    pEvents = self._readFrom('pEvents', pEvents, ctypes.c_uint64, eventCount)
    pMemoryBarriers = self._readFrom(
        'pMemoryBarriers', pMemoryBarriers, 'VkMemoryBarrier',
        memoryBarrierCount)
    pBufferMemoryBarriers = self._readFrom(
        'pBufferMemoryBarriers', pBufferMemoryBarriers,
        'VkBufferMemoryBarrier', bufferMemoryBarrierCount)
    pImageMemoryBarriers = self._readFrom(
        'pImageMemoryBarriers', pImageMemoryBarriers,
        'VkImageMemoryBarrier', imageMemoryBarrierCount)
    self.uglySide.call(
        'ritual_cute_vkCmdWaitEvents',
        commandBuffer, eventCount, pEvents[0], srcStageMask, dstStageMask,
        memoryBarrierCount, pMemoryBarriers[0], bufferMemoryBarrierCount,
        pBufferMemoryBarriers[0], imageMemoryBarrierCount,
        pImageMemoryBarriers[0],
    )

  @overload(int, int, int, int, int, object, int, object, int, object)
  def vkCmdPipelineBarrier(
      self,
      commandBuffer: int,
      srcStageMask: int,
      dstStageMask: int,
      dependencyFlags: int,
      memoryBarrierCount: int,
      pMemoryBarriers: object,
      bufferMemoryBarrierCount: int,
      pBufferMemoryBarriers: object,
      imageMemoryBarrierCount: int,
      pImageMemoryBarriers: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPipelineBarrier(VkCommandBuffer
    commandBuffer, VkPipelineStageFlags srcStageMask, VkPipelineStageFlags
    dstStageMask, VkDependencyFlags dependencyFlags, uint32_t
    memoryBarrierCount, const VkMemoryBarrier *pMemoryBarriers, uint32_t
    bufferMemoryBarrierCount, const VkBufferMemoryBarrier
    *pBufferMemoryBarriers, uint32_t imageMemoryBarrierCount, const
    VkImageMemoryBarrier *pImageMemoryBarriers)'.

    Vulkan's own words: the page 'vkCmdPipelineBarrier.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    srcStageMask : int
      The bits of VkPipelineStageFlags, as one whole number.

    dstStageMask : int
      The bits of VkPipelineStageFlags, as one whole number.

    dependencyFlags : int
      The bits of VkDependencyFlags, as one whole number.

    memoryBarrierCount : int
      Passed on as it is, a uint32_t.

    pMemoryBarriers : object
      Memory Vulkan reads: 'memoryBarrierCount' VkMemoryBarrier in a row, as
      bytes or an array of 'ctypes'; or its address as an int. None where
      'memoryBarrierCount' is 0.

    bufferMemoryBarrierCount : int
      Passed on as it is, a uint32_t.

    pBufferMemoryBarriers : object
      Memory Vulkan reads: 'bufferMemoryBarrierCount' VkBufferMemoryBarrier
      in a row, as bytes or an array of 'ctypes'; or its address as an int.
      None where 'bufferMemoryBarrierCount' is 0.

    imageMemoryBarrierCount : int
      Passed on as it is, a uint32_t.

    pImageMemoryBarriers : object
      Memory Vulkan reads: 'imageMemoryBarrierCount' VkImageMemoryBarrier in
      a row, as bytes or an array of 'ctypes'; or its address as an int. None
      where 'imageMemoryBarrierCount' is 0.
    """
    #  void vkCmdPipelineBarrier(VkCommandBuffer commandBuffer,
    #      VkPipelineStageFlags srcStageMask, VkPipelineStageFlags
    #      dstStageMask, VkDependencyFlags dependencyFlags, uint32_t
    #      memoryBarrierCount, const VkMemoryBarrier *pMemoryBarriers,
    #      uint32_t bufferMemoryBarrierCount, const VkBufferMemoryBarrier
    #      *pBufferMemoryBarriers, uint32_t imageMemoryBarrierCount, const
    #      VkImageMemoryBarrier *pImageMemoryBarriers)
    self._checkCall('vkCmdPipelineBarrier', commandBuffer=commandBuffer)
    pMemoryBarriers = self._readFrom(
        'pMemoryBarriers', pMemoryBarriers, 'VkMemoryBarrier',
        memoryBarrierCount)
    pBufferMemoryBarriers = self._readFrom(
        'pBufferMemoryBarriers', pBufferMemoryBarriers,
        'VkBufferMemoryBarrier', bufferMemoryBarrierCount)
    pImageMemoryBarriers = self._readFrom(
        'pImageMemoryBarriers', pImageMemoryBarriers,
        'VkImageMemoryBarrier', imageMemoryBarrierCount)
    self.uglySide.call(
        'ritual_cute_vkCmdPipelineBarrier',
        commandBuffer, srcStageMask, dstStageMask, dependencyFlags,
        memoryBarrierCount, pMemoryBarriers[0], bufferMemoryBarrierCount,
        pBufferMemoryBarriers[0], imageMemoryBarrierCount,
        pImageMemoryBarriers[0],
    )

  @overload(int, int, int, int)
  def vkCmdBeginQuery(
      self,
      commandBuffer: int,
      queryPool: int,
      query: int,
      flags: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdBeginQuery(VkCommandBuffer
    commandBuffer, VkQueryPool queryPool, uint32_t query, VkQueryControlFlags
    flags)'.

    Vulkan's own words: the page 'vkCmdBeginQuery.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    query : int
      Passed on as it is, a uint32_t.

    flags : int
      The bits of VkQueryControlFlags, as one whole number.
    """
    #  void vkCmdBeginQuery(VkCommandBuffer commandBuffer, VkQueryPool
    #      queryPool, uint32_t query, VkQueryControlFlags flags)
    self._checkCall(
        'vkCmdBeginQuery', commandBuffer=commandBuffer, queryPool=queryPool)
    self.uglySide.call(
        'ritual_cute_vkCmdBeginQuery',
        commandBuffer, queryPool, query, flags,
    )

  @overload(int, int, int)
  def vkCmdEndQuery(
      self,
      commandBuffer: int,
      queryPool: int,
      query: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdEndQuery(VkCommandBuffer
    commandBuffer, VkQueryPool queryPool, uint32_t query)'.

    Vulkan's own words: the page 'vkCmdEndQuery.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    query : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdEndQuery(VkCommandBuffer commandBuffer, VkQueryPool
    #      queryPool, uint32_t query)
    self._checkCall(
        'vkCmdEndQuery', commandBuffer=commandBuffer, queryPool=queryPool)
    self.uglySide.call(
        'ritual_cute_vkCmdEndQuery',
        commandBuffer, queryPool, query,
    )

  @overload(int, int, int, int)
  def vkCmdResetQueryPool(
      self,
      commandBuffer: int,
      queryPool: int,
      firstQuery: int,
      queryCount: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdResetQueryPool(VkCommandBuffer
    commandBuffer, VkQueryPool queryPool, uint32_t firstQuery, uint32_t
    queryCount)'.

    Vulkan's own words: the page 'vkCmdResetQueryPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    firstQuery : int
      Passed on as it is, a uint32_t.

    queryCount : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdResetQueryPool(VkCommandBuffer commandBuffer, VkQueryPool
    #      queryPool, uint32_t firstQuery, uint32_t queryCount)
    self._checkCall(
        'vkCmdResetQueryPool', commandBuffer=commandBuffer,
        queryPool=queryPool)
    self.uglySide.call(
        'ritual_cute_vkCmdResetQueryPool',
        commandBuffer, queryPool, firstQuery, queryCount,
    )

  @overload(int, int, int, int)
  def vkCmdWriteTimestamp(
      self,
      commandBuffer: int,
      pipelineStage: int,
      queryPool: int,
      query: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdWriteTimestamp(VkCommandBuffer
    commandBuffer, VkPipelineStageFlagBits pipelineStage, VkQueryPool
    queryPool, uint32_t query)'.

    Vulkan's own words: the page 'vkCmdWriteTimestamp.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pipelineStage : int
      The number of a VkPipelineStageFlagBits of Vulkan.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    query : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdWriteTimestamp(VkCommandBuffer commandBuffer,
    #      VkPipelineStageFlagBits pipelineStage, VkQueryPool queryPool,
    #      uint32_t query)
    self._checkCall(
        'vkCmdWriteTimestamp', commandBuffer=commandBuffer,
        queryPool=queryPool)
    self.uglySide.call(
        'ritual_cute_vkCmdWriteTimestamp',
        commandBuffer, pipelineStage, queryPool, query,
    )

  @overload(int, int, int, int, int, int, int, int)
  def vkCmdCopyQueryPoolResults(
      self,
      commandBuffer: int,
      queryPool: int,
      firstQuery: int,
      queryCount: int,
      dstBuffer: int,
      dstOffset: int,
      stride: int,
      flags: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdCopyQueryPoolResults(VkCommandBuffer
    commandBuffer, VkQueryPool queryPool, uint32_t firstQuery, uint32_t
    queryCount, VkBuffer dstBuffer, VkDeviceSize dstOffset, VkDeviceSize
    stride, VkQueryResultFlags flags)'.

    Vulkan's own words: the page 'vkCmdCopyQueryPoolResults.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    firstQuery : int
      Passed on as it is, a uint32_t.

    queryCount : int
      Passed on as it is, a uint32_t.

    dstBuffer : int
      The handle of a VkBuffer, as its number.

    dstOffset : int
      Passed on as it is, a VkDeviceSize.

    stride : int
      Passed on as it is, a VkDeviceSize.

    flags : int
      The bits of VkQueryResultFlags, as one whole number.
    """
    #  void vkCmdCopyQueryPoolResults(VkCommandBuffer commandBuffer,
    #      VkQueryPool queryPool, uint32_t firstQuery, uint32_t queryCount,
    #      VkBuffer dstBuffer, VkDeviceSize dstOffset, VkDeviceSize stride,
    #      VkQueryResultFlags flags)
    self._checkCall(
        'vkCmdCopyQueryPoolResults', commandBuffer=commandBuffer,
        queryPool=queryPool, dstBuffer=dstBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdCopyQueryPoolResults',
        commandBuffer, queryPool, firstQuery, queryCount, dstBuffer,
        dstOffset, stride, flags,
    )

  @overload(int, int, int, int, int, object)
  def vkCmdPushConstants(
      self,
      commandBuffer: int,
      layout: int,
      stageFlags: int,
      offset: int,
      size: int,
      pValues: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPushConstants(VkCommandBuffer commandBuffer,
    VkPipelineLayout layout, VkShaderStageFlags stageFlags, uint32_t offset,
    uint32_t size, const void *pValues)'.

    Vulkan's own words: the page 'vkCmdPushConstants.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    layout : int
      The handle of a VkPipelineLayout, as its number.

    stageFlags : int
      The bits of VkShaderStageFlags, as one whole number.

    offset : int
      Passed on as it is, a uint32_t.

    size : int
      Passed on as it is, a uint32_t.

    pValues : object
      Memory Vulkan reads: 'size' bytes; or its address as an int. None where
      'size' is 0.
    """
    #  void vkCmdPushConstants(VkCommandBuffer commandBuffer,
    #      VkPipelineLayout layout, VkShaderStageFlags stageFlags, uint32_t
    #      offset, uint32_t size, const void *pValues)
    self._checkCall(
        'vkCmdPushConstants', commandBuffer=commandBuffer, layout=layout)
    pValues = self._readFrom('pValues', pValues, 'void', size)
    self.uglySide.call(
        'ritual_cute_vkCmdPushConstants',
        commandBuffer, layout, stageFlags, offset, size, pValues[0],
    )

  @overload(int, object, int)
  def vkCmdBeginRenderPass(
      self,
      commandBuffer: int,
      pRenderPassBegin: object,
      contents: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBeginRenderPass(VkCommandBuffer
    commandBuffer, const VkRenderPassBeginInfo *pRenderPassBegin,
    VkSubpassContents contents)'.

    Vulkan's own words: the page 'vkCmdBeginRenderPass.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pRenderPassBegin : object
      Memory Vulkan reads: a VkRenderPassBeginInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    contents : int
      The number of a VkSubpassContents of Vulkan.
    """
    #  void vkCmdBeginRenderPass(VkCommandBuffer commandBuffer, const
    #      VkRenderPassBeginInfo *pRenderPassBegin, VkSubpassContents
    #      contents)
    self._checkCall('vkCmdBeginRenderPass', commandBuffer=commandBuffer)
    pRenderPassBegin = self._readFrom(
        'pRenderPassBegin', pRenderPassBegin, 'VkRenderPassBeginInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdBeginRenderPass',
        commandBuffer, pRenderPassBegin[0], contents,
    )

  @overload(int, int)
  def vkCmdNextSubpass(self, commandBuffer: int, contents: int) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdNextSubpass(VkCommandBuffer
    commandBuffer, VkSubpassContents contents)'.

    Vulkan's own words: the page 'vkCmdNextSubpass.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    contents : int
      The number of a VkSubpassContents of Vulkan.
    """
    #  void vkCmdNextSubpass(VkCommandBuffer commandBuffer, VkSubpassContents
    #      contents)
    self._checkCall('vkCmdNextSubpass', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdNextSubpass',
        commandBuffer, contents,
    )

  @overload(int)
  def vkCmdEndRenderPass(self, commandBuffer: int) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdEndRenderPass(VkCommandBuffer
    commandBuffer)'.

    Vulkan's own words: the page 'vkCmdEndRenderPass.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.
    """
    #  void vkCmdEndRenderPass(VkCommandBuffer commandBuffer)
    self._checkCall('vkCmdEndRenderPass', commandBuffer=commandBuffer)
    self.uglySide.call('ritual_cute_vkCmdEndRenderPass', commandBuffer)

  @overload(int, int, object)
  def vkCmdExecuteCommands(
      self,
      commandBuffer: int,
      commandBufferCount: int,
      pCommandBuffers: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdExecuteCommands(VkCommandBuffer
    commandBuffer, uint32_t commandBufferCount, const VkCommandBuffer
    *pCommandBuffers)'.

    Vulkan's own words: the page 'vkCmdExecuteCommands.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    commandBufferCount : int
      Passed on as it is, a uint32_t.

    pCommandBuffers : object
      Memory Vulkan reads: 'commandBufferCount' VkCommandBuffer in a row, as
      a list of numbers, or as bytes or an array of 'ctypes'; or its address
      as an int. None where 'commandBufferCount' is 0.
    """
    #  void vkCmdExecuteCommands(VkCommandBuffer commandBuffer, uint32_t
    #      commandBufferCount, const VkCommandBuffer *pCommandBuffers)
    self._checkCall('vkCmdExecuteCommands', commandBuffer=commandBuffer)
    pCommandBuffers = self._readFrom(
        'pCommandBuffers', pCommandBuffers, ctypes.c_void_p,
        commandBufferCount)
    self.uglySide.call(
        'ritual_cute_vkCmdExecuteCommands',
        commandBuffer, commandBufferCount, pCommandBuffers[0],
    )

  @overload(int, int, int)
  def vkTrimCommandPool(
      self,
      device: int,
      commandPool: int,
      flags: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkTrimCommandPool(VkDevice
    device, VkCommandPool commandPool, VkCommandPoolTrimFlags flags)'.

    Vulkan's own words: the page 'vkTrimCommandPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    commandPool : int
      The handle of a VkCommandPool, as its number.

    flags : int
      The bits of VkCommandPoolTrimFlags, as one whole number.
    """
    #  void vkTrimCommandPool(VkDevice device, VkCommandPool commandPool,
    #      VkCommandPoolTrimFlags flags)
    self._checkCall(
        'vkTrimCommandPool', device=device, commandPool=commandPool)
    self.uglySide.call(
        'ritual_cute_vkTrimCommandPool',
        device, commandPool, flags,
    )

  @overload(int, int, int, int)
  def vkGetDeviceGroupPeerMemoryFeatures(
      self,
      device: int,
      heapIndex: int,
      localDeviceIndex: int,
      remoteDeviceIndex: int,
  ) -> int:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetDeviceGroupPeerMemoryFeatures(VkDevice
    device, uint32_t heapIndex, uint32_t localDeviceIndex, uint32_t
    remoteDeviceIndex, VkPeerMemoryFeatureFlags *pPeerMemoryFeatures)'.

    Vulkan's own words: the page 'vkGetDeviceGroupPeerMemoryFeatures.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    heapIndex : int
      Passed on as it is, a uint32_t.

    localDeviceIndex : int
      Passed on as it is, a uint32_t.

    remoteDeviceIndex : int
      Passed on as it is, a uint32_t.

    Returns
    -------

    int
      The bits of VkPeerMemoryFeatureFlags, as one whole number.
    """
    #  void vkGetDeviceGroupPeerMemoryFeatures(VkDevice device, uint32_t
    #      heapIndex, uint32_t localDeviceIndex, uint32_t remoteDeviceIndex,
    #      VkPeerMemoryFeatureFlags *pPeerMemoryFeatures)
    self._checkCall('vkGetDeviceGroupPeerMemoryFeatures', device=device)
    pPeerMemoryFeatures = ctypes.c_uint32()
    self.uglySide.call(
        'ritual_cute_vkGetDeviceGroupPeerMemoryFeatures',
        device, heapIndex, localDeviceIndex, remoteDeviceIndex,
        ctypes.addressof(pPeerMemoryFeatures),
    )
    return pPeerMemoryFeatures.value

  @overload(int, int, object)
  def vkBindBufferMemory2(
      self,
      device: int,
      bindInfoCount: int,
      pBindInfos: object,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkBindBufferMemory2(VkDevice
    device, uint32_t bindInfoCount, const VkBindBufferMemoryInfo
    *pBindInfos)'.

    Vulkan's own words: the page 'vkBindBufferMemory2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    bindInfoCount : int
      Passed on as it is, a uint32_t.

    pBindInfos : object
      Memory Vulkan reads: 'bindInfoCount' VkBindBufferMemoryInfo in a row,
      as bytes or an array of 'ctypes'; or its address as an int. None where
      'bindInfoCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkBindBufferMemory2(VkDevice device, uint32_t bindInfoCount,
    #      const VkBindBufferMemoryInfo *pBindInfos)
    self._checkCall('vkBindBufferMemory2', device=device)
    pBindInfos = self._readFrom(
        'pBindInfos', pBindInfos, 'VkBindBufferMemoryInfo', bindInfoCount)
    return self.uglySide.call(
        'ritual_cute_vkBindBufferMemory2',
        device, bindInfoCount, pBindInfos[0],
    )

  @overload(int, int, object)
  def vkBindImageMemory2(
      self,
      device: int,
      bindInfoCount: int,
      pBindInfos: object,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkBindImageMemory2(VkDevice
    device, uint32_t bindInfoCount, const VkBindImageMemoryInfo
    *pBindInfos)'.

    Vulkan's own words: the page 'vkBindImageMemory2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    bindInfoCount : int
      Passed on as it is, a uint32_t.

    pBindInfos : object
      Memory Vulkan reads: 'bindInfoCount' VkBindImageMemoryInfo in a row, as
      bytes or an array of 'ctypes'; or its address as an int. None where
      'bindInfoCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkBindImageMemory2(VkDevice device, uint32_t bindInfoCount,
    #      const VkBindImageMemoryInfo *pBindInfos)
    self._checkCall('vkBindImageMemory2', device=device)
    pBindInfos = self._readFrom(
        'pBindInfos', pBindInfos, 'VkBindImageMemoryInfo', bindInfoCount)
    return self.uglySide.call(
        'ritual_cute_vkBindImageMemory2',
        device, bindInfoCount, pBindInfos[0],
    )

  @overload(int, int)
  def vkCmdSetDeviceMask(self, commandBuffer: int, deviceMask: int) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDeviceMask(VkCommandBuffer commandBuffer,
    uint32_t deviceMask)'.

    Vulkan's own words: the page 'vkCmdSetDeviceMask.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    deviceMask : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdSetDeviceMask(VkCommandBuffer commandBuffer, uint32_t
    #      deviceMask)
    self._checkCall('vkCmdSetDeviceMask', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDeviceMask',
        commandBuffer, deviceMask,
    )

  @overload(int, int, int, int, int, int, int)
  def vkCmdDispatchBase(
      self,
      commandBuffer: int,
      baseGroupX: int,
      baseGroupY: int,
      baseGroupZ: int,
      groupCountX: int,
      groupCountY: int,
      groupCountZ: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdDispatchBase(VkCommandBuffer commandBuffer,
    uint32_t baseGroupX, uint32_t baseGroupY, uint32_t baseGroupZ, uint32_t
    groupCountX, uint32_t groupCountY, uint32_t groupCountZ)'.

    Vulkan's own words: the page 'vkCmdDispatchBase.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    baseGroupX : int
      Passed on as it is, a uint32_t.

    baseGroupY : int
      Passed on as it is, a uint32_t.

    baseGroupZ : int
      Passed on as it is, a uint32_t.

    groupCountX : int
      Passed on as it is, a uint32_t.

    groupCountY : int
      Passed on as it is, a uint32_t.

    groupCountZ : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDispatchBase(VkCommandBuffer commandBuffer, uint32_t
    #      baseGroupX, uint32_t baseGroupY, uint32_t baseGroupZ, uint32_t
    #      groupCountX, uint32_t groupCountY, uint32_t groupCountZ)
    self._checkCall('vkCmdDispatchBase', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDispatchBase',
        commandBuffer, baseGroupX, baseGroupY, baseGroupZ, groupCountX,
        groupCountY, groupCountZ,
    )

  @overload(int, object, object)
  def vkCreateDescriptorUpdateTemplate(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreateDescriptorUpdateTemplate(VkDevice device,
    const VkDescriptorUpdateTemplateCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkDescriptorUpdateTemplate
    *pDescriptorUpdateTemplate)'.

    Vulkan's own words: the page 'vkCreateDescriptorUpdateTemplate.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkDescriptorUpdateTemplateCreateInfo, as bytes
      or a structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the
      VkDescriptorUpdateTemplate, as its number, 0 where there is none.
    """
    #  VkResult vkCreateDescriptorUpdateTemplate(VkDevice device, const
    #      VkDescriptorUpdateTemplateCreateInfo *pCreateInfo, const
    #      VkAllocationCallbacks *pAllocator, VkDescriptorUpdateTemplate
    #      *pDescriptorUpdateTemplate)
    self._checkCall('vkCreateDescriptorUpdateTemplate', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkDescriptorUpdateTemplateCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pDescriptorUpdateTemplate = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateDescriptorUpdateTemplate',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pDescriptorUpdateTemplate),
    )
    return result, pDescriptorUpdateTemplate.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyDescriptorUpdateTemplate(
      self,
      device: int,
      descriptorUpdateTemplate: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkDestroyDescriptorUpdateTemplate(VkDevice
    device, VkDescriptorUpdateTemplate descriptorUpdateTemplate, const
    VkAllocationCallbacks *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyDescriptorUpdateTemplate.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    descriptorUpdateTemplate : Optional[int]
      The handle of a VkDescriptorUpdateTemplate, as its number; 0 or None
      for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyDescriptorUpdateTemplate(VkDevice device,
    #      VkDescriptorUpdateTemplate descriptorUpdateTemplate, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyDescriptorUpdateTemplate', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyDescriptorUpdateTemplate',
        device, descriptorUpdateTemplate or 0, pAllocator[0],
    )

  @overload(int, int, int, object)
  def vkUpdateDescriptorSetWithTemplate(
      self,
      device: int,
      descriptorSet: int,
      descriptorUpdateTemplate: int,
      pData: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkUpdateDescriptorSetWithTemplate(VkDevice
    device, VkDescriptorSet descriptorSet, VkDescriptorUpdateTemplate
    descriptorUpdateTemplate, const void *pData)'.

    Vulkan's own words: the page 'vkUpdateDescriptorSetWithTemplate.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    descriptorSet : int
      The handle of a VkDescriptorSet, as its number.

    descriptorUpdateTemplate : int
      The handle of a VkDescriptorUpdateTemplate, as its number.

    pData : object
      Memory Vulkan reads: as many bytes as it needs; or its address as an
      int.
    """
    #  void vkUpdateDescriptorSetWithTemplate(VkDevice device,
    #      VkDescriptorSet descriptorSet, VkDescriptorUpdateTemplate
    #      descriptorUpdateTemplate, const void *pData)
    self._checkCall(
        'vkUpdateDescriptorSetWithTemplate', device=device,
        descriptorSet=descriptorSet,
        descriptorUpdateTemplate=descriptorUpdateTemplate)
    pData = self._readFrom('pData', pData, 'void')
    self.uglySide.call(
        'ritual_cute_vkUpdateDescriptorSetWithTemplate',
        device, descriptorSet, descriptorUpdateTemplate, pData[0],
    )

  @overload(int, object, object)
  def vkGetBufferMemoryRequirements2(
      self,
      device: int,
      pInfo: object,
      pMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetBufferMemoryRequirements2(VkDevice device,
    const VkBufferMemoryRequirementsInfo2 *pInfo, VkMemoryRequirements2
    *pMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetBufferMemoryRequirements2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkBufferMemoryRequirementsInfo2, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pMemoryRequirements : object
      Memory Vulkan writes: a VkMemoryRequirements2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetBufferMemoryRequirements2(VkDevice device, const
    #      VkBufferMemoryRequirementsInfo2 *pInfo, VkMemoryRequirements2
    #      *pMemoryRequirements)
    self._checkCall('vkGetBufferMemoryRequirements2', device=device)
    pInfo = self._readFrom('pInfo', pInfo, 'VkBufferMemoryRequirementsInfo2')
    pMemoryRequirements = self._writeTo(
        'pMemoryRequirements', pMemoryRequirements, 'VkMemoryRequirements2')
    self.uglySide.call(
        'ritual_cute_vkGetBufferMemoryRequirements2',
        device, pInfo[0], pMemoryRequirements[0],
    )

  @overload(int, object, object)
  def vkGetImageMemoryRequirements2(
      self,
      device: int,
      pInfo: object,
      pMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetImageMemoryRequirements2(VkDevice device,
    const VkImageMemoryRequirementsInfo2 *pInfo, VkMemoryRequirements2
    *pMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetImageMemoryRequirements2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkImageMemoryRequirementsInfo2, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pMemoryRequirements : object
      Memory Vulkan writes: a VkMemoryRequirements2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetImageMemoryRequirements2(VkDevice device, const
    #      VkImageMemoryRequirementsInfo2 *pInfo, VkMemoryRequirements2
    #      *pMemoryRequirements)
    self._checkCall('vkGetImageMemoryRequirements2', device=device)
    pInfo = self._readFrom('pInfo', pInfo, 'VkImageMemoryRequirementsInfo2')
    pMemoryRequirements = self._writeTo(
        'pMemoryRequirements', pMemoryRequirements, 'VkMemoryRequirements2')
    self.uglySide.call(
        'ritual_cute_vkGetImageMemoryRequirements2',
        device, pInfo[0], pMemoryRequirements[0],
    )

  @overload(int, object, object, object)
  def vkGetImageSparseMemoryRequirements2(
      self,
      device: int,
      pInfo: object,
      pSparseMemoryRequirementCount: object,
      pSparseMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetImageSparseMemoryRequirements2(VkDevice
    device, const VkImageSparseMemoryRequirementsInfo2 *pInfo, uint32_t
    *pSparseMemoryRequirementCount, VkSparseImageMemoryRequirements2
    *pSparseMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetImageSparseMemoryRequirements2.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkImageSparseMemoryRequirementsInfo2, as bytes
      or a structure of 'ctypes'; or its address as an int.

    pSparseMemoryRequirementCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pSparseMemoryRequirements' is given, Vulkan reads here first how many
      fit there.

    pSparseMemoryRequirements : object
      Memory Vulkan writes: as many VkSparseImageMemoryRequirements2 in a row
      as 'pSparseMemoryRequirementCount' says, as an array of 'ctypes' or a
      bytearray, or its address as an int. None asks only how many there are.
    """
    #  void vkGetImageSparseMemoryRequirements2(VkDevice device, const
    #      VkImageSparseMemoryRequirementsInfo2 *pInfo, uint32_t
    #      *pSparseMemoryRequirementCount, VkSparseImageMemoryRequirements2
    #      *pSparseMemoryRequirements)
    self._checkCall('vkGetImageSparseMemoryRequirements2', device=device)
    pInfo = self._readFrom(
        'pInfo', pInfo, 'VkImageSparseMemoryRequirementsInfo2')
    pSparseMemoryRequirementCount = self._writeTo(
        'pSparseMemoryRequirementCount', pSparseMemoryRequirementCount,
        ctypes.c_uint32)
    count = self._countAt(
        pSparseMemoryRequirementCount, pSparseMemoryRequirements)
    pSparseMemoryRequirements = self._writeTo(
        'pSparseMemoryRequirements', pSparseMemoryRequirements,
        'VkSparseImageMemoryRequirements2', count, True)
    self.uglySide.call(
        'ritual_cute_vkGetImageSparseMemoryRequirements2',
        device, pInfo[0], pSparseMemoryRequirementCount[0],
        pSparseMemoryRequirements[0],
    )

  @overload(int, object, object)
  def vkCreateSamplerYcbcrConversion(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreateSamplerYcbcrConversion(VkDevice device,
    const VkSamplerYcbcrConversionCreateInfo *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkSamplerYcbcrConversion
    *pYcbcrConversion)'.

    Vulkan's own words: the page 'vkCreateSamplerYcbcrConversion.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkSamplerYcbcrConversionCreateInfo, as bytes or
      a structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the
      VkSamplerYcbcrConversion, as its number, 0 where there is none.
    """
    #  VkResult vkCreateSamplerYcbcrConversion(VkDevice device, const
    #      VkSamplerYcbcrConversionCreateInfo *pCreateInfo, const
    #      VkAllocationCallbacks *pAllocator, VkSamplerYcbcrConversion
    #      *pYcbcrConversion)
    self._checkCall('vkCreateSamplerYcbcrConversion', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkSamplerYcbcrConversionCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pYcbcrConversion = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateSamplerYcbcrConversion',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pYcbcrConversion),
    )
    return result, pYcbcrConversion.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroySamplerYcbcrConversion(
      self,
      device: int,
      ycbcrConversion: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkDestroySamplerYcbcrConversion(VkDevice device,
    VkSamplerYcbcrConversion ycbcrConversion, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroySamplerYcbcrConversion.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    ycbcrConversion : Optional[int]
      The handle of a VkSamplerYcbcrConversion, as its number; 0 or None for
      none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroySamplerYcbcrConversion(VkDevice device,
    #      VkSamplerYcbcrConversion ycbcrConversion, const
    #      VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroySamplerYcbcrConversion', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroySamplerYcbcrConversion',
        device, ycbcrConversion or 0, pAllocator[0],
    )

  @overload(int, object)
  def vkGetDeviceQueue2(self, device: int, pQueueInfo: object) -> int:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkGetDeviceQueue2(VkDevice
    device, const VkDeviceQueueInfo2 *pQueueInfo, VkQueue *pQueue)'.

    Vulkan's own words: the page 'vkGetDeviceQueue2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pQueueInfo : object
      Memory Vulkan reads: a VkDeviceQueueInfo2, as bytes or a structure of
      'ctypes'; or its address as an int.

    Returns
    -------

    int
      The handle of the VkQueue, as its number, 0 where there is none.
    """
    #  void vkGetDeviceQueue2(VkDevice device, const VkDeviceQueueInfo2
    #      *pQueueInfo, VkQueue *pQueue)
    self._checkCall('vkGetDeviceQueue2', device=device)
    pQueueInfo = self._readFrom(
        'pQueueInfo', pQueueInfo, 'VkDeviceQueueInfo2')
    pQueue = ctypes.c_uint64()
    self.uglySide.call(
        'ritual_cute_vkGetDeviceQueue2',
        device, pQueueInfo[0], ctypes.addressof(pQueue),
    )
    return pQueue.value

  @overload(int, object, object)
  def vkGetDescriptorSetLayoutSupport(
      self,
      device: int,
      pCreateInfo: object,
      pSupport: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetDescriptorSetLayoutSupport(VkDevice device,
    const VkDescriptorSetLayoutCreateInfo *pCreateInfo,
    VkDescriptorSetLayoutSupport *pSupport)'.

    Vulkan's own words: the page 'vkGetDescriptorSetLayoutSupport.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkDescriptorSetLayoutCreateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pSupport : object
      Memory Vulkan writes: a VkDescriptorSetLayoutSupport, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetDescriptorSetLayoutSupport(VkDevice device, const
    #      VkDescriptorSetLayoutCreateInfo *pCreateInfo,
    #      VkDescriptorSetLayoutSupport *pSupport)
    self._checkCall('vkGetDescriptorSetLayoutSupport', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkDescriptorSetLayoutCreateInfo')
    pSupport = self._writeTo(
        'pSupport', pSupport, 'VkDescriptorSetLayoutSupport')
    self.uglySide.call(
        'ritual_cute_vkGetDescriptorSetLayoutSupport',
        device, pCreateInfo[0], pSupport[0],
    )

  @overload(int, int, int, int)
  def vkResetQueryPool(
      self,
      device: int,
      queryPool: int,
      firstQuery: int,
      queryCount: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkResetQueryPool(VkDevice
    device, VkQueryPool queryPool, uint32_t firstQuery, uint32_t
    queryCount)'.

    Vulkan's own words: the page 'vkResetQueryPool.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    firstQuery : int
      Passed on as it is, a uint32_t.

    queryCount : int
      Passed on as it is, a uint32_t.
    """
    #  void vkResetQueryPool(VkDevice device, VkQueryPool queryPool, uint32_t
    #      firstQuery, uint32_t queryCount)
    self._checkCall('vkResetQueryPool', device=device, queryPool=queryPool)
    self.uglySide.call(
        'ritual_cute_vkResetQueryPool',
        device, queryPool, firstQuery, queryCount,
    )

  @overload(int, object, object)
  def vkCreateRenderPass2(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCreateRenderPass2(VkDevice
    device, const VkRenderPassCreateInfo2 *pCreateInfo, const
    VkAllocationCallbacks *pAllocator, VkRenderPass *pRenderPass)'.

    Vulkan's own words: the page 'vkCreateRenderPass2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkRenderPassCreateInfo2, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the VkRenderPass,
      as its number, 0 where there is none.
    """
    #  VkResult vkCreateRenderPass2(VkDevice device, const
    #      VkRenderPassCreateInfo2 *pCreateInfo, const VkAllocationCallbacks
    #      *pAllocator, VkRenderPass *pRenderPass)
    self._checkCall('vkCreateRenderPass2', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkRenderPassCreateInfo2')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pRenderPass = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreateRenderPass2',
        device, pCreateInfo[0], pAllocator[0], ctypes.addressof(pRenderPass),
    )
    return result, pRenderPass.value

  @overload(int, object, object)
  def vkCmdBeginRenderPass2(
      self,
      commandBuffer: int,
      pRenderPassBegin: object,
      pSubpassBeginInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBeginRenderPass2(VkCommandBuffer
    commandBuffer, const VkRenderPassBeginInfo *pRenderPassBegin, const
    VkSubpassBeginInfo *pSubpassBeginInfo)'.

    Vulkan's own words: the page 'vkCmdBeginRenderPass2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pRenderPassBegin : object
      Memory Vulkan reads: a VkRenderPassBeginInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    pSubpassBeginInfo : object
      Memory Vulkan reads: a VkSubpassBeginInfo, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdBeginRenderPass2(VkCommandBuffer commandBuffer, const
    #      VkRenderPassBeginInfo *pRenderPassBegin, const VkSubpassBeginInfo
    #      *pSubpassBeginInfo)
    self._checkCall('vkCmdBeginRenderPass2', commandBuffer=commandBuffer)
    pRenderPassBegin = self._readFrom(
        'pRenderPassBegin', pRenderPassBegin, 'VkRenderPassBeginInfo')
    pSubpassBeginInfo = self._readFrom(
        'pSubpassBeginInfo', pSubpassBeginInfo, 'VkSubpassBeginInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdBeginRenderPass2',
        commandBuffer, pRenderPassBegin[0], pSubpassBeginInfo[0],
    )

  @overload(int, object, object)
  def vkCmdNextSubpass2(
      self,
      commandBuffer: int,
      pSubpassBeginInfo: object,
      pSubpassEndInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdNextSubpass2(VkCommandBuffer commandBuffer,
    const VkSubpassBeginInfo *pSubpassBeginInfo, const VkSubpassEndInfo
    *pSubpassEndInfo)'.

    Vulkan's own words: the page 'vkCmdNextSubpass2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pSubpassBeginInfo : object
      Memory Vulkan reads: a VkSubpassBeginInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pSubpassEndInfo : object
      Memory Vulkan reads: a VkSubpassEndInfo, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdNextSubpass2(VkCommandBuffer commandBuffer, const
    #      VkSubpassBeginInfo *pSubpassBeginInfo, const VkSubpassEndInfo
    #      *pSubpassEndInfo)
    self._checkCall('vkCmdNextSubpass2', commandBuffer=commandBuffer)
    pSubpassBeginInfo = self._readFrom(
        'pSubpassBeginInfo', pSubpassBeginInfo, 'VkSubpassBeginInfo')
    pSubpassEndInfo = self._readFrom(
        'pSubpassEndInfo', pSubpassEndInfo, 'VkSubpassEndInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdNextSubpass2',
        commandBuffer, pSubpassBeginInfo[0], pSubpassEndInfo[0],
    )

  @overload(int, object)
  def vkCmdEndRenderPass2(
      self,
      commandBuffer: int,
      pSubpassEndInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdEndRenderPass2(VkCommandBuffer
    commandBuffer, const VkSubpassEndInfo *pSubpassEndInfo)'.

    Vulkan's own words: the page 'vkCmdEndRenderPass2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pSubpassEndInfo : object
      Memory Vulkan reads: a VkSubpassEndInfo, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdEndRenderPass2(VkCommandBuffer commandBuffer, const
    #      VkSubpassEndInfo *pSubpassEndInfo)
    self._checkCall('vkCmdEndRenderPass2', commandBuffer=commandBuffer)
    pSubpassEndInfo = self._readFrom(
        'pSubpassEndInfo', pSubpassEndInfo, 'VkSubpassEndInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdEndRenderPass2',
        commandBuffer, pSubpassEndInfo[0],
    )

  @overload(int, int)
  def vkGetSemaphoreCounterValue(
      self,
      device: int,
      semaphore: int,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkGetSemaphoreCounterValue(VkDevice device,
    VkSemaphore semaphore, uint64_t *pValue)'.

    Vulkan's own words: the page 'vkGetSemaphoreCounterValue.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    semaphore : int
      The handle of a VkSemaphore, as its number.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and what Vulkan writes to 'pValue', a
      whole number.
    """
    #  VkResult vkGetSemaphoreCounterValue(VkDevice device, VkSemaphore
    #      semaphore, uint64_t *pValue)
    self._checkCall(
        'vkGetSemaphoreCounterValue', device=device, semaphore=semaphore)
    pValue = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkGetSemaphoreCounterValue',
        device, semaphore, ctypes.addressof(pValue),
    )
    return result, pValue.value

  @overload(int, object, int)
  def vkWaitSemaphores(
      self,
      device: int,
      pWaitInfo: object,
      timeout: int,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkWaitSemaphores(VkDevice
    device, const VkSemaphoreWaitInfo *pWaitInfo, uint64_t timeout)'.

    Vulkan's own words: the page 'vkWaitSemaphores.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pWaitInfo : object
      Memory Vulkan reads: a VkSemaphoreWaitInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    timeout : int
      Passed on as it is, a uint64_t.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkWaitSemaphores(VkDevice device, const VkSemaphoreWaitInfo
    #      *pWaitInfo, uint64_t timeout)
    self._checkCall('vkWaitSemaphores', device=device)
    pWaitInfo = self._readFrom('pWaitInfo', pWaitInfo, 'VkSemaphoreWaitInfo')
    return self.uglySide.call(
        'ritual_cute_vkWaitSemaphores',
        device, pWaitInfo[0], timeout,
    )

  @overload(int, object)
  def vkSignalSemaphore(self, device: int, pSignalInfo: object) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkSignalSemaphore(VkDevice
    device, const VkSemaphoreSignalInfo *pSignalInfo)'.

    Vulkan's own words: the page 'vkSignalSemaphore.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pSignalInfo : object
      Memory Vulkan reads: a VkSemaphoreSignalInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkSignalSemaphore(VkDevice device, const
    #      VkSemaphoreSignalInfo *pSignalInfo)
    self._checkCall('vkSignalSemaphore', device=device)
    pSignalInfo = self._readFrom(
        'pSignalInfo', pSignalInfo, 'VkSemaphoreSignalInfo')
    return self.uglySide.call(
        'ritual_cute_vkSignalSemaphore',
        device, pSignalInfo[0],
    )

  @overload(int, int, int, int, int, int, int)
  def vkCmdDrawIndirectCount(
      self,
      commandBuffer: int,
      buffer: int,
      offset: int,
      countBuffer: int,
      countBufferOffset: int,
      maxDrawCount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdDrawIndirectCount(VkCommandBuffer
    commandBuffer, VkBuffer buffer, VkDeviceSize offset, VkBuffer
    countBuffer, VkDeviceSize countBufferOffset, uint32_t maxDrawCount,
    uint32_t stride)'.

    Vulkan's own words: the page 'vkCmdDrawIndirectCount.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    buffer : int
      The handle of a VkBuffer, as its number.

    offset : int
      Passed on as it is, a VkDeviceSize.

    countBuffer : int
      The handle of a VkBuffer, as its number.

    countBufferOffset : int
      Passed on as it is, a VkDeviceSize.

    maxDrawCount : int
      Passed on as it is, a uint32_t.

    stride : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDrawIndirectCount(VkCommandBuffer commandBuffer, VkBuffer
    #      buffer, VkDeviceSize offset, VkBuffer countBuffer, VkDeviceSize
    #      countBufferOffset, uint32_t maxDrawCount, uint32_t stride)
    self._checkCall(
        'vkCmdDrawIndirectCount', commandBuffer=commandBuffer,
        buffer=buffer, countBuffer=countBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDrawIndirectCount',
        commandBuffer, buffer, offset, countBuffer, countBufferOffset,
        maxDrawCount, stride,
    )

  @overload(int, int, int, int, int, int, int)
  def vkCmdDrawIndexedIndirectCount(
      self,
      commandBuffer: int,
      buffer: int,
      offset: int,
      countBuffer: int,
      countBufferOffset: int,
      maxDrawCount: int,
      stride: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdDrawIndexedIndirectCount(VkCommandBuffer
    commandBuffer, VkBuffer buffer, VkDeviceSize offset, VkBuffer
    countBuffer, VkDeviceSize countBufferOffset, uint32_t maxDrawCount,
    uint32_t stride)'.

    Vulkan's own words: the page 'vkCmdDrawIndexedIndirectCount.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    buffer : int
      The handle of a VkBuffer, as its number.

    offset : int
      Passed on as it is, a VkDeviceSize.

    countBuffer : int
      The handle of a VkBuffer, as its number.

    countBufferOffset : int
      Passed on as it is, a VkDeviceSize.

    maxDrawCount : int
      Passed on as it is, a uint32_t.

    stride : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdDrawIndexedIndirectCount(VkCommandBuffer commandBuffer,
    #      VkBuffer buffer, VkDeviceSize offset, VkBuffer countBuffer,
    #      VkDeviceSize countBufferOffset, uint32_t maxDrawCount, uint32_t
    #      stride)
    self._checkCall(
        'vkCmdDrawIndexedIndirectCount', commandBuffer=commandBuffer,
        buffer=buffer, countBuffer=countBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdDrawIndexedIndirectCount',
        commandBuffer, buffer, offset, countBuffer, countBufferOffset,
        maxDrawCount, stride,
    )

  @overload(int, object)
  def vkGetBufferOpaqueCaptureAddress(
      self,
      device: int,
      pInfo: object,
  ) -> int:
    """
    Calls Qt's 'uint64_t
    QVulkanDeviceFunctions::vkGetBufferOpaqueCaptureAddress(VkDevice device,
    const VkBufferDeviceAddressInfo *pInfo)'.

    Vulkan's own words: the page 'vkGetBufferOpaqueCaptureAddress.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkBufferDeviceAddressInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The number Vulkan gave back.
    """
    #  uint64_t vkGetBufferOpaqueCaptureAddress(VkDevice device, const
    #      VkBufferDeviceAddressInfo *pInfo)
    self._checkCall('vkGetBufferOpaqueCaptureAddress', device=device)
    pInfo = self._readFrom('pInfo', pInfo, 'VkBufferDeviceAddressInfo')
    return self.uglySide.call(
        'ritual_cute_vkGetBufferOpaqueCaptureAddress',
        device, pInfo[0],
    )

  @overload(int, object)
  def vkGetBufferDeviceAddress(self, device: int, pInfo: object) -> int:
    """
    Calls Qt's 'VkDeviceAddress
    QVulkanDeviceFunctions::vkGetBufferDeviceAddress(VkDevice device, const
    VkBufferDeviceAddressInfo *pInfo)'.

    Vulkan's own words: the page 'vkGetBufferDeviceAddress.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkBufferDeviceAddressInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The address, as the device counts it.
    """
    #  VkDeviceAddress vkGetBufferDeviceAddress(VkDevice device, const
    #      VkBufferDeviceAddressInfo *pInfo)
    self._checkCall('vkGetBufferDeviceAddress', device=device)
    pInfo = self._readFrom('pInfo', pInfo, 'VkBufferDeviceAddressInfo')
    return self.uglySide.call(
        'ritual_cute_vkGetBufferDeviceAddress',
        device, pInfo[0],
    )

  @overload(int, object)
  def vkGetDeviceMemoryOpaqueCaptureAddress(
      self,
      device: int,
      pInfo: object,
  ) -> int:
    """
    Calls Qt's 'uint64_t
    QVulkanDeviceFunctions::vkGetDeviceMemoryOpaqueCaptureAddress(VkDevice
    device, const VkDeviceMemoryOpaqueCaptureAddressInfo *pInfo)'.

    Vulkan's own words: the page 'vkGetDeviceMemoryOpaqueCaptureAddress.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkDeviceMemoryOpaqueCaptureAddressInfo, as bytes
      or a structure of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The number Vulkan gave back.
    """
    #  uint64_t vkGetDeviceMemoryOpaqueCaptureAddress(VkDevice device, const
    #      VkDeviceMemoryOpaqueCaptureAddressInfo *pInfo)
    self._checkCall('vkGetDeviceMemoryOpaqueCaptureAddress', device=device)
    pInfo = self._readFrom(
        'pInfo', pInfo, 'VkDeviceMemoryOpaqueCaptureAddressInfo')
    return self.uglySide.call(
        'ritual_cute_vkGetDeviceMemoryOpaqueCaptureAddress',
        device, pInfo[0],
    )

  @overload(int, object, object)
  def vkGetDeviceBufferMemoryRequirements(
      self,
      device: int,
      pInfo: object,
      pMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetDeviceBufferMemoryRequirements(VkDevice
    device, const VkDeviceBufferMemoryRequirements *pInfo,
    VkMemoryRequirements2 *pMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetDeviceBufferMemoryRequirements.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkDeviceBufferMemoryRequirements, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pMemoryRequirements : object
      Memory Vulkan writes: a VkMemoryRequirements2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetDeviceBufferMemoryRequirements(VkDevice device, const
    #      VkDeviceBufferMemoryRequirements *pInfo, VkMemoryRequirements2
    #      *pMemoryRequirements)
    self._checkCall('vkGetDeviceBufferMemoryRequirements', device=device)
    pInfo = self._readFrom(
        'pInfo', pInfo, 'VkDeviceBufferMemoryRequirements')
    pMemoryRequirements = self._writeTo(
        'pMemoryRequirements', pMemoryRequirements, 'VkMemoryRequirements2')
    self.uglySide.call(
        'ritual_cute_vkGetDeviceBufferMemoryRequirements',
        device, pInfo[0], pMemoryRequirements[0],
    )

  @overload(int, object, object)
  def vkGetDeviceImageMemoryRequirements(
      self,
      device: int,
      pInfo: object,
      pMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetDeviceImageMemoryRequirements(VkDevice
    device, const VkDeviceImageMemoryRequirements *pInfo,
    VkMemoryRequirements2 *pMemoryRequirements)'.

    Vulkan's own words: the page 'vkGetDeviceImageMemoryRequirements.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkDeviceImageMemoryRequirements, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pMemoryRequirements : object
      Memory Vulkan writes: a VkMemoryRequirements2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetDeviceImageMemoryRequirements(VkDevice device, const
    #      VkDeviceImageMemoryRequirements *pInfo, VkMemoryRequirements2
    #      *pMemoryRequirements)
    self._checkCall('vkGetDeviceImageMemoryRequirements', device=device)
    pInfo = self._readFrom('pInfo', pInfo, 'VkDeviceImageMemoryRequirements')
    pMemoryRequirements = self._writeTo(
        'pMemoryRequirements', pMemoryRequirements, 'VkMemoryRequirements2')
    self.uglySide.call(
        'ritual_cute_vkGetDeviceImageMemoryRequirements',
        device, pInfo[0], pMemoryRequirements[0],
    )

  @overload(int, object, object, object)
  def vkGetDeviceImageSparseMemoryRequirements(
      self,
      device: int,
      pInfo: object,
      pSparseMemoryRequirementCount: object,
      pSparseMemoryRequirements: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetDeviceImageSparseMemoryRequirements(VkDevice
    device, const VkDeviceImageMemoryRequirements *pInfo, uint32_t
    *pSparseMemoryRequirementCount, VkSparseImageMemoryRequirements2
    *pSparseMemoryRequirements)'.

    Vulkan's own words: the page
    'vkGetDeviceImageSparseMemoryRequirements.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkDeviceImageMemoryRequirements, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pSparseMemoryRequirementCount : object
      Memory Vulkan writes: a uint32_t, as 'ctypes.c_uint32()', or its
      address as an int. It gets how many of them there are. Where
      'pSparseMemoryRequirements' is given, Vulkan reads here first how many
      fit there.

    pSparseMemoryRequirements : object
      Memory Vulkan writes: as many VkSparseImageMemoryRequirements2 in a row
      as 'pSparseMemoryRequirementCount' says, as an array of 'ctypes' or a
      bytearray, or its address as an int. None asks only how many there are.
    """
    #  void vkGetDeviceImageSparseMemoryRequirements(VkDevice device, const
    #      VkDeviceImageMemoryRequirements *pInfo, uint32_t
    #      *pSparseMemoryRequirementCount, VkSparseImageMemoryRequirements2
    #      *pSparseMemoryRequirements)
    self._checkCall(
        'vkGetDeviceImageSparseMemoryRequirements', device=device)
    pInfo = self._readFrom('pInfo', pInfo, 'VkDeviceImageMemoryRequirements')
    pSparseMemoryRequirementCount = self._writeTo(
        'pSparseMemoryRequirementCount', pSparseMemoryRequirementCount,
        ctypes.c_uint32)
    count = self._countAt(
        pSparseMemoryRequirementCount, pSparseMemoryRequirements)
    pSparseMemoryRequirements = self._writeTo(
        'pSparseMemoryRequirements', pSparseMemoryRequirements,
        'VkSparseImageMemoryRequirements2', count, True)
    self.uglySide.call(
        'ritual_cute_vkGetDeviceImageSparseMemoryRequirements',
        device, pInfo[0], pSparseMemoryRequirementCount[0],
        pSparseMemoryRequirements[0],
    )

  @overload(int, int)
  def vkCmdSetCullMode(self, commandBuffer: int, cullMode: int) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdSetCullMode(VkCommandBuffer
    commandBuffer, VkCullModeFlags cullMode)'.

    Vulkan's own words: the page 'vkCmdSetCullMode.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    cullMode : int
      The bits of VkCullModeFlags, as one whole number.
    """
    #  void vkCmdSetCullMode(VkCommandBuffer commandBuffer, VkCullModeFlags
    #      cullMode)
    self._checkCall('vkCmdSetCullMode', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetCullMode',
        commandBuffer, cullMode,
    )

  @overload(int, int)
  def vkCmdSetFrontFace(self, commandBuffer: int, frontFace: int) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetFrontFace(VkCommandBuffer commandBuffer,
    VkFrontFace frontFace)'.

    Vulkan's own words: the page 'vkCmdSetFrontFace.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    frontFace : int
      The number of a VkFrontFace of Vulkan.
    """
    #  void vkCmdSetFrontFace(VkCommandBuffer commandBuffer, VkFrontFace
    #      frontFace)
    self._checkCall('vkCmdSetFrontFace', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetFrontFace',
        commandBuffer, frontFace,
    )

  @overload(int, int)
  def vkCmdSetPrimitiveTopology(
      self,
      commandBuffer: int,
      primitiveTopology: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetPrimitiveTopology(VkCommandBuffer
    commandBuffer, VkPrimitiveTopology primitiveTopology)'.

    Vulkan's own words: the page 'vkCmdSetPrimitiveTopology.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    primitiveTopology : int
      The number of a VkPrimitiveTopology of Vulkan.
    """
    #  void vkCmdSetPrimitiveTopology(VkCommandBuffer commandBuffer,
    #      VkPrimitiveTopology primitiveTopology)
    self._checkCall('vkCmdSetPrimitiveTopology', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetPrimitiveTopology',
        commandBuffer, primitiveTopology,
    )

  @overload(int, int, object)
  def vkCmdSetViewportWithCount(
      self,
      commandBuffer: int,
      viewportCount: int,
      pViewports: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetViewportWithCount(VkCommandBuffer
    commandBuffer, uint32_t viewportCount, const VkViewport *pViewports)'.

    Vulkan's own words: the page 'vkCmdSetViewportWithCount.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    viewportCount : int
      Passed on as it is, a uint32_t.

    pViewports : object
      Memory Vulkan reads: 'viewportCount' VkViewport in a row, as bytes or
      an array of 'ctypes'; or its address as an int. None where
      'viewportCount' is 0.
    """
    #  void vkCmdSetViewportWithCount(VkCommandBuffer commandBuffer, uint32_t
    #      viewportCount, const VkViewport *pViewports)
    self._checkCall('vkCmdSetViewportWithCount', commandBuffer=commandBuffer)
    pViewports = self._readFrom(
        'pViewports', pViewports, 'VkViewport', viewportCount)
    self.uglySide.call(
        'ritual_cute_vkCmdSetViewportWithCount',
        commandBuffer, viewportCount, pViewports[0],
    )

  @overload(int, int, object)
  def vkCmdSetScissorWithCount(
      self,
      commandBuffer: int,
      scissorCount: int,
      pScissors: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetScissorWithCount(VkCommandBuffer
    commandBuffer, uint32_t scissorCount, const VkRect2D *pScissors)'.

    Vulkan's own words: the page 'vkCmdSetScissorWithCount.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    scissorCount : int
      Passed on as it is, a uint32_t.

    pScissors : object
      Memory Vulkan reads: 'scissorCount' VkRect2D in a row, as bytes or an
      array of 'ctypes'; or its address as an int. None where 'scissorCount'
      is 0.
    """
    #  void vkCmdSetScissorWithCount(VkCommandBuffer commandBuffer, uint32_t
    #      scissorCount, const VkRect2D *pScissors)
    self._checkCall('vkCmdSetScissorWithCount', commandBuffer=commandBuffer)
    pScissors = self._readFrom(
        'pScissors', pScissors, 'VkRect2D', scissorCount)
    self.uglySide.call(
        'ritual_cute_vkCmdSetScissorWithCount',
        commandBuffer, scissorCount, pScissors[0],
    )

  @overload(int, int, int, object, object, object, object)
  def vkCmdBindVertexBuffers2(
      self,
      commandBuffer: int,
      firstBinding: int,
      bindingCount: int,
      pBuffers: object,
      pOffsets: object,
      pSizes: object,
      pStrides: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBindVertexBuffers2(VkCommandBuffer
    commandBuffer, uint32_t firstBinding, uint32_t bindingCount, const
    VkBuffer *pBuffers, const VkDeviceSize *pOffsets, const VkDeviceSize
    *pSizes, const VkDeviceSize *pStrides)'.

    Vulkan's own words: the page 'vkCmdBindVertexBuffers2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    firstBinding : int
      Passed on as it is, a uint32_t.

    bindingCount : int
      Passed on as it is, a uint32_t.

    pBuffers : object
      Memory Vulkan reads: 'bindingCount' VkBuffer in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'bindingCount' is 0.

    pOffsets : object
      Memory Vulkan reads: 'bindingCount' VkDeviceSize in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'bindingCount' is 0.

    pSizes : object
      Memory Vulkan reads: 'bindingCount' VkDeviceSize in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None for none.

    pStrides : object
      Memory Vulkan reads: 'bindingCount' VkDeviceSize in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None for none.
    """
    #  void vkCmdBindVertexBuffers2(VkCommandBuffer commandBuffer, uint32_t
    #      firstBinding, uint32_t bindingCount, const VkBuffer *pBuffers,
    #      const VkDeviceSize *pOffsets, const VkDeviceSize *pSizes, const
    #      VkDeviceSize *pStrides)
    self._checkCall('vkCmdBindVertexBuffers2', commandBuffer=commandBuffer)
    pBuffers = self._readFrom(
        'pBuffers', pBuffers, ctypes.c_uint64, bindingCount)
    pOffsets = self._readFrom(
        'pOffsets', pOffsets, ctypes.c_uint64, bindingCount)
    pSizes = self._readFrom(
        'pSizes', pSizes, ctypes.c_uint64, bindingCount, True)
    pStrides = self._readFrom(
        'pStrides', pStrides, ctypes.c_uint64, bindingCount, True)
    self.uglySide.call(
        'ritual_cute_vkCmdBindVertexBuffers2',
        commandBuffer, firstBinding, bindingCount, pBuffers[0], pOffsets[0],
        pSizes[0], pStrides[0],
    )

  @overload(int, bool)
  def vkCmdSetDepthTestEnable(
      self,
      commandBuffer: int,
      depthTestEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDepthTestEnable(VkCommandBuffer
    commandBuffer, VkBool32 depthTestEnable)'.

    Vulkan's own words: the page 'vkCmdSetDepthTestEnable.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    depthTestEnable : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.
    """
    #  void vkCmdSetDepthTestEnable(VkCommandBuffer commandBuffer, VkBool32
    #      depthTestEnable)
    self._checkCall('vkCmdSetDepthTestEnable', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDepthTestEnable',
        commandBuffer, depthTestEnable,
    )

  @overload(int, bool)
  def vkCmdSetDepthWriteEnable(
      self,
      commandBuffer: int,
      depthWriteEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDepthWriteEnable(VkCommandBuffer
    commandBuffer, VkBool32 depthWriteEnable)'.

    Vulkan's own words: the page 'vkCmdSetDepthWriteEnable.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    depthWriteEnable : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.
    """
    #  void vkCmdSetDepthWriteEnable(VkCommandBuffer commandBuffer, VkBool32
    #      depthWriteEnable)
    self._checkCall('vkCmdSetDepthWriteEnable', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDepthWriteEnable',
        commandBuffer, depthWriteEnable,
    )

  @overload(int, int)
  def vkCmdSetDepthCompareOp(
      self,
      commandBuffer: int,
      depthCompareOp: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDepthCompareOp(VkCommandBuffer
    commandBuffer, VkCompareOp depthCompareOp)'.

    Vulkan's own words: the page 'vkCmdSetDepthCompareOp.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    depthCompareOp : int
      The number of a VkCompareOp of Vulkan.
    """
    #  void vkCmdSetDepthCompareOp(VkCommandBuffer commandBuffer, VkCompareOp
    #      depthCompareOp)
    self._checkCall('vkCmdSetDepthCompareOp', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDepthCompareOp',
        commandBuffer, depthCompareOp,
    )

  @overload(int, bool)
  def vkCmdSetDepthBoundsTestEnable(
      self,
      commandBuffer: int,
      depthBoundsTestEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDepthBoundsTestEnable(VkCommandBuffer
    commandBuffer, VkBool32 depthBoundsTestEnable)'.

    Vulkan's own words: the page 'vkCmdSetDepthBoundsTestEnable.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    depthBoundsTestEnable : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.
    """
    #  void vkCmdSetDepthBoundsTestEnable(VkCommandBuffer commandBuffer,
    #      VkBool32 depthBoundsTestEnable)
    self._checkCall(
        'vkCmdSetDepthBoundsTestEnable', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDepthBoundsTestEnable',
        commandBuffer, depthBoundsTestEnable,
    )

  @overload(int, bool)
  def vkCmdSetStencilTestEnable(
      self,
      commandBuffer: int,
      stencilTestEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetStencilTestEnable(VkCommandBuffer
    commandBuffer, VkBool32 stencilTestEnable)'.

    Vulkan's own words: the page 'vkCmdSetStencilTestEnable.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    stencilTestEnable : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.
    """
    #  void vkCmdSetStencilTestEnable(VkCommandBuffer commandBuffer, VkBool32
    #      stencilTestEnable)
    self._checkCall('vkCmdSetStencilTestEnable', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetStencilTestEnable',
        commandBuffer, stencilTestEnable,
    )

  @overload(int, int, int, int, int, int)
  def vkCmdSetStencilOp(
      self,
      commandBuffer: int,
      faceMask: int,
      failOp: int,
      passOp: int,
      depthFailOp: int,
      compareOp: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetStencilOp(VkCommandBuffer commandBuffer,
    VkStencilFaceFlags faceMask, VkStencilOp failOp, VkStencilOp passOp,
    VkStencilOp depthFailOp, VkCompareOp compareOp)'.

    Vulkan's own words: the page 'vkCmdSetStencilOp.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    faceMask : int
      The bits of VkStencilFaceFlags, as one whole number.

    failOp : int
      The number of a VkStencilOp of Vulkan.

    passOp : int
      The number of a VkStencilOp of Vulkan.

    depthFailOp : int
      The number of a VkStencilOp of Vulkan.

    compareOp : int
      The number of a VkCompareOp of Vulkan.
    """
    #  void vkCmdSetStencilOp(VkCommandBuffer commandBuffer,
    #      VkStencilFaceFlags faceMask, VkStencilOp failOp, VkStencilOp
    #      passOp, VkStencilOp depthFailOp, VkCompareOp compareOp)
    self._checkCall('vkCmdSetStencilOp', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetStencilOp',
        commandBuffer, faceMask, failOp, passOp, depthFailOp, compareOp,
    )

  @overload(int, bool)
  def vkCmdSetRasterizerDiscardEnable(
      self,
      commandBuffer: int,
      rasterizerDiscardEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetRasterizerDiscardEnable(VkCommandBuffer
    commandBuffer, VkBool32 rasterizerDiscardEnable)'.

    Vulkan's own words: the page 'vkCmdSetRasterizerDiscardEnable.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    rasterizerDiscardEnable : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.
    """
    #  void vkCmdSetRasterizerDiscardEnable(VkCommandBuffer commandBuffer,
    #      VkBool32 rasterizerDiscardEnable)
    self._checkCall(
        'vkCmdSetRasterizerDiscardEnable', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetRasterizerDiscardEnable',
        commandBuffer, rasterizerDiscardEnable,
    )

  @overload(int, bool)
  def vkCmdSetDepthBiasEnable(
      self,
      commandBuffer: int,
      depthBiasEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetDepthBiasEnable(VkCommandBuffer
    commandBuffer, VkBool32 depthBiasEnable)'.

    Vulkan's own words: the page 'vkCmdSetDepthBiasEnable.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    depthBiasEnable : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.
    """
    #  void vkCmdSetDepthBiasEnable(VkCommandBuffer commandBuffer, VkBool32
    #      depthBiasEnable)
    self._checkCall('vkCmdSetDepthBiasEnable', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetDepthBiasEnable',
        commandBuffer, depthBiasEnable,
    )

  @overload(int, bool)
  def vkCmdSetPrimitiveRestartEnable(
      self,
      commandBuffer: int,
      primitiveRestartEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetPrimitiveRestartEnable(VkCommandBuffer
    commandBuffer, VkBool32 primitiveRestartEnable)'.

    Vulkan's own words: the page 'vkCmdSetPrimitiveRestartEnable.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    primitiveRestartEnable : bool
      Passed on as 'VK_TRUE' or 'VK_FALSE'.
    """
    #  void vkCmdSetPrimitiveRestartEnable(VkCommandBuffer commandBuffer,
    #      VkBool32 primitiveRestartEnable)
    self._checkCall(
        'vkCmdSetPrimitiveRestartEnable', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetPrimitiveRestartEnable',
        commandBuffer, primitiveRestartEnable,
    )

  @overload(int, object, object)
  def vkCreatePrivateDataSlot(
      self,
      device: int,
      pCreateInfo: object,
      pAllocator: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkCreatePrivateDataSlot(VkDevice device, const
    VkPrivateDataSlotCreateInfo *pCreateInfo, const VkAllocationCallbacks
    *pAllocator, VkPrivateDataSlot *pPrivateDataSlot)'.

    Vulkan's own words: the page 'vkCreatePrivateDataSlot.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCreateInfo : object
      Memory Vulkan reads: a VkPrivateDataSlotCreateInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the handle of the
      VkPrivateDataSlot, as its number, 0 where there is none.
    """
    #  VkResult vkCreatePrivateDataSlot(VkDevice device, const
    #      VkPrivateDataSlotCreateInfo *pCreateInfo, const
    #      VkAllocationCallbacks *pAllocator, VkPrivateDataSlot
    #      *pPrivateDataSlot)
    self._checkCall('vkCreatePrivateDataSlot', device=device)
    pCreateInfo = self._readFrom(
        'pCreateInfo', pCreateInfo, 'VkPrivateDataSlotCreateInfo')
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    pPrivateDataSlot = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkCreatePrivateDataSlot',
        device, pCreateInfo[0], pAllocator[0],
        ctypes.addressof(pPrivateDataSlot),
    )
    return result, pPrivateDataSlot.value

  @overload(int, int, object)
  @overload(int, NoneType, object)
  def vkDestroyPrivateDataSlot(
      self,
      device: int,
      privateDataSlot: Optional[int],
      pAllocator: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkDestroyPrivateDataSlot(VkDevice device,
    VkPrivateDataSlot privateDataSlot, const VkAllocationCallbacks
    *pAllocator)'.

    Vulkan's own words: the page 'vkDestroyPrivateDataSlot.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    privateDataSlot : Optional[int]
      The handle of a VkPrivateDataSlot, as its number; 0 or None for none.

    pAllocator : object
      Memory Vulkan reads: a VkAllocationCallbacks, as bytes or a structure
      of 'ctypes'; or its address as an int. None for none.
    """
    #  void vkDestroyPrivateDataSlot(VkDevice device, VkPrivateDataSlot
    #      privateDataSlot, const VkAllocationCallbacks *pAllocator)
    self._checkCall('vkDestroyPrivateDataSlot', device=device)
    pAllocator = self._readFrom(
        'pAllocator', pAllocator, 'VkAllocationCallbacks', empty=True)
    self.uglySide.call(
        'ritual_cute_vkDestroyPrivateDataSlot',
        device, privateDataSlot or 0, pAllocator[0],
    )

  @overload(int, int, int, int, int)
  def vkSetPrivateData(
      self,
      device: int,
      objectType: int,
      objectHandle: int,
      privateDataSlot: int,
      data: int,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkSetPrivateData(VkDevice
    device, VkObjectType objectType, uint64_t objectHandle, VkPrivateDataSlot
    privateDataSlot, uint64_t data)'.

    Vulkan's own words: the page 'vkSetPrivateData.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    objectType : int
      The number of a VkObjectType of Vulkan.

    objectHandle : int
      Passed on as it is, a uint64_t.

    privateDataSlot : int
      The handle of a VkPrivateDataSlot, as its number.

    data : int
      Passed on as it is, a uint64_t.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkSetPrivateData(VkDevice device, VkObjectType objectType,
    #      uint64_t objectHandle, VkPrivateDataSlot privateDataSlot, uint64_t
    #      data)
    self._checkCall(
        'vkSetPrivateData', device=device, privateDataSlot=privateDataSlot)
    return self.uglySide.call(
        'ritual_cute_vkSetPrivateData',
        device, objectType, objectHandle, privateDataSlot, data,
    )

  @overload(int, int, int, int)
  def vkGetPrivateData(
      self,
      device: int,
      objectType: int,
      objectHandle: int,
      privateDataSlot: int,
  ) -> int:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkGetPrivateData(VkDevice
    device, VkObjectType objectType, uint64_t objectHandle, VkPrivateDataSlot
    privateDataSlot, uint64_t *pData)'.

    Vulkan's own words: the page 'vkGetPrivateData.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    objectType : int
      The number of a VkObjectType of Vulkan.

    objectHandle : int
      Passed on as it is, a uint64_t.

    privateDataSlot : int
      The handle of a VkPrivateDataSlot, as its number.

    Returns
    -------

    int
      What Vulkan writes to 'pData', a whole number.
    """
    #  void vkGetPrivateData(VkDevice device, VkObjectType objectType,
    #      uint64_t objectHandle, VkPrivateDataSlot privateDataSlot, uint64_t
    #      *pData)
    self._checkCall(
        'vkGetPrivateData', device=device, privateDataSlot=privateDataSlot)
    pData = ctypes.c_uint64()
    self.uglySide.call(
        'ritual_cute_vkGetPrivateData',
        device, objectType, objectHandle, privateDataSlot,
        ctypes.addressof(pData),
    )
    return pData.value

  @overload(int, object)
  def vkCmdCopyBuffer2(
      self,
      commandBuffer: int,
      pCopyBufferInfo: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdCopyBuffer2(VkCommandBuffer
    commandBuffer, const VkCopyBufferInfo2 *pCopyBufferInfo)'.

    Vulkan's own words: the page 'vkCmdCopyBuffer2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pCopyBufferInfo : object
      Memory Vulkan reads: a VkCopyBufferInfo2, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdCopyBuffer2(VkCommandBuffer commandBuffer, const
    #      VkCopyBufferInfo2 *pCopyBufferInfo)
    self._checkCall('vkCmdCopyBuffer2', commandBuffer=commandBuffer)
    pCopyBufferInfo = self._readFrom(
        'pCopyBufferInfo', pCopyBufferInfo, 'VkCopyBufferInfo2')
    self.uglySide.call(
        'ritual_cute_vkCmdCopyBuffer2',
        commandBuffer, pCopyBufferInfo[0],
    )

  @overload(int, object)
  def vkCmdCopyImage2(
      self,
      commandBuffer: int,
      pCopyImageInfo: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdCopyImage2(VkCommandBuffer
    commandBuffer, const VkCopyImageInfo2 *pCopyImageInfo)'.

    Vulkan's own words: the page 'vkCmdCopyImage2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pCopyImageInfo : object
      Memory Vulkan reads: a VkCopyImageInfo2, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdCopyImage2(VkCommandBuffer commandBuffer, const
    #      VkCopyImageInfo2 *pCopyImageInfo)
    self._checkCall('vkCmdCopyImage2', commandBuffer=commandBuffer)
    pCopyImageInfo = self._readFrom(
        'pCopyImageInfo', pCopyImageInfo, 'VkCopyImageInfo2')
    self.uglySide.call(
        'ritual_cute_vkCmdCopyImage2',
        commandBuffer, pCopyImageInfo[0],
    )

  @overload(int, object)
  def vkCmdBlitImage2(
      self,
      commandBuffer: int,
      pBlitImageInfo: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdBlitImage2(VkCommandBuffer
    commandBuffer, const VkBlitImageInfo2 *pBlitImageInfo)'.

    Vulkan's own words: the page 'vkCmdBlitImage2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pBlitImageInfo : object
      Memory Vulkan reads: a VkBlitImageInfo2, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdBlitImage2(VkCommandBuffer commandBuffer, const
    #      VkBlitImageInfo2 *pBlitImageInfo)
    self._checkCall('vkCmdBlitImage2', commandBuffer=commandBuffer)
    pBlitImageInfo = self._readFrom(
        'pBlitImageInfo', pBlitImageInfo, 'VkBlitImageInfo2')
    self.uglySide.call(
        'ritual_cute_vkCmdBlitImage2',
        commandBuffer, pBlitImageInfo[0],
    )

  @overload(int, object)
  def vkCmdCopyBufferToImage2(
      self,
      commandBuffer: int,
      pCopyBufferToImageInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdCopyBufferToImage2(VkCommandBuffer
    commandBuffer, const VkCopyBufferToImageInfo2 *pCopyBufferToImageInfo)'.

    Vulkan's own words: the page 'vkCmdCopyBufferToImage2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pCopyBufferToImageInfo : object
      Memory Vulkan reads: a VkCopyBufferToImageInfo2, as bytes or a
      structure of 'ctypes'; or its address as an int.
    """
    #  void vkCmdCopyBufferToImage2(VkCommandBuffer commandBuffer, const
    #      VkCopyBufferToImageInfo2 *pCopyBufferToImageInfo)
    self._checkCall('vkCmdCopyBufferToImage2', commandBuffer=commandBuffer)
    pCopyBufferToImageInfo = self._readFrom(
        'pCopyBufferToImageInfo', pCopyBufferToImageInfo,
        'VkCopyBufferToImageInfo2')
    self.uglySide.call(
        'ritual_cute_vkCmdCopyBufferToImage2',
        commandBuffer, pCopyBufferToImageInfo[0],
    )

  @overload(int, object)
  def vkCmdCopyImageToBuffer2(
      self,
      commandBuffer: int,
      pCopyImageToBufferInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdCopyImageToBuffer2(VkCommandBuffer
    commandBuffer, const VkCopyImageToBufferInfo2 *pCopyImageToBufferInfo)'.

    Vulkan's own words: the page 'vkCmdCopyImageToBuffer2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pCopyImageToBufferInfo : object
      Memory Vulkan reads: a VkCopyImageToBufferInfo2, as bytes or a
      structure of 'ctypes'; or its address as an int.
    """
    #  void vkCmdCopyImageToBuffer2(VkCommandBuffer commandBuffer, const
    #      VkCopyImageToBufferInfo2 *pCopyImageToBufferInfo)
    self._checkCall('vkCmdCopyImageToBuffer2', commandBuffer=commandBuffer)
    pCopyImageToBufferInfo = self._readFrom(
        'pCopyImageToBufferInfo', pCopyImageToBufferInfo,
        'VkCopyImageToBufferInfo2')
    self.uglySide.call(
        'ritual_cute_vkCmdCopyImageToBuffer2',
        commandBuffer, pCopyImageToBufferInfo[0],
    )

  @overload(int, object)
  def vkCmdResolveImage2(
      self,
      commandBuffer: int,
      pResolveImageInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdResolveImage2(VkCommandBuffer commandBuffer,
    const VkResolveImageInfo2 *pResolveImageInfo)'.

    Vulkan's own words: the page 'vkCmdResolveImage2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pResolveImageInfo : object
      Memory Vulkan reads: a VkResolveImageInfo2, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdResolveImage2(VkCommandBuffer commandBuffer, const
    #      VkResolveImageInfo2 *pResolveImageInfo)
    self._checkCall('vkCmdResolveImage2', commandBuffer=commandBuffer)
    pResolveImageInfo = self._readFrom(
        'pResolveImageInfo', pResolveImageInfo, 'VkResolveImageInfo2')
    self.uglySide.call(
        'ritual_cute_vkCmdResolveImage2',
        commandBuffer, pResolveImageInfo[0],
    )

  @overload(int, int, object)
  def vkCmdSetEvent2(
      self,
      commandBuffer: int,
      event: int,
      pDependencyInfo: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdSetEvent2(VkCommandBuffer
    commandBuffer, VkEvent event, const VkDependencyInfo *pDependencyInfo)'.

    Vulkan's own words: the page 'vkCmdSetEvent2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    event : int
      The handle of a VkEvent, as its number.

    pDependencyInfo : object
      Memory Vulkan reads: a VkDependencyInfo, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdSetEvent2(VkCommandBuffer commandBuffer, VkEvent event,
    #      const VkDependencyInfo *pDependencyInfo)
    self._checkCall(
        'vkCmdSetEvent2', commandBuffer=commandBuffer, event=event)
    pDependencyInfo = self._readFrom(
        'pDependencyInfo', pDependencyInfo, 'VkDependencyInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdSetEvent2',
        commandBuffer, event, pDependencyInfo[0],
    )

  @overload(int, int, int)
  def vkCmdResetEvent2(
      self,
      commandBuffer: int,
      event: int,
      stageMask: int,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdResetEvent2(VkCommandBuffer
    commandBuffer, VkEvent event, VkPipelineStageFlags2 stageMask)'.

    Vulkan's own words: the page 'vkCmdResetEvent2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    event : int
      The handle of a VkEvent, as its number.

    stageMask : int
      The bits of VkPipelineStageFlags2, as one whole number.
    """
    #  void vkCmdResetEvent2(VkCommandBuffer commandBuffer, VkEvent event,
    #      VkPipelineStageFlags2 stageMask)
    self._checkCall(
        'vkCmdResetEvent2', commandBuffer=commandBuffer, event=event)
    self.uglySide.call(
        'ritual_cute_vkCmdResetEvent2',
        commandBuffer, event, stageMask,
    )

  @overload(int, int, object, object)
  def vkCmdWaitEvents2(
      self,
      commandBuffer: int,
      eventCount: int,
      pEvents: object,
      pDependencyInfos: object,
  ) -> None:
    """
    Calls Qt's 'void QVulkanDeviceFunctions::vkCmdWaitEvents2(VkCommandBuffer
    commandBuffer, uint32_t eventCount, const VkEvent *pEvents, const
    VkDependencyInfo *pDependencyInfos)'.

    Vulkan's own words: the page 'vkCmdWaitEvents2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    eventCount : int
      Passed on as it is, a uint32_t.

    pEvents : object
      Memory Vulkan reads: 'eventCount' VkEvent in a row, as a list of
      numbers, or as bytes or an array of 'ctypes'; or its address as an int.
      None where 'eventCount' is 0.

    pDependencyInfos : object
      Memory Vulkan reads: 'eventCount' VkDependencyInfo in a row, as bytes
      or an array of 'ctypes'; or its address as an int. None where
      'eventCount' is 0.
    """
    #  void vkCmdWaitEvents2(VkCommandBuffer commandBuffer, uint32_t
    #      eventCount, const VkEvent *pEvents, const VkDependencyInfo
    #      *pDependencyInfos)
    self._checkCall('vkCmdWaitEvents2', commandBuffer=commandBuffer)
    pEvents = self._readFrom('pEvents', pEvents, ctypes.c_uint64, eventCount)
    pDependencyInfos = self._readFrom(
        'pDependencyInfos', pDependencyInfos, 'VkDependencyInfo', eventCount)
    self.uglySide.call(
        'ritual_cute_vkCmdWaitEvents2',
        commandBuffer, eventCount, pEvents[0], pDependencyInfos[0],
    )

  @overload(int, object)
  def vkCmdPipelineBarrier2(
      self,
      commandBuffer: int,
      pDependencyInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPipelineBarrier2(VkCommandBuffer
    commandBuffer, const VkDependencyInfo *pDependencyInfo)'.

    Vulkan's own words: the page 'vkCmdPipelineBarrier2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pDependencyInfo : object
      Memory Vulkan reads: a VkDependencyInfo, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdPipelineBarrier2(VkCommandBuffer commandBuffer, const
    #      VkDependencyInfo *pDependencyInfo)
    self._checkCall('vkCmdPipelineBarrier2', commandBuffer=commandBuffer)
    pDependencyInfo = self._readFrom(
        'pDependencyInfo', pDependencyInfo, 'VkDependencyInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdPipelineBarrier2',
        commandBuffer, pDependencyInfo[0],
    )

  @overload(int, int, object, int)
  @overload(int, int, object, NoneType)
  def vkQueueSubmit2(
      self,
      queue: int,
      submitCount: int,
      pSubmits: object,
      fence: Optional[int],
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkQueueSubmit2(VkQueue
    queue, uint32_t submitCount, const VkSubmitInfo2 *pSubmits, VkFence
    fence)'.

    Vulkan's own words: the page 'vkQueueSubmit2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    queue : int
      The handle of a VkQueue, as its number.

    submitCount : int
      Passed on as it is, a uint32_t.

    pSubmits : object
      Memory Vulkan reads: 'submitCount' VkSubmitInfo2 in a row, as bytes or
      an array of 'ctypes'; or its address as an int. None where
      'submitCount' is 0.

    fence : Optional[int]
      The handle of a VkFence, as its number; 0 or None for none.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkQueueSubmit2(VkQueue queue, uint32_t submitCount, const
    #      VkSubmitInfo2 *pSubmits, VkFence fence)
    self._checkCall('vkQueueSubmit2', queue=queue)
    pSubmits = self._readFrom(
        'pSubmits', pSubmits, 'VkSubmitInfo2', submitCount)
    return self.uglySide.call(
        'ritual_cute_vkQueueSubmit2',
        queue, submitCount, pSubmits[0], fence or 0,
    )

  @overload(int, int, int, int)
  def vkCmdWriteTimestamp2(
      self,
      commandBuffer: int,
      stage: int,
      queryPool: int,
      query: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdWriteTimestamp2(VkCommandBuffer
    commandBuffer, VkPipelineStageFlags2 stage, VkQueryPool queryPool,
    uint32_t query)'.

    Vulkan's own words: the page 'vkCmdWriteTimestamp2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    stage : int
      The bits of VkPipelineStageFlags2, as one whole number.

    queryPool : int
      The handle of a VkQueryPool, as its number.

    query : int
      Passed on as it is, a uint32_t.
    """
    #  void vkCmdWriteTimestamp2(VkCommandBuffer commandBuffer,
    #      VkPipelineStageFlags2 stage, VkQueryPool queryPool, uint32_t
    #      query)
    self._checkCall(
        'vkCmdWriteTimestamp2', commandBuffer=commandBuffer,
        queryPool=queryPool)
    self.uglySide.call(
        'ritual_cute_vkCmdWriteTimestamp2',
        commandBuffer, stage, queryPool, query,
    )

  @overload(int, object)
  def vkCmdBeginRendering(
      self,
      commandBuffer: int,
      pRenderingInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBeginRendering(VkCommandBuffer
    commandBuffer, const VkRenderingInfo *pRenderingInfo)'.

    Vulkan's own words: the page 'vkCmdBeginRendering.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pRenderingInfo : object
      Memory Vulkan reads: a VkRenderingInfo, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdBeginRendering(VkCommandBuffer commandBuffer, const
    #      VkRenderingInfo *pRenderingInfo)
    self._checkCall('vkCmdBeginRendering', commandBuffer=commandBuffer)
    pRenderingInfo = self._readFrom(
        'pRenderingInfo', pRenderingInfo, 'VkRenderingInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdBeginRendering',
        commandBuffer, pRenderingInfo[0],
    )

  @overload(int)
  def vkCmdEndRendering(self, commandBuffer: int) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdEndRendering(VkCommandBuffer
    commandBuffer)'.

    Vulkan's own words: the page 'vkCmdEndRendering.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.
    """
    #  void vkCmdEndRendering(VkCommandBuffer commandBuffer)
    self._checkCall('vkCmdEndRendering', commandBuffer=commandBuffer)
    self.uglySide.call('ritual_cute_vkCmdEndRendering', commandBuffer)

  @overload(int, object, object)
  def vkGetRenderingAreaGranularity(
      self,
      device: int,
      pRenderingAreaInfo: object,
      pGranularity: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetRenderingAreaGranularity(VkDevice device,
    const VkRenderingAreaInfo *pRenderingAreaInfo, VkExtent2D
    *pGranularity)'.

    Vulkan's own words: the page 'vkGetRenderingAreaGranularity.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pRenderingAreaInfo : object
      Memory Vulkan reads: a VkRenderingAreaInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    pGranularity : object
      Memory Vulkan writes: a VkExtent2D, as a structure of 'ctypes' or a
      bytearray, or its address as an int.
    """
    #  void vkGetRenderingAreaGranularity(VkDevice device, const
    #      VkRenderingAreaInfo *pRenderingAreaInfo, VkExtent2D *pGranularity)
    self._checkCall('vkGetRenderingAreaGranularity', device=device)
    pRenderingAreaInfo = self._readFrom(
        'pRenderingAreaInfo', pRenderingAreaInfo, 'VkRenderingAreaInfo')
    pGranularity = self._writeTo('pGranularity', pGranularity, 'VkExtent2D')
    self.uglySide.call(
        'ritual_cute_vkGetRenderingAreaGranularity',
        device, pRenderingAreaInfo[0], pGranularity[0],
    )

  @overload(int, int, int, int, int, object)
  def vkCmdPushDescriptorSet(
      self,
      commandBuffer: int,
      pipelineBindPoint: int,
      layout: int,
      set: int,
      descriptorWriteCount: int,
      pDescriptorWrites: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPushDescriptorSet(VkCommandBuffer
    commandBuffer, VkPipelineBindPoint pipelineBindPoint, VkPipelineLayout
    layout, uint32_t set, uint32_t descriptorWriteCount, const
    VkWriteDescriptorSet *pDescriptorWrites)'.

    Vulkan's own words: the page 'vkCmdPushDescriptorSet.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pipelineBindPoint : int
      The number of a VkPipelineBindPoint of Vulkan.

    layout : int
      The handle of a VkPipelineLayout, as its number.

    set : int
      Passed on as it is, a uint32_t.

    descriptorWriteCount : int
      Passed on as it is, a uint32_t.

    pDescriptorWrites : object
      Memory Vulkan reads: 'descriptorWriteCount' VkWriteDescriptorSet in a
      row, as bytes or an array of 'ctypes'; or its address as an int. None
      where 'descriptorWriteCount' is 0.
    """
    #  void vkCmdPushDescriptorSet(VkCommandBuffer commandBuffer,
    #      VkPipelineBindPoint pipelineBindPoint, VkPipelineLayout layout,
    #      uint32_t set, uint32_t descriptorWriteCount, const
    #      VkWriteDescriptorSet *pDescriptorWrites)
    self._checkCall(
        'vkCmdPushDescriptorSet', commandBuffer=commandBuffer, layout=layout)
    pDescriptorWrites = self._readFrom(
        'pDescriptorWrites', pDescriptorWrites, 'VkWriteDescriptorSet',
        descriptorWriteCount)
    self.uglySide.call(
        'ritual_cute_vkCmdPushDescriptorSet',
        commandBuffer, pipelineBindPoint, layout, set, descriptorWriteCount,
        pDescriptorWrites[0],
    )

  @overload(int, int, int, int, object)
  def vkCmdPushDescriptorSetWithTemplate(
      self,
      commandBuffer: int,
      descriptorUpdateTemplate: int,
      layout: int,
      set: int,
      pData: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPushDescriptorSetWithTemplate(
    VkCommandBuffer commandBuffer, VkDescriptorUpdateTemplate
    descriptorUpdateTemplate, VkPipelineLayout layout, uint32_t set, const
    void *pData)'.

    Vulkan's own words: the page 'vkCmdPushDescriptorSetWithTemplate.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    descriptorUpdateTemplate : int
      The handle of a VkDescriptorUpdateTemplate, as its number.

    layout : int
      The handle of a VkPipelineLayout, as its number.

    set : int
      Passed on as it is, a uint32_t.

    pData : object
      Memory Vulkan reads: as many bytes as it needs; or its address as an
      int.
    """
    #  void vkCmdPushDescriptorSetWithTemplate(VkCommandBuffer commandBuffer,
    #      VkDescriptorUpdateTemplate descriptorUpdateTemplate,
    #      VkPipelineLayout layout, uint32_t set, const void *pData)
    self._checkCall(
        'vkCmdPushDescriptorSetWithTemplate', commandBuffer=commandBuffer,
        descriptorUpdateTemplate=descriptorUpdateTemplate, layout=layout)
    pData = self._readFrom('pData', pData, 'void')
    self.uglySide.call(
        'ritual_cute_vkCmdPushDescriptorSetWithTemplate',
        commandBuffer, descriptorUpdateTemplate, layout, set, pData[0],
    )

  @overload(int, int, int)
  def vkCmdSetLineStipple(
      self,
      commandBuffer: int,
      lineStippleFactor: int,
      lineStipplePattern: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetLineStipple(VkCommandBuffer
    commandBuffer, uint32_t lineStippleFactor, uint16_t lineStipplePattern)'.

    Vulkan's own words: the page 'vkCmdSetLineStipple.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    lineStippleFactor : int
      Passed on as it is, a uint32_t.

    lineStipplePattern : int
      Passed on as it is, a uint16_t.
    """
    #  void vkCmdSetLineStipple(VkCommandBuffer commandBuffer, uint32_t
    #      lineStippleFactor, uint16_t lineStipplePattern)
    self._checkCall('vkCmdSetLineStipple', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdSetLineStipple',
        commandBuffer, lineStippleFactor, lineStipplePattern,
    )

  @overload(int, int, int, int, int)
  @overload(int, NoneType, int, int, int)
  def vkCmdBindIndexBuffer2(
      self,
      commandBuffer: int,
      buffer: Optional[int],
      offset: int,
      size: int,
      indexType: int,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBindIndexBuffer2(VkCommandBuffer
    commandBuffer, VkBuffer buffer, VkDeviceSize offset, VkDeviceSize size,
    VkIndexType indexType)'.

    Vulkan's own words: the page 'vkCmdBindIndexBuffer2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    buffer : Optional[int]
      The handle of a VkBuffer, as its number; 0 or None for none.

    offset : int
      Passed on as it is, a VkDeviceSize.

    size : int
      Passed on as it is, a VkDeviceSize.

    indexType : int
      The number of a VkIndexType of Vulkan.
    """
    #  void vkCmdBindIndexBuffer2(VkCommandBuffer commandBuffer, VkBuffer
    #      buffer, VkDeviceSize offset, VkDeviceSize size, VkIndexType
    #      indexType)
    self._checkCall('vkCmdBindIndexBuffer2', commandBuffer=commandBuffer)
    self.uglySide.call(
        'ritual_cute_vkCmdBindIndexBuffer2',
        commandBuffer, buffer or 0, offset, size, indexType,
    )

  @overload(int, object)
  def vkCopyMemoryToImage(
      self,
      device: int,
      pCopyMemoryToImageInfo: object,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCopyMemoryToImage(VkDevice
    device, const VkCopyMemoryToImageInfo *pCopyMemoryToImageInfo)'.

    Vulkan's own words: the page 'vkCopyMemoryToImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCopyMemoryToImageInfo : object
      Memory Vulkan reads: a VkCopyMemoryToImageInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkCopyMemoryToImage(VkDevice device, const
    #      VkCopyMemoryToImageInfo *pCopyMemoryToImageInfo)
    self._checkCall('vkCopyMemoryToImage', device=device)
    pCopyMemoryToImageInfo = self._readFrom(
        'pCopyMemoryToImageInfo', pCopyMemoryToImageInfo,
        'VkCopyMemoryToImageInfo')
    return self.uglySide.call(
        'ritual_cute_vkCopyMemoryToImage',
        device, pCopyMemoryToImageInfo[0],
    )

  @overload(int, object)
  def vkCopyImageToMemory(
      self,
      device: int,
      pCopyImageToMemoryInfo: object,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCopyImageToMemory(VkDevice
    device, const VkCopyImageToMemoryInfo *pCopyImageToMemoryInfo)'.

    Vulkan's own words: the page 'vkCopyImageToMemory.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCopyImageToMemoryInfo : object
      Memory Vulkan reads: a VkCopyImageToMemoryInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkCopyImageToMemory(VkDevice device, const
    #      VkCopyImageToMemoryInfo *pCopyImageToMemoryInfo)
    self._checkCall('vkCopyImageToMemory', device=device)
    pCopyImageToMemoryInfo = self._readFrom(
        'pCopyImageToMemoryInfo', pCopyImageToMemoryInfo,
        'VkCopyImageToMemoryInfo')
    return self.uglySide.call(
        'ritual_cute_vkCopyImageToMemory',
        device, pCopyImageToMemoryInfo[0],
    )

  @overload(int, object)
  def vkCopyImageToImage(
      self,
      device: int,
      pCopyImageToImageInfo: object,
  ) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkCopyImageToImage(VkDevice
    device, const VkCopyImageToImageInfo *pCopyImageToImageInfo)'.

    Vulkan's own words: the page 'vkCopyImageToImage.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pCopyImageToImageInfo : object
      Memory Vulkan reads: a VkCopyImageToImageInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkCopyImageToImage(VkDevice device, const
    #      VkCopyImageToImageInfo *pCopyImageToImageInfo)
    self._checkCall('vkCopyImageToImage', device=device)
    pCopyImageToImageInfo = self._readFrom(
        'pCopyImageToImageInfo', pCopyImageToImageInfo,
        'VkCopyImageToImageInfo')
    return self.uglySide.call(
        'ritual_cute_vkCopyImageToImage',
        device, pCopyImageToImageInfo[0],
    )

  @overload(int, int, object)
  def vkTransitionImageLayout(
      self,
      device: int,
      transitionCount: int,
      pTransitions: object,
  ) -> int:
    """
    Calls Qt's 'VkResult
    QVulkanDeviceFunctions::vkTransitionImageLayout(VkDevice device, uint32_t
    transitionCount, const VkHostImageLayoutTransitionInfo *pTransitions)'.

    Vulkan's own words: the page 'vkTransitionImageLayout.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    transitionCount : int
      Passed on as it is, a uint32_t.

    pTransitions : object
      Memory Vulkan reads: 'transitionCount' VkHostImageLayoutTransitionInfo
      in a row, as bytes or an array of 'ctypes'; or its address as an int.
      None where 'transitionCount' is 0.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkTransitionImageLayout(VkDevice device, uint32_t
    #      transitionCount, const VkHostImageLayoutTransitionInfo
    #      *pTransitions)
    self._checkCall('vkTransitionImageLayout', device=device)
    pTransitions = self._readFrom(
        'pTransitions', pTransitions, 'VkHostImageLayoutTransitionInfo',
        transitionCount)
    return self.uglySide.call(
        'ritual_cute_vkTransitionImageLayout',
        device, transitionCount, pTransitions[0],
    )

  @overload(int, int, object, object)
  def vkGetImageSubresourceLayout2(
      self,
      device: int,
      image: int,
      pSubresource: object,
      pLayout: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetImageSubresourceLayout2(VkDevice device,
    VkImage image, const VkImageSubresource2 *pSubresource,
    VkSubresourceLayout2 *pLayout)'.

    Vulkan's own words: the page 'vkGetImageSubresourceLayout2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    image : int
      The handle of a VkImage, as its number.

    pSubresource : object
      Memory Vulkan reads: a VkImageSubresource2, as bytes or a structure of
      'ctypes'; or its address as an int.

    pLayout : object
      Memory Vulkan writes: a VkSubresourceLayout2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetImageSubresourceLayout2(VkDevice device, VkImage image,
    #      const VkImageSubresource2 *pSubresource, VkSubresourceLayout2
    #      *pLayout)
    self._checkCall(
        'vkGetImageSubresourceLayout2', device=device, image=image)
    pSubresource = self._readFrom(
        'pSubresource', pSubresource, 'VkImageSubresource2')
    pLayout = self._writeTo('pLayout', pLayout, 'VkSubresourceLayout2')
    self.uglySide.call(
        'ritual_cute_vkGetImageSubresourceLayout2',
        device, image, pSubresource[0], pLayout[0],
    )

  @overload(int, object, object)
  def vkGetDeviceImageSubresourceLayout(
      self,
      device: int,
      pInfo: object,
      pLayout: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkGetDeviceImageSubresourceLayout(VkDevice
    device, const VkDeviceImageSubresourceInfo *pInfo, VkSubresourceLayout2
    *pLayout)'.

    Vulkan's own words: the page 'vkGetDeviceImageSubresourceLayout.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pInfo : object
      Memory Vulkan reads: a VkDeviceImageSubresourceInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.

    pLayout : object
      Memory Vulkan writes: a VkSubresourceLayout2, as a structure of
      'ctypes' or a bytearray, or its address as an int.
    """
    #  void vkGetDeviceImageSubresourceLayout(VkDevice device, const
    #      VkDeviceImageSubresourceInfo *pInfo, VkSubresourceLayout2
    #      *pLayout)
    self._checkCall('vkGetDeviceImageSubresourceLayout', device=device)
    pInfo = self._readFrom('pInfo', pInfo, 'VkDeviceImageSubresourceInfo')
    pLayout = self._writeTo('pLayout', pLayout, 'VkSubresourceLayout2')
    self.uglySide.call(
        'ritual_cute_vkGetDeviceImageSubresourceLayout',
        device, pInfo[0], pLayout[0],
    )

  @overload(int, object)
  def vkMapMemory2(
      self,
      device: int,
      pMemoryMapInfo: object,
  ) -> Tuple[int, int]:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkMapMemory2(VkDevice
    device, const VkMemoryMapInfo *pMemoryMapInfo, void **ppData)'.

    Vulkan's own words: the page 'vkMapMemory2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pMemoryMapInfo : object
      Memory Vulkan reads: a VkMemoryMapInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    Returns
    -------

    Tuple[int, int]
      The VkResult, 0 for 'VK_SUCCESS'; and the address the memory is at, 0
      where there is none.
    """
    #  VkResult vkMapMemory2(VkDevice device, const VkMemoryMapInfo
    #      *pMemoryMapInfo, void **ppData)
    self._checkCall('vkMapMemory2', device=device)
    pMemoryMapInfo = self._readFrom(
        'pMemoryMapInfo', pMemoryMapInfo, 'VkMemoryMapInfo')
    ppData = ctypes.c_uint64()
    result = self.uglySide.call(
        'ritual_cute_vkMapMemory2',
        device, pMemoryMapInfo[0], ctypes.addressof(ppData),
    )
    return result, ppData.value

  @overload(int, object)
  def vkUnmapMemory2(self, device: int, pMemoryUnmapInfo: object) -> int:
    """
    Calls Qt's 'VkResult QVulkanDeviceFunctions::vkUnmapMemory2(VkDevice
    device, const VkMemoryUnmapInfo *pMemoryUnmapInfo)'.

    Vulkan's own words: the page 'vkUnmapMemory2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    device : int
      The handle of a VkDevice, as its number.

    pMemoryUnmapInfo : object
      Memory Vulkan reads: a VkMemoryUnmapInfo, as bytes or a structure of
      'ctypes'; or its address as an int.

    Returns
    -------

    int
      The VkResult, 0 for 'VK_SUCCESS'.
    """
    #  VkResult vkUnmapMemory2(VkDevice device, const VkMemoryUnmapInfo
    #      *pMemoryUnmapInfo)
    self._checkCall('vkUnmapMemory2', device=device)
    pMemoryUnmapInfo = self._readFrom(
        'pMemoryUnmapInfo', pMemoryUnmapInfo, 'VkMemoryUnmapInfo')
    return self.uglySide.call(
        'ritual_cute_vkUnmapMemory2',
        device, pMemoryUnmapInfo[0],
    )

  @overload(int, object)
  def vkCmdBindDescriptorSets2(
      self,
      commandBuffer: int,
      pBindDescriptorSetsInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdBindDescriptorSets2(VkCommandBuffer
    commandBuffer, const VkBindDescriptorSetsInfo *pBindDescriptorSetsInfo)'.

    Vulkan's own words: the page 'vkCmdBindDescriptorSets2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pBindDescriptorSetsInfo : object
      Memory Vulkan reads: a VkBindDescriptorSetsInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.
    """
    #  void vkCmdBindDescriptorSets2(VkCommandBuffer commandBuffer, const
    #      VkBindDescriptorSetsInfo *pBindDescriptorSetsInfo)
    self._checkCall('vkCmdBindDescriptorSets2', commandBuffer=commandBuffer)
    pBindDescriptorSetsInfo = self._readFrom(
        'pBindDescriptorSetsInfo', pBindDescriptorSetsInfo,
        'VkBindDescriptorSetsInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdBindDescriptorSets2',
        commandBuffer, pBindDescriptorSetsInfo[0],
    )

  @overload(int, object)
  def vkCmdPushConstants2(
      self,
      commandBuffer: int,
      pPushConstantsInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPushConstants2(VkCommandBuffer
    commandBuffer, const VkPushConstantsInfo *pPushConstantsInfo)'.

    Vulkan's own words: the page 'vkCmdPushConstants2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pPushConstantsInfo : object
      Memory Vulkan reads: a VkPushConstantsInfo, as bytes or a structure of
      'ctypes'; or its address as an int.
    """
    #  void vkCmdPushConstants2(VkCommandBuffer commandBuffer, const
    #      VkPushConstantsInfo *pPushConstantsInfo)
    self._checkCall('vkCmdPushConstants2', commandBuffer=commandBuffer)
    pPushConstantsInfo = self._readFrom(
        'pPushConstantsInfo', pPushConstantsInfo, 'VkPushConstantsInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdPushConstants2',
        commandBuffer, pPushConstantsInfo[0],
    )

  @overload(int, object)
  def vkCmdPushDescriptorSet2(
      self,
      commandBuffer: int,
      pPushDescriptorSetInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPushDescriptorSet2(VkCommandBuffer
    commandBuffer, const VkPushDescriptorSetInfo *pPushDescriptorSetInfo)'.

    Vulkan's own words: the page 'vkCmdPushDescriptorSet2.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pPushDescriptorSetInfo : object
      Memory Vulkan reads: a VkPushDescriptorSetInfo, as bytes or a structure
      of 'ctypes'; or its address as an int.
    """
    #  void vkCmdPushDescriptorSet2(VkCommandBuffer commandBuffer, const
    #      VkPushDescriptorSetInfo *pPushDescriptorSetInfo)
    self._checkCall('vkCmdPushDescriptorSet2', commandBuffer=commandBuffer)
    pPushDescriptorSetInfo = self._readFrom(
        'pPushDescriptorSetInfo', pPushDescriptorSetInfo,
        'VkPushDescriptorSetInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdPushDescriptorSet2',
        commandBuffer, pPushDescriptorSetInfo[0],
    )

  @overload(int, object)
  def vkCmdPushDescriptorSetWithTemplate2(
      self,
      commandBuffer: int,
      pPushDescriptorSetWithTemplateInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdPushDescriptorSetWithTemplate2(
    VkCommandBuffer commandBuffer, const VkPushDescriptorSetWithTemplateInfo
    *pPushDescriptorSetWithTemplateInfo)'.

    Vulkan's own words: the page 'vkCmdPushDescriptorSetWithTemplate2.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pPushDescriptorSetWithTemplateInfo : object
      Memory Vulkan reads: a VkPushDescriptorSetWithTemplateInfo, as bytes or
      a structure of 'ctypes'; or its address as an int.
    """
    #  void vkCmdPushDescriptorSetWithTemplate2(VkCommandBuffer
    #      commandBuffer, const VkPushDescriptorSetWithTemplateInfo
    #      *pPushDescriptorSetWithTemplateInfo)
    self._checkCall(
        'vkCmdPushDescriptorSetWithTemplate2', commandBuffer=commandBuffer)
    pPushDescriptorSetWithTemplateInfo = self._readFrom(
        'pPushDescriptorSetWithTemplateInfo',
        pPushDescriptorSetWithTemplateInfo,
        'VkPushDescriptorSetWithTemplateInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdPushDescriptorSetWithTemplate2',
        commandBuffer, pPushDescriptorSetWithTemplateInfo[0],
    )

  @overload(int, object)
  def vkCmdSetRenderingAttachmentLocations(
      self,
      commandBuffer: int,
      pLocationInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetRenderingAttachmentLocations(
    VkCommandBuffer commandBuffer, const VkRenderingAttachmentLocationInfo
    *pLocationInfo)'.

    Vulkan's own words: the page 'vkCmdSetRenderingAttachmentLocations.html'
    of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pLocationInfo : object
      Memory Vulkan reads: a VkRenderingAttachmentLocationInfo, as bytes or a
      structure of 'ctypes'; or its address as an int.
    """
    #  void vkCmdSetRenderingAttachmentLocations(VkCommandBuffer
    #      commandBuffer, const VkRenderingAttachmentLocationInfo
    #      *pLocationInfo)
    self._checkCall(
        'vkCmdSetRenderingAttachmentLocations', commandBuffer=commandBuffer)
    pLocationInfo = self._readFrom(
        'pLocationInfo', pLocationInfo, 'VkRenderingAttachmentLocationInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdSetRenderingAttachmentLocations',
        commandBuffer, pLocationInfo[0],
    )

  @overload(int, object)
  def vkCmdSetRenderingInputAttachmentIndices(
      self,
      commandBuffer: int,
      pInputAttachmentIndexInfo: object,
  ) -> None:
    """
    Calls Qt's 'void
    QVulkanDeviceFunctions::vkCmdSetRenderingInputAttachmentIndices(
    VkCommandBuffer commandBuffer, const VkRenderingInputAttachmentIndexInfo
    *pInputAttachmentIndexInfo)'.

    Vulkan's own words: the page
    'vkCmdSetRenderingInputAttachmentIndices.html' of
    https://registry.khronos.org/vulkan/specs/latest/man/html/

    Parameters
    ----------

    commandBuffer : int
      The handle of a VkCommandBuffer, as its number.

    pInputAttachmentIndexInfo : object
      Memory Vulkan reads: a VkRenderingInputAttachmentIndexInfo, as bytes or
      a structure of 'ctypes'; or its address as an int.
    """
    #  void vkCmdSetRenderingInputAttachmentIndices(VkCommandBuffer
    #      commandBuffer, const VkRenderingInputAttachmentIndexInfo
    #      *pInputAttachmentIndexInfo)
    self._checkCall(
        'vkCmdSetRenderingInputAttachmentIndices',
        commandBuffer=commandBuffer)
    pInputAttachmentIndexInfo = self._readFrom(
        'pInputAttachmentIndexInfo', pInputAttachmentIndexInfo,
        'VkRenderingInputAttachmentIndexInfo')
    self.uglySide.call(
        'ritual_cute_vkCmdSetRenderingInputAttachmentIndices',
        commandBuffer, pInputAttachmentIndexInfo[0],
    )
