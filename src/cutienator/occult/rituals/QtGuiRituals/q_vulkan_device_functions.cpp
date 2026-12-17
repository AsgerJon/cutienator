//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt: the rituals of QVulkanDeviceFunctions,
//  one for each function of Vulkan it declares. An eldritch class: a program
//  cannot make one, and 'QVulkanInstance.deviceFunctions(device)' gives one.
//  A handle of Vulkan comes as its number, as an address or of 64 bits; a
//  struct or an array by the address of the memory Python has for it.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(vulkan)
#if __has_include(<vulkan/vulkan.h>)
#include <QtGui/qvulkanfunctions.h>
#include <QtGui/qvulkaninstance.h>
#include <type_traits>

namespace {

//  The handle a number stands for. Vulkan declares a handle as a pointer,
//  or, on a machine of 32 bits, most of them as a number of 64.
template <typename Handle>
Handle toHandle(unsigned long long number) {
  if constexpr (std::is_pointer_v<Handle>)
    return reinterpret_cast<Handle>(static_cast<quintptr>(number));
  else
    return static_cast<Handle>(number);
}

}  // namespace

#if VK_VERSION_1_0

//  void vkDestroyDevice(VkDevice device, const VkAllocationCallbacks
//      *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyDevice(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyDevice(toHandle<VkDevice>(device), pAllocator);
}

//  void vkGetDeviceQueue(VkDevice device, uint32_t queueFamilyIndex,
//      uint32_t queueIndex, VkQueue *pQueue)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceQueue(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int queueFamilyIndex,
    unsigned int queueIndex,
    VkQueue *pQueue) {
  self->vkGetDeviceQueue(
      toHandle<VkDevice>(device), queueFamilyIndex, queueIndex, pQueue);
}

//  VkResult vkQueueSubmit(VkQueue queue, uint32_t submitCount, const
//      VkSubmitInfo *pSubmits, VkFence fence)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkQueueSubmit(
    QVulkanDeviceFunctions *self,
    unsigned long long queue,
    unsigned int submitCount,
    const VkSubmitInfo *pSubmits,
    unsigned long long fence) {
  return static_cast<int>(self->vkQueueSubmit(
      toHandle<VkQueue>(queue), submitCount, pSubmits,
      toHandle<VkFence>(fence)));
}

//  VkResult vkQueueWaitIdle(VkQueue queue)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkQueueWaitIdle(
    QVulkanDeviceFunctions *self,
    unsigned long long queue) {
  return static_cast<int>(self->vkQueueWaitIdle(toHandle<VkQueue>(queue)));
}

//  VkResult vkDeviceWaitIdle(VkDevice device)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkDeviceWaitIdle(
    QVulkanDeviceFunctions *self,
    unsigned long long device) {
  return static_cast<int>(self->vkDeviceWaitIdle(
      toHandle<VkDevice>(device)));
}

//  VkResult vkAllocateMemory(VkDevice device, const VkMemoryAllocateInfo
//      *pAllocateInfo, const VkAllocationCallbacks *pAllocator,
//      VkDeviceMemory *pMemory)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkAllocateMemory(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkMemoryAllocateInfo *pAllocateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkDeviceMemory *pMemory) {
  return static_cast<int>(self->vkAllocateMemory(
      toHandle<VkDevice>(device), pAllocateInfo, pAllocator, pMemory));
}

//  void vkFreeMemory(VkDevice device, VkDeviceMemory memory, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkFreeMemory(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long memory,
    const VkAllocationCallbacks *pAllocator) {
  self->vkFreeMemory(
      toHandle<VkDevice>(device), toHandle<VkDeviceMemory>(memory),
      pAllocator);
}

//  VkResult vkMapMemory(VkDevice device, VkDeviceMemory memory, VkDeviceSize
//      offset, VkDeviceSize size, VkMemoryMapFlags flags, void **ppData)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkMapMemory(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long memory,
    unsigned long long offset,
    unsigned long long size,
    unsigned int flags,
    void **ppData) {
  return static_cast<int>(self->vkMapMemory(
      toHandle<VkDevice>(device), toHandle<VkDeviceMemory>(memory),
      offset, size, flags, ppData));
}

//  void vkUnmapMemory(VkDevice device, VkDeviceMemory memory)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkUnmapMemory(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long memory) {
  self->vkUnmapMemory(
      toHandle<VkDevice>(device), toHandle<VkDeviceMemory>(memory));
}

//  VkResult vkFlushMappedMemoryRanges(VkDevice device, uint32_t
//      memoryRangeCount, const VkMappedMemoryRange *pMemoryRanges)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkFlushMappedMemoryRanges(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int memoryRangeCount,
    const VkMappedMemoryRange *pMemoryRanges) {
  return static_cast<int>(self->vkFlushMappedMemoryRanges(
      toHandle<VkDevice>(device), memoryRangeCount, pMemoryRanges));
}

//  VkResult vkInvalidateMappedMemoryRanges(VkDevice device, uint32_t
//      memoryRangeCount, const VkMappedMemoryRange *pMemoryRanges)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkInvalidateMappedMemoryRanges(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int memoryRangeCount,
    const VkMappedMemoryRange *pMemoryRanges) {
  return static_cast<int>(self->vkInvalidateMappedMemoryRanges(
      toHandle<VkDevice>(device), memoryRangeCount, pMemoryRanges));
}

//  void vkGetDeviceMemoryCommitment(VkDevice device, VkDeviceMemory memory,
//      VkDeviceSize *pCommittedMemoryInBytes)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceMemoryCommitment(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long memory,
    VkDeviceSize *pCommittedMemoryInBytes) {
  self->vkGetDeviceMemoryCommitment(
      toHandle<VkDevice>(device), toHandle<VkDeviceMemory>(memory),
      pCommittedMemoryInBytes);
}

//  void vkGetBufferMemoryRequirements(VkDevice device, VkBuffer buffer,
//      VkMemoryRequirements *pMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetBufferMemoryRequirements(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long buffer,
    VkMemoryRequirements *pMemoryRequirements) {
  self->vkGetBufferMemoryRequirements(
      toHandle<VkDevice>(device), toHandle<VkBuffer>(buffer),
      pMemoryRequirements);
}

//  VkResult vkBindBufferMemory(VkDevice device, VkBuffer buffer,
//      VkDeviceMemory memory, VkDeviceSize memoryOffset)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkBindBufferMemory(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long buffer,
    unsigned long long memory,
    unsigned long long memoryOffset) {
  return static_cast<int>(self->vkBindBufferMemory(
      toHandle<VkDevice>(device), toHandle<VkBuffer>(buffer),
      toHandle<VkDeviceMemory>(memory), memoryOffset));
}

//  void vkGetImageMemoryRequirements(VkDevice device, VkImage image,
//      VkMemoryRequirements *pMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetImageMemoryRequirements(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long image,
    VkMemoryRequirements *pMemoryRequirements) {
  self->vkGetImageMemoryRequirements(
      toHandle<VkDevice>(device), toHandle<VkImage>(image),
      pMemoryRequirements);
}

//  VkResult vkBindImageMemory(VkDevice device, VkImage image, VkDeviceMemory
//      memory, VkDeviceSize memoryOffset)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkBindImageMemory(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long image,
    unsigned long long memory,
    unsigned long long memoryOffset) {
  return static_cast<int>(self->vkBindImageMemory(
      toHandle<VkDevice>(device), toHandle<VkImage>(image),
      toHandle<VkDeviceMemory>(memory), memoryOffset));
}

//  void vkGetImageSparseMemoryRequirements(VkDevice device, VkImage image,
//      uint32_t *pSparseMemoryRequirementCount,
//      VkSparseImageMemoryRequirements *pSparseMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetImageSparseMemoryRequirements(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long image,
    uint32_t *pSparseMemoryRequirementCount,
    VkSparseImageMemoryRequirements *pSparseMemoryRequirements) {
  self->vkGetImageSparseMemoryRequirements(
      toHandle<VkDevice>(device), toHandle<VkImage>(image),
      pSparseMemoryRequirementCount, pSparseMemoryRequirements);
}

//  VkResult vkQueueBindSparse(VkQueue queue, uint32_t bindInfoCount, const
//      VkBindSparseInfo *pBindInfo, VkFence fence)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkQueueBindSparse(
    QVulkanDeviceFunctions *self,
    unsigned long long queue,
    unsigned int bindInfoCount,
    const VkBindSparseInfo *pBindInfo,
    unsigned long long fence) {
  return static_cast<int>(self->vkQueueBindSparse(
      toHandle<VkQueue>(queue), bindInfoCount, pBindInfo,
      toHandle<VkFence>(fence)));
}

//  VkResult vkCreateFence(VkDevice device, const VkFenceCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkFence
//      *pFence)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateFence(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkFenceCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkFence *pFence) {
  return static_cast<int>(self->vkCreateFence(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pFence));
}

//  void vkDestroyFence(VkDevice device, VkFence fence, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyFence(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long fence,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyFence(
      toHandle<VkDevice>(device), toHandle<VkFence>(fence), pAllocator);
}

//  VkResult vkResetFences(VkDevice device, uint32_t fenceCount, const
//      VkFence *pFences)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkResetFences(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int fenceCount,
    const VkFence *pFences) {
  return static_cast<int>(self->vkResetFences(
      toHandle<VkDevice>(device), fenceCount, pFences));
}

//  VkResult vkGetFenceStatus(VkDevice device, VkFence fence)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetFenceStatus(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long fence) {
  return static_cast<int>(self->vkGetFenceStatus(
      toHandle<VkDevice>(device), toHandle<VkFence>(fence)));
}

//  VkResult vkWaitForFences(VkDevice device, uint32_t fenceCount, const
//      VkFence *pFences, VkBool32 waitAll, uint64_t timeout)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkWaitForFences(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int fenceCount,
    const VkFence *pFences,
    bool waitAll,
    unsigned long long timeout) {
  return static_cast<int>(self->vkWaitForFences(
      toHandle<VkDevice>(device), fenceCount, pFences,
      waitAll ? VK_TRUE : VK_FALSE, timeout));
}

//  VkResult vkCreateSemaphore(VkDevice device, const VkSemaphoreCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkSemaphore
//      *pSemaphore)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateSemaphore(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkSemaphoreCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkSemaphore *pSemaphore) {
  return static_cast<int>(self->vkCreateSemaphore(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pSemaphore));
}

//  void vkDestroySemaphore(VkDevice device, VkSemaphore semaphore, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroySemaphore(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long semaphore,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroySemaphore(
      toHandle<VkDevice>(device), toHandle<VkSemaphore>(semaphore),
      pAllocator);
}

//  VkResult vkCreateEvent(VkDevice device, const VkEventCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkEvent
//      *pEvent)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateEvent(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkEventCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkEvent *pEvent) {
  return static_cast<int>(self->vkCreateEvent(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pEvent));
}

//  void vkDestroyEvent(VkDevice device, VkEvent event, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyEvent(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long event,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyEvent(
      toHandle<VkDevice>(device), toHandle<VkEvent>(event), pAllocator);
}

//  VkResult vkGetEventStatus(VkDevice device, VkEvent event)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetEventStatus(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long event) {
  return static_cast<int>(self->vkGetEventStatus(
      toHandle<VkDevice>(device), toHandle<VkEvent>(event)));
}

