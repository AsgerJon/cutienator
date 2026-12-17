//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt: the rituals of QVulkanFunctions,
//  one for each function of Vulkan it declares. An eldritch class: a program
//  cannot make one, and 'QVulkanInstance.functions()' gives one.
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

//  VkResult vkEnumeratePhysicalDevices(VkInstance instance, uint32_t
//      *pPhysicalDeviceCount, VkPhysicalDevice *pPhysicalDevices)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkEnumeratePhysicalDevices(
    QVulkanFunctions *self,
    unsigned long long instance,
    uint32_t *pPhysicalDeviceCount,
    VkPhysicalDevice *pPhysicalDevices) {
  return static_cast<int>(self->vkEnumeratePhysicalDevices(
      toHandle<VkInstance>(instance), pPhysicalDeviceCount,
      pPhysicalDevices));
}

//  PFN_vkVoidFunction vkGetDeviceProcAddr(VkDevice device, const char
//      *pName)
extern "C" Q_DECL_EXPORT
void *ritual_cute_vkGetDeviceProcAddr(
    QVulkanFunctions *self,
    unsigned long long device,
    const char *pName) {
  return reinterpret_cast<void *>(self->vkGetDeviceProcAddr(
      toHandle<VkDevice>(device), pName));
}

//  void vkGetPhysicalDeviceProperties(VkPhysicalDevice physicalDevice,
//      VkPhysicalDeviceProperties *pProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    VkPhysicalDeviceProperties *pProperties) {
  self->vkGetPhysicalDeviceProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pProperties);
}

//  void vkGetPhysicalDeviceQueueFamilyProperties(VkPhysicalDevice
//      physicalDevice, uint32_t *pQueueFamilyPropertyCount,
//      VkQueueFamilyProperties *pQueueFamilyProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceQueueFamilyProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    uint32_t *pQueueFamilyPropertyCount,
    VkQueueFamilyProperties *pQueueFamilyProperties) {
  self->vkGetPhysicalDeviceQueueFamilyProperties(
      toHandle<VkPhysicalDevice>(physicalDevice),
      pQueueFamilyPropertyCount, pQueueFamilyProperties);
}

//  void vkGetPhysicalDeviceMemoryProperties(VkPhysicalDevice physicalDevice,
//      VkPhysicalDeviceMemoryProperties *pMemoryProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceMemoryProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    VkPhysicalDeviceMemoryProperties *pMemoryProperties) {
  self->vkGetPhysicalDeviceMemoryProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pMemoryProperties);
}

//  void vkGetPhysicalDeviceFeatures(VkPhysicalDevice physicalDevice,
//      VkPhysicalDeviceFeatures *pFeatures)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceFeatures(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    VkPhysicalDeviceFeatures *pFeatures) {
  self->vkGetPhysicalDeviceFeatures(
      toHandle<VkPhysicalDevice>(physicalDevice), pFeatures);
}

//  void vkGetPhysicalDeviceFormatProperties(VkPhysicalDevice physicalDevice,
//      VkFormat format, VkFormatProperties *pFormatProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceFormatProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    int format,
    VkFormatProperties *pFormatProperties) {
  self->vkGetPhysicalDeviceFormatProperties(
      toHandle<VkPhysicalDevice>(physicalDevice),
      static_cast<VkFormat>(format), pFormatProperties);
}

//  VkResult vkGetPhysicalDeviceImageFormatProperties(VkPhysicalDevice
//      physicalDevice, VkFormat format, VkImageType type, VkImageTiling
//      tiling, VkImageUsageFlags usage, VkImageCreateFlags flags,
//      VkImageFormatProperties *pImageFormatProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetPhysicalDeviceImageFormatProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    int format,
    int type,
    int tiling,
    unsigned int usage,
    unsigned int flags,
    VkImageFormatProperties *pImageFormatProperties) {
  return static_cast<int>(self->vkGetPhysicalDeviceImageFormatProperties(
      toHandle<VkPhysicalDevice>(physicalDevice),
      static_cast<VkFormat>(format), static_cast<VkImageType>(type),
      static_cast<VkImageTiling>(tiling), usage, flags,
      pImageFormatProperties));
}

