//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::~TextureAndOrSa
//      mplerData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRhiShaderResourceBinding4Data23TextureAndOrSamplerDataD1Ev(
    QRhiShaderResourceBinding::Data::TextureAndOrSamplerData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::TextureAndOrSam
//      plerData()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::TextureAndOrSamplerData *ritual_ZN25QRhiShaderResourceBinding4Data23TextureAndOrSamplerDataC1Ev() {
  return new QRhiShaderResourceBinding::Data::TextureAndOrSamplerData();
}

//  QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::TextureAndOrSam
//      plerData(const
//      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData &other)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::TextureAndOrSamplerData *ritual_ZN25QRhiShaderResourceBinding4Data23TextureAndOrSamplerDataC1ERKS1_(
    const QRhiShaderResourceBinding::Data::TextureAndOrSamplerData *other) {
  return new QRhiShaderResourceBinding::Data::TextureAndOrSamplerData(
      *other);
}

//  reads the data member int
//      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::count
extern "C" Q_DECL_EXPORT
int ritual_get_25QRhiShaderResourceBinding4Data23TextureAndOrSamplerData5count(
    QRhiShaderResourceBinding::Data::TextureAndOrSamplerData *self) {
  return self->count;
}

//  writes the data member int
//      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData::count
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data23TextureAndOrSamplerData5count(
    QRhiShaderResourceBinding::Data::TextureAndOrSamplerData *self,
    int value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QRhiShaderResourceBinding::Data::TextureAndOrSamplerData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiShaderResourceBinding_Data_TextureAndOrSamplerData() {
  return new QMetaType(QMetaType::fromType<QRhiShaderResourceBinding::Data::TextureAndOrSamplerData>());
}