//  VkResult vkSetEvent(VkDevice device, VkEvent event)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkSetEvent(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long event) {
  return static_cast<int>(self->vkSetEvent(
      toHandle<VkDevice>(device), toHandle<VkEvent>(event)));
}

//  VkResult vkResetEvent(VkDevice device, VkEvent event)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkResetEvent(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long event) {
  return static_cast<int>(self->vkResetEvent(
      toHandle<VkDevice>(device), toHandle<VkEvent>(event)));
}

//  VkResult vkCreateQueryPool(VkDevice device, const VkQueryPoolCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkQueryPool
//      *pQueryPool)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateQueryPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkQueryPoolCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkQueryPool *pQueryPool) {
  return static_cast<int>(self->vkCreateQueryPool(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pQueryPool));
}

//  void vkDestroyQueryPool(VkDevice device, VkQueryPool queryPool, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyQueryPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long queryPool,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyQueryPool(
      toHandle<VkDevice>(device), toHandle<VkQueryPool>(queryPool),
      pAllocator);
}

//  VkResult vkGetQueryPoolResults(VkDevice device, VkQueryPool queryPool,
//      uint32_t firstQuery, uint32_t queryCount, size_t dataSize, void
//      *pData, VkDeviceSize stride, VkQueryResultFlags flags)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetQueryPoolResults(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long queryPool,
    unsigned int firstQuery,
    unsigned int queryCount,
    size_t dataSize,
    void *pData,
    unsigned long long stride,
    unsigned int flags) {
  return static_cast<int>(self->vkGetQueryPoolResults(
      toHandle<VkDevice>(device), toHandle<VkQueryPool>(queryPool),
      firstQuery, queryCount, dataSize, pData, stride, flags));
}

//  VkResult vkCreateBuffer(VkDevice device, const VkBufferCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkBuffer
//      *pBuffer)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkBufferCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkBuffer *pBuffer) {
  return static_cast<int>(self->vkCreateBuffer(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pBuffer));
}

//  void vkDestroyBuffer(VkDevice device, VkBuffer buffer, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long buffer,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyBuffer(
      toHandle<VkDevice>(device), toHandle<VkBuffer>(buffer), pAllocator);
}

//  VkResult vkCreateBufferView(VkDevice device, const VkBufferViewCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkBufferView
//      *pView)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateBufferView(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkBufferViewCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkBufferView *pView) {
  return static_cast<int>(self->vkCreateBufferView(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pView));
}

//  void vkDestroyBufferView(VkDevice device, VkBufferView bufferView, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyBufferView(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long bufferView,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyBufferView(
      toHandle<VkDevice>(device), toHandle<VkBufferView>(bufferView),
      pAllocator);
}

//  VkResult vkCreateImage(VkDevice device, const VkImageCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkImage
//      *pImage)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateImage(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkImageCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkImage *pImage) {
  return static_cast<int>(self->vkCreateImage(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pImage));
}

//  void vkDestroyImage(VkDevice device, VkImage image, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyImage(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long image,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyImage(
      toHandle<VkDevice>(device), toHandle<VkImage>(image), pAllocator);
}

//  void vkGetImageSubresourceLayout(VkDevice device, VkImage image, const
//      VkImageSubresource *pSubresource, VkSubresourceLayout *pLayout)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetImageSubresourceLayout(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long image,
    const VkImageSubresource *pSubresource,
    VkSubresourceLayout *pLayout) {
  self->vkGetImageSubresourceLayout(
      toHandle<VkDevice>(device), toHandle<VkImage>(image), pSubresource,
      pLayout);
}

//  VkResult vkCreateImageView(VkDevice device, const VkImageViewCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkImageView
//      *pView)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateImageView(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkImageViewCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkImageView *pView) {
  return static_cast<int>(self->vkCreateImageView(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pView));
}

//  void vkDestroyImageView(VkDevice device, VkImageView imageView, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyImageView(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long imageView,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyImageView(
      toHandle<VkDevice>(device), toHandle<VkImageView>(imageView),
      pAllocator);
}

//  VkResult vkCreateShaderModule(VkDevice device, const
//      VkShaderModuleCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkShaderModule *pShaderModule)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateShaderModule(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkShaderModuleCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkShaderModule *pShaderModule) {
  return static_cast<int>(self->vkCreateShaderModule(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pShaderModule));
}

//  void vkDestroyShaderModule(VkDevice device, VkShaderModule shaderModule,
//      const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyShaderModule(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long shaderModule,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyShaderModule(
      toHandle<VkDevice>(device), toHandle<VkShaderModule>(shaderModule),
      pAllocator);
}

//  VkResult vkCreatePipelineCache(VkDevice device, const
//      VkPipelineCacheCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkPipelineCache *pPipelineCache)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreatePipelineCache(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkPipelineCacheCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkPipelineCache *pPipelineCache) {
  return static_cast<int>(self->vkCreatePipelineCache(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pPipelineCache));
}

//  void vkDestroyPipelineCache(VkDevice device, VkPipelineCache
//      pipelineCache, const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyPipelineCache(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long pipelineCache,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyPipelineCache(
      toHandle<VkDevice>(device),
      toHandle<VkPipelineCache>(pipelineCache), pAllocator);
}

//  VkResult vkGetPipelineCacheData(VkDevice device, VkPipelineCache
//      pipelineCache, size_t *pDataSize, void *pData)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetPipelineCacheData(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long pipelineCache,
    size_t *pDataSize,
    void *pData) {
  return static_cast<int>(self->vkGetPipelineCacheData(
      toHandle<VkDevice>(device),
      toHandle<VkPipelineCache>(pipelineCache), pDataSize, pData));
}

//  VkResult vkMergePipelineCaches(VkDevice device, VkPipelineCache dstCache,
//      uint32_t srcCacheCount, const VkPipelineCache *pSrcCaches)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkMergePipelineCaches(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long dstCache,
    unsigned int srcCacheCount,
    const VkPipelineCache *pSrcCaches) {
  return static_cast<int>(self->vkMergePipelineCaches(
      toHandle<VkDevice>(device), toHandle<VkPipelineCache>(dstCache),
      srcCacheCount, pSrcCaches));
}

//  VkResult vkCreateGraphicsPipelines(VkDevice device, VkPipelineCache
//      pipelineCache, uint32_t createInfoCount, const
//      VkGraphicsPipelineCreateInfo *pCreateInfos, const
//      VkAllocationCallbacks *pAllocator, VkPipeline *pPipelines)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateGraphicsPipelines(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long pipelineCache,
    unsigned int createInfoCount,
    const VkGraphicsPipelineCreateInfo *pCreateInfos,
    const VkAllocationCallbacks *pAllocator,
    VkPipeline *pPipelines) {
  return static_cast<int>(self->vkCreateGraphicsPipelines(
      toHandle<VkDevice>(device),
      toHandle<VkPipelineCache>(pipelineCache), createInfoCount,
      pCreateInfos, pAllocator, pPipelines));
}

//  VkResult vkCreateComputePipelines(VkDevice device, VkPipelineCache
//      pipelineCache, uint32_t createInfoCount, const
//      VkComputePipelineCreateInfo *pCreateInfos, const
//      VkAllocationCallbacks *pAllocator, VkPipeline *pPipelines)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateComputePipelines(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long pipelineCache,
    unsigned int createInfoCount,
    const VkComputePipelineCreateInfo *pCreateInfos,
    const VkAllocationCallbacks *pAllocator,
    VkPipeline *pPipelines) {
  return static_cast<int>(self->vkCreateComputePipelines(
      toHandle<VkDevice>(device),
      toHandle<VkPipelineCache>(pipelineCache), createInfoCount,
      pCreateInfos, pAllocator, pPipelines));
}

//  void vkDestroyPipeline(VkDevice device, VkPipeline pipeline, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyPipeline(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long pipeline,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyPipeline(
      toHandle<VkDevice>(device), toHandle<VkPipeline>(pipeline),
      pAllocator);
}

//  VkResult vkCreatePipelineLayout(VkDevice device, const
//      VkPipelineLayoutCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkPipelineLayout *pPipelineLayout)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreatePipelineLayout(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkPipelineLayoutCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkPipelineLayout *pPipelineLayout) {
  return static_cast<int>(self->vkCreatePipelineLayout(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pPipelineLayout));
}

//  void vkDestroyPipelineLayout(VkDevice device, VkPipelineLayout
//      pipelineLayout, const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyPipelineLayout(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long pipelineLayout,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyPipelineLayout(
      toHandle<VkDevice>(device),
      toHandle<VkPipelineLayout>(pipelineLayout), pAllocator);
}

//  VkResult vkCreateSampler(VkDevice device, const VkSamplerCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkSampler
//      *pSampler)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateSampler(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkSamplerCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkSampler *pSampler) {
  return static_cast<int>(self->vkCreateSampler(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pSampler));
}

//  void vkDestroySampler(VkDevice device, VkSampler sampler, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroySampler(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long sampler,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroySampler(
      toHandle<VkDevice>(device), toHandle<VkSampler>(sampler), pAllocator);
}

//  VkResult vkCreateDescriptorSetLayout(VkDevice device, const
//      VkDescriptorSetLayoutCreateInfo *pCreateInfo, const
//      VkAllocationCallbacks *pAllocator, VkDescriptorSetLayout *pSetLayout)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateDescriptorSetLayout(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDescriptorSetLayoutCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkDescriptorSetLayout *pSetLayout) {
  return static_cast<int>(self->vkCreateDescriptorSetLayout(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pSetLayout));
}

//  void vkDestroyDescriptorSetLayout(VkDevice device, VkDescriptorSetLayout
//      descriptorSetLayout, const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyDescriptorSetLayout(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long descriptorSetLayout,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyDescriptorSetLayout(
      toHandle<VkDevice>(device),
      toHandle<VkDescriptorSetLayout>(descriptorSetLayout), pAllocator);
}

//  VkResult vkCreateDescriptorPool(VkDevice device, const
//      VkDescriptorPoolCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkDescriptorPool *pDescriptorPool)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateDescriptorPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDescriptorPoolCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkDescriptorPool *pDescriptorPool) {
  return static_cast<int>(self->vkCreateDescriptorPool(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pDescriptorPool));
}

//  void vkDestroyDescriptorPool(VkDevice device, VkDescriptorPool
//      descriptorPool, const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyDescriptorPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long descriptorPool,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyDescriptorPool(
      toHandle<VkDevice>(device),
      toHandle<VkDescriptorPool>(descriptorPool), pAllocator);
}

//  VkResult vkResetDescriptorPool(VkDevice device, VkDescriptorPool
//      descriptorPool, VkDescriptorPoolResetFlags flags)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkResetDescriptorPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long descriptorPool,
    unsigned int flags) {
  return static_cast<int>(self->vkResetDescriptorPool(
      toHandle<VkDevice>(device),
      toHandle<VkDescriptorPool>(descriptorPool), flags));
}