//  VkResult vkCreateDevice(VkPhysicalDevice physicalDevice, const
//      VkDeviceCreateInfo *pCreateInfo, const VkAllocationCallbacks
//      *pAllocator, VkDevice *pDevice)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkCreateDevice(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    const VkDeviceCreateInfo *pCreateInfo,
    const VkAllocationCallbacks *pAllocator,
    VkDevice *pDevice) {
  return static_cast<int>(self->vkCreateDevice(
      toHandle<VkPhysicalDevice>(physicalDevice), pCreateInfo, pAllocator,
      pDevice));
}

//  VkResult vkEnumerateInstanceLayerProperties(uint32_t *pPropertyCount,
//      VkLayerProperties *pProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkEnumerateInstanceLayerProperties(
    QVulkanFunctions *self,
    uint32_t *pPropertyCount,
    VkLayerProperties *pProperties) {
  return static_cast<int>(self->vkEnumerateInstanceLayerProperties(
      pPropertyCount, pProperties));
}

//  VkResult vkEnumerateInstanceExtensionProperties(const char *pLayerName,
//      uint32_t *pPropertyCount, VkExtensionProperties *pProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkEnumerateInstanceExtensionProperties(
    QVulkanFunctions *self,
    const char *pLayerName,
    uint32_t *pPropertyCount,
    VkExtensionProperties *pProperties) {
  return static_cast<int>(self->vkEnumerateInstanceExtensionProperties(
      pLayerName, pPropertyCount, pProperties));
}

//  VkResult vkEnumerateDeviceLayerProperties(VkPhysicalDevice
//      physicalDevice, uint32_t *pPropertyCount, VkLayerProperties
//      *pProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkEnumerateDeviceLayerProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    uint32_t *pPropertyCount,
    VkLayerProperties *pProperties) {
  return static_cast<int>(self->vkEnumerateDeviceLayerProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pPropertyCount,
      pProperties));
}

//  VkResult vkEnumerateDeviceExtensionProperties(VkPhysicalDevice
//      physicalDevice, const char *pLayerName, uint32_t *pPropertyCount,
//      VkExtensionProperties *pProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkEnumerateDeviceExtensionProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    const char *pLayerName,
    uint32_t *pPropertyCount,
    VkExtensionProperties *pProperties) {
  return static_cast<int>(self->vkEnumerateDeviceExtensionProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pLayerName,
      pPropertyCount, pProperties));
}

//  void vkGetPhysicalDeviceSparseImageFormatProperties(VkPhysicalDevice
//      physicalDevice, VkFormat format, VkImageType type,
//      VkSampleCountFlagBits samples, VkImageUsageFlags usage, VkImageTiling
//      tiling, uint32_t *pPropertyCount, VkSparseImageFormatProperties
//      *pProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceSparseImageFormatProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    int format,
    int type,
    int samples,
    unsigned int usage,
    int tiling,
    uint32_t *pPropertyCount,
    VkSparseImageFormatProperties *pProperties) {
  self->vkGetPhysicalDeviceSparseImageFormatProperties(
      toHandle<VkPhysicalDevice>(physicalDevice),
      static_cast<VkFormat>(format), static_cast<VkImageType>(type),
      static_cast<VkSampleCountFlagBits>(samples), usage,
      static_cast<VkImageTiling>(tiling), pPropertyCount, pProperties);
}

#endif  // VK_VERSION_1_0

#if VK_VERSION_1_1

//  void vkGetPhysicalDeviceFeatures2(VkPhysicalDevice physicalDevice,
//      VkPhysicalDeviceFeatures2 *pFeatures)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceFeatures2(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    VkPhysicalDeviceFeatures2 *pFeatures) {
  self->vkGetPhysicalDeviceFeatures2(
      toHandle<VkPhysicalDevice>(physicalDevice), pFeatures);
}

