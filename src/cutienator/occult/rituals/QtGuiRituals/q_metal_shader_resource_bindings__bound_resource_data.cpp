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

//  QMetalShaderResourceBindings::BoundResourceData::~BoundResourceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QMetalShaderResourceBindings17BoundResourceDataD1Ev(
    QMetalShaderResourceBindings::BoundResourceData *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  QMetalShaderResourceBindings::BoundResourceData::BoundResourceData()
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundResourceData *ritual_ZN28QMetalShaderResourceBindings17BoundResourceDataC1Ev() {
  return new QMetalShaderResourceBindings::BoundResourceData();
}

//  QMetalShaderResourceBindings::BoundResourceData::BoundResourceData(const
//      QMetalShaderResourceBindings::BoundResourceData &other)
extern "C" Q_DECL_EXPORT
QMetalShaderResourceBindings::BoundResourceData *ritual_ZN28QMetalShaderResourceBindings17BoundResourceDataC1ERKS0_(
    const QMetalShaderResourceBindings::BoundResourceData *other) {
  return new QMetalShaderResourceBindings::BoundResourceData(*other);
}

#endif  // QT_CONFIG(metal)