//  VkResult vkAllocateDescriptorSets(VkDevice device, const
//      VkDescriptorSetAllocateInfo *pAllocateInfo, VkDescriptorSet
//      *pDescriptorSets)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkAllocateDescriptorSets(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDescriptorSetAllocateInfo *pAllocateInfo,
    VkDescriptorSet *pDescriptorSets) {
  return static_cast<int>(self->vkAllocateDescriptorSets(
      toHandle<VkDevice>(device), pAllocateInfo, pDescriptorSets));
}

//  VkResult vkFreeDescriptorSets(VkDevice device, VkDescriptorPool
//      descriptorPool, uint32_t descriptorSetCount, const VkDescriptorSet
//      *pDescriptorSets)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkFreeDescriptorSets(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long descriptorPool,
    unsigned int descriptorSetCount,
    const VkDescriptorSet *pDescriptorSets) {
  return static_cast<int>(self->vkFreeDescriptorSets(
      toHandle<VkDevice>(device),
      toHandle<VkDescriptorPool>(descriptorPool), descriptorSetCount,
      pDescriptorSets));
}

//  void vkUpdateDescriptorSets(VkDevice device, uint32_t
//      descriptorWriteCount, const VkWriteDescriptorSet *pDescriptorWrites,
//      uint32_t descriptorCopyCount, const VkCopyDescriptorSet
//      *pDescriptorCopies)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkUpdateDescriptorSets(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int descriptorWriteCount,
    const VkWriteDescriptorSet *pDescriptorWrites,
    unsigned int descriptorCopyCount,
    const VkCopyDescriptorSet *pDescriptorCopies) {
  self->vkUpdateDescriptorSets(
      toHandle<VkDevice>(device), descriptorWriteCount, pDescriptorWrites,
      descriptorCopyCount, pDescriptorCopies);
}

//  VkResult vkCreateFramebuffer(VkDevice device, const
//      VkFramebufferCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkFramebuffer *pFramebuffer)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateFramebuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkFramebufferCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkFramebuffer *pFramebuffer) {
  return static_cast<int>(self->vkCreateFramebuffer(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pFramebuffer));
}

//  void vkDestroyFramebuffer(VkDevice device, VkFramebuffer framebuffer,
//      const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyFramebuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long framebuffer,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyFramebuffer(
      toHandle<VkDevice>(device), toHandle<VkFramebuffer>(framebuffer),
      pAllocator);
}

//  VkResult vkCreateRenderPass(VkDevice device, const VkRenderPassCreateInfo
//      *pCreateInfo, const VkAllocationCallbacks *pAllocator, VkRenderPass
//      *pRenderPass)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateRenderPass(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkRenderPassCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkRenderPass *pRenderPass) {
  return static_cast<int>(self->vkCreateRenderPass(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pRenderPass));
}

//  void vkDestroyRenderPass(VkDevice device, VkRenderPass renderPass, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyRenderPass(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long renderPass,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyRenderPass(
      toHandle<VkDevice>(device), toHandle<VkRenderPass>(renderPass),
      pAllocator);
}

//  void vkGetRenderAreaGranularity(VkDevice device, VkRenderPass renderPass,
//      VkExtent2D *pGranularity)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetRenderAreaGranularity(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long renderPass,
    VkExtent2D *pGranularity) {
  self->vkGetRenderAreaGranularity(
      toHandle<VkDevice>(device), toHandle<VkRenderPass>(renderPass),
      pGranularity);
}

//  VkResult vkCreateCommandPool(VkDevice device, const
//      VkCommandPoolCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkCommandPool *pCommandPool)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateCommandPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkCommandPoolCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkCommandPool *pCommandPool) {
  return static_cast<int>(self->vkCreateCommandPool(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pCommandPool));
}

//  void vkDestroyCommandPool(VkDevice device, VkCommandPool commandPool,
//      const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyCommandPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long commandPool,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyCommandPool(
      toHandle<VkDevice>(device), toHandle<VkCommandPool>(commandPool),
      pAllocator);
}

//  VkResult vkResetCommandPool(VkDevice device, VkCommandPool commandPool,
//      VkCommandPoolResetFlags flags)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkResetCommandPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long commandPool,
    unsigned int flags) {
  return static_cast<int>(self->vkResetCommandPool(
      toHandle<VkDevice>(device), toHandle<VkCommandPool>(commandPool),
      flags));
}

//  VkResult vkAllocateCommandBuffers(VkDevice device, const
//      VkCommandBufferAllocateInfo *pAllocateInfo, VkCommandBuffer
//      *pCommandBuffers)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkAllocateCommandBuffers(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkCommandBufferAllocateInfo *pAllocateInfo,
    VkCommandBuffer *pCommandBuffers) {
  return static_cast<int>(self->vkAllocateCommandBuffers(
      toHandle<VkDevice>(device), pAllocateInfo, pCommandBuffers));
}

//  void vkFreeCommandBuffers(VkDevice device, VkCommandPool commandPool,
//      uint32_t commandBufferCount, const VkCommandBuffer *pCommandBuffers)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkFreeCommandBuffers(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long commandPool,
    unsigned int commandBufferCount,
    const VkCommandBuffer *pCommandBuffers) {
  self->vkFreeCommandBuffers(
      toHandle<VkDevice>(device), toHandle<VkCommandPool>(commandPool),
      commandBufferCount, pCommandBuffers);
}

//  VkResult vkBeginCommandBuffer(VkCommandBuffer commandBuffer, const
//      VkCommandBufferBeginInfo *pBeginInfo)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkBeginCommandBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkCommandBufferBeginInfo *pBeginInfo) {
  return static_cast<int>(self->vkBeginCommandBuffer(
      toHandle<VkCommandBuffer>(commandBuffer), pBeginInfo));
}

//  VkResult vkEndCommandBuffer(VkCommandBuffer commandBuffer)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkEndCommandBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer) {
  return static_cast<int>(self->vkEndCommandBuffer(
      toHandle<VkCommandBuffer>(commandBuffer)));
}

//  VkResult vkResetCommandBuffer(VkCommandBuffer commandBuffer,
//      VkCommandBufferResetFlags flags)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkResetCommandBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int flags) {
  return static_cast<int>(self->vkResetCommandBuffer(
      toHandle<VkCommandBuffer>(commandBuffer), flags));
}

//  void vkCmdBindPipeline(VkCommandBuffer commandBuffer, VkPipelineBindPoint
//      pipelineBindPoint, VkPipeline pipeline)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBindPipeline(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int pipelineBindPoint,
    unsigned long long pipeline) {
  self->vkCmdBindPipeline(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkPipelineBindPoint>(pipelineBindPoint),
      toHandle<VkPipeline>(pipeline));
}

//  void vkCmdSetViewport(VkCommandBuffer commandBuffer, uint32_t
//      firstViewport, uint32_t viewportCount, const VkViewport *pViewports)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetViewport(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int firstViewport,
    unsigned int viewportCount,
    const VkViewport *pViewports) {
  self->vkCmdSetViewport(
      toHandle<VkCommandBuffer>(commandBuffer), firstViewport,
      viewportCount, pViewports);
}

//  void vkCmdSetScissor(VkCommandBuffer commandBuffer, uint32_t
//      firstScissor, uint32_t scissorCount, const VkRect2D *pScissors)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetScissor(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int firstScissor,
    unsigned int scissorCount,
    const VkRect2D *pScissors) {
  self->vkCmdSetScissor(
      toHandle<VkCommandBuffer>(commandBuffer), firstScissor,
      scissorCount, pScissors);
}

//  void vkCmdSetLineWidth(VkCommandBuffer commandBuffer, float lineWidth)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetLineWidth(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    float lineWidth) {
  self->vkCmdSetLineWidth(
      toHandle<VkCommandBuffer>(commandBuffer), lineWidth);
}

//  void vkCmdSetDepthBias(VkCommandBuffer commandBuffer, float
//      depthBiasConstantFactor, float depthBiasClamp, float
//      depthBiasSlopeFactor)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDepthBias(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    float depthBiasConstantFactor,
    float depthBiasClamp,
    float depthBiasSlopeFactor) {
  self->vkCmdSetDepthBias(
      toHandle<VkCommandBuffer>(commandBuffer), depthBiasConstantFactor,
      depthBiasClamp, depthBiasSlopeFactor);
}

//  void vkCmdSetBlendConstants(VkCommandBuffer commandBuffer, const float
//      blendConstants[4])
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetBlendConstants(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const float *blendConstants) {
  self->vkCmdSetBlendConstants(
      toHandle<VkCommandBuffer>(commandBuffer), blendConstants);
}

//  void vkCmdSetDepthBounds(VkCommandBuffer commandBuffer, float
//      minDepthBounds, float maxDepthBounds)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDepthBounds(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    float minDepthBounds,
    float maxDepthBounds) {
  self->vkCmdSetDepthBounds(
      toHandle<VkCommandBuffer>(commandBuffer), minDepthBounds,
      maxDepthBounds);
}

//  void vkCmdSetStencilCompareMask(VkCommandBuffer commandBuffer,
//      VkStencilFaceFlags faceMask, uint32_t compareMask)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetStencilCompareMask(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int faceMask,
    unsigned int compareMask) {
  self->vkCmdSetStencilCompareMask(
      toHandle<VkCommandBuffer>(commandBuffer), faceMask, compareMask);
}

//  void vkCmdSetStencilWriteMask(VkCommandBuffer commandBuffer,
//      VkStencilFaceFlags faceMask, uint32_t writeMask)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetStencilWriteMask(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int faceMask,
    unsigned int writeMask) {
  self->vkCmdSetStencilWriteMask(
      toHandle<VkCommandBuffer>(commandBuffer), faceMask, writeMask);
}

//  void vkCmdSetStencilReference(VkCommandBuffer commandBuffer,
//      VkStencilFaceFlags faceMask, uint32_t reference)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetStencilReference(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int faceMask,
    unsigned int reference) {
  self->vkCmdSetStencilReference(
      toHandle<VkCommandBuffer>(commandBuffer), faceMask, reference);
}

//  void vkCmdBindDescriptorSets(VkCommandBuffer commandBuffer,
//      VkPipelineBindPoint pipelineBindPoint, VkPipelineLayout layout,
//      uint32_t firstSet, uint32_t descriptorSetCount, const VkDescriptorSet
//      *pDescriptorSets, uint32_t dynamicOffsetCount, const uint32_t
//      *pDynamicOffsets)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBindDescriptorSets(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int pipelineBindPoint,
    unsigned long long layout,
    unsigned int firstSet,
    unsigned int descriptorSetCount,
    const VkDescriptorSet *pDescriptorSets,
    unsigned int dynamicOffsetCount,
    const uint32_t *pDynamicOffsets) {
  self->vkCmdBindDescriptorSets(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkPipelineBindPoint>(pipelineBindPoint),
      toHandle<VkPipelineLayout>(layout), firstSet, descriptorSetCount,
      pDescriptorSets, dynamicOffsetCount, pDynamicOffsets);
}

//  void vkCmdBindIndexBuffer(VkCommandBuffer commandBuffer, VkBuffer buffer,
//      VkDeviceSize offset, VkIndexType indexType)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBindIndexBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long buffer,
    unsigned long long offset,
    int indexType) {
  self->vkCmdBindIndexBuffer(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(buffer), offset,
      static_cast<VkIndexType>(indexType));
}

