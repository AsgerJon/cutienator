//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoSatelliteInfoForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoSatelliteInfoForeign20qt_qmlMarker_foreignEv(
    QGeoSatelliteInfoForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoSatelliteInfoForeign::~QGeoSatelliteInfoForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoSatelliteInfoForeignD1Ev(
    QGeoSatelliteInfoForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoSatelliteInfoForeign::QGeoSatelliteInfoForeign()
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoForeign *ritual_ZN24QGeoSatelliteInfoForeignC1Ev() {
  return new QGeoSatelliteInfoForeign();
}

//  QGeoSatelliteInfoForeign::QGeoSatelliteInfoForeign(const
//      QGeoSatelliteInfoForeign &other)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoForeign *ritual_ZN24QGeoSatelliteInfoForeignC1ERKS_(
    const QGeoSatelliteInfoForeign *other) {
  return new QGeoSatelliteInfoForeign(*other);
}
