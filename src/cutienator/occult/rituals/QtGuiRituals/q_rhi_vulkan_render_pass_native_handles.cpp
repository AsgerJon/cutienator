//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi_platform.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi_platform.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiVulkanRenderPassNativeHandles::~QRhiVulkanRenderPassNativeHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QRhiVulkanRenderPassNativeHandlesD1Ev(
    QRhiVulkanRenderPassNativeHandles *self) {
  delete self;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  QRhiVulkanRenderPassNativeHandles::QRhiVulkanRenderPassNativeHandles()
extern "C" Q_DECL_EXPORT
QRhiVulkanRenderPassNativeHandles *ritual_ZN33QRhiVulkanRenderPassNativeHandlesC1Ev() {
  return new QRhiVulkanRenderPassNativeHandles();
}

//  QRhiVulkanRenderPassNativeHandles::QRhiVulkanRenderPassNativeHandles(cons
//      t QRhiVulkanRenderPassNativeHandles &other)
extern "C" Q_DECL_EXPORT
QRhiVulkanRenderPassNativeHandles *ritual_ZN33QRhiVulkanRenderPassNativeHandlesC1ERKS_(
    const QRhiVulkanRenderPassNativeHandles *other) {
  return new QRhiVulkanRenderPassNativeHandles(*other);
}

//  reads the data member VkRenderPass
//      QRhiVulkanRenderPassNativeHandles::renderPass
extern "C" Q_DECL_EXPORT
VkRenderPass ritual_get_33QRhiVulkanRenderPassNativeHandles10renderPass(
    QRhiVulkanRenderPassNativeHandles *self) {
  return self->renderPass;
}

//  writes the data member VkRenderPass
//      QRhiVulkanRenderPassNativeHandles::renderPass
extern "C" Q_DECL_EXPORT
void ritual_set_33QRhiVulkanRenderPassNativeHandles10renderPass(
    QRhiVulkanRenderPassNativeHandles *self,
    VkRenderPass value) {
  self->renderPass = value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