//  void vkCmdBindVertexBuffers(VkCommandBuffer commandBuffer, uint32_t
//      firstBinding, uint32_t bindingCount, const VkBuffer *pBuffers, const
//      VkDeviceSize *pOffsets)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBindVertexBuffers(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int firstBinding,
    unsigned int bindingCount,
    const VkBuffer *pBuffers,
    const VkDeviceSize *pOffsets) {
  self->vkCmdBindVertexBuffers(
      toHandle<VkCommandBuffer>(commandBuffer), firstBinding,
      bindingCount, pBuffers, pOffsets);
}

//  void vkCmdDraw(VkCommandBuffer commandBuffer, uint32_t vertexCount,
//      uint32_t instanceCount, uint32_t firstVertex, uint32_t firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDraw(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int vertexCount,
    unsigned int instanceCount,
    unsigned int firstVertex,
    unsigned int firstInstance) {
  self->vkCmdDraw(
      toHandle<VkCommandBuffer>(commandBuffer), vertexCount,
      instanceCount, firstVertex, firstInstance);
}

//  void vkCmdDrawIndexed(VkCommandBuffer commandBuffer, uint32_t indexCount,
//      uint32_t instanceCount, uint32_t firstIndex, int32_t vertexOffset,
//      uint32_t firstInstance)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDrawIndexed(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int indexCount,
    unsigned int instanceCount,
    unsigned int firstIndex,
    int vertexOffset,
    unsigned int firstInstance) {
  self->vkCmdDrawIndexed(
      toHandle<VkCommandBuffer>(commandBuffer), indexCount, instanceCount,
      firstIndex, vertexOffset, firstInstance);
}

//  void vkCmdDrawIndirect(VkCommandBuffer commandBuffer, VkBuffer buffer,
//      VkDeviceSize offset, uint32_t drawCount, uint32_t stride)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDrawIndirect(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long buffer,
    unsigned long long offset,
    unsigned int drawCount,
    unsigned int stride) {
  self->vkCmdDrawIndirect(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(buffer), offset, drawCount, stride);
}

//  void vkCmdDrawIndexedIndirect(VkCommandBuffer commandBuffer, VkBuffer
//      buffer, VkDeviceSize offset, uint32_t drawCount, uint32_t stride)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDrawIndexedIndirect(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long buffer,
    unsigned long long offset,
    unsigned int drawCount,
    unsigned int stride) {
  self->vkCmdDrawIndexedIndirect(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(buffer), offset, drawCount, stride);
}

//  void vkCmdDispatch(VkCommandBuffer commandBuffer, uint32_t groupCountX,
//      uint32_t groupCountY, uint32_t groupCountZ)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDispatch(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int groupCountX,
    unsigned int groupCountY,
    unsigned int groupCountZ) {
  self->vkCmdDispatch(
      toHandle<VkCommandBuffer>(commandBuffer), groupCountX, groupCountY,
      groupCountZ);
}

//  void vkCmdDispatchIndirect(VkCommandBuffer commandBuffer, VkBuffer
//      buffer, VkDeviceSize offset)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDispatchIndirect(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long buffer,
    unsigned long long offset) {
  self->vkCmdDispatchIndirect(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(buffer), offset);
}

//  void vkCmdCopyBuffer(VkCommandBuffer commandBuffer, VkBuffer srcBuffer,
//      VkBuffer dstBuffer, uint32_t regionCount, const VkBufferCopy
//      *pRegions)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long srcBuffer,
    unsigned long long dstBuffer,
    unsigned int regionCount,
    const VkBufferCopy *pRegions) {
  self->vkCmdCopyBuffer(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(srcBuffer), toHandle<VkBuffer>(dstBuffer),
      regionCount, pRegions);
}

//  void vkCmdCopyImage(VkCommandBuffer commandBuffer, VkImage srcImage,
//      VkImageLayout srcImageLayout, VkImage dstImage, VkImageLayout
//      dstImageLayout, uint32_t regionCount, const VkImageCopy *pRegions)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyImage(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long srcImage,
    int srcImageLayout,
    unsigned long long dstImage,
    int dstImageLayout,
    unsigned int regionCount,
    const VkImageCopy *pRegions) {
  self->vkCmdCopyImage(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkImage>(srcImage),
      static_cast<VkImageLayout>(srcImageLayout),
      toHandle<VkImage>(dstImage),
      static_cast<VkImageLayout>(dstImageLayout), regionCount, pRegions);
}

//  void vkCmdBlitImage(VkCommandBuffer commandBuffer, VkImage srcImage,
//      VkImageLayout srcImageLayout, VkImage dstImage, VkImageLayout
//      dstImageLayout, uint32_t regionCount, const VkImageBlit *pRegions,
//      VkFilter filter)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBlitImage(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long srcImage,
    int srcImageLayout,
    unsigned long long dstImage,
    int dstImageLayout,
    unsigned int regionCount,
    const VkImageBlit *pRegions,
    int filter) {
  self->vkCmdBlitImage(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkImage>(srcImage),
      static_cast<VkImageLayout>(srcImageLayout),
      toHandle<VkImage>(dstImage),
      static_cast<VkImageLayout>(dstImageLayout), regionCount, pRegions,
      static_cast<VkFilter>(filter));
}

//  void vkCmdCopyBufferToImage(VkCommandBuffer commandBuffer, VkBuffer
//      srcBuffer, VkImage dstImage, VkImageLayout dstImageLayout, uint32_t
//      regionCount, const VkBufferImageCopy *pRegions)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyBufferToImage(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long srcBuffer,
    unsigned long long dstImage,
    int dstImageLayout,
    unsigned int regionCount,
    const VkBufferImageCopy *pRegions) {
  self->vkCmdCopyBufferToImage(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(srcBuffer), toHandle<VkImage>(dstImage),
      static_cast<VkImageLayout>(dstImageLayout), regionCount, pRegions);
}

//  void vkCmdCopyImageToBuffer(VkCommandBuffer commandBuffer, VkImage
//      srcImage, VkImageLayout srcImageLayout, VkBuffer dstBuffer, uint32_t
//      regionCount, const VkBufferImageCopy *pRegions)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyImageToBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long srcImage,
    int srcImageLayout,
    unsigned long long dstBuffer,
    unsigned int regionCount,
    const VkBufferImageCopy *pRegions) {
  self->vkCmdCopyImageToBuffer(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkImage>(srcImage),
      static_cast<VkImageLayout>(srcImageLayout),
      toHandle<VkBuffer>(dstBuffer), regionCount, pRegions);
}

//  void vkCmdUpdateBuffer(VkCommandBuffer commandBuffer, VkBuffer dstBuffer,
//      VkDeviceSize dstOffset, VkDeviceSize dataSize, const void *pData)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdUpdateBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long dstBuffer,
    unsigned long long dstOffset,
    unsigned long long dataSize,
    const void *pData) {
  self->vkCmdUpdateBuffer(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(dstBuffer), dstOffset, dataSize, pData);
}

//  void vkCmdFillBuffer(VkCommandBuffer commandBuffer, VkBuffer dstBuffer,
//      VkDeviceSize dstOffset, VkDeviceSize size, uint32_t data)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdFillBuffer(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long dstBuffer,
    unsigned long long dstOffset,
    unsigned long long size,
    unsigned int data) {
  self->vkCmdFillBuffer(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(dstBuffer), dstOffset, size, data);
}

//  void vkCmdClearColorImage(VkCommandBuffer commandBuffer, VkImage image,
//      VkImageLayout imageLayout, const VkClearColorValue *pColor, uint32_t
//      rangeCount, const VkImageSubresourceRange *pRanges)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdClearColorImage(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long image,
    int imageLayout,
    const VkClearColorValue *pColor,
    unsigned int rangeCount,
    const VkImageSubresourceRange *pRanges) {
  self->vkCmdClearColorImage(
      toHandle<VkCommandBuffer>(commandBuffer), toHandle<VkImage>(image),
      static_cast<VkImageLayout>(imageLayout), pColor, rangeCount, pRanges);
}

//  void vkCmdClearDepthStencilImage(VkCommandBuffer commandBuffer, VkImage
//      image, VkImageLayout imageLayout, const VkClearDepthStencilValue
//      *pDepthStencil, uint32_t rangeCount, const VkImageSubresourceRange
//      *pRanges)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdClearDepthStencilImage(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long image,
    int imageLayout,
    const VkClearDepthStencilValue *pDepthStencil,
    unsigned int rangeCount,
    const VkImageSubresourceRange *pRanges) {
  self->vkCmdClearDepthStencilImage(
      toHandle<VkCommandBuffer>(commandBuffer), toHandle<VkImage>(image),
      static_cast<VkImageLayout>(imageLayout), pDepthStencil, rangeCount,
      pRanges);
}

//  void vkCmdClearAttachments(VkCommandBuffer commandBuffer, uint32_t
//      attachmentCount, const VkClearAttachment *pAttachments, uint32_t
//      rectCount, const VkClearRect *pRects)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdClearAttachments(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int attachmentCount,
    const VkClearAttachment *pAttachments,
    unsigned int rectCount,
    const VkClearRect *pRects) {
  self->vkCmdClearAttachments(
      toHandle<VkCommandBuffer>(commandBuffer), attachmentCount,
      pAttachments, rectCount, pRects);
}

//  void vkCmdResolveImage(VkCommandBuffer commandBuffer, VkImage srcImage,
//      VkImageLayout srcImageLayout, VkImage dstImage, VkImageLayout
//      dstImageLayout, uint32_t regionCount, const VkImageResolve *pRegions)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdResolveImage(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long srcImage,
    int srcImageLayout,
    unsigned long long dstImage,
    int dstImageLayout,
    unsigned int regionCount,
    const VkImageResolve *pRegions) {
  self->vkCmdResolveImage(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkImage>(srcImage),
      static_cast<VkImageLayout>(srcImageLayout),
      toHandle<VkImage>(dstImage),
      static_cast<VkImageLayout>(dstImageLayout), regionCount, pRegions);
}

//  void vkCmdSetEvent(VkCommandBuffer commandBuffer, VkEvent event,
//      VkPipelineStageFlags stageMask)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetEvent(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long event,
    unsigned int stageMask) {
  self->vkCmdSetEvent(
      toHandle<VkCommandBuffer>(commandBuffer), toHandle<VkEvent>(event),
      stageMask);
}

//  void vkCmdResetEvent(VkCommandBuffer commandBuffer, VkEvent event,
//      VkPipelineStageFlags stageMask)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdResetEvent(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long event,
    unsigned int stageMask) {
  self->vkCmdResetEvent(
      toHandle<VkCommandBuffer>(commandBuffer), toHandle<VkEvent>(event),
      stageMask);
}

