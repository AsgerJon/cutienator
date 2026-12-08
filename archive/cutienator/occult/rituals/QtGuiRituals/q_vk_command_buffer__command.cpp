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

//  QVkCommandBuffer::Command::~Command()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVkCommandBuffer7CommandD1Ev(
    QVkCommandBuffer::Command *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  QVkCommandBuffer::Command::Command()
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::Command *ritual_ZN16QVkCommandBuffer7CommandC1Ev() {
  return new QVkCommandBuffer::Command();
}

//  QVkCommandBuffer::Command::Command(const QVkCommandBuffer::Command
//      &other)
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::Command *ritual_ZN16QVkCommandBuffer7CommandC1ERKS0_(
    const QVkCommandBuffer::Command *other) {
  return new QVkCommandBuffer::Command(*other);
}

//  reads the data member Cmd QVkCommandBuffer::Command::cmd
extern "C" Q_DECL_EXPORT
QVkCommandBuffer::Command::Cmd ritual_get_16QVkCommandBuffer7Command3cmd(
    QVkCommandBuffer::Command *self) {
  return self->cmd;
}

//  writes the data member Cmd QVkCommandBuffer::Command::cmd
extern "C" Q_DECL_EXPORT
void ritual_set_16QVkCommandBuffer7Command3cmd(
    QVkCommandBuffer::Command *self,
    QVkCommandBuffer::Command::Cmd value) {
  self->cmd = value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkCommandBuffer::Command, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkCommandBuffer_Command() {
  return new QMetaType(QMetaType::fromType<QVkCommandBuffer::Command>());
}

#endif  // QT_CONFIG(vulkan)
