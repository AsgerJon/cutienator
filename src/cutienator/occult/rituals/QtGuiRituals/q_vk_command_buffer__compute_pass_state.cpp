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

//  void QVkCommandBuffer::ComputePassState::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer16ComputePassState5resetEv(
    QVkCommandBuffer::ComputePassState *self) {
  self->reset();
}

//  QVkCommandBuffer::ComputePassState::~ComputePassState()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer16ComputePassStateD1Ev(
    QVkCommandBuffer::ComputePassState *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkCommandBuffer::ComputePassState::ComputePassState()
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::ComputePassState *ritual_ZN16QVkCommandBuffer16ComputePassStateC1Ev() {
  return new QVkCommandBuffer::ComputePassState();
}

//  QVkCommandBuffer::ComputePassState::ComputePassState(const
//      QVkCommandBuffer::ComputePassState &other)
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::ComputePassState *ritual_ZN16QVkCommandBuffer16ComputePassStateC1ERKS0_(
    const QVkCommandBuffer::ComputePassState *other) {
  return new QVkCommandBuffer::ComputePassState(*other);
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkCommandBuffer::ComputePassState, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkCommandBuffer_ComputePassState() {
  return new QMetaType(QMetaType::fromType<QVkCommandBuffer::ComputePassState>());
}

#endif  // QT_CONFIG(vulkan)
