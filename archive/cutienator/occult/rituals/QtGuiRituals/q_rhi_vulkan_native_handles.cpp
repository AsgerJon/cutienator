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

//  QRhiVulkanNativeHandles::~QRhiVulkanNativeHandles()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiVulkanNativeHandlesD1Ev(QRhiVulkanNativeHandles *self) {
  delete self;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles()
extern "C" Q_DECL_EXPORT
QRhiVulkanNativeHandles *ritual_ZN23QRhiVulkanNativeHandlesC1Ev() {
  return new QRhiVulkanNativeHandles();
}

//  QRhiVulkanNativeHandles::QRhiVulkanNativeHandles(const
//      QRhiVulkanNativeHandles &other)
extern "C" Q_DECL_EXPORT
QRhiVulkanNativeHandles *ritual_ZN23QRhiVulkanNativeHandlesC1ERKS_(
    const QRhiVulkanNativeHandles *other) {
  return new QRhiVulkanNativeHandles(*other);
}

//  reads the data member VkPhysicalDevice QRhiVulkanNativeHandles::physDev
extern "C" Q_DECL_EXPORT
VkPhysicalDevice ritual_get_23QRhiVulkanNativeHandles7physDev(
    QRhiVulkanNativeHandles *self) {
  return self->physDev;
}

//  writes the data member VkPhysicalDevice QRhiVulkanNativeHandles::physDev
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiVulkanNativeHandles7physDev(
    QRhiVulkanNativeHandles *self,
    VkPhysicalDevice value) {
  self->physDev = value;
}

//  reads the data member VkDevice QRhiVulkanNativeHandles::dev
extern "C" Q_DECL_EXPORT
VkDevice ritual_get_23QRhiVulkanNativeHandles3dev(
    QRhiVulkanNativeHandles *self) {
  return self->dev;
}

//  writes the data member VkDevice QRhiVulkanNativeHandles::dev
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiVulkanNativeHandles3dev(
    QRhiVulkanNativeHandles *self,
    VkDevice value) {
  self->dev = value;
}

//  reads the data member quint32 QRhiVulkanNativeHandles::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QRhiVulkanNativeHandles17gfxQueueFamilyIdx(
    QRhiVulkanNativeHandles *self) {
  return self->gfxQueueFamilyIdx;
}

//  writes the data member quint32 QRhiVulkanNativeHandles::gfxQueueFamilyIdx
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiVulkanNativeHandles17gfxQueueFamilyIdx(
    QRhiVulkanNativeHandles *self,
    quint32 value) {
  self->gfxQueueFamilyIdx = value;
}

//  reads the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
extern "C" Q_DECL_EXPORT
quint32 ritual_get_23QRhiVulkanNativeHandles11gfxQueueIdx(
    QRhiVulkanNativeHandles *self) {
  return self->gfxQueueIdx;
}

//  writes the data member quint32 QRhiVulkanNativeHandles::gfxQueueIdx
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiVulkanNativeHandles11gfxQueueIdx(
    QRhiVulkanNativeHandles *self,
    quint32 value) {
  self->gfxQueueIdx = value;
}

//  reads the data member void * QRhiVulkanNativeHandles::vmemAllocator
extern "C" Q_DECL_EXPORT
void *ritual_get_23QRhiVulkanNativeHandles13vmemAllocator(
    QRhiVulkanNativeHandles *self) {
  return self->vmemAllocator;
}

//  writes the data member void * QRhiVulkanNativeHandles::vmemAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiVulkanNativeHandles13vmemAllocator(
    QRhiVulkanNativeHandles *self,
    void *value) {
  self->vmemAllocator = value;
}

//  reads the data member VkQueue QRhiVulkanNativeHandles::gfxQueue
extern "C" Q_DECL_EXPORT
VkQueue ritual_get_23QRhiVulkanNativeHandles8gfxQueue(
    QRhiVulkanNativeHandles *self) {
  return self->gfxQueue;
}

//  writes the data member VkQueue QRhiVulkanNativeHandles::gfxQueue
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiVulkanNativeHandles8gfxQueue(
    QRhiVulkanNativeHandles *self,
    VkQueue value) {
  self->gfxQueue = value;
}

//  reads the data member QVulkanInstance * QRhiVulkanNativeHandles::inst
extern "C" Q_DECL_EXPORT
QVulkanInstance *ritual_get_23QRhiVulkanNativeHandles4inst(
    QRhiVulkanNativeHandles *self) {
  return self->inst;
}

//  writes the data member QVulkanInstance * QRhiVulkanNativeHandles::inst
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiVulkanNativeHandles4inst(
    QRhiVulkanNativeHandles *self,
    QVulkanInstance *value) {
  self->inst = value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  the QMetaType of QRhiVulkanNativeHandles, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiVulkanNativeHandles() {
  return new QMetaType(QMetaType::fromType<QRhiVulkanNativeHandles>());
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
