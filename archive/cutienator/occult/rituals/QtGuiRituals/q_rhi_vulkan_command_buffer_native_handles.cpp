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

//  QRhiVulkanCommandBufferNativeHandles::~QRhiVulkanCommandBufferNativeHandl
//      es()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QRhiVulkanCommandBufferNativeHandlesD1Ev(
    QRhiVulkanCommandBufferNativeHandles *self) {
  delete self;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  QRhiVulkanCommandBufferNativeHandles::QRhiVulkanCommandBufferNativeHandle
//      s()
extern "C" Q_DECL_EXPORT
QRhiVulkanCommandBufferNativeHandles *ritual_ZN36QRhiVulkanCommandBufferNativeHandlesC1Ev() {
  return new QRhiVulkanCommandBufferNativeHandles();
}

//  QRhiVulkanCommandBufferNativeHandles::QRhiVulkanCommandBufferNativeHandle
//      s(const QRhiVulkanCommandBufferNativeHandles &other)
extern "C" Q_DECL_EXPORT
QRhiVulkanCommandBufferNativeHandles *ritual_ZN36QRhiVulkanCommandBufferNativeHandlesC1ERKS_(
    const QRhiVulkanCommandBufferNativeHandles *other) {
  return new QRhiVulkanCommandBufferNativeHandles(*other);
}

//  reads the data member VkCommandBuffer
//      QRhiVulkanCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
VkCommandBuffer ritual_get_36QRhiVulkanCommandBufferNativeHandles13commandBuffer(
    QRhiVulkanCommandBufferNativeHandles *self) {
  return self->commandBuffer;
}

//  writes the data member VkCommandBuffer
//      QRhiVulkanCommandBufferNativeHandles::commandBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_36QRhiVulkanCommandBufferNativeHandles13commandBuffer(
    QRhiVulkanCommandBufferNativeHandles *self,
    VkCommandBuffer value) {
  self->commandBuffer = value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  the QMetaType of QRhiVulkanCommandBufferNativeHandles, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkanCommandBufferNativeHandles() {
  return new QMetaType(QMetaType::fromType<QRhiVulkanCommandBufferNativeHandles>());
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
