//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiVulkanNativeHandles, a struct: what a QRhi that draws by Vulkan draws
//  with. Qt declares it in 'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings
//  in, gives its objects in 'QRhi::nativeHandles' and takes them in
//  'QRhi::create'. Each data member is read and written by rituals of its
//  own. The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/qvulkaninstance.h>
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

//  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiVulkanNativeHandles *ritual_cute_rhi_vulkan_native_handles_new() {
  return new QRhiVulkanNativeHandles();
}

//  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles(const
//      QRhiVulkanNativeHandles &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanNativeHandles *ritual_cute_rhi_vulkan_native_handles_copy(
    const QRhiVulkanNativeHandles *other) {
  return new QRhiVulkanNativeHandles(*other);
}

//  QRhiVulkanNativeHandles::~QRhiVulkanNativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_drop(
    QRhiVulkanNativeHandles *self) {
  delete self;
}

//  reads the data member VkPhysicalDevice QRhiVulkanNativeHandles::physDev
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_rhi_vulkan_native_handles_phys_dev(
    const QRhiVulkanNativeHandles *self) {
  return cuteNumberOf(self->physDev);
}

//  writes the data member VkPhysicalDevice QRhiVulkanNativeHandles::physDev
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_set_phys_dev(
    QRhiVulkanNativeHandles *self,
    unsigned long long value) {
  self->physDev = cuteHandleOf<VkPhysicalDevice>(value);
}

//  reads the data member VkDevice QRhiVulkanNativeHandles::dev
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_rhi_vulkan_native_handles_dev(
    const QRhiVulkanNativeHandles *self) {
  return cuteNumberOf(self->dev);
}

//  writes the data member VkDevice QRhiVulkanNativeHandles::dev
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_set_dev(
    QRhiVulkanNativeHandles *self,
    unsigned long long value) {
  self->dev = cuteHandleOf<VkDevice>(value);
}

//  reads the data member quint32 QRhiVulkanNativeHandles::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vulkan_native_handles_gfx_queue_family_idx(
    const QRhiVulkanNativeHandles *self) {
  return self->gfxQueueFamilyIdx;
}

//  writes the data member quint32 QRhiVulkanNativeHandles::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_set_gfx_queue_family_idx(
    QRhiVulkanNativeHandles *self,
    quint32 value) {
  self->gfxQueueFamilyIdx = value;
}

//  reads the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vulkan_native_handles_gfx_queue_idx(
    const QRhiVulkanNativeHandles *self) {
  return self->gfxQueueIdx;
}

//  writes the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_set_gfx_queue_idx(
    QRhiVulkanNativeHandles *self,
    quint32 value) {
  self->gfxQueueIdx = value;
}

//  reads the data member void *QRhiVulkanNativeHandles::vmemAllocator
extern "C" Q_DECL_EXPORT
void *ritual_cute_rhi_vulkan_native_handles_vmem_allocator(
    const QRhiVulkanNativeHandles *self) {
  return self->vmemAllocator;
}

//  writes the data member void *QRhiVulkanNativeHandles::vmemAllocator
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_set_vmem_allocator(
    QRhiVulkanNativeHandles *self,
    void *value) {
  self->vmemAllocator = value;
}

//  reads the data member VkQueue QRhiVulkanNativeHandles::gfxQueue
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_rhi_vulkan_native_handles_gfx_queue(
    const QRhiVulkanNativeHandles *self) {
  return cuteNumberOf(self->gfxQueue);
}

//  writes the data member VkQueue QRhiVulkanNativeHandles::gfxQueue
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_set_gfx_queue(
    QRhiVulkanNativeHandles *self,
    unsigned long long value) {
  self->gfxQueue = cuteHandleOf<VkQueue>(value);
}

//  reads the data member QVulkanInstance *QRhiVulkanNativeHandles::inst
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_cute_rhi_vulkan_native_handles_inst(
    const QRhiVulkanNativeHandles *self) {
  return self->inst;
}

//  writes the data member QVulkanInstance *QRhiVulkanNativeHandles::inst
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_native_handles_set_inst(
    QRhiVulkanNativeHandles *self,
    QVulkanInstance *value) {
  self->inst = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
