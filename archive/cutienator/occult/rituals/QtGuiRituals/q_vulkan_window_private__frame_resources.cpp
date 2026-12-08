//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qvulkanwindow_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qvulkanwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVulkanWindowPrivate::FrameResources::~FrameResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate14FrameResourcesD1Ev(
    QVulkanWindowPrivate::FrameResources *self) {
  delete self;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  QVulkanWindowPrivate::FrameResources::FrameResources()
extern "C" Q_DECL_EXPORT
QVulkanWindowPrivate::FrameResources *ritual_ZN20QVulkanWindowPrivate14FrameResourcesC1Ev() {
  return new QVulkanWindowPrivate::FrameResources();
}

//  QVulkanWindowPrivate::FrameResources::FrameResources(const
//      QVulkanWindowPrivate::FrameResources &other)
extern "C" Q_DECL_EXPORT
QVulkanWindowPrivate::FrameResources *ritual_ZN20QVulkanWindowPrivate14FrameResourcesC1ERKS0_(
    const QVulkanWindowPrivate::FrameResources *other) {
  return new QVulkanWindowPrivate::FrameResources(*other);
}

//  reads the data member VkSemaphore
//      QVulkanWindowPrivate::FrameResources::imageSem
extern "C" Q_DECL_EXPORT
VkSemaphore ritual_get_20QVulkanWindowPrivate14FrameResources8imageSem(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->imageSem;
}

//  writes the data member VkSemaphore
//      QVulkanWindowPrivate::FrameResources::imageSem
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources8imageSem(
    QVulkanWindowPrivate::FrameResources *self,
    VkSemaphore value) {
  self->imageSem = value;
}

//  reads the data member VkSemaphore
//      QVulkanWindowPrivate::FrameResources::drawSem
extern "C" Q_DECL_EXPORT
VkSemaphore ritual_get_20QVulkanWindowPrivate14FrameResources7drawSem(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->drawSem;
}

//  writes the data member VkSemaphore
//      QVulkanWindowPrivate::FrameResources::drawSem
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources7drawSem(
    QVulkanWindowPrivate::FrameResources *self,
    VkSemaphore value) {
  self->drawSem = value;
}

//  reads the data member VkSemaphore
//      QVulkanWindowPrivate::FrameResources::presTransSem
extern "C" Q_DECL_EXPORT
VkSemaphore ritual_get_20QVulkanWindowPrivate14FrameResources12presTransSem(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->presTransSem;
}

//  writes the data member VkSemaphore
//      QVulkanWindowPrivate::FrameResources::presTransSem
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources12presTransSem(
    QVulkanWindowPrivate::FrameResources *self,
    VkSemaphore value) {
  self->presTransSem = value;
}

//  reads the data member VkFence
//      QVulkanWindowPrivate::FrameResources::cmdFence
extern "C" Q_DECL_EXPORT
VkFence ritual_get_20QVulkanWindowPrivate14FrameResources8cmdFence(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->cmdFence;
}

//  writes the data member VkFence
//      QVulkanWindowPrivate::FrameResources::cmdFence
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources8cmdFence(
    QVulkanWindowPrivate::FrameResources *self,
    VkFence value) {
  self->cmdFence = value;
}

//  reads the data member VkCommandBuffer
//      QVulkanWindowPrivate::FrameResources::cmdBuf
extern "C" Q_DECL_EXPORT
VkCommandBuffer ritual_get_20QVulkanWindowPrivate14FrameResources6cmdBuf(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->cmdBuf;
}

//  writes the data member VkCommandBuffer
//      QVulkanWindowPrivate::FrameResources::cmdBuf
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources6cmdBuf(
    QVulkanWindowPrivate::FrameResources *self,
    VkCommandBuffer value) {
  self->cmdBuf = value;
}

//  reads the data member bool
//      QVulkanWindowPrivate::FrameResources::imageAcquired
extern "C" Q_DECL_EXPORT
bool ritual_get_20QVulkanWindowPrivate14FrameResources13imageAcquired(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->imageAcquired;
}

//  writes the data member bool
//      QVulkanWindowPrivate::FrameResources::imageAcquired
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources13imageAcquired(
    QVulkanWindowPrivate::FrameResources *self,
    bool value) {
  self->imageAcquired = value;
}

//  reads the data member bool
//      QVulkanWindowPrivate::FrameResources::imageSemWaitable
extern "C" Q_DECL_EXPORT
bool ritual_get_20QVulkanWindowPrivate14FrameResources16imageSemWaitable(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->imageSemWaitable;
}

//  writes the data member bool
//      QVulkanWindowPrivate::FrameResources::imageSemWaitable
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources16imageSemWaitable(
    QVulkanWindowPrivate::FrameResources *self,
    bool value) {
  self->imageSemWaitable = value;
}

//  reads the data member bool
//      QVulkanWindowPrivate::FrameResources::cmdFenceWaitable
extern "C" Q_DECL_EXPORT
bool ritual_get_20QVulkanWindowPrivate14FrameResources16cmdFenceWaitable(
    QVulkanWindowPrivate::FrameResources *self) {
  return self->cmdFenceWaitable;
}

//  writes the data member bool
//      QVulkanWindowPrivate::FrameResources::cmdFenceWaitable
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14FrameResources16cmdFenceWaitable(
    QVulkanWindowPrivate::FrameResources *self,
    bool value) {
  self->cmdFenceWaitable = value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  the QMetaType of QVulkanWindowPrivate::FrameResources, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVulkanWindowPrivate_FrameResources() {
  return new QMetaType(QMetaType::fromType<QVulkanWindowPrivate::FrameResources>());
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)
