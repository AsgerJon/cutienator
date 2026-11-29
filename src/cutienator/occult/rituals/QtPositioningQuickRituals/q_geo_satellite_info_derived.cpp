//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoSatelliteInfoDerived::~QGeoSatelliteInfoDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoSatelliteInfoDerivedD1Ev(
    QGeoSatelliteInfoDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoSatelliteInfoDerived::QGeoSatelliteInfoDerived()
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoDerived *ritual_ZN24QGeoSatelliteInfoDerivedC1Ev() {
  return new QGeoSatelliteInfoDerived();
}

//  QGeoSatelliteInfoDerived::QGeoSatelliteInfoDerived(const
//      QGeoSatelliteInfoDerived &other)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoDerived *ritual_ZN24QGeoSatelliteInfoDerivedC1ERKS_(
    const QGeoSatelliteInfoDerived *other) {
  return new QGeoSatelliteInfoDerived(*other);
}
