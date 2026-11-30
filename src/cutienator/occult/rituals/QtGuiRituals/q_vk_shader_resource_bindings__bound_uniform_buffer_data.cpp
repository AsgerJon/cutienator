//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the file stands under
//  '__has_include(<vulkan/vulkan.h>)' as well, as Qt's 'qvulkaninstance.h'
//  does, because 'qrhivulkan_p.h' names Vulkan's types ('VkBuffer') and a
//  machine with Qt built for Vulkan may lack Vulkan's headers. Kept as it
//  is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkShaderResourceBindings::BoundUniformBufferData::~BoundUniformBufferDat
//      a()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QVkShaderResourceBindings22BoundUniformBufferDataD1Ev(
    QVkShaderResourceBindings::BoundUniformBufferData *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkShaderResourceBindings::BoundUniformBufferData::BoundUniformBufferData
//      ()
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundUniformBufferData *ritual_ZN25QVkShaderResourceBindings22BoundUniformBufferDataC1Ev() {
  return new QVkShaderResourceBindings::BoundUniformBufferData();
}

//  QVkShaderResourceBindings::BoundUniformBufferData::BoundUniformBufferData
//      (const QVkShaderResourceBindings::BoundUniformBufferData &other)
extern "C" Q_DECL_EXPORT
QVkShaderResourceBindings::BoundUniformBufferData *ritual_ZN25QVkShaderResourceBindings22BoundUniformBufferDataC1ERKS0_(
    const QVkShaderResourceBindings::BoundUniformBufferData *other) {
  return new QVkShaderResourceBindings::BoundUniformBufferData(*other);
}

//  reads the data member quint64
//      QVkShaderResourceBindings::BoundUniformBufferData::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_25QVkShaderResourceBindings22BoundUniformBufferData2id(
    QVkShaderResourceBindings::BoundUniformBufferData *self) {
  return self->id;
}

//  writes the data member quint64
//      QVkShaderResourceBindings::BoundUniformBufferData::id
extern "C" Q_DECL_EXPORT
void ritual_set_25QVkShaderResourceBindings22BoundUniformBufferData2id(
    QVkShaderResourceBindings::BoundUniformBufferData *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member uint
//      QVkShaderResourceBindings::BoundUniformBufferData::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_25QVkShaderResourceBindings22BoundUniformBufferData10generation(
    QVkShaderResourceBindings::BoundUniformBufferData *self) {
  return self->generation;
}

//  writes the data member uint
//      QVkShaderResourceBindings::BoundUniformBufferData::generation
extern "C" Q_DECL_EXPORT
void ritual_set_25QVkShaderResourceBindings22BoundUniformBufferData10generation(
    QVkShaderResourceBindings::BoundUniformBufferData *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
