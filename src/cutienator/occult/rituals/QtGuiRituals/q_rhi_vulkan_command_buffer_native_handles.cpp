//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiVulkanCommandBufferNativeHandles, a struct: what Vulkan records the
//  drawing of a QRhiCommandBuffer into. Qt declares it in
//  'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings in, and gives its
//  objects in 'QRhiCommandBuffer::nativeHandles'. Each data member is read
//  and written by rituals of its own. The dev tooling writes no ritual file
//  for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <type_traits>

//  A handle of Vulkan crosses as its whole number, 0 for VK_NULL_HANDLE: the
//  C++ compiler has some as pointers and, on systems of 32 bits, some as
//  uint64_t.
template <typename Handle>
static unsigned long long cuteNumberOf(Handle handle) {
  if constexpr (std::is_pointer_v<Handle>)
    return static_cast<unsigned long long>(
        reinterpret_cast<quintptr>(handle));
  else
    return static_cast<unsigned long long>(handle);
}

template <typename Handle>
static Handle cuteHandleOf(unsigned long long number) {
  if constexpr (std::is_pointer_v<Handle>)
    return reinterpret_cast<Handle>(static_cast<quintptr>(number));
  else
    return static_cast<Handle>(number);
}

//  QRhiVulkanCommandBufferNativeHandles::
//      QRhiVulkanCommandBufferNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanCommandBufferNativeHandles *
ritual_cute_rhi_vulkan_cb_handles_new() {
  return new QRhiVulkanCommandBufferNativeHandles();
}

//  QRhiVulkanCommandBufferNativeHandles::
//      QRhiVulkanCommandBufferNativeHandles(const
//      QRhiVulkanCommandBufferNativeHandles &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiVulkanCommandBufferNativeHandles *ritual_cute_rhi_vulkan_cb_handles_copy(
    const QRhiVulkanCommandBufferNativeHandles *other) {
  return new QRhiVulkanCommandBufferNativeHandles(*other);
}

//  QRhiVulkanCommandBufferNativeHandles::
//      ~QRhiVulkanCommandBufferNativeHandles(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_cb_handles_drop(
    QRhiVulkanCommandBufferNativeHandles *self) {
  delete self;
}

//  reads the data member VkCommandBuffer
//      QRhiVulkanCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_rhi_vulkan_cb_handles_command_buffer(
    const QRhiVulkanCommandBufferNativeHandles *self) {
  return cuteNumberOf(self->commandBuffer);
}

//  writes the data member VkCommandBuffer
//      QRhiVulkanCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_cb_handles_set_command_buffer(
    QRhiVulkanCommandBufferNativeHandles *self,
    unsigned long long value) {
  self->commandBuffer = cuteHandleOf<VkCommandBuffer>(value);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
