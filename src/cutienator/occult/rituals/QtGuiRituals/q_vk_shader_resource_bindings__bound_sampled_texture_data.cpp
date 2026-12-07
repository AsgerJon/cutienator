//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: everything after the global includes
//  stands also under '__has_include(<vulkan/vulkan.h>)', the check Qt's
//  'qvulkaninstance.h' makes, because without Vulkan's headers Qt
//  declares none of the Vulkan types ('VkBuffer' and the rest) that
//  'qrhivulkan_p.h' uses. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkShaderResourceBindings::BoundSampledTextureData::~BoundSampledTextureD
//      ata()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QVkShaderResourceBindings23BoundSampledTextureDataD1Ev(
    QVkShaderResourceBindings::BoundSampledTextureData *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkShaderResourceBindings::BoundSampledTextureData::BoundSampledTextureDa
//      ta()
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundSampledTextureData *ritual_ZN25QVkShaderResourceBindings23BoundSampledTextureDataC1Ev() {
  return new QVkShaderResourceBindings::BoundSampledTextureData();
}

//  QVkShaderResourceBindings::BoundSampledTextureData::BoundSampledTextureDa
//      ta(const QVkShaderResourceBindings::BoundSampledTextureData &other)
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundSampledTextureData *ritual_ZN25QVkShaderResourceBindings23BoundSampledTextureDataC1ERKS0_(
    const QVkShaderResourceBindings::BoundSampledTextureData *other) {
  return new QVkShaderResourceBindings::BoundSampledTextureData(*other);
}

//  reads the data member int
//      QVkShaderResourceBindings::BoundSampledTextureData::count
extern "C" Q_DECL_EXPORT
int ritual_get_25QVkShaderResourceBindings23BoundSampledTextureData5count(
    QVkShaderResourceBindings::BoundSampledTextureData *self) {
  return self->count;
}

//  writes the data member int
//      QVkShaderResourceBindings::BoundSampledTextureData::count
extern "C" Q_DECL_EXPORT
void ritual_set_25QVkShaderResourceBindings23BoundSampledTextureData5count(
    QVkShaderResourceBindings::BoundSampledTextureData *self,
    int value) {
  self->count = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkShaderResourceBindings::BoundSampledTextureData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkShaderResourceBindings_BoundSampledTextureData() {
  return new QMetaType(QMetaType::fromType<QVkShaderResourceBindings::BoundSampledTextureData>());
}

#endif  // QT_CONFIG(vulkan)
