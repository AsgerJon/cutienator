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

//  QVkTexture::UsageState::~UsageState()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVkTexture10UsageStateD1Ev(QVkTexture::UsageState *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkTexture::UsageState::UsageState()
extern "C" Q_DECL_EXPORT
QVkTexture::UsageState *ritual_ZN10QVkTexture10UsageStateC1Ev() {
  return new QVkTexture::UsageState();
}

//  QVkTexture::UsageState::UsageState(const QVkTexture::UsageState &other)
extern "C" Q_DECL_EXPORT
QVkTexture::UsageState *ritual_ZN10QVkTexture10UsageStateC1ERKS0_(
    const QVkTexture::UsageState *other) {
  return new QVkTexture::UsageState(*other);
}

//  reads the data member VkAccessFlags QVkTexture::UsageState::access
extern "C" Q_DECL_EXPORT
VkAccessFlags ritual_get_10QVkTexture10UsageState6access(
    QVkTexture::UsageState *self) {
  return self->access;
}

//  writes the data member VkAccessFlags QVkTexture::UsageState::access
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture10UsageState6access(
    QVkTexture::UsageState *self,
    VkAccessFlags value) {
  self->access = value;
}

//  reads the data member VkPipelineStageFlags QVkTexture::UsageState::stage
extern "C" Q_DECL_EXPORT
VkPipelineStageFlags ritual_get_10QVkTexture10UsageState5stage(
    QVkTexture::UsageState *self) {
  return self->stage;
}

//  writes the data member VkPipelineStageFlags QVkTexture::UsageState::stage
extern "C" Q_DECL_EXPORT
void ritual_set_10QVkTexture10UsageState5stage(
    QVkTexture::UsageState *self,
    VkPipelineStageFlags value) {
  self->stage = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkTexture::UsageState, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkTexture_UsageState() {
  return new QMetaType(QMetaType::fromType<QVkTexture::UsageState>());
}

#endif  // QT_CONFIG(vulkan)
