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

//  QVulkanWindowPrivate::ImageResources::~ImageResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVulkanWindowPrivate14ImageResourcesD1Ev(
    QVulkanWindowPrivate::ImageResources *self) {
  delete self;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  QVulkanWindowPrivate::ImageResources::ImageResources()
extern "C" Q_DECL_EXPORT
QVulkanWindowPrivate::ImageResources *ritual_ZN20QVulkanWindowPrivate14ImageResourcesC1Ev() {
  return new QVulkanWindowPrivate::ImageResources();
}

//  QVulkanWindowPrivate::ImageResources::ImageResources(const
//      QVulkanWindowPrivate::ImageResources &other)
extern "C" Q_DECL_EXPORT
QVulkanWindowPrivate::ImageResources *ritual_ZN20QVulkanWindowPrivate14ImageResourcesC1ERKS0_(
    const QVulkanWindowPrivate::ImageResources *other) {
  return new QVulkanWindowPrivate::ImageResources(*other);
}

//  reads the data member VkImage QVulkanWindowPrivate::ImageResources::image
extern "C" Q_DECL_EXPORT
VkImage ritual_get_20QVulkanWindowPrivate14ImageResources5image(
    QVulkanWindowPrivate::ImageResources *self) {
  return self->image;
}

//  writes the data member VkImage
//      QVulkanWindowPrivate::ImageResources::image
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14ImageResources5image(
    QVulkanWindowPrivate::ImageResources *self,
    VkImage value) {
  self->image = value;
}

//  reads the data member VkImageView
//      QVulkanWindowPrivate::ImageResources::imageView
extern "C" Q_DECL_EXPORT
VkImageView ritual_get_20QVulkanWindowPrivate14ImageResources9imageView(
    QVulkanWindowPrivate::ImageResources *self) {
  return self->imageView;
}

//  writes the data member VkImageView
//      QVulkanWindowPrivate::ImageResources::imageView
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14ImageResources9imageView(
    QVulkanWindowPrivate::ImageResources *self,
    VkImageView value) {
  self->imageView = value;
}

//  reads the data member VkFramebuffer
//      QVulkanWindowPrivate::ImageResources::fb
extern "C" Q_DECL_EXPORT
VkFramebuffer ritual_get_20QVulkanWindowPrivate14ImageResources2fb(
    QVulkanWindowPrivate::ImageResources *self) {
  return self->fb;
}

//  writes the data member VkFramebuffer
//      QVulkanWindowPrivate::ImageResources::fb
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14ImageResources2fb(
    QVulkanWindowPrivate::ImageResources *self,
    VkFramebuffer value) {
  self->fb = value;
}

//  reads the data member VkCommandBuffer
//      QVulkanWindowPrivate::ImageResources::presTransCmdBuf
extern "C" Q_DECL_EXPORT
VkCommandBuffer ritual_get_20QVulkanWindowPrivate14ImageResources15presTransCmdBuf(
    QVulkanWindowPrivate::ImageResources *self) {
  return self->presTransCmdBuf;
}

//  writes the data member VkCommandBuffer
//      QVulkanWindowPrivate::ImageResources::presTransCmdBuf
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14ImageResources15presTransCmdBuf(
    QVulkanWindowPrivate::ImageResources *self,
    VkCommandBuffer value) {
  self->presTransCmdBuf = value;
}

//  reads the data member VkImage
//      QVulkanWindowPrivate::ImageResources::msaaImage
extern "C" Q_DECL_EXPORT
VkImage ritual_get_20QVulkanWindowPrivate14ImageResources9msaaImage(
    QVulkanWindowPrivate::ImageResources *self) {
  return self->msaaImage;
}

//  writes the data member VkImage
//      QVulkanWindowPrivate::ImageResources::msaaImage
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14ImageResources9msaaImage(
    QVulkanWindowPrivate::ImageResources *self,
    VkImage value) {
  self->msaaImage = value;
}

//  reads the data member VkImageView
//      QVulkanWindowPrivate::ImageResources::msaaImageView
extern "C" Q_DECL_EXPORT
VkImageView ritual_get_20QVulkanWindowPrivate14ImageResources13msaaImageView(
    QVulkanWindowPrivate::ImageResources *self) {
  return self->msaaImageView;
}

//  writes the data member VkImageView
//      QVulkanWindowPrivate::ImageResources::msaaImageView
extern "C" Q_DECL_EXPORT
void ritual_set_20QVulkanWindowPrivate14ImageResources13msaaImageView(
    QVulkanWindowPrivate::ImageResources *self,
    VkImageView value) {
  self->msaaImageView = value;
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)
#if (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)

//  the QMetaType of QVulkanWindowPrivate::ImageResources, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVulkanWindowPrivate_ImageResources() {
  return new QMetaType(QMetaType::fromType<QVulkanWindowPrivate::ImageResources>());
}

#endif  // (QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)) || defined(Q_QDOC)
#endif  // QT_CONFIG(vulkan)
