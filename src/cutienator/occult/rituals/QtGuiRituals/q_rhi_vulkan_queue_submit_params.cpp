//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiVulkanQueueSubmitParams, a struct: the semaphores of Vulkan the next
//  work handed to the graphics card waits for and signals. Qt declares it in
//  'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings in, and takes its
//  objects in 'QRhi::setQueueSubmitParams'. A semaphore has 64 bits on every
//  system, so an array of them is an array of whole numbers to Python. The
//  dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

static_assert(sizeof(VkSemaphore) == 8);

//  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanQueueSubmitParams *ritual_cute_rhi_vulkan_submit_params_new() {
  return new QRhiVulkanQueueSubmitParams();
}

//  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams(const
//      QRhiVulkanQueueSubmitParams &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiVulkanQueueSubmitParams *ritual_cute_rhi_vulkan_submit_params_copy(
    const QRhiVulkanQueueSubmitParams *other) {
  return new QRhiVulkanQueueSubmitParams(*other);
}

//  QRhiVulkanQueueSubmitParams::~QRhiVulkanQueueSubmitParams(), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_submit_params_drop(
    QRhiVulkanQueueSubmitParams *self) {
  delete self;
}

//  reads the data member VkSemaphore
//      *QRhiVulkanQueueSubmitParams::waitSemaphores
extern "C" Q_DECL_EXPORT
VkSemaphore *ritual_cute_rhi_vulkan_submit_params_wait_semaphores(
    const QRhiVulkanQueueSubmitParams *self) {
  return self->waitSemaphores;
}

//  reads the data member uint32_t
//      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vulkan_submit_params_wait_semaphore_count(
    const QRhiVulkanQueueSubmitParams *self) {
  return self->waitSemaphoreCount;
}

//  writes the data members VkSemaphore
//      *QRhiVulkanQueueSubmitParams::waitSemaphores and uint32_t
//      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
//  Python hands where the 'count' numbers of 64 bits are, which it keeps as
//  long as the struct names them.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_submit_params_set_wait_semaphores(
    QRhiVulkanQueueSubmitParams *self,
    VkSemaphore *first,
    quint32 count) {
  self->waitSemaphores = first;
  self->waitSemaphoreCount = count;
}

//  reads the data member VkSemaphore
//      *QRhiVulkanQueueSubmitParams::signalSemaphores
extern "C" Q_DECL_EXPORT
VkSemaphore *ritual_cute_rhi_vulkan_submit_params_signal_semaphores(
    const QRhiVulkanQueueSubmitParams *self) {
  return self->signalSemaphores;
}

//  reads the data member uint32_t
//      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vulkan_submit_params_signal_semaphore_count(
    const QRhiVulkanQueueSubmitParams *self) {
  return self->signalSemaphoreCount;
}

//  writes the data members VkSemaphore
//      *QRhiVulkanQueueSubmitParams::signalSemaphores and uint32_t
//      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
//  Python hands where the 'count' numbers of 64 bits are, which it keeps as
//  long as the struct names them.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_submit_params_set_signal_semaphores(
    QRhiVulkanQueueSubmitParams *self,
    VkSemaphore *first,
    quint32 count) {
  self->signalSemaphores = first;
  self->signalSemaphoreCount = count;
}

//  reads the data member VkSemaphore
//      *QRhiVulkanQueueSubmitParams::presentWaitSemaphores
extern "C" Q_DECL_EXPORT
VkSemaphore *ritual_cute_rhi_vulkan_submit_params_present_wait_semaphores(
    const QRhiVulkanQueueSubmitParams *self) {
  return self->presentWaitSemaphores;
}

//  reads the data member uint32_t
//      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
extern "C" Q_DECL_EXPORT
quint32 ritual_cute_rhi_vulkan_submit_params_present_wait_semaphore_count(
    const QRhiVulkanQueueSubmitParams *self) {
  return self->presentWaitSemaphoreCount;
}

//  writes the data members VkSemaphore
//      *QRhiVulkanQueueSubmitParams::presentWaitSemaphores and uint32_t
//      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
//  Python hands where the 'count' numbers of 64 bits are, which it keeps as
//  long as the struct names them.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_vulkan_submit_params_set_present_wait_semaphores(
    QRhiVulkanQueueSubmitParams *self,
    VkSemaphore *first,
    quint32 count) {
  self->presentWaitSemaphores = first;
  self->presentWaitSemaphoreCount = count;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
