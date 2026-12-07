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

//  QVkBuffer::UsageState::~UsageState()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QVkBuffer10UsageStateD1Ev(QVkBuffer::UsageState *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkBuffer::UsageState::UsageState()
extern "C" Q_DECL_EXPORT
QVkBuffer::UsageState *ritual_ZN9QVkBuffer10UsageStateC1Ev() {
  return new QVkBuffer::UsageState();
}

//  QVkBuffer::UsageState::UsageState(const QVkBuffer::UsageState &other)
extern "C" Q_DECL_EXPORT
QVkBuffer::UsageState *ritual_ZN9QVkBuffer10UsageStateC1ERKS0_(
    const QVkBuffer::UsageState *other) {
  return new QVkBuffer::UsageState(*other);
}

//  reads the data member VkAccessFlags QVkBuffer::UsageState::access
extern "C" Q_DECL_EXPORT
VkAccessFlags ritual_get_9QVkBuffer10UsageState6access(
    QVkBuffer::UsageState *self) {
  return self->access;
}

//  writes the data member VkAccessFlags QVkBuffer::UsageState::access
extern "C" Q_DECL_EXPORT
void ritual_set_9QVkBuffer10UsageState6access(
    QVkBuffer::UsageState *self,
    VkAccessFlags value) {
  self->access = value;
}

//  reads the data member VkPipelineStageFlags QVkBuffer::UsageState::stage
extern "C" Q_DECL_EXPORT
VkPipelineStageFlags ritual_get_9QVkBuffer10UsageState5stage(
    QVkBuffer::UsageState *self) {
  return self->stage;
}

//  writes the data member VkPipelineStageFlags QVkBuffer::UsageState::stage
extern "C" Q_DECL_EXPORT
void ritual_set_9QVkBuffer10UsageState5stage(
    QVkBuffer::UsageState *self,
    VkPipelineStageFlags value) {
  self->stage = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkBuffer::UsageState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkBuffer_UsageState() {
  return new QMetaType(QMetaType::fromType<QVkBuffer::UsageState>());
}

#endif  // QT_CONFIG(vulkan)
