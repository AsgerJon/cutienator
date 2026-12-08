//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qvkconvenience_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-27: what names Vulkan's types stands under
//  '__has_include(<vulkan/vulkan.h>)' as well, as in every other ritual file
//  naming them, since Qt's 'qvulkaninstance.h' stands in for those types
//  with others of its own ('quint64' for 'VkImage') when Vulkan's headers
//  are missing, which no function of Qt's library takes. Kept as it is when
//  the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtOpenGL/qtopenglglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qvkconvenience_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#if QT_CONFIG(opengl)
//  VkFormat QVkConvenience::vkFormatFromGlFormat(uint glFormat)
extern "C" Q_DECL_EXPORT
VkFormat *ritual_ZN14QVkConvenience20vkFormatFromGlFormatEj(uint glFormat) {
  return new VkFormat(QVkConvenience::vkFormatFromGlFormat(glFormat));
}
#endif  // QT_CONFIG(opengl)

//  QVkConvenience::~QVkConvenience()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QVkConvenienceD1Ev(QVkConvenience *self) {
  delete self;
}

//  a VkFormat a ritual of QVkConvenience gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVkConvenience__VkFormat(VkFormat *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkConvenience::QVkConvenience()
extern "C" Q_DECL_EXPORT
QVkConvenience *ritual_ZN14QVkConvenienceC1Ev() {
  return new QVkConvenience();
}

//  QVkConvenience::QVkConvenience(const QVkConvenience &other)
extern "C" Q_DECL_EXPORT
QVkConvenience *ritual_ZN14QVkConvenienceC1ERKS_(
    const QVkConvenience *other) {
  return new QVkConvenience(*other);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkConvenience, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkConvenience() {
  return new QMetaType(QMetaType::fromType<QVkConvenience>());
}

#endif  // QT_CONFIG(vulkan)