//  void vkCmdWaitEvents(VkCommandBuffer commandBuffer, uint32_t eventCount,
//      const VkEvent *pEvents, VkPipelineStageFlags srcStageMask,
//      VkPipelineStageFlags dstStageMask, uint32_t memoryBarrierCount, const
//      VkMemoryBarrier *pMemoryBarriers, uint32_t bufferMemoryBarrierCount,
//      const VkBufferMemoryBarrier *pBufferMemoryBarriers, uint32_t
//      imageMemoryBarrierCount, const VkImageMemoryBarrier
//      *pImageMemoryBarriers)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdWaitEvents(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int eventCount,
    const VkEvent *pEvents,
    unsigned int srcStageMask,
    unsigned int dstStageMask,
    unsigned int memoryBarrierCount,
    const VkMemoryBarrier *pMemoryBarriers,
    unsigned int bufferMemoryBarrierCount,
    const VkBufferMemoryBarrier *pBufferMemoryBarriers,
    unsigned int imageMemoryBarrierCount,
    const VkImageMemoryBarrier *pImageMemoryBarriers) {
  self->vkCmdWaitEvents(
      toHandle<VkCommandBuffer>(commandBuffer), eventCount, pEvents,
      srcStageMask, dstStageMask, memoryBarrierCount, pMemoryBarriers,
      bufferMemoryBarrierCount, pBufferMemoryBarriers,
      imageMemoryBarrierCount, pImageMemoryBarriers);
}

//  void vkCmdPipelineBarrier(VkCommandBuffer commandBuffer,
//      VkPipelineStageFlags srcStageMask, VkPipelineStageFlags dstStageMask,
//      VkDependencyFlags dependencyFlags, uint32_t memoryBarrierCount, const
//      VkMemoryBarrier *pMemoryBarriers, uint32_t bufferMemoryBarrierCount,
//      const VkBufferMemoryBarrier *pBufferMemoryBarriers, uint32_t
//      imageMemoryBarrierCount, const VkImageMemoryBarrier
//      *pImageMemoryBarriers)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPipelineBarrier(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int srcStageMask,
    unsigned int dstStageMask,
    unsigned int dependencyFlags,
    unsigned int memoryBarrierCount,
    const VkMemoryBarrier *pMemoryBarriers,
    unsigned int bufferMemoryBarrierCount,
    const VkBufferMemoryBarrier *pBufferMemoryBarriers,
    unsigned int imageMemoryBarrierCount,
    const VkImageMemoryBarrier *pImageMemoryBarriers) {
  self->vkCmdPipelineBarrier(
      toHandle<VkCommandBuffer>(commandBuffer), srcStageMask,
      dstStageMask, dependencyFlags, memoryBarrierCount, pMemoryBarriers,
      bufferMemoryBarrierCount, pBufferMemoryBarriers,
      imageMemoryBarrierCount, pImageMemoryBarriers);
}

//  void vkCmdBeginQuery(VkCommandBuffer commandBuffer, VkQueryPool
//      queryPool, uint32_t query, VkQueryControlFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBeginQuery(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long queryPool,
    unsigned int query,
    unsigned int flags) {
  self->vkCmdBeginQuery(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkQueryPool>(queryPool), query, flags);
}

//  void vkCmdEndQuery(VkCommandBuffer commandBuffer, VkQueryPool queryPool,
//      uint32_t query)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdEndQuery(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long queryPool,
    unsigned int query) {
  self->vkCmdEndQuery(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkQueryPool>(queryPool), query);
}

//  void vkCmdResetQueryPool(VkCommandBuffer commandBuffer, VkQueryPool
//      queryPool, uint32_t firstQuery, uint32_t queryCount)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdResetQueryPool(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long queryPool,
    unsigned int firstQuery,
    unsigned int queryCount) {
  self->vkCmdResetQueryPool(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkQueryPool>(queryPool), firstQuery, queryCount);
}

//  void vkCmdWriteTimestamp(VkCommandBuffer commandBuffer,
//      VkPipelineStageFlagBits pipelineStage, VkQueryPool queryPool,
//      uint32_t query)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdWriteTimestamp(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int pipelineStage,
    unsigned long long queryPool,
    unsigned int query) {
  self->vkCmdWriteTimestamp(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkPipelineStageFlagBits>(pipelineStage),
      toHandle<VkQueryPool>(queryPool), query);
}

//  void vkCmdCopyQueryPoolResults(VkCommandBuffer commandBuffer, VkQueryPool
//      queryPool, uint32_t firstQuery, uint32_t queryCount, VkBuffer
//      dstBuffer, VkDeviceSize dstOffset, VkDeviceSize stride,
//      VkQueryResultFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyQueryPoolResults(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long queryPool,
    unsigned int firstQuery,
    unsigned int queryCount,
    unsigned long long dstBuffer,
    unsigned long long dstOffset,
    unsigned long long stride,
    unsigned int flags) {
  self->vkCmdCopyQueryPoolResults(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkQueryPool>(queryPool), firstQuery, queryCount,
      toHandle<VkBuffer>(dstBuffer), dstOffset, stride, flags);
}

//  void vkCmdPushConstants(VkCommandBuffer commandBuffer, VkPipelineLayout
//      layout, VkShaderStageFlags stageFlags, uint32_t offset, uint32_t
//      size, const void *pValues)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPushConstants(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long layout,
    unsigned int stageFlags,
    unsigned int offset,
    unsigned int size,
    const void *pValues) {
  self->vkCmdPushConstants(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkPipelineLayout>(layout), stageFlags, offset, size,
      pValues);
}

//  void vkCmdBeginRenderPass(VkCommandBuffer commandBuffer, const
//      VkRenderPassBeginInfo *pRenderPassBegin, VkSubpassContents contents)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBeginRenderPass(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkRenderPassBeginInfo *pRenderPassBegin,
    int contents) {
  self->vkCmdBeginRenderPass(
      toHandle<VkCommandBuffer>(commandBuffer), pRenderPassBegin,
      static_cast<VkSubpassContents>(contents));
}

//  void vkCmdNextSubpass(VkCommandBuffer commandBuffer, VkSubpassContents
//      contents)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdNextSubpass(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int contents) {
  self->vkCmdNextSubpass(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkSubpassContents>(contents));
}

//  void vkCmdEndRenderPass(VkCommandBuffer commandBuffer)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdEndRenderPass(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer) {
  self->vkCmdEndRenderPass(toHandle<VkCommandBuffer>(commandBuffer));
}

//  void vkCmdExecuteCommands(VkCommandBuffer commandBuffer, uint32_t
//      commandBufferCount, const VkCommandBuffer *pCommandBuffers)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdExecuteCommands(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int commandBufferCount,
    const VkCommandBuffer *pCommandBuffers) {
  self->vkCmdExecuteCommands(
      toHandle<VkCommandBuffer>(commandBuffer), commandBufferCount,
      pCommandBuffers);
}

#endif  // VK_VERSION_1_0

#if VK_VERSION_1_1

//  void vkTrimCommandPool(VkDevice device, VkCommandPool commandPool,
//      VkCommandPoolTrimFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkTrimCommandPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long commandPool,
    unsigned int flags) {
  self->vkTrimCommandPool(
      toHandle<VkDevice>(device), toHandle<VkCommandPool>(commandPool),
      flags);
}

//  void vkGetDeviceGroupPeerMemoryFeatures(VkDevice device, uint32_t
//      heapIndex, uint32_t localDeviceIndex, uint32_t remoteDeviceIndex,
//      VkPeerMemoryFeatureFlags *pPeerMemoryFeatures)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceGroupPeerMemoryFeatures(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int heapIndex,
    unsigned int localDeviceIndex,
    unsigned int remoteDeviceIndex,
    VkPeerMemoryFeatureFlags *pPeerMemoryFeatures) {
  self->vkGetDeviceGroupPeerMemoryFeatures(
      toHandle<VkDevice>(device), heapIndex, localDeviceIndex,
      remoteDeviceIndex, pPeerMemoryFeatures);
}

//  VkResult vkBindBufferMemory2(VkDevice device, uint32_t bindInfoCount,
//      const VkBindBufferMemoryInfo *pBindInfos)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkBindBufferMemory2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int bindInfoCount,
    const VkBindBufferMemoryInfo *pBindInfos) {
  return static_cast<int>(self->vkBindBufferMemory2(
      toHandle<VkDevice>(device), bindInfoCount, pBindInfos));
}

//  VkResult vkBindImageMemory2(VkDevice device, uint32_t bindInfoCount,
//      const VkBindImageMemoryInfo *pBindInfos)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkBindImageMemory2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int bindInfoCount,
    const VkBindImageMemoryInfo *pBindInfos) {
  return static_cast<int>(self->vkBindImageMemory2(
      toHandle<VkDevice>(device), bindInfoCount, pBindInfos));
}

//  void vkCmdSetDeviceMask(VkCommandBuffer commandBuffer, uint32_t
//      deviceMask)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDeviceMask(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int deviceMask) {
  self->vkCmdSetDeviceMask(
      toHandle<VkCommandBuffer>(commandBuffer), deviceMask);
}

//  void vkCmdDispatchBase(VkCommandBuffer commandBuffer, uint32_t
//      baseGroupX, uint32_t baseGroupY, uint32_t baseGroupZ, uint32_t
//      groupCountX, uint32_t groupCountY, uint32_t groupCountZ)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDispatchBase(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int baseGroupX,
    unsigned int baseGroupY,
    unsigned int baseGroupZ,
    unsigned int groupCountX,
    unsigned int groupCountY,
    unsigned int groupCountZ) {
  self->vkCmdDispatchBase(
      toHandle<VkCommandBuffer>(commandBuffer), baseGroupX, baseGroupY,
      baseGroupZ, groupCountX, groupCountY, groupCountZ);
}

//  VkResult vkCreateDescriptorUpdateTemplate(VkDevice device, const
//      VkDescriptorUpdateTemplateCreateInfo *pCreateInfo, const
//      VkAllocationCallbacks *pAllocator, VkDescriptorUpdateTemplate
//      *pDescriptorUpdateTemplate)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateDescriptorUpdateTemplate(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDescriptorUpdateTemplateCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkDescriptorUpdateTemplate *pDescriptorUpdateTemplate) {
  return static_cast<int>(self->vkCreateDescriptorUpdateTemplate(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator,
      pDescriptorUpdateTemplate));
}

//  void vkDestroyDescriptorUpdateTemplate(VkDevice device,
//      VkDescriptorUpdateTemplate descriptorUpdateTemplate, const
//      VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyDescriptorUpdateTemplate(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long descriptorUpdateTemplate,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyDescriptorUpdateTemplate(
      toHandle<VkDevice>(device),
      toHandle<VkDescriptorUpdateTemplate>(descriptorUpdateTemplate),
      pAllocator);
}

//  void vkUpdateDescriptorSetWithTemplate(VkDevice device, VkDescriptorSet
//      descriptorSet, VkDescriptorUpdateTemplate descriptorUpdateTemplate,
//      const void *pData)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkUpdateDescriptorSetWithTemplate(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long descriptorSet,
    unsigned long long descriptorUpdateTemplate,
    const void *pData) {
  self->vkUpdateDescriptorSetWithTemplate(
      toHandle<VkDevice>(device),
      toHandle<VkDescriptorSet>(descriptorSet),
      toHandle<VkDescriptorUpdateTemplate>(descriptorUpdateTemplate),
      pData);
}

//  void vkGetBufferMemoryRequirements2(VkDevice device, const
//      VkBufferMemoryRequirementsInfo2 *pInfo, VkMemoryRequirements2
//      *pMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetBufferMemoryRequirements2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkBufferMemoryRequirementsInfo2 *pInfo,
    VkMemoryRequirements2 *pMemoryRequirements) {
  self->vkGetBufferMemoryRequirements2(
      toHandle<VkDevice>(device), pInfo, pMemoryRequirements);
}

