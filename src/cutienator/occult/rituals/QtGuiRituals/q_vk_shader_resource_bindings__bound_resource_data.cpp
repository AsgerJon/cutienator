//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  '__has_include(<vulkan/vulkan.h>)' beside 'QT_CONFIG(vulkan)', as
//  Qt's 'qvulkaninstance.h' checks it, since without Vulkan's headers
//  'qrhivulkan_p.h' fails on 'VkBuffer'. Kept as it is when the
//  generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkShaderResourceBindings::BoundResourceData::~BoundResourceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QVkShaderResourceBindings17BoundResourceDataD1Ev(
    QVkShaderResourceBindings::BoundResourceData *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkShaderResourceBindings::BoundResourceData::BoundResourceData()
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundResourceData *ritual_ZN25QVkShaderResourceBindings17BoundResourceDataC1Ev() {
  return new QVkShaderResourceBindings::BoundResourceData();
}

//  QVkShaderResourceBindings::BoundResourceData::BoundResourceData(const
//      QVkShaderResourceBindings::BoundResourceData &other)
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundResourceData *ritual_ZN25QVkShaderResourceBindings17BoundResourceDataC1ERKS0_(
    const QVkShaderResourceBindings::BoundResourceData *other) {
  return new QVkShaderResourceBindings::BoundResourceData(*other);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkShaderResourceBindings::BoundResourceData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkShaderResourceBindings_BoundResourceData() {
  return new QMetaType(QMetaType::fromType<QVkShaderResourceBindings::BoundResourceData>());
}

#endif  // QT_CONFIG(vulkan)
