//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the file stands under
//  '__has_include(<vulkan/vulkan.h>)' as well, as Qt's 'qvulkaninstance.h'
//  does, because 'qrhivulkan_p.h' names Vulkan's types ('VkBuffer') and a
//  machine with Qt built for Vulkan may lack Vulkan's headers. Kept as it
//  is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::~AccessFlagsAndI
//      sNew()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNewD1Ev(
    QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::AccessFlagsAndIs
//      New()
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *ritual_ZN16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNewC1Ev() {
  return new QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew();
}

//  QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::AccessFlagsAndIs
//      New(const QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew
//      &other)
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *ritual_ZN16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNewC1ERKS1_(
    const QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *other) {
  return new QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew(*other);
}

//  reads the data member VkAccessFlags
//      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::accessFlags
extern "C" Q_DECL_EXPORT
VkAccessFlags ritual_get_16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNew11accessFlags(
    QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *self) {
  return self->accessFlags;
}

//  writes the data member VkAccessFlags
//      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::accessFlags
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNew11accessFlags(
    QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *self,
    VkAccessFlags value) {
  self->accessFlags = value;
}

//  reads the data member bool
//      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::isNew
extern "C" Q_DECL_EXPORT
bool ritual_get_16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNew5isNew(
    QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *self) {
  return self->isNew;
}

//  writes the data member bool
//      QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew::isNew
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer16ComputePassState19AccessFlagsAndIsNew5isNew(
    QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew *self,
    bool value) {
  self->isNew = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkCommandBuffer_ComputePassState_AccessFlagsAndIsNew() {
  return new QMetaType(QMetaType::fromType<QVkCommandBuffer::ComputePassState::AccessFlagsAndIsNew>());
}

#endif  // QT_CONFIG(vulkan)
