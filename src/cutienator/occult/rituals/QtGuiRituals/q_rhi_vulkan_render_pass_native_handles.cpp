//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiVulkanRenderPassNativeHandles, a struct: what Vulkan knows a
//  QRhiRenderPassDescriptor by. Qt declares it in 'rhi/qrhi_platform.h',
//  which 'rhi/qrhi.h' brings in, and gives its objects in
//  'QRhiRenderPassDescriptor::nativeHandles'. Each data member is read and
//  written by rituals of its own. The dev tooling writes no ritual file for
//  a class of that folder.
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

//  QRhiVulkanRenderPassNativeHandles:: QRhiVulkanRenderPassNativeHandles(),
//      which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanRenderPassNativeHandles *ritual_cute_rhi_vulkan_rp_handles_new() {
  return new QRhiVulkanRenderPassNativeHandles();
}

//  QRhiVulkanRenderPassNativeHandles::
//      QRhiVulkanRenderPassNativeHandles(const
//      QRhiVulkanRenderPassNativeHandles &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanRenderPassNativeHandles *ritual_cute_rhi_vulkan_rp_handles_copy(
    const QRhiVulkanRenderPassNativeHandles *other) {
  return new QRhiVulkanRenderPassNativeHandles(*other);
}

//  QRhiVulkanRenderPassNativeHandles:: ~QRhiVulkanRenderPassNativeHandles(),
//      which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_rp_handles_drop(
    QRhiVulkanRenderPassNativeHandles *self) {
  delete self;
}

//  reads the data member VkRenderPass
//      QRhiVulkanRenderPassNativeHandles::renderPass
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_rhi_vulkan_rp_handles_render_pass(
    const QRhiVulkanRenderPassNativeHandles *self) {
  return cuteNumberOf(self->renderPass);
}

//  writes the data member VkRenderPass
//      QRhiVulkanRenderPassNativeHandles::renderPass
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_rp_handles_set_render_pass(
    QRhiVulkanRenderPassNativeHandles *self,
    unsigned long long value) {
  self->renderPass = cuteHandleOf<VkRenderPass>(value);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