//  void vkGetImageMemoryRequirements2(VkDevice device, const
//      VkImageMemoryRequirementsInfo2 *pInfo, VkMemoryRequirements2
//      *pMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetImageMemoryRequirements2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkImageMemoryRequirementsInfo2 *pInfo,
    VkMemoryRequirements2 *pMemoryRequirements) {
  self->vkGetImageMemoryRequirements2(
      toHandle<VkDevice>(device), pInfo, pMemoryRequirements);
}

//  void vkGetImageSparseMemoryRequirements2(VkDevice device, const
//      VkImageSparseMemoryRequirementsInfo2 *pInfo, uint32_t
//      *pSparseMemoryRequirementCount, VkSparseImageMemoryRequirements2
//      *pSparseMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetImageSparseMemoryRequirements2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkImageSparseMemoryRequirementsInfo2 *pInfo,
    uint32_t *pSparseMemoryRequirementCount,
    VkSparseImageMemoryRequirements2 *pSparseMemoryRequirements) {
  self->vkGetImageSparseMemoryRequirements2(
      toHandle<VkDevice>(device), pInfo, pSparseMemoryRequirementCount,
      pSparseMemoryRequirements);
}

//  VkResult vkCreateSamplerYcbcrConversion(VkDevice device, const
//      VkSamplerYcbcrConversionCreateInfo *pCreateInfo, const
//      VkAllocationCallbacks *pAllocator, VkSamplerYcbcrConversion
//      *pYcbcrConversion)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateSamplerYcbcrConversion(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkSamplerYcbcrConversionCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkSamplerYcbcrConversion *pYcbcrConversion) {
  return static_cast<int>(self->vkCreateSamplerYcbcrConversion(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator,
      pYcbcrConversion));
}

//  void vkDestroySamplerYcbcrConversion(VkDevice device,
//      VkSamplerYcbcrConversion ycbcrConversion, const VkAllocationCallbacks
//      *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroySamplerYcbcrConversion(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long ycbcrConversion,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroySamplerYcbcrConversion(
      toHandle<VkDevice>(device),
      toHandle<VkSamplerYcbcrConversion>(ycbcrConversion), pAllocator);
}

//  void vkGetDeviceQueue2(VkDevice device, const VkDeviceQueueInfo2
//      *pQueueInfo, VkQueue *pQueue)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceQueue2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDeviceQueueInfo2 *pQueueInfo,
    VkQueue *pQueue) {
  self->vkGetDeviceQueue2(toHandle<VkDevice>(device), pQueueInfo, pQueue);
}

//  void vkGetDescriptorSetLayoutSupport(VkDevice device, const
//      VkDescriptorSetLayoutCreateInfo *pCreateInfo,
//      VkDescriptorSetLayoutSupport *pSupport)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDescriptorSetLayoutSupport(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDescriptorSetLayoutCreateInfo *pCreateInfo,
    VkDescriptorSetLayoutSupport *pSupport) {
  self->vkGetDescriptorSetLayoutSupport(
      toHandle<VkDevice>(device), pCreateInfo, pSupport);
}

#endif  // VK_VERSION_1_1

#if VK_VERSION_1_2

//  void vkResetQueryPool(VkDevice device, VkQueryPool queryPool, uint32_t
//      firstQuery, uint32_t queryCount)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkResetQueryPool(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long queryPool,
    unsigned int firstQuery,
    unsigned int queryCount) {
  self->vkResetQueryPool(
      toHandle<VkDevice>(device), toHandle<VkQueryPool>(queryPool),
      firstQuery, queryCount);
}

//  VkResult vkCreateRenderPass2(VkDevice device, const
//      VkRenderPassCreateInfo2 *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkRenderPass *pRenderPass)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateRenderPass2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkRenderPassCreateInfo2 *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkRenderPass *pRenderPass) {
  return static_cast<int>(self->vkCreateRenderPass2(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator, pRenderPass));
}

//  void vkCmdBeginRenderPass2(VkCommandBuffer commandBuffer, const
//      VkRenderPassBeginInfo *pRenderPassBegin, const VkSubpassBeginInfo
//      *pSubpassBeginInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBeginRenderPass2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkRenderPassBeginInfo *pRenderPassBegin,
    const VkSubpassBeginInfo *pSubpassBeginInfo) {
  self->vkCmdBeginRenderPass2(
      toHandle<VkCommandBuffer>(commandBuffer), pRenderPassBegin,
      pSubpassBeginInfo);
}

//  void vkCmdNextSubpass2(VkCommandBuffer commandBuffer, const
//      VkSubpassBeginInfo *pSubpassBeginInfo, const VkSubpassEndInfo
//      *pSubpassEndInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdNextSubpass2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkSubpassBeginInfo *pSubpassBeginInfo,
    const VkSubpassEndInfo *pSubpassEndInfo) {
  self->vkCmdNextSubpass2(
      toHandle<VkCommandBuffer>(commandBuffer), pSubpassBeginInfo,
      pSubpassEndInfo);
}

//  void vkCmdEndRenderPass2(VkCommandBuffer commandBuffer, const
//      VkSubpassEndInfo *pSubpassEndInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdEndRenderPass2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkSubpassEndInfo *pSubpassEndInfo) {
  self->vkCmdEndRenderPass2(
      toHandle<VkCommandBuffer>(commandBuffer), pSubpassEndInfo);
}

//  VkResult vkGetSemaphoreCounterValue(VkDevice device, VkSemaphore
//      semaphore, uint64_t *pValue)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetSemaphoreCounterValue(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long semaphore,
    uint64_t *pValue) {
  return static_cast<int>(self->vkGetSemaphoreCounterValue(
      toHandle<VkDevice>(device), toHandle<VkSemaphore>(semaphore), pValue));
}

//  VkResult vkWaitSemaphores(VkDevice device, const VkSemaphoreWaitInfo
//      *pWaitInfo, uint64_t timeout)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkWaitSemaphores(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkSemaphoreWaitInfo *pWaitInfo,
    unsigned long long timeout) {
  return static_cast<int>(self->vkWaitSemaphores(
      toHandle<VkDevice>(device), pWaitInfo, timeout));
}

//  VkResult vkSignalSemaphore(VkDevice device, const VkSemaphoreSignalInfo
//      *pSignalInfo)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkSignalSemaphore(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkSemaphoreSignalInfo *pSignalInfo) {
  return static_cast<int>(self->vkSignalSemaphore(
      toHandle<VkDevice>(device), pSignalInfo));
}

//  void vkCmdDrawIndirectCount(VkCommandBuffer commandBuffer, VkBuffer
//      buffer, VkDeviceSize offset, VkBuffer countBuffer, VkDeviceSize
//      countBufferOffset, uint32_t maxDrawCount, uint32_t stride)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDrawIndirectCount(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long buffer,
    unsigned long long offset,
    unsigned long long countBuffer,
    unsigned long long countBufferOffset,
    unsigned int maxDrawCount,
    unsigned int stride) {
  self->vkCmdDrawIndirectCount(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(buffer), offset, toHandle<VkBuffer>(countBuffer),
      countBufferOffset, maxDrawCount, stride);
}

//  void vkCmdDrawIndexedIndirectCount(VkCommandBuffer commandBuffer,
//      VkBuffer buffer, VkDeviceSize offset, VkBuffer countBuffer,
//      VkDeviceSize countBufferOffset, uint32_t maxDrawCount, uint32_t
//      stride)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdDrawIndexedIndirectCount(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long buffer,
    unsigned long long offset,
    unsigned long long countBuffer,
    unsigned long long countBufferOffset,
    unsigned int maxDrawCount,
    unsigned int stride) {
  self->vkCmdDrawIndexedIndirectCount(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(buffer), offset, toHandle<VkBuffer>(countBuffer),
      countBufferOffset, maxDrawCount, stride);
}

//  uint64_t vkGetBufferOpaqueCaptureAddress(VkDevice device, const
//      VkBufferDeviceAddressInfo *pInfo)
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_vkGetBufferOpaqueCaptureAddress(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkBufferDeviceAddressInfo *pInfo) {
  return self->vkGetBufferOpaqueCaptureAddress(
      toHandle<VkDevice>(device), pInfo);
}

//  VkDeviceAddress vkGetBufferDeviceAddress(VkDevice device, const
//      VkBufferDeviceAddressInfo *pInfo)
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_vkGetBufferDeviceAddress(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkBufferDeviceAddressInfo *pInfo) {
  return self->vkGetBufferDeviceAddress(toHandle<VkDevice>(device), pInfo);
}

//  uint64_t vkGetDeviceMemoryOpaqueCaptureAddress(VkDevice device, const
//      VkDeviceMemoryOpaqueCaptureAddressInfo *pInfo)
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_vkGetDeviceMemoryOpaqueCaptureAddress(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDeviceMemoryOpaqueCaptureAddressInfo *pInfo) {
  return self->vkGetDeviceMemoryOpaqueCaptureAddress(
      toHandle<VkDevice>(device), pInfo);
}

#endif  // VK_VERSION_1_2

#if VK_VERSION_1_3

//  void vkGetDeviceBufferMemoryRequirements(VkDevice device, const
//      VkDeviceBufferMemoryRequirements *pInfo, VkMemoryRequirements2
//      *pMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceBufferMemoryRequirements(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDeviceBufferMemoryRequirements *pInfo,
    VkMemoryRequirements2 *pMemoryRequirements) {
  self->vkGetDeviceBufferMemoryRequirements(
      toHandle<VkDevice>(device), pInfo, pMemoryRequirements);
}

//  void vkGetDeviceImageMemoryRequirements(VkDevice device, const
//      VkDeviceImageMemoryRequirements *pInfo, VkMemoryRequirements2
//      *pMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceImageMemoryRequirements(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDeviceImageMemoryRequirements *pInfo,
    VkMemoryRequirements2 *pMemoryRequirements) {
  self->vkGetDeviceImageMemoryRequirements(
      toHandle<VkDevice>(device), pInfo, pMemoryRequirements);
}

//  void vkGetDeviceImageSparseMemoryRequirements(VkDevice device, const
//      VkDeviceImageMemoryRequirements *pInfo, uint32_t
//      *pSparseMemoryRequirementCount, VkSparseImageMemoryRequirements2
//      *pSparseMemoryRequirements)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceImageSparseMemoryRequirements(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDeviceImageMemoryRequirements *pInfo,
    uint32_t *pSparseMemoryRequirementCount,
    VkSparseImageMemoryRequirements2 *pSparseMemoryRequirements) {
  self->vkGetDeviceImageSparseMemoryRequirements(
      toHandle<VkDevice>(device), pInfo, pSparseMemoryRequirementCount,
      pSparseMemoryRequirements);
}

//  void vkCmdSetCullMode(VkCommandBuffer commandBuffer, VkCullModeFlags
//      cullMode)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetCullMode(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int cullMode) {
  self->vkCmdSetCullMode(toHandle<VkCommandBuffer>(commandBuffer), cullMode);
}

