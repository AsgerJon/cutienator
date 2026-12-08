//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qbuffer_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qbuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DCore::QBufferUpdate::~QBufferUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore13QBufferUpdateD1Ev(Qt3DCore::QBufferUpdate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  Qt3DCore::QBufferUpdate::QBufferUpdate()
extern "C" Q_DECL_EXPORT
Qt3DCore::QBufferUpdate *ritual_ZN8Qt3DCore13QBufferUpdateC1Ev() {
  return new Qt3DCore::QBufferUpdate();
}

//  Qt3DCore::QBufferUpdate::QBufferUpdate(const Qt3DCore::QBufferUpdate
//      &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::QBufferUpdate *ritual_ZN8Qt3DCore13QBufferUpdateC1ERKS0_(
    const Qt3DCore::QBufferUpdate *other) {
  return new Qt3DCore::QBufferUpdate(*other);
}

//  reads the data member qsizetype Qt3DCore::QBufferUpdate::offset
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_8Qt3DCore13QBufferUpdate6offset(
    Qt3DCore::QBufferUpdate *self) {
  return self->offset;
}

//  writes the data member qsizetype Qt3DCore::QBufferUpdate::offset
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QBufferUpdate6offset(
    Qt3DCore::QBufferUpdate *self,
    qsizetype value) {
  self->offset = value;
}

//  reads the data member QByteArray Qt3DCore::QBufferUpdate::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_8Qt3DCore13QBufferUpdate4data(
    Qt3DCore::QBufferUpdate *self) {
  return &self->data;
}

//  writes the data member QByteArray Qt3DCore::QBufferUpdate::data
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore13QBufferUpdate4data(
    Qt3DCore::QBufferUpdate *self,
    const QByteArray *value) {
  self->data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QBufferUpdate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QBufferUpdate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QBufferUpdate>());
}
