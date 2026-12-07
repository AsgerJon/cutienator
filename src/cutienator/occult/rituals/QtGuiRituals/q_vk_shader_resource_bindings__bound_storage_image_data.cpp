//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands also under
//  '__has_include(<vulkan/vulkan.h>)', as Qt's 'qvulkaninstance.h'
//  checks it, since 'qrhivulkan_p.h' needs Vulkan's headers, which a
//  machine may lack though its Qt was built with Vulkan. Kept as it is
//  when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkShaderResourceBindings::BoundStorageImageData::~BoundStorageImageData(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN25QVkShaderResourceBindings21BoundStorageImageDataD1Ev(
    QVkShaderResourceBindings::BoundStorageImageData *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkShaderResourceBindings::BoundStorageImageData::BoundStorageImageData()
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundStorageImageData *ritual_ZN25QVkShaderResourceBindings21BoundStorageImageDataC1Ev() {
  return new QVkShaderResourceBindings::BoundStorageImageData();
}

//  QVkShaderResourceBindings::BoundStorageImageData::BoundStorageImageData(c
//      onst QVkShaderResourceBindings::BoundStorageImageData &other)
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundStorageImageData *ritual_ZN25QVkShaderResourceBindings21BoundStorageImageDataC1ERKS0_(
    const QVkShaderResourceBindings::BoundStorageImageData *other) {
  return new QVkShaderResourceBindings::BoundStorageImageData(*other);
}

//  reads the data member quint64
//      QVkShaderResourceBindings::BoundStorageImageData::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_25QVkShaderResourceBindings21BoundStorageImageData2id(
    QVkShaderResourceBindings::BoundStorageImageData *self) {
  return self->id;
}

//  writes the data member quint64
//      QVkShaderResourceBindings::BoundStorageImageData::id
extern "C" Q_DECL_EXPORT
void ritual_set_25QVkShaderResourceBindings21BoundStorageImageData2id(
    QVkShaderResourceBindings::BoundStorageImageData *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member uint
//      QVkShaderResourceBindings::BoundStorageImageData::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_25QVkShaderResourceBindings21BoundStorageImageData10generation(
    QVkShaderResourceBindings::BoundStorageImageData *self) {
  return self->generation;
}

//  writes the data member uint
//      QVkShaderResourceBindings::BoundStorageImageData::generation
extern "C" Q_DECL_EXPORT
void ritual_set_25QVkShaderResourceBindings21BoundStorageImageData10generation(
    QVkShaderResourceBindings::BoundStorageImageData *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkShaderResourceBindings::BoundStorageImageData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkShaderResourceBindings_BoundStorageImageData() {
  return new QMetaType(QMetaType::fromType<QVkShaderResourceBindings::BoundStorageImageData>());
}

#endif  // QT_CONFIG(vulkan)
