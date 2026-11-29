//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShaderResourceBinding::Data::StorageImageData::~StorageImageData()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRhiShaderResourceBinding4Data16StorageImageDataD1Ev(
    QRhiShaderResourceBinding::Data::StorageImageData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShaderResourceBinding::Data::StorageImageData::StorageImageData()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::StorageImageData *ritual_ZN25QRhiShaderResourceBinding4Data16StorageImageDataC1Ev() {
  return new QRhiShaderResourceBinding::Data::StorageImageData();
}

//  QRhiShaderResourceBinding::Data::StorageImageData::StorageImageData(const
//      QRhiShaderResourceBinding::Data::StorageImageData &other)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::Data::StorageImageData *ritual_ZN25QRhiShaderResourceBinding4Data16StorageImageDataC1ERKS1_(
    const QRhiShaderResourceBinding::Data::StorageImageData *other) {
  return new QRhiShaderResourceBinding::Data::StorageImageData(*other);
}

//  reads the data member QRhiTexture *
//      QRhiShaderResourceBinding::Data::StorageImageData::tex
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_25QRhiShaderResourceBinding4Data16StorageImageData3tex(
    QRhiShaderResourceBinding::Data::StorageImageData *self) {
  return self->tex;
}

//  writes the data member QRhiTexture *
//      QRhiShaderResourceBinding::Data::StorageImageData::tex
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data16StorageImageData3tex(
    QRhiShaderResourceBinding::Data::StorageImageData *self,
    QRhiTexture *value) {
  self->tex = value;
}

//  reads the data member int
//      QRhiShaderResourceBinding::Data::StorageImageData::level
extern "C" Q_DECL_EXPORT
int ritual_get_25QRhiShaderResourceBinding4Data16StorageImageData5level(
    QRhiShaderResourceBinding::Data::StorageImageData *self) {
  return self->level;
}

//  writes the data member int
//      QRhiShaderResourceBinding::Data::StorageImageData::level
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding4Data16StorageImageData5level(
    QRhiShaderResourceBinding::Data::StorageImageData *self,
    int value) {
  self->level = value;
}