//  void vkCmdSetFrontFace(VkCommandBuffer commandBuffer, VkFrontFace
//      frontFace)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetFrontFace(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int frontFace) {
  self->vkCmdSetFrontFace(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkFrontFace>(frontFace));
}

//  void vkCmdSetPrimitiveTopology(VkCommandBuffer commandBuffer,
//      VkPrimitiveTopology primitiveTopology)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetPrimitiveTopology(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int primitiveTopology) {
  self->vkCmdSetPrimitiveTopology(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkPrimitiveTopology>(primitiveTopology));
}

//  void vkCmdSetViewportWithCount(VkCommandBuffer commandBuffer, uint32_t
//      viewportCount, const VkViewport *pViewports)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetViewportWithCount(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int viewportCount,
    const VkViewport *pViewports) {
  self->vkCmdSetViewportWithCount(
      toHandle<VkCommandBuffer>(commandBuffer), viewportCount, pViewports);
}

//  void vkCmdSetScissorWithCount(VkCommandBuffer commandBuffer, uint32_t
//      scissorCount, const VkRect2D *pScissors)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetScissorWithCount(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int scissorCount,
    const VkRect2D *pScissors) {
  self->vkCmdSetScissorWithCount(
      toHandle<VkCommandBuffer>(commandBuffer), scissorCount, pScissors);
}

//  void vkCmdBindVertexBuffers2(VkCommandBuffer commandBuffer, uint32_t
//      firstBinding, uint32_t bindingCount, const VkBuffer *pBuffers, const
//      VkDeviceSize *pOffsets, const VkDeviceSize *pSizes, const
//      VkDeviceSize *pStrides)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBindVertexBuffers2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int firstBinding,
    unsigned int bindingCount,
    const VkBuffer *pBuffers,
    const VkDeviceSize *pOffsets,
    const VkDeviceSize *pSizes,
    const VkDeviceSize *pStrides) {
  self->vkCmdBindVertexBuffers2(
      toHandle<VkCommandBuffer>(commandBuffer), firstBinding,
      bindingCount, pBuffers, pOffsets, pSizes, pStrides);
}

//  void vkCmdSetDepthTestEnable(VkCommandBuffer commandBuffer, VkBool32
//      depthTestEnable)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDepthTestEnable(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    bool depthTestEnable) {
  self->vkCmdSetDepthTestEnable(
      toHandle<VkCommandBuffer>(commandBuffer),
      depthTestEnable ? VK_TRUE : VK_FALSE);
}

//  void vkCmdSetDepthWriteEnable(VkCommandBuffer commandBuffer, VkBool32
//      depthWriteEnable)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDepthWriteEnable(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    bool depthWriteEnable) {
  self->vkCmdSetDepthWriteEnable(
      toHandle<VkCommandBuffer>(commandBuffer),
      depthWriteEnable ? VK_TRUE : VK_FALSE);
}

//  void vkCmdSetDepthCompareOp(VkCommandBuffer commandBuffer, VkCompareOp
//      depthCompareOp)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDepthCompareOp(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int depthCompareOp) {
  self->vkCmdSetDepthCompareOp(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkCompareOp>(depthCompareOp));
}

//  void vkCmdSetDepthBoundsTestEnable(VkCommandBuffer commandBuffer,
//      VkBool32 depthBoundsTestEnable)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDepthBoundsTestEnable(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    bool depthBoundsTestEnable) {
  self->vkCmdSetDepthBoundsTestEnable(
      toHandle<VkCommandBuffer>(commandBuffer),
      depthBoundsTestEnable ? VK_TRUE : VK_FALSE);
}

//  void vkCmdSetStencilTestEnable(VkCommandBuffer commandBuffer, VkBool32
//      stencilTestEnable)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetStencilTestEnable(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    bool stencilTestEnable) {
  self->vkCmdSetStencilTestEnable(
      toHandle<VkCommandBuffer>(commandBuffer),
      stencilTestEnable ? VK_TRUE : VK_FALSE);
}

//  void vkCmdSetStencilOp(VkCommandBuffer commandBuffer, VkStencilFaceFlags
//      faceMask, VkStencilOp failOp, VkStencilOp passOp, VkStencilOp
//      depthFailOp, VkCompareOp compareOp)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetStencilOp(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int faceMask,
    int failOp,
    int passOp,
    int depthFailOp,
    int compareOp) {
  self->vkCmdSetStencilOp(
      toHandle<VkCommandBuffer>(commandBuffer), faceMask,
      static_cast<VkStencilOp>(failOp), static_cast<VkStencilOp>(passOp),
      static_cast<VkStencilOp>(depthFailOp),
      static_cast<VkCompareOp>(compareOp));
}

//  void vkCmdSetRasterizerDiscardEnable(VkCommandBuffer commandBuffer,
//      VkBool32 rasterizerDiscardEnable)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetRasterizerDiscardEnable(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    bool rasterizerDiscardEnable) {
  self->vkCmdSetRasterizerDiscardEnable(
      toHandle<VkCommandBuffer>(commandBuffer),
      rasterizerDiscardEnable ? VK_TRUE : VK_FALSE);
}

//  void vkCmdSetDepthBiasEnable(VkCommandBuffer commandBuffer, VkBool32
//      depthBiasEnable)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetDepthBiasEnable(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    bool depthBiasEnable) {
  self->vkCmdSetDepthBiasEnable(
      toHandle<VkCommandBuffer>(commandBuffer),
      depthBiasEnable ? VK_TRUE : VK_FALSE);
}

//  void vkCmdSetPrimitiveRestartEnable(VkCommandBuffer commandBuffer,
//      VkBool32 primitiveRestartEnable)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetPrimitiveRestartEnable(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    bool primitiveRestartEnable) {
  self->vkCmdSetPrimitiveRestartEnable(
      toHandle<VkCommandBuffer>(commandBuffer),
      primitiveRestartEnable ? VK_TRUE : VK_FALSE);
}

//  VkResult vkCreatePrivateDataSlot(VkDevice device, const
//      VkPrivateDataSlotCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkPrivateDataSlot *pPrivateDataSlot)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreatePrivateDataSlot(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkPrivateDataSlotCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkPrivateDataSlot *pPrivateDataSlot) {
  return static_cast<int>(self->vkCreatePrivateDataSlot(
      toHandle<VkDevice>(device), pCreateInfo, pAllocator,
      pPrivateDataSlot));
}

//  void vkDestroyPrivateDataSlot(VkDevice device, VkPrivateDataSlot
//      privateDataSlot, const VkAllocationCallbacks *pAllocator)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkDestroyPrivateDataSlot(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long privateDataSlot,
    const VkAllocationCallbacks *pAllocator) {
  self->vkDestroyPrivateDataSlot(
      toHandle<VkDevice>(device),
      toHandle<VkPrivateDataSlot>(privateDataSlot), pAllocator);
}

//  VkResult vkSetPrivateData(VkDevice device, VkObjectType objectType,
//      uint64_t objectHandle, VkPrivateDataSlot privateDataSlot, uint64_t
//      data)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkSetPrivateData(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    int objectType,
    unsigned long long objectHandle,
    unsigned long long privateDataSlot,
    unsigned long long data) {
  return static_cast<int>(self->vkSetPrivateData(
      toHandle<VkDevice>(device), static_cast<VkObjectType>(objectType),
      objectHandle, toHandle<VkPrivateDataSlot>(privateDataSlot), data));
}

//  void vkGetPrivateData(VkDevice device, VkObjectType objectType, uint64_t
//      objectHandle, VkPrivateDataSlot privateDataSlot, uint64_t *pData)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPrivateData(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    int objectType,
    unsigned long long objectHandle,
    unsigned long long privateDataSlot,
    uint64_t *pData) {
  self->vkGetPrivateData(
      toHandle<VkDevice>(device), static_cast<VkObjectType>(objectType),
      objectHandle, toHandle<VkPrivateDataSlot>(privateDataSlot), pData);
}

//  void vkCmdCopyBuffer2(VkCommandBuffer commandBuffer, const
//      VkCopyBufferInfo2 *pCopyBufferInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyBuffer2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkCopyBufferInfo2 *pCopyBufferInfo) {
  self->vkCmdCopyBuffer2(
      toHandle<VkCommandBuffer>(commandBuffer), pCopyBufferInfo);
}

//  void vkCmdCopyImage2(VkCommandBuffer commandBuffer, const
//      VkCopyImageInfo2 *pCopyImageInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyImage2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkCopyImageInfo2 *pCopyImageInfo) {
  self->vkCmdCopyImage2(
      toHandle<VkCommandBuffer>(commandBuffer), pCopyImageInfo);
}

//  void vkCmdBlitImage2(VkCommandBuffer commandBuffer, const
//      VkBlitImageInfo2 *pBlitImageInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBlitImage2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkBlitImageInfo2 *pBlitImageInfo) {
  self->vkCmdBlitImage2(
      toHandle<VkCommandBuffer>(commandBuffer), pBlitImageInfo);
}

//  void vkCmdCopyBufferToImage2(VkCommandBuffer commandBuffer, const
//      VkCopyBufferToImageInfo2 *pCopyBufferToImageInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyBufferToImage2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkCopyBufferToImageInfo2 *pCopyBufferToImageInfo) {
  self->vkCmdCopyBufferToImage2(
      toHandle<VkCommandBuffer>(commandBuffer), pCopyBufferToImageInfo);
}

//  void vkCmdCopyImageToBuffer2(VkCommandBuffer commandBuffer, const
//      VkCopyImageToBufferInfo2 *pCopyImageToBufferInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdCopyImageToBuffer2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkCopyImageToBufferInfo2 *pCopyImageToBufferInfo) {
  self->vkCmdCopyImageToBuffer2(
      toHandle<VkCommandBuffer>(commandBuffer), pCopyImageToBufferInfo);
}

//  void vkCmdResolveImage2(VkCommandBuffer commandBuffer, const
//      VkResolveImageInfo2 *pResolveImageInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdResolveImage2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkResolveImageInfo2 *pResolveImageInfo) {
  self->vkCmdResolveImage2(
      toHandle<VkCommandBuffer>(commandBuffer), pResolveImageInfo);
}

//  void vkCmdSetEvent2(VkCommandBuffer commandBuffer, VkEvent event, const
//      VkDependencyInfo *pDependencyInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetEvent2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long event,
    const VkDependencyInfo *pDependencyInfo) {
  self->vkCmdSetEvent2(
      toHandle<VkCommandBuffer>(commandBuffer), toHandle<VkEvent>(event),
      pDependencyInfo);
}

//  void vkCmdResetEvent2(VkCommandBuffer commandBuffer, VkEvent event,
//      VkPipelineStageFlags2 stageMask)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdResetEvent2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long event,
    unsigned long long stageMask) {
  self->vkCmdResetEvent2(
      toHandle<VkCommandBuffer>(commandBuffer), toHandle<VkEvent>(event),
      stageMask);
}

//  void vkCmdWaitEvents2(VkCommandBuffer commandBuffer, uint32_t eventCount,
//      const VkEvent *pEvents, const VkDependencyInfo *pDependencyInfos)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdWaitEvents2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int eventCount,
    const VkEvent *pEvents,
    const VkDependencyInfo *pDependencyInfos) {
  self->vkCmdWaitEvents2(
      toHandle<VkCommandBuffer>(commandBuffer), eventCount, pEvents,
      pDependencyInfos);
}

