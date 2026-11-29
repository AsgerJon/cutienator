//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShadingRateMap::NativeShadingRateMap::~NativeShadingRateMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRhiShadingRateMap20NativeShadingRateMapD1Ev(
    QRhiShadingRateMap::NativeShadingRateMap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap()
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap::NativeShadingRateMap *ritual_ZN18QRhiShadingRateMap20NativeShadingRateMapC1Ev() {
  return new QRhiShadingRateMap::NativeShadingRateMap();
}

//  QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap(const
//      QRhiShadingRateMap::NativeShadingRateMap &other)
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap::NativeShadingRateMap *ritual_ZN18QRhiShadingRateMap20NativeShadingRateMapC1ERKS0_(
    const QRhiShadingRateMap::NativeShadingRateMap *other) {
  return new QRhiShadingRateMap::NativeShadingRateMap(*other);
}

//  reads the data member quint64
//      QRhiShadingRateMap::NativeShadingRateMap::object
extern "C" Q_DECL_EXPORT
quint64 ritual_get_18QRhiShadingRateMap20NativeShadingRateMap6object(
    QRhiShadingRateMap::NativeShadingRateMap *self) {
  return self->object;
}

//  writes the data member quint64
//      QRhiShadingRateMap::NativeShadingRateMap::object
extern "C" Q_DECL_EXPORT
void ritual_set_18QRhiShadingRateMap20NativeShadingRateMap6object(
    QRhiShadingRateMap::NativeShadingRateMap *self,
    quint64 value) {
  self->object = value;
}
