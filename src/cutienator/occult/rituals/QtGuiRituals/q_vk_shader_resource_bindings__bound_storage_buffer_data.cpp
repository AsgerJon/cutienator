//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file also stands under
//  '__has_include(<vulkan/vulkan.h>)', as in Qt's 'qvulkaninstance.h',
//  since 'qrhivulkan_p.h' uses the types of Vulkan's own header, which a
//  machine with Qt but without Vulkan's headers lacks. Kept as it is
//  when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkShaderResourceBindings::BoundStorageBufferData::~BoundStorageBufferDat
//      a()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QVkShaderResourceBindings22BoundStorageBufferDataD1Ev(
    QVkShaderResourceBindings::BoundStorageBufferData *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkShaderResourceBindings::BoundStorageBufferData::BoundStorageBufferData
//      ()
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundStorageBufferData *ritual_ZN25QVkShaderResourceBindings22BoundStorageBufferDataC1Ev() {
  return new QVkShaderResourceBindings::BoundStorageBufferData();
}

//  QVkShaderResourceBindings::BoundStorageBufferData::BoundStorageBufferData
//      (const QVkShaderResourceBindings::BoundStorageBufferData &other)
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundStorageBufferData *ritual_ZN25QVkShaderResourceBindings22BoundStorageBufferDataC1ERKS0_(
    const QVkShaderResourceBindings::BoundStorageBufferData *other) {
  return new QVkShaderResourceBindings::BoundStorageBufferData(*other);
}

//  reads the data member quint64
//      QVkShaderResourceBindings::BoundStorageBufferData::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_25QVkShaderResourceBindings22BoundStorageBufferData2id(
    QVkShaderResourceBindings::BoundStorageBufferData *self) {
  return self->id;
}

//  writes the data member quint64
//      QVkShaderResourceBindings::BoundStorageBufferData::id
extern "C" Q_DECL_EXPORT
void ritual_set_25QVkShaderResourceBindings22BoundStorageBufferData2id(
    QVkShaderResourceBindings::BoundStorageBufferData *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member uint
//      QVkShaderResourceBindings::BoundStorageBufferData::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_25QVkShaderResourceBindings22BoundStorageBufferData10generation(
    QVkShaderResourceBindings::BoundStorageBufferData *self) {
  return self->generation;
}

//  writes the data member uint
//      QVkShaderResourceBindings::BoundStorageBufferData::generation
extern "C" Q_DECL_EXPORT
void ritual_set_25QVkShaderResourceBindings22BoundStorageBufferData10generation(
    QVkShaderResourceBindings::BoundStorageBufferData *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkShaderResourceBindings::BoundStorageBufferData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkShaderResourceBindings_BoundStorageBufferData() {
  return new QMetaType(QMetaType::fromType<QVkShaderResourceBindings::BoundStorageBufferData>());
}

#endif  // QT_CONFIG(vulkan)
