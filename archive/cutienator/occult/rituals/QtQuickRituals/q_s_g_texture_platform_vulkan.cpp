//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtexture_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-27: what names Vulkan's types stands under
//  '__has_include(<vulkan/vulkan.h>)' as well, as in every other ritual file
//  naming them, since Qt's 'qvulkaninstance.h' stands in for those types
//  with others of its own ('quint64' for 'VkImage') when Vulkan's headers
//  are missing, which no function of Qt's library takes. Kept as it is when
//  the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGTexturePlatformVulkan::QSGTexturePlatformVulkan(QSGTexture *t)
extern "C" Q_DECL_EXPORT
QSGTexturePlatformVulkan *ritual_ZN24QSGTexturePlatformVulkanC1EP10QSGTexture(
    QSGTexture *t) {
  return new QSGTexturePlatformVulkan(t);
}

//  VkImage QSGTexturePlatformVulkan::nativeImage() const
extern "C" Q_DECL_EXPORT
VkImage *ritual_ZNK24QSGTexturePlatformVulkan11nativeImageEv(
    const QSGTexturePlatformVulkan *self) {
  return new VkImage(self->nativeImage());
}

//  VkImageLayout QSGTexturePlatformVulkan::nativeImageLayout() const
extern "C" Q_DECL_EXPORT
VkImageLayout *ritual_ZNK24QSGTexturePlatformVulkan17nativeImageLayoutEv(
    const QSGTexturePlatformVulkan *self) {
  return new VkImageLayout(self->nativeImageLayout());
}

//  a VkImage a ritual of QSGTexturePlatformVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSGTexturePlatformVulkan__VkImage(VkImage *self) {
  delete self;
}

//  a VkImageLayout a ritual of QSGTexturePlatformVulkan gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSGTexturePlatformVulkan__VkImageLayout(
    VkImageLayout *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  reads the data member QSGTexture * QSGTexturePlatformVulkan::m_texture
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_get_24QSGTexturePlatformVulkan9m_texture(
    QSGTexturePlatformVulkan *self) {
  return self->m_texture;
}

//  writes the data member QSGTexture * QSGTexturePlatformVulkan::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_24QSGTexturePlatformVulkan9m_texture(
    QSGTexturePlatformVulkan *self,
    QSGTexture *value) {
  self->m_texture = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QSGTexturePlatformVulkan, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGTexturePlatformVulkan() {
  return new QMetaType(QMetaType::fromType<QSGTexturePlatformVulkan>());
}

#endif  // QT_CONFIG(vulkan)
