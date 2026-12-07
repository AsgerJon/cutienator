//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands also under
//  '__has_include(<vulkan/vulkan.h>)', as Qt's 'qvulkaninstance.h' does,
//  because 'qrhivulkan_p.h' cannot compile on a machine without the
//  headers of Vulkan. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkSwapChain::ImageResources::~ImageResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QVkSwapChain14ImageResourcesD1Ev(
    QVkSwapChain::ImageResources *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkSwapChain::ImageResources::ImageResources()
extern "C" Q_DECL_EXPORT
QVkSwapChain::ImageResources *ritual_ZN12QVkSwapChain14ImageResourcesC1Ev() {
  return new QVkSwapChain::ImageResources();
}

//  QVkSwapChain::ImageResources::ImageResources(const
//      QVkSwapChain::ImageResources &other)
extern "C" Q_DECL_EXPORT
QVkSwapChain::ImageResources *ritual_ZN12QVkSwapChain14ImageResourcesC1ERKS0_(
    const QVkSwapChain::ImageResources *other) {
  return new QVkSwapChain::ImageResources(*other);
}

//  reads the data member VkImage QVkSwapChain::ImageResources::image
extern "C" Q_DECL_EXPORT
VkImage ritual_get_12QVkSwapChain14ImageResources5image(
    QVkSwapChain::ImageResources *self) {
  return self->image;
}

//  writes the data member VkImage QVkSwapChain::ImageResources::image
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14ImageResources5image(
    QVkSwapChain::ImageResources *self,
    VkImage value) {
  self->image = value;
}

//  reads the data member VkImageView QVkSwapChain::ImageResources::imageView
extern "C" Q_DECL_EXPORT
VkImageView ritual_get_12QVkSwapChain14ImageResources9imageView(
    QVkSwapChain::ImageResources *self) {
  return self->imageView;
}

//  writes the data member VkImageView
//      QVkSwapChain::ImageResources::imageView
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14ImageResources9imageView(
    QVkSwapChain::ImageResources *self,
    VkImageView value) {
  self->imageView = value;
}

//  reads the data member VkFramebuffer QVkSwapChain::ImageResources::fb
extern "C" Q_DECL_EXPORT
VkFramebuffer ritual_get_12QVkSwapChain14ImageResources2fb(
    QVkSwapChain::ImageResources *self) {
  return self->fb;
}

//  writes the data member VkFramebuffer QVkSwapChain::ImageResources::fb
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14ImageResources2fb(
    QVkSwapChain::ImageResources *self,
    VkFramebuffer value) {
  self->fb = value;
}

//  reads the data member VkImage QVkSwapChain::ImageResources::msaaImage
extern "C" Q_DECL_EXPORT
VkImage ritual_get_12QVkSwapChain14ImageResources9msaaImage(
    QVkSwapChain::ImageResources *self) {
  return self->msaaImage;
}

//  writes the data member VkImage QVkSwapChain::ImageResources::msaaImage
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14ImageResources9msaaImage(
    QVkSwapChain::ImageResources *self,
    VkImage value) {
  self->msaaImage = value;
}

//  reads the data member VkImageView
//      QVkSwapChain::ImageResources::msaaImageView
extern "C" Q_DECL_EXPORT
VkImageView ritual_get_12QVkSwapChain14ImageResources13msaaImageView(
    QVkSwapChain::ImageResources *self) {
  return self->msaaImageView;
}

//  writes the data member VkImageView
//      QVkSwapChain::ImageResources::msaaImageView
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14ImageResources13msaaImageView(
    QVkSwapChain::ImageResources *self,
    VkImageView value) {
  self->msaaImageView = value;
}

//  reads the data member VkSemaphore QVkSwapChain::ImageResources::drawSem
extern "C" Q_DECL_EXPORT
VkSemaphore ritual_get_12QVkSwapChain14ImageResources7drawSem(
    QVkSwapChain::ImageResources *self) {
  return self->drawSem;
}

//  writes the data member VkSemaphore QVkSwapChain::ImageResources::drawSem
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14ImageResources7drawSem(
    QVkSwapChain::ImageResources *self,
    VkSemaphore value) {
  self->drawSem = value;
}

//  reads the data member LastUse QVkSwapChain::ImageResources::lastUse
extern "C" Q_DECL_EXPORT
QVkSwapChain::ImageResources::LastUse ritual_get_12QVkSwapChain14ImageResources7lastUse(
    QVkSwapChain::ImageResources *self) {
  return self->lastUse;
}

//  writes the data member LastUse QVkSwapChain::ImageResources::lastUse
extern "C" Q_DECL_EXPORT
void ritual_set_12QVkSwapChain14ImageResources7lastUse(
    QVkSwapChain::ImageResources *self,
    QVkSwapChain::ImageResources::LastUse value) {
  self->lastUse = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkSwapChain::ImageResources, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkSwapChain_ImageResources() {
  return new QMetaType(QMetaType::fromType<QVkSwapChain::ImageResources>());
}

#endif  // QT_CONFIG(vulkan)
