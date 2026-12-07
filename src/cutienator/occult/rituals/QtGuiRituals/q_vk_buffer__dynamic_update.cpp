//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhivulkan_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file also stands under
//  '__has_include(<vulkan/vulkan.h>)', since Qt's 'qrhivulkan_p.h' does
//  not compile on a machine without the headers of Vulkan.
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhivulkan_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVkBuffer::DynamicUpdate::~DynamicUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QVkBuffer13DynamicUpdateD1Ev(QVkBuffer::DynamicUpdate *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtGui/private/qrhi_p.h>

//  QVkBuffer::DynamicUpdate::DynamicUpdate()
extern "C" Q_DECL_EXPORT
QVkBuffer::DynamicUpdate *ritual_ZN9QVkBuffer13DynamicUpdateC1Ev() {
  return new QVkBuffer::DynamicUpdate();
}

//  QVkBuffer::DynamicUpdate::DynamicUpdate(const QVkBuffer::DynamicUpdate
//      &other)
extern "C" Q_DECL_EXPORT
QVkBuffer::DynamicUpdate *ritual_ZN9QVkBuffer13DynamicUpdateC1ERKS0_(
    const QVkBuffer::DynamicUpdate *other) {
  return new QVkBuffer::DynamicUpdate(*other);
}

//  reads the data member quint32 QVkBuffer::DynamicUpdate::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_9QVkBuffer13DynamicUpdate6offset(
    QVkBuffer::DynamicUpdate *self) {
  return self->offset;
}

//  writes the data member quint32 QVkBuffer::DynamicUpdate::offset
extern "C" Q_DECL_EXPORT
void ritual_set_9QVkBuffer13DynamicUpdate6offset(
    QVkBuffer::DynamicUpdate *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member QRhiBufferData QVkBuffer::DynamicUpdate::data
extern "C" Q_DECL_EXPORT
QRhiBufferData *ritual_get_9QVkBuffer13DynamicUpdate4data(
    QVkBuffer::DynamicUpdate *self) {
  return &self->data;
}

//  writes the data member QRhiBufferData QVkBuffer::DynamicUpdate::data
extern "C" Q_DECL_EXPORT
void ritual_set_9QVkBuffer13DynamicUpdate4data(
    QVkBuffer::DynamicUpdate *self,
    const QRhiBufferData *value) {
  self->data = *value;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan)

//  the QMetaType of QVkBuffer::DynamicUpdate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVkBuffer_DynamicUpdate() {
  return new QMetaType(QMetaType::fromType<QVkBuffer::DynamicUpdate>());
}

#endif  // QT_CONFIG(vulkan)