//  void vkGetPhysicalDeviceProperties2(VkPhysicalDevice physicalDevice,
//      VkPhysicalDeviceProperties2 *pProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceProperties2(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    VkPhysicalDeviceProperties2 *pProperties) {
  self->vkGetPhysicalDeviceProperties2(
      toHandle<VkPhysicalDevice>(physicalDevice), pProperties);
}

//  void vkGetPhysicalDeviceFormatProperties2(VkPhysicalDevice
//      physicalDevice, VkFormat format, VkFormatProperties2
//      *pFormatProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceFormatProperties2(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    int format,
    VkFormatProperties2 *pFormatProperties) {
  self->vkGetPhysicalDeviceFormatProperties2(
      toHandle<VkPhysicalDevice>(physicalDevice),
      static_cast<VkFormat>(format), pFormatProperties);
}

//  VkResult vkGetPhysicalDeviceImageFormatProperties2(VkPhysicalDevice
//      physicalDevice, const VkPhysicalDeviceImageFormatInfo2
//      *pImageFormatInfo, VkImageFormatProperties2 *pImageFormatProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetPhysicalDeviceImageFormatProperties2(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    const VkPhysicalDeviceImageFormatInfo2 *pImageFormatInfo,
    VkImageFormatProperties2 *pImageFormatProperties) {
  return static_cast<int>(self->vkGetPhysicalDeviceImageFormatProperties2(
      toHandle<VkPhysicalDevice>(physicalDevice), pImageFormatInfo,
      pImageFormatProperties));
}

//  void vkGetPhysicalDeviceQueueFamilyProperties2(VkPhysicalDevice
//      physicalDevice, uint32_t *pQueueFamilyPropertyCount,
//      VkQueueFamilyProperties2 *pQueueFamilyProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceQueueFamilyProperties2(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    uint32_t *pQueueFamilyPropertyCount,
    VkQueueFamilyProperties2 *pQueueFamilyProperties) {
  self->vkGetPhysicalDeviceQueueFamilyProperties2(
      toHandle<VkPhysicalDevice>(physicalDevice),
      pQueueFamilyPropertyCount, pQueueFamilyProperties);
}

//  void vkGetPhysicalDeviceMemoryProperties2(VkPhysicalDevice
//      physicalDevice, VkPhysicalDeviceMemoryProperties2 *pMemoryProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceMemoryProperties2(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    VkPhysicalDeviceMemoryProperties2 *pMemoryProperties) {
  self->vkGetPhysicalDeviceMemoryProperties2(
      toHandle<VkPhysicalDevice>(physicalDevice), pMemoryProperties);
}

//  void vkGetPhysicalDeviceSparseImageFormatProperties2(VkPhysicalDevice
//      physicalDevice, const VkPhysicalDeviceSparseImageFormatInfo2
//      *pFormatInfo, uint32_t *pPropertyCount,
//      VkSparseImageFormatProperties2 *pProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceSparseImageFormatProperties2(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    const VkPhysicalDeviceSparseImageFormatInfo2 *pFormatInfo,
    uint32_t *pPropertyCount,
    VkSparseImageFormatProperties2 *pProperties) {
  self->vkGetPhysicalDeviceSparseImageFormatProperties2(
      toHandle<VkPhysicalDevice>(physicalDevice), pFormatInfo,
      pPropertyCount, pProperties);
}

//  void vkGetPhysicalDeviceExternalBufferProperties(VkPhysicalDevice
//      physicalDevice, const VkPhysicalDeviceExternalBufferInfo
//      *pExternalBufferInfo, VkExternalBufferProperties
//      *pExternalBufferProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceExternalBufferProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    const VkPhysicalDeviceExternalBufferInfo *pExternalBufferInfo,
    VkExternalBufferProperties *pExternalBufferProperties) {
  self->vkGetPhysicalDeviceExternalBufferProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pExternalBufferInfo,
      pExternalBufferProperties);
}

