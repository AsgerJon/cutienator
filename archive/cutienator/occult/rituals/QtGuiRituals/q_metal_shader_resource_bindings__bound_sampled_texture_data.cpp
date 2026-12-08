//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QMetalShaderResourceBindings::BoundSampledTextureData::~BoundSampledTextu
//      reData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QMetalShaderResourceBindings23BoundSampledTextureDataD1Ev(
    QMetalShaderResourceBindings::BoundSampledTextureData *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  QMetalShaderResourceBindings::BoundSampledTextureData::BoundSampledTextur
//      eData()
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundSampledTextureData *ritual_ZN28QMetalShaderResourceBindings23BoundSampledTextureDataC1Ev() {
  return new QMetalShaderResourceBindings::BoundSampledTextureData();
}

//  QMetalShaderResourceBindings::BoundSampledTextureData::BoundSampledTextur
//      eData(const QMetalShaderResourceBindings::BoundSampledTextureData
//      &other)
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundSampledTextureData *ritual_ZN28QMetalShaderResourceBindings23BoundSampledTextureDataC1ERKS0_(
    const QMetalShaderResourceBindings::BoundSampledTextureData *other) {
  return new QMetalShaderResourceBindings::BoundSampledTextureData(*other);
}

//  reads the data member int
//      QMetalShaderResourceBindings::BoundSampledTextureData::count
extern "C" Q_DECL_EXPORT
int ritual_get_28QMetalShaderResourceBindings23BoundSampledTextureData5count(
    QMetalShaderResourceBindings::BoundSampledTextureData *self) {
  return self->count;
}

//  writes the data member int
//      QMetalShaderResourceBindings::BoundSampledTextureData::count
extern "C" Q_DECL_EXPORT
void ritual_set_28QMetalShaderResourceBindings23BoundSampledTextureData5count(
    QMetalShaderResourceBindings::BoundSampledTextureData *self,
    int value) {
  self->count = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalShaderResourceBindings::BoundSampledTextureData,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalShaderResourceBindings_BoundSampledTextureData() {
  return new QMetaType(QMetaType::fromType<QMetalShaderResourceBindings::BoundSampledTextureData>());
}

#endif  // QT_CONFIG(metal)
