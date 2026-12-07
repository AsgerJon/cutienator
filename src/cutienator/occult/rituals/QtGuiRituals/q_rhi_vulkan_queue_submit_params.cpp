//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVulkanQueueSubmitParams::~QRhiVulkanQueueSubmitParams()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QRhiVulkanQueueSubmitParamsD1Ev(
    QRhiVulkanQueueSubmitParams *self) {
  delete self;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams()
extern "C" Q_DECL_EXPORT
QRhiVulkanQueueSubmitParams *ritual_ZN27QRhiVulkanQueueSubmitParamsC1Ev() {
  return new QRhiVulkanQueueSubmitParams();
}

//  QRhiVulkanQueueSubmitParams::QRhiVulkanQueueSubmitParams(const
//      QRhiVulkanQueueSubmitParams &other)
extern "C" Q_DECL_EXPORT
QRhiVulkanQueueSubmitParams *ritual_ZN27QRhiVulkanQueueSubmitParamsC1ERKS_(
    const QRhiVulkanQueueSubmitParams *other) {
  return new QRhiVulkanQueueSubmitParams(*other);
}

//  reads the data member uint32_t
//      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_27QRhiVulkanQueueSubmitParams18waitSemaphoreCount(
    QRhiVulkanQueueSubmitParams *self) {
  return self->waitSemaphoreCount;
}

//  writes the data member uint32_t
//      QRhiVulkanQueueSubmitParams::waitSemaphoreCount
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiVulkanQueueSubmitParams18waitSemaphoreCount(
    QRhiVulkanQueueSubmitParams *self,
    uint32_t value) {
  self->waitSemaphoreCount = value;
}

//  reads the data member VkSemaphore *
//      QRhiVulkanQueueSubmitParams::waitSemaphores
extern "C" Q_DECL_EXPORT
VkSemaphore *ritual_get_27QRhiVulkanQueueSubmitParams14waitSemaphores(
    QRhiVulkanQueueSubmitParams *self) {
  return self->waitSemaphores;
}

//  writes the data member VkSemaphore *
//      QRhiVulkanQueueSubmitParams::waitSemaphores
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiVulkanQueueSubmitParams14waitSemaphores(
    QRhiVulkanQueueSubmitParams *self,
    VkSemaphore *value) {
  self->waitSemaphores = value;
}

//  reads the data member uint32_t
//      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_27QRhiVulkanQueueSubmitParams20signalSemaphoreCount(
    QRhiVulkanQueueSubmitParams *self) {
  return self->signalSemaphoreCount;
}

//  writes the data member uint32_t
//      QRhiVulkanQueueSubmitParams::signalSemaphoreCount
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiVulkanQueueSubmitParams20signalSemaphoreCount(
    QRhiVulkanQueueSubmitParams *self,
    uint32_t value) {
  self->signalSemaphoreCount = value;
}

//  reads the data member VkSemaphore *
//      QRhiVulkanQueueSubmitParams::signalSemaphores
extern "C" Q_DECL_EXPORT
VkSemaphore *ritual_get_27QRhiVulkanQueueSubmitParams16signalSemaphores(
    QRhiVulkanQueueSubmitParams *self) {
  return self->signalSemaphores;
}

//  writes the data member VkSemaphore *
//      QRhiVulkanQueueSubmitParams::signalSemaphores
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiVulkanQueueSubmitParams16signalSemaphores(
    QRhiVulkanQueueSubmitParams *self,
    VkSemaphore *value) {
  self->signalSemaphores = value;
}

//  reads the data member uint32_t
//      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
extern "C" Q_DECL_EXPORT
uint32_t ritual_get_27QRhiVulkanQueueSubmitParams25presentWaitSemaphoreCount(
    QRhiVulkanQueueSubmitParams *self) {
  return self->presentWaitSemaphoreCount;
}

//  writes the data member uint32_t
//      QRhiVulkanQueueSubmitParams::presentWaitSemaphoreCount
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiVulkanQueueSubmitParams25presentWaitSemaphoreCount(
    QRhiVulkanQueueSubmitParams *self,
    uint32_t value) {
  self->presentWaitSemaphoreCount = value;
}

//  reads the data member VkSemaphore *
//      QRhiVulkanQueueSubmitParams::presentWaitSemaphores
extern "C" Q_DECL_EXPORT
VkSemaphore *ritual_get_27QRhiVulkanQueueSubmitParams21presentWaitSemaphores(
    QRhiVulkanQueueSubmitParams *self) {
  return self->presentWaitSemaphores;
}

//  writes the data member VkSemaphore *
//      QRhiVulkanQueueSubmitParams::presentWaitSemaphores
extern "C" Q_DECL_EXPORT
void ritual_set_27QRhiVulkanQueueSubmitParams21presentWaitSemaphores(
    QRhiVulkanQueueSubmitParams *self,
    VkSemaphore *value) {
  self->presentWaitSemaphores = value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  the QMetaType of QRhiVulkanQueueSubmitParams, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkanQueueSubmitParams() {
  return new QMetaType(QMetaType::fromType<QRhiVulkanQueueSubmitParams>());
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
