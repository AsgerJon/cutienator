//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShaderResourceBinding::Data::UniformBufferData::~UniformBufferData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRhiShaderResourceBinding4Data17UniformBufferDataD1Ev(
    QRhiShaderResourceBinding::Data::UniformBufferData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShaderResourceBinding::Data::UniformBufferData::UniformBufferData()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::UniformBufferData *ritual_ZN25QRhiShaderResourceBinding4Data17UniformBufferDataC1Ev() {
  return new QRhiShaderResourceBinding::Data::UniformBufferData();
}

//  QRhiShaderResourceBinding::Data::UniformBufferData::UniformBufferData(con
//      st QRhiShaderResourceBinding::Data::UniformBufferData &other)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::UniformBufferData *ritual_ZN25QRhiShaderResourceBinding4Data17UniformBufferDataC1ERKS1_(
    const QRhiShaderResourceBinding::Data::UniformBufferData *other) {
  return new QRhiShaderResourceBinding::Data::UniformBufferData(*other);
}

//  reads the data member QRhiBuffer *
//      QRhiShaderResourceBinding::Data::UniformBufferData::buf
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData3buf(
    QRhiShaderResourceBinding::Data::UniformBufferData *self) {
  return self->buf;
}

//  writes the data member QRhiBuffer *
//      QRhiShaderResourceBinding::Data::UniformBufferData::buf
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData3buf(
    QRhiShaderResourceBinding::Data::UniformBufferData *self,
    QRhiBuffer *value) {
  self->buf = value;
}

//  reads the data member quint32
//      QRhiShaderResourceBinding::Data::UniformBufferData::offset
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData6offset(
    QRhiShaderResourceBinding::Data::UniformBufferData *self) {
  return self->offset;
}

//  writes the data member quint32
//      QRhiShaderResourceBinding::Data::UniformBufferData::offset
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData6offset(
    QRhiShaderResourceBinding::Data::UniformBufferData *self,
    quint32 value) {
  self->offset = value;
}

//  reads the data member quint32
//      QRhiShaderResourceBinding::Data::UniformBufferData::maybeSize
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData9maybeSize(
    QRhiShaderResourceBinding::Data::UniformBufferData *self) {
  return self->maybeSize;
}

//  writes the data member quint32
//      QRhiShaderResourceBinding::Data::UniformBufferData::maybeSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData9maybeSize(
    QRhiShaderResourceBinding::Data::UniformBufferData *self,
    quint32 value) {
  self->maybeSize = value;
}

//  reads the data member bool
//      QRhiShaderResourceBinding::Data::UniformBufferData::hasDynamicOffset
extern "C" Q_DECL_EXPORT
bool ritual_get_25QRhiShaderResourceBinding4Data17UniformBufferData16hasDynamicOffset(
    QRhiShaderResourceBinding::Data::UniformBufferData *self) {
  return self->hasDynamicOffset;
}

//  writes the data member bool
//      QRhiShaderResourceBinding::Data::UniformBufferData::hasDynamicOffset
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data17UniformBufferData16hasDynamicOffset(
    QRhiShaderResourceBinding::Data::UniformBufferData *self,
    bool value) {
  self->hasDynamicOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiShaderResourceBinding::Data::UniformBufferData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderResourceBinding_Data_UniformBufferData() {
  return new QMetaType(QMetaType::fromType<QRhiShaderResourceBinding::Data::UniformBufferData>());
}
