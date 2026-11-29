//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMetalShaderResourceBindings::BoundStorageImageData::~BoundStorageImageDa
//      ta()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QMetalShaderResourceBindings21BoundStorageImageDataD1Ev(
    QMetalShaderResourceBindings::BoundStorageImageData *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  QMetalShaderResourceBindings::BoundStorageImageData::BoundStorageImageDat
//      a()
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundStorageImageData *ritual_ZN28QMetalShaderResourceBindings21BoundStorageImageDataC1Ev() {
  return new QMetalShaderResourceBindings::BoundStorageImageData();
}

//  QMetalShaderResourceBindings::BoundStorageImageData::BoundStorageImageDat
//      a(const QMetalShaderResourceBindings::BoundStorageImageData &other)
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundStorageImageData *ritual_ZN28QMetalShaderResourceBindings21BoundStorageImageDataC1ERKS0_(
    const QMetalShaderResourceBindings::BoundStorageImageData *other) {
  return new QMetalShaderResourceBindings::BoundStorageImageData(*other);
}

//  reads the data member quint64
//      QMetalShaderResourceBindings::BoundStorageImageData::id
extern "C" Q_DECL_EXPORT
quint64 ritual_get_28QMetalShaderResourceBindings21BoundStorageImageData2id(
    QMetalShaderResourceBindings::BoundStorageImageData *self) {
  return self->id;
}

//  writes the data member quint64
//      QMetalShaderResourceBindings::BoundStorageImageData::id
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings21BoundStorageImageData2id(
    QMetalShaderResourceBindings::BoundStorageImageData *self,
    quint64 value) {
  self->id = value;
}

//  reads the data member uint
//      QMetalShaderResourceBindings::BoundStorageImageData::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_28QMetalShaderResourceBindings21BoundStorageImageData10generation(
    QMetalShaderResourceBindings::BoundStorageImageData *self) {
  return self->generation;
}

//  writes the data member uint
//      QMetalShaderResourceBindings::BoundStorageImageData::generation
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings21BoundStorageImageData10generation(
    QMetalShaderResourceBindings::BoundStorageImageData *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(metal)
