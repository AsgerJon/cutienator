//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiRenderTargetAttachmentTracker::ResId::~ResId()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QRhiRenderTargetAttachmentTracker5ResIdD1Ev(
    QRhiRenderTargetAttachmentTracker::ResId *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiRenderTargetAttachmentTracker::ResId::ResId()
extern "C" Q_DECL_EXPORT
QRhiRenderTargetAttachmentTracker::ResId *ritual_ZN33QRhiRenderTargetAttachmentTracker5ResIdC1Ev() {
  return new QRhiRenderTargetAttachmentTracker::ResId();
}

//  QRhiRenderTargetAttachmentTracker::ResId::ResId(const
//      QRhiRenderTargetAttachmentTracker::ResId &other)
extern "C" Q_DECL_EXPORT
QRhiRenderTargetAttachmentTracker::ResId *ritual_ZN33QRhiRenderTargetAttachmentTracker5ResIdC1ERKS0_(
    const QRhiRenderTargetAttachmentTracker::ResId *other) {
  return new QRhiRenderTargetAttachmentTracker::ResId(*other);
}

//  reads the data member quint64
//      QRhiRenderTargetAttachmentTracker::ResId::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_33QRhiRenderTargetAttachmentTracker5ResId2id(
    QRhiRenderTargetAttachmentTracker::ResId *self) {
  return self->id;
}

//  writes the data member quint64
//      QRhiRenderTargetAttachmentTracker::ResId::id
extern "C" Q_DECL_EXPORT
void ritual_set_33QRhiRenderTargetAttachmentTracker5ResId2id(
    QRhiRenderTargetAttachmentTracker::ResId *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member uint
//      QRhiRenderTargetAttachmentTracker::ResId::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_33QRhiRenderTargetAttachmentTracker5ResId10generation(
    QRhiRenderTargetAttachmentTracker::ResId *self) {
  return self->generation;
}

//  writes the data member uint
//      QRhiRenderTargetAttachmentTracker::ResId::generation
extern "C" Q_DECL_EXPORT
void ritual_set_33QRhiRenderTargetAttachmentTracker5ResId10generation(
    QRhiRenderTargetAttachmentTracker::ResId *self,
    uint value) {
  self->generation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiRenderTargetAttachmentTracker::ResId, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiRenderTargetAttachmentTracker_ResId() {
  return new QMetaType(QMetaType::fromType<QRhiRenderTargetAttachmentTracker::ResId>());
}