//  void vkGetPhysicalDeviceExternalSemaphoreProperties(VkPhysicalDevice
//      physicalDevice, const VkPhysicalDeviceExternalSemaphoreInfo
//      *pExternalSemaphoreInfo, VkExternalSemaphoreProperties
//      *pExternalSemaphoreProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceExternalSemaphoreProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    const VkPhysicalDeviceExternalSemaphoreInfo *pExternalSemaphoreInfo,
    VkExternalSemaphoreProperties *pExternalSemaphoreProperties) {
  self->vkGetPhysicalDeviceExternalSemaphoreProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pExternalSemaphoreInfo,
      pExternalSemaphoreProperties);
}

//  void vkGetPhysicalDeviceExternalFenceProperties(VkPhysicalDevice
//      physicalDevice, const VkPhysicalDeviceExternalFenceInfo
//      *pExternalFenceInfo, VkExternalFenceProperties
//      *pExternalFenceProperties)
extern "C" Q_DECL_EXPORT
void ritual_cute_vkGetPhysicalDeviceExternalFenceProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    const VkPhysicalDeviceExternalFenceInfo *pExternalFenceInfo,
    VkExternalFenceProperties *pExternalFenceProperties) {
  self->vkGetPhysicalDeviceExternalFenceProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pExternalFenceInfo,
      pExternalFenceProperties);
}

//  VkResult vkEnumeratePhysicalDeviceGroups(VkInstance instance, uint32_t
//      *pPhysicalDeviceGroupCount, VkPhysicalDeviceGroupProperties
//      *pPhysicalDeviceGroupProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkEnumeratePhysicalDeviceGroups(
    QVulkanFunctions *self,
    unsigned long long instance,
    uint32_t *pPhysicalDeviceGroupCount,
    VkPhysicalDeviceGroupProperties *pPhysicalDeviceGroupProperties) {
  return static_cast<int>(self->vkEnumeratePhysicalDeviceGroups(
      toHandle<VkInstance>(instance), pPhysicalDeviceGroupCount,
      pPhysicalDeviceGroupProperties));
}

#endif  // VK_VERSION_1_1

#if VK_VERSION_1_3

//  VkResult vkGetPhysicalDeviceToolProperties(VkPhysicalDevice
//      physicalDevice, uint32_t *pToolCount, VkPhysicalDeviceToolProperties
//      *pToolProperties)
extern "C" Q_DECL_EXPORT
int ritual_cute_vkGetPhysicalDeviceToolProperties(
    QVulkanFunctions *self,
    unsigned long long physicalDevice,
    uint32_t *pToolCount,
    VkPhysicalDeviceToolProperties *pToolProperties) {
  return static_cast<int>(self->vkGetPhysicalDeviceToolProperties(
      toHandle<VkPhysicalDevice>(physicalDevice), pToolCount,
      pToolProperties));
}

#endif  // VK_VERSION_1_3

