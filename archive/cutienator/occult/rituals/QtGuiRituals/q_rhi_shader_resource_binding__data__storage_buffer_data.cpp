//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShaderResourceBinding::Data::StorageBufferData::~StorageBufferData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRhiShaderResourceBinding4Data17StorageBufferDataD1Ev(
    QRhiShaderResourceBinding::Data::StorageBufferData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShaderResourceBinding::Data::StorageBufferData::StorageBufferData()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::StorageBufferData *ritual_ZN25QRhiShaderResourceBinding4Data17StorageBufferDataC1Ev() {
  return new QRhiShaderResourceBinding::Data::StorageBufferData();
}

//  QRhiShaderResourceBinding::Data::StorageBufferData::StorageBufferData(con
//      st QRhiShaderResourceBinding::Data::StorageBufferData &other)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::StorageBufferData *ritual_ZN25QRhiShaderResourceBinding4Data17StorageBufferDataC1ERKS1_(
    const QRhiShaderResourceBinding::Data::StorageBufferData *other) {
  return new QRhiShaderResourceBinding::Data::StorageBufferData(*other);
}

//  reads the data member QRhiBuffer *
//      QRhiShaderResourceBinding::Data::StorageBufferData::buf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_25QRhiShaderResourceBinding4Data17StorageBufferData3buf(
    QRhiShaderResourceBinding::Data::StorageBufferData *self) {
  return self->buf;
}

//  writes the data member QRhiBuffer *
//      QRhiShaderResourceBinding::Data::StorageBufferData::buf
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data17StorageBufferData3buf(
    QRhiShaderResourceBinding::Data::StorageBufferData *self,
    QRhiBuffer *value) {
  self->buf = value;
}

//  reads the data member quint32
//      QRhiShaderResourceBinding::Data::StorageBufferData::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QRhiShaderResourceBinding4Data17StorageBufferData6offset(
    QRhiShaderResourceBinding::Data::StorageBufferData *self) {
  return self->offset;
}

//  writes the data member quint32
//      QRhiShaderResourceBinding::Data::StorageBufferData::offset
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data17StorageBufferData6offset(
    QRhiShaderResourceBinding::Data::StorageBufferData *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32
//      QRhiShaderResourceBinding::Data::StorageBufferData::maybeSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QRhiShaderResourceBinding4Data17StorageBufferData9maybeSize(
    QRhiShaderResourceBinding::Data::StorageBufferData *self) {
  return self->maybeSize;
}

//  writes the data member quint32
//      QRhiShaderResourceBinding::Data::StorageBufferData::maybeSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data17StorageBufferData9maybeSize(
    QRhiShaderResourceBinding::Data::StorageBufferData *self,
    quint32 value) {
  self->maybeSize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiShaderResourceBinding::Data::StorageBufferData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderResourceBinding_Data_StorageBufferData() {
  return new QMetaType(QMetaType::fromType<QRhiShaderResourceBinding::Data::StorageBufferData>());
}