//  void vkCmdPipelineBarrier2(VkCommandBuffer commandBuffer, const
//      VkDependencyInfo *pDependencyInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPipelineBarrier2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkDependencyInfo *pDependencyInfo) {
  self->vkCmdPipelineBarrier2(
      toHandle<VkCommandBuffer>(commandBuffer), pDependencyInfo);
}

//  VkResult vkQueueSubmit2(VkQueue queue, uint32_t submitCount, const
//      VkSubmitInfo2 *pSubmits, VkFence fence)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkQueueSubmit2(
    QVulkanDeviceFunctions *self,
    unsigned long long queue,
    unsigned int submitCount,
    const VkSubmitInfo2 *pSubmits,
    unsigned long long fence) {
  return static_cast<int>(self->vkQueueSubmit2(
      toHandle<VkQueue>(queue), submitCount, pSubmits,
      toHandle<VkFence>(fence)));
}

//  void vkCmdWriteTimestamp2(VkCommandBuffer commandBuffer,
//      VkPipelineStageFlags2 stage, VkQueryPool queryPool, uint32_t query)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdWriteTimestamp2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long stage,
    unsigned long long queryPool,
    unsigned int query) {
  self->vkCmdWriteTimestamp2(
      toHandle<VkCommandBuffer>(commandBuffer), stage,
      toHandle<VkQueryPool>(queryPool), query);
}

//  void vkCmdBeginRendering(VkCommandBuffer commandBuffer, const
//      VkRenderingInfo *pRenderingInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBeginRendering(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkRenderingInfo *pRenderingInfo) {
  self->vkCmdBeginRendering(
      toHandle<VkCommandBuffer>(commandBuffer), pRenderingInfo);
}

//  void vkCmdEndRendering(VkCommandBuffer commandBuffer)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdEndRendering(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer) {
  self->vkCmdEndRendering(toHandle<VkCommandBuffer>(commandBuffer));
}

#endif  // VK_VERSION_1_3

#if VK_VERSION_1_4

//  void vkGetRenderingAreaGranularity(VkDevice device, const
//      VkRenderingAreaInfo *pRenderingAreaInfo, VkExtent2D *pGranularity)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetRenderingAreaGranularity(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkRenderingAreaInfo *pRenderingAreaInfo,
    VkExtent2D *pGranularity) {
  self->vkGetRenderingAreaGranularity(
      toHandle<VkDevice>(device), pRenderingAreaInfo, pGranularity);
}

//  void vkCmdPushDescriptorSet(VkCommandBuffer commandBuffer,
//      VkPipelineBindPoint pipelineBindPoint, VkPipelineLayout layout,
//      uint32_t set, uint32_t descriptorWriteCount, const
//      VkWriteDescriptorSet *pDescriptorWrites)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPushDescriptorSet(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    int pipelineBindPoint,
    unsigned long long layout,
    unsigned int set,
    unsigned int descriptorWriteCount,
    const VkWriteDescriptorSet *pDescriptorWrites) {
  self->vkCmdPushDescriptorSet(
      toHandle<VkCommandBuffer>(commandBuffer),
      static_cast<VkPipelineBindPoint>(pipelineBindPoint),
      toHandle<VkPipelineLayout>(layout), set, descriptorWriteCount,
      pDescriptorWrites);
}

//  void vkCmdPushDescriptorSetWithTemplate(VkCommandBuffer commandBuffer,
//      VkDescriptorUpdateTemplate descriptorUpdateTemplate, VkPipelineLayout
//      layout, uint32_t set, const void *pData)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPushDescriptorSetWithTemplate(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long descriptorUpdateTemplate,
    unsigned long long layout,
    unsigned int set,
    const void *pData) {
  self->vkCmdPushDescriptorSetWithTemplate(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkDescriptorUpdateTemplate>(descriptorUpdateTemplate),
      toHandle<VkPipelineLayout>(layout), set, pData);
}

//  void vkCmdSetLineStipple(VkCommandBuffer commandBuffer, uint32_t
//      lineStippleFactor, uint16_t lineStipplePattern)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetLineStipple(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned int lineStippleFactor,
    unsigned short lineStipplePattern) {
  self->vkCmdSetLineStipple(
      toHandle<VkCommandBuffer>(commandBuffer), lineStippleFactor,
      lineStipplePattern);
}

//  void vkCmdBindIndexBuffer2(VkCommandBuffer commandBuffer, VkBuffer
//      buffer, VkDeviceSize offset, VkDeviceSize size, VkIndexType
//      indexType)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBindIndexBuffer2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    unsigned long long buffer,
    unsigned long long offset,
    unsigned long long size,
    int indexType) {
  self->vkCmdBindIndexBuffer2(
      toHandle<VkCommandBuffer>(commandBuffer),
      toHandle<VkBuffer>(buffer), offset, size,
      static_cast<VkIndexType>(indexType));
}

//  VkResult vkCopyMemoryToImage(VkDevice device, const
//      VkCopyMemoryToImageInfo *pCopyMemoryToImageInfo)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCopyMemoryToImage(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkCopyMemoryToImageInfo *pCopyMemoryToImageInfo) {
  return static_cast<int>(self->vkCopyMemoryToImage(
      toHandle<VkDevice>(device), pCopyMemoryToImageInfo));
}

//  VkResult vkCopyImageToMemory(VkDevice device, const
//      VkCopyImageToMemoryInfo *pCopyImageToMemoryInfo)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCopyImageToMemory(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkCopyImageToMemoryInfo *pCopyImageToMemoryInfo) {
  return static_cast<int>(self->vkCopyImageToMemory(
      toHandle<VkDevice>(device), pCopyImageToMemoryInfo));
}

//  VkResult vkCopyImageToImage(VkDevice device, const VkCopyImageToImageInfo
//      *pCopyImageToImageInfo)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCopyImageToImage(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkCopyImageToImageInfo *pCopyImageToImageInfo) {
  return static_cast<int>(self->vkCopyImageToImage(
      toHandle<VkDevice>(device), pCopyImageToImageInfo));
}

//  VkResult vkTransitionImageLayout(VkDevice device, uint32_t
//      transitionCount, const VkHostImageLayoutTransitionInfo *pTransitions)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkTransitionImageLayout(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned int transitionCount,
    const VkHostImageLayoutTransitionInfo *pTransitions) {
  return static_cast<int>(self->vkTransitionImageLayout(
      toHandle<VkDevice>(device), transitionCount, pTransitions));
}

//  void vkGetImageSubresourceLayout2(VkDevice device, VkImage image, const
//      VkImageSubresource2 *pSubresource, VkSubresourceLayout2 *pLayout)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetImageSubresourceLayout2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    unsigned long long image,
    const VkImageSubresource2 *pSubresource,
    VkSubresourceLayout2 *pLayout) {
  self->vkGetImageSubresourceLayout2(
      toHandle<VkDevice>(device), toHandle<VkImage>(image), pSubresource,
      pLayout);
}

//  void vkGetDeviceImageSubresourceLayout(VkDevice device, const
//      VkDeviceImageSubresourceInfo *pInfo, VkSubresourceLayout2 *pLayout)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetDeviceImageSubresourceLayout(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkDeviceImageSubresourceInfo *pInfo,
    VkSubresourceLayout2 *pLayout) {
  self->vkGetDeviceImageSubresourceLayout(
      toHandle<VkDevice>(device), pInfo, pLayout);
}

//  VkResult vkMapMemory2(VkDevice device, const VkMemoryMapInfo
//      *pMemoryMapInfo, void **ppData)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkMapMemory2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkMemoryMapInfo *pMemoryMapInfo,
    void **ppData) {
  return static_cast<int>(self->vkMapMemory2(
      toHandle<VkDevice>(device), pMemoryMapInfo, ppData));
}

//  VkResult vkUnmapMemory2(VkDevice device, const VkMemoryUnmapInfo
//      *pMemoryUnmapInfo)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkUnmapMemory2(
    QVulkanDeviceFunctions *self,
    unsigned long long device,
    const VkMemoryUnmapInfo *pMemoryUnmapInfo) {
  return static_cast<int>(self->vkUnmapMemory2(
      toHandle<VkDevice>(device), pMemoryUnmapInfo));
}

//  void vkCmdBindDescriptorSets2(VkCommandBuffer commandBuffer, const
//      VkBindDescriptorSetsInfo *pBindDescriptorSetsInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdBindDescriptorSets2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkBindDescriptorSetsInfo *pBindDescriptorSetsInfo) {
  self->vkCmdBindDescriptorSets2(
      toHandle<VkCommandBuffer>(commandBuffer), pBindDescriptorSetsInfo);
}

//  void vkCmdPushConstants2(VkCommandBuffer commandBuffer, const
//      VkPushConstantsInfo *pPushConstantsInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPushConstants2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkPushConstantsInfo *pPushConstantsInfo) {
  self->vkCmdPushConstants2(
      toHandle<VkCommandBuffer>(commandBuffer), pPushConstantsInfo);
}

//  void vkCmdPushDescriptorSet2(VkCommandBuffer commandBuffer, const
//      VkPushDescriptorSetInfo *pPushDescriptorSetInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPushDescriptorSet2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkPushDescriptorSetInfo *pPushDescriptorSetInfo) {
  self->vkCmdPushDescriptorSet2(
      toHandle<VkCommandBuffer>(commandBuffer), pPushDescriptorSetInfo);
}

//  void vkCmdPushDescriptorSetWithTemplate2(VkCommandBuffer commandBuffer,
//      const VkPushDescriptorSetWithTemplateInfo
//      *pPushDescriptorSetWithTemplateInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdPushDescriptorSetWithTemplate2(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkPushDescriptorSetWithTemplateInfo
        *pPushDescriptorSetWithTemplateInfo) {
  self->vkCmdPushDescriptorSetWithTemplate2(
      toHandle<VkCommandBuffer>(commandBuffer),
      pPushDescriptorSetWithTemplateInfo);
}

//  void vkCmdSetRenderingAttachmentLocations(VkCommandBuffer commandBuffer,
//      const VkRenderingAttachmentLocationInfo *pLocationInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetRenderingAttachmentLocations(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkRenderingAttachmentLocationInfo *pLocationInfo) {
  self->vkCmdSetRenderingAttachmentLocations(
      toHandle<VkCommandBuffer>(commandBuffer), pLocationInfo);
}

//  void vkCmdSetRenderingInputAttachmentIndices(VkCommandBuffer
//      commandBuffer, const VkRenderingInputAttachmentIndexInfo
//      *pInputAttachmentIndexInfo)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkCmdSetRenderingInputAttachmentIndices(
    QVulkanDeviceFunctions *self,
    unsigned long long commandBuffer,
    const VkRenderingInputAttachmentIndexInfo *pInputAttachmentIndexInfo) {
  self->vkCmdSetRenderingInputAttachmentIndices(
      toHandle<VkCommandBuffer>(commandBuffer), pInputAttachmentIndexInfo);
}

#endif  // VK_VERSION_1_4

#endif  // __has_include(<vulkan/vulkan.h>)
#endif  // QT_CONFIG(vulkan)
