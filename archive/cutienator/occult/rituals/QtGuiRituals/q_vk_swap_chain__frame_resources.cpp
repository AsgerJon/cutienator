//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  '__has_include(<vulkan/vulkan.h>)' as well as 'QT_CONFIG(vulkan)',
//  as Qt's 'qvulkaninstance.h' checks it, because 'qrhivulkan_p.h'
//  needs Vulkan's 'vulkan/vulkan.h', missing on a machine without
//  Vulkan's headers. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkSwapChain::FrameResources::~FrameResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVkSwapChain14FrameResourcesD1Ev(
    QVkSwapChain::FrameResources *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkSwapChain::FrameResources::FrameResources()
extern "C" Q_DECL_EXPORT
QVkSwapChain::FrameResources *ritual_ZN12QVkSwapChain14FrameResourcesC1Ev() {
  return new QVkSwapChain::FrameResources();
}

//  QVkSwapChain::FrameResources::FrameResources(const
//      QVkSwapChain::FrameResources &other)
extern "C" Q_DECL_EXPORT
QVkSwapChain::FrameResources *ritual_ZN12QVkSwapChain14FrameResourcesC1ERKS0_(
    const QVkSwapChain::FrameResources *other) {
  return new QVkSwapChain::FrameResources(*other);
}

//  reads the data member VkSemaphore QVkSwapChain::FrameResources::imageSem
extern "C" Q_DECL_EXPORT
VkSemaphore ritual_get_12QVkSwapChain14FrameResources8imageSem(
    QVkSwapChain::FrameResources *self) {
  return self->imageSem;
}

//  writes the data member VkSemaphore QVkSwapChain::FrameResources::imageSem
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14FrameResources8imageSem(
    QVkSwapChain::FrameResources *self,
    VkSemaphore value) {
  self->imageSem = value;
}

//  reads the data member bool QVkSwapChain::FrameResources::imageAcquired
extern "C" Q_DECL_EXPORT
bool ritual_get_12QVkSwapChain14FrameResources13imageAcquired(
    QVkSwapChain::FrameResources *self) {
  return self->imageAcquired;
}

//  writes the data member bool QVkSwapChain::FrameResources::imageAcquired
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14FrameResources13imageAcquired(
    QVkSwapChain::FrameResources *self,
    bool value) {
  self->imageAcquired = value;
}

//  reads the data member bool QVkSwapChain::FrameResources::imageSemWaitable
extern "C" Q_DECL_EXPORT
bool ritual_get_12QVkSwapChain14FrameResources16imageSemWaitable(
    QVkSwapChain::FrameResources *self) {
  return self->imageSemWaitable;
}

//  writes the data member bool
//      QVkSwapChain::FrameResources::imageSemWaitable
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14FrameResources16imageSemWaitable(
    QVkSwapChain::FrameResources *self,
    bool value) {
  self->imageSemWaitable = value;
}

//  reads the data member VkFence QVkSwapChain::FrameResources::cmdFence
extern "C" Q_DECL_EXPORT
VkFence ritual_get_12QVkSwapChain14FrameResources8cmdFence(
    QVkSwapChain::FrameResources *self) {
  return self->cmdFence;
}

//  writes the data member VkFence QVkSwapChain::FrameResources::cmdFence
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14FrameResources8cmdFence(
    QVkSwapChain::FrameResources *self,
    VkFence value) {
  self->cmdFence = value;
}

//  reads the data member bool QVkSwapChain::FrameResources::cmdFenceWaitable
extern "C" Q_DECL_EXPORT
bool ritual_get_12QVkSwapChain14FrameResources16cmdFenceWaitable(
    QVkSwapChain::FrameResources *self) {
  return self->cmdFenceWaitable;
}

//  writes the data member bool
//      QVkSwapChain::FrameResources::cmdFenceWaitable
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14FrameResources16cmdFenceWaitable(
    QVkSwapChain::FrameResources *self,
    bool value) {
  self->cmdFenceWaitable = value;
}

//  reads the data member VkCommandBuffer
//      QVkSwapChain::FrameResources::cmdBuf
extern "C" Q_DECL_EXPORT
VkCommandBuffer ritual_get_12QVkSwapChain14FrameResources6cmdBuf(
    QVkSwapChain::FrameResources *self) {
  return self->cmdBuf;
}

//  writes the data member VkCommandBuffer
//      QVkSwapChain::FrameResources::cmdBuf
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14FrameResources6cmdBuf(
    QVkSwapChain::FrameResources *self,
    VkCommandBuffer value) {
  self->cmdBuf = value;
}

//  reads the data member int
//      QVkSwapChain::FrameResources::timestampQueryIndex
extern "C" Q_DECL_EXPORT
int ritual_get_12QVkSwapChain14FrameResources19timestampQueryIndex(
    QVkSwapChain::FrameResources *self) {
  return self->timestampQueryIndex;
}

//  writes the data member int
//      QVkSwapChain::FrameResources::timestampQueryIndex
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14FrameResources19timestampQueryIndex(
    QVkSwapChain::FrameResources *self,
    int value) {
  self->timestampQueryIndex = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkSwapChain::FrameResources, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkSwapChain_FrameResources() {
  return new QMetaType(QMetaType::fromType<QVkSwapChain::FrameResources>());
}

#endif  // QT_CONFIG(vulkan)