//  how many bytes a struct of Vulkan takes, by its name, 0 for a name that
//      is not here: so Python sees a memory that is too short for it
extern "C" Q_DECL_EXPORT
long long ritual_cute_vulkan_size_of(const char *name) {
  static const struct {
    const char *name;
    size_t size;
  } known[] = {
#if VK_VERSION_1_0
    {"VkAllocationCallbacks", sizeof(VkAllocationCallbacks)},
    {"VkBindSparseInfo", sizeof(VkBindSparseInfo)},
    {"VkBufferCopy", sizeof(VkBufferCopy)},
    {"VkBufferCreateInfo", sizeof(VkBufferCreateInfo)},
    {"VkBufferImageCopy", sizeof(VkBufferImageCopy)},
    {"VkBufferMemoryBarrier", sizeof(VkBufferMemoryBarrier)},
    {"VkBufferViewCreateInfo", sizeof(VkBufferViewCreateInfo)},
    {"VkClearAttachment", sizeof(VkClearAttachment)},
    {"VkClearColorValue", sizeof(VkClearColorValue)},
    {"VkClearDepthStencilValue", sizeof(VkClearDepthStencilValue)},
    {"VkClearRect", sizeof(VkClearRect)},
    {"VkCommandBufferAllocateInfo", sizeof(VkCommandBufferAllocateInfo)},
    {"VkCommandBufferBeginInfo", sizeof(VkCommandBufferBeginInfo)},
    {"VkCommandPoolCreateInfo", sizeof(VkCommandPoolCreateInfo)},
    {"VkComputePipelineCreateInfo", sizeof(VkComputePipelineCreateInfo)},
    {"VkCopyDescriptorSet", sizeof(VkCopyDescriptorSet)},
    {"VkDescriptorPoolCreateInfo", sizeof(VkDescriptorPoolCreateInfo)},
    {"VkDescriptorSetAllocateInfo", sizeof(VkDescriptorSetAllocateInfo)},
    {"VkDescriptorSetLayoutCreateInfo",
     sizeof(VkDescriptorSetLayoutCreateInfo)},
    {"VkDeviceCreateInfo", sizeof(VkDeviceCreateInfo)},
    {"VkEventCreateInfo", sizeof(VkEventCreateInfo)},
    {"VkExtensionProperties", sizeof(VkExtensionProperties)},
    {"VkExtent2D", sizeof(VkExtent2D)},
    {"VkFenceCreateInfo", sizeof(VkFenceCreateInfo)},
    {"VkFormatProperties", sizeof(VkFormatProperties)},
    {"VkFramebufferCreateInfo", sizeof(VkFramebufferCreateInfo)},
    {"VkGraphicsPipelineCreateInfo", sizeof(VkGraphicsPipelineCreateInfo)},
    {"VkImageBlit", sizeof(VkImageBlit)},
    {"VkImageCopy", sizeof(VkImageCopy)},
    {"VkImageCreateInfo", sizeof(VkImageCreateInfo)},
    {"VkImageFormatProperties", sizeof(VkImageFormatProperties)},
    {"VkImageMemoryBarrier", sizeof(VkImageMemoryBarrier)},
    {"VkImageResolve", sizeof(VkImageResolve)},
    {"VkImageSubresource", sizeof(VkImageSubresource)},
    {"VkImageSubresourceRange", sizeof(VkImageSubresourceRange)},
    {"VkImageViewCreateInfo", sizeof(VkImageViewCreateInfo)},
    {"VkLayerProperties", sizeof(VkLayerProperties)},
    {"VkMappedMemoryRange", sizeof(VkMappedMemoryRange)},
    {"VkMemoryAllocateInfo", sizeof(VkMemoryAllocateInfo)},
    {"VkMemoryBarrier", sizeof(VkMemoryBarrier)},
    {"VkMemoryRequirements", sizeof(VkMemoryRequirements)},
    {"VkPhysicalDeviceFeatures", sizeof(VkPhysicalDeviceFeatures)},
    {"VkPhysicalDeviceMemoryProperties",
     sizeof(VkPhysicalDeviceMemoryProperties)},
    {"VkPhysicalDeviceProperties", sizeof(VkPhysicalDeviceProperties)},
    {"VkPipelineCacheCreateInfo", sizeof(VkPipelineCacheCreateInfo)},
    {"VkPipelineLayoutCreateInfo", sizeof(VkPipelineLayoutCreateInfo)},
    {"VkQueryPoolCreateInfo", sizeof(VkQueryPoolCreateInfo)},
    {"VkQueueFamilyProperties", sizeof(VkQueueFamilyProperties)},
    {"VkRect2D", sizeof(VkRect2D)},
    {"VkRenderPassBeginInfo", sizeof(VkRenderPassBeginInfo)},
    {"VkRenderPassCreateInfo", sizeof(VkRenderPassCreateInfo)},
    {"VkSamplerCreateInfo", sizeof(VkSamplerCreateInfo)},
    {"VkSemaphoreCreateInfo", sizeof(VkSemaphoreCreateInfo)},
    {"VkShaderModuleCreateInfo", sizeof(VkShaderModuleCreateInfo)},
    {"VkSparseImageFormatProperties", sizeof(VkSparseImageFormatProperties)},
    {"VkSparseImageMemoryRequirements",
     sizeof(VkSparseImageMemoryRequirements)},
    {"VkSubmitInfo", sizeof(VkSubmitInfo)},
    {"VkSubresourceLayout", sizeof(VkSubresourceLayout)},
    {"VkViewport", sizeof(VkViewport)},
    {"VkWriteDescriptorSet", sizeof(VkWriteDescriptorSet)},
#endif
#if VK_VERSION_1_1
    {"VkBindBufferMemoryInfo", sizeof(VkBindBufferMemoryInfo)},
    {"VkBindImageMemoryInfo", sizeof(VkBindImageMemoryInfo)},
    {"VkBufferMemoryRequirementsInfo2",
     sizeof(VkBufferMemoryRequirementsInfo2)},
    {"VkDescriptorSetLayoutSupport", sizeof(VkDescriptorSetLayoutSupport)},
    {"VkDescriptorUpdateTemplateCreateInfo",
     sizeof(VkDescriptorUpdateTemplateCreateInfo)},
    {"VkDeviceQueueInfo2", sizeof(VkDeviceQueueInfo2)},
    {"VkExternalBufferProperties", sizeof(VkExternalBufferProperties)},
    {"VkExternalFenceProperties", sizeof(VkExternalFenceProperties)},
    {"VkExternalSemaphoreProperties", sizeof(VkExternalSemaphoreProperties)},
    {"VkFormatProperties2", sizeof(VkFormatProperties2)},
    {"VkImageFormatProperties2", sizeof(VkImageFormatProperties2)},
    {"VkImageMemoryRequirementsInfo2",
     sizeof(VkImageMemoryRequirementsInfo2)},
    {"VkImageSparseMemoryRequirementsInfo2",
     sizeof(VkImageSparseMemoryRequirementsInfo2)},
    {"VkMemoryRequirements2", sizeof(VkMemoryRequirements2)},
    {"VkPhysicalDeviceExternalBufferInfo",
     sizeof(VkPhysicalDeviceExternalBufferInfo)},
    {"VkPhysicalDeviceExternalFenceInfo",
     sizeof(VkPhysicalDeviceExternalFenceInfo)},
    {"VkPhysicalDeviceExternalSemaphoreInfo",
     sizeof(VkPhysicalDeviceExternalSemaphoreInfo)},
    {"VkPhysicalDeviceFeatures2", sizeof(VkPhysicalDeviceFeatures2)},
    {"VkPhysicalDeviceGroupProperties",
     sizeof(VkPhysicalDeviceGroupProperties)},
    {"VkPhysicalDeviceImageFormatInfo2",
     sizeof(VkPhysicalDeviceImageFormatInfo2)},
    {"VkPhysicalDeviceMemoryProperties2",
     sizeof(VkPhysicalDeviceMemoryProperties2)},
    {"VkPhysicalDeviceProperties2", sizeof(VkPhysicalDeviceProperties2)},
    {"VkPhysicalDeviceSparseImageFormatInfo2",
     sizeof(VkPhysicalDeviceSparseImageFormatInfo2)},
    {"VkQueueFamilyProperties2", sizeof(VkQueueFamilyProperties2)},
    {"VkSamplerYcbcrConversionCreateInfo",
     sizeof(VkSamplerYcbcrConversionCreateInfo)},
    {"VkSparseImageFormatProperties2",
     sizeof(VkSparseImageFormatProperties2)},
    {"VkSparseImageMemoryRequirements2",
     sizeof(VkSparseImageMemoryRequirements2)},
#endif
#if VK_VERSION_1_2
    {"VkBufferDeviceAddressInfo", sizeof(VkBufferDeviceAddressInfo)},
    {"VkDeviceMemoryOpaqueCaptureAddressInfo",
     sizeof(VkDeviceMemoryOpaqueCaptureAddressInfo)},
    {"VkRenderPassCreateInfo2", sizeof(VkRenderPassCreateInfo2)},
    {"VkSemaphoreSignalInfo", sizeof(VkSemaphoreSignalInfo)},
    {"VkSemaphoreWaitInfo", sizeof(VkSemaphoreWaitInfo)},
    {"VkSubpassBeginInfo", sizeof(VkSubpassBeginInfo)},
    {"VkSubpassEndInfo", sizeof(VkSubpassEndInfo)},
#endif
#if VK_VERSION_1_3
    {"VkBlitImageInfo2", sizeof(VkBlitImageInfo2)},
    {"VkCopyBufferInfo2", sizeof(VkCopyBufferInfo2)},
    {"VkCopyBufferToImageInfo2", sizeof(VkCopyBufferToImageInfo2)},
    {"VkCopyImageInfo2", sizeof(VkCopyImageInfo2)},
    {"VkCopyImageToBufferInfo2", sizeof(VkCopyImageToBufferInfo2)},
    {"VkDependencyInfo", sizeof(VkDependencyInfo)},
    {"VkDeviceBufferMemoryRequirements",
     sizeof(VkDeviceBufferMemoryRequirements)},
    {"VkDeviceImageMemoryRequirements",
     sizeof(VkDeviceImageMemoryRequirements)},
    {"VkPhysicalDeviceToolProperties",
     sizeof(VkPhysicalDeviceToolProperties)},
    {"VkPrivateDataSlotCreateInfo", sizeof(VkPrivateDataSlotCreateInfo)},
    {"VkRenderingInfo", sizeof(VkRenderingInfo)},
    {"VkResolveImageInfo2", sizeof(VkResolveImageInfo2)},
    {"VkSubmitInfo2", sizeof(VkSubmitInfo2)},
#endif
#if VK_VERSION_1_4
    {"VkBindDescriptorSetsInfo", sizeof(VkBindDescriptorSetsInfo)},
    {"VkCopyImageToImageInfo", sizeof(VkCopyImageToImageInfo)},
    {"VkCopyImageToMemoryInfo", sizeof(VkCopyImageToMemoryInfo)},
    {"VkCopyMemoryToImageInfo", sizeof(VkCopyMemoryToImageInfo)},
    {"VkDeviceImageSubresourceInfo", sizeof(VkDeviceImageSubresourceInfo)},
    {"VkHostImageLayoutTransitionInfo",
     sizeof(VkHostImageLayoutTransitionInfo)},
    {"VkImageSubresource2", sizeof(VkImageSubresource2)},
    {"VkMemoryMapInfo", sizeof(VkMemoryMapInfo)},
    {"VkMemoryUnmapInfo", sizeof(VkMemoryUnmapInfo)},
    {"VkPushConstantsInfo", sizeof(VkPushConstantsInfo)},
    {"VkPushDescriptorSetInfo", sizeof(VkPushDescriptorSetInfo)},
    {"VkPushDescriptorSetWithTemplateInfo",
     sizeof(VkPushDescriptorSetWithTemplateInfo)},
    {"VkRenderingAreaInfo", sizeof(VkRenderingAreaInfo)},
    {"VkRenderingAttachmentLocationInfo",
     sizeof(VkRenderingAttachmentLocationInfo)},
    {"VkRenderingInputAttachmentIndexInfo",
     sizeof(VkRenderingInputAttachmentIndexInfo)},
    {"VkSubresourceLayout2", sizeof(VkSubresourceLayout2)},
#endif
  };
  for (const auto &one : known) {
    if (qstrcmp(one.name, name) == 0)
      return static_cast<long long>(one.size);
  }
  return 0;
}

#endif  // __has_include(<vulkan/vulkan.h>)
#endif  // QT_CONFIG(vulkan)
