//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoCoordinateForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoCoordinateForeign20qt_qmlMarker_foreignEv(
    QGeoCoordinateForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoCoordinateForeign::~QGeoCoordinateForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGeoCoordinateForeignD1Ev(QGeoCoordinateForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoCoordinateForeign::QGeoCoordinateForeign()
extern "C" Q_DECL_EXPORT
QGeoCoordinateForeign *ritual_ZN21QGeoCoordinateForeignC1Ev() {
  return new QGeoCoordinateForeign();
}

//  QGeoCoordinateForeign::QGeoCoordinateForeign(const QGeoCoordinateForeign
//      &other)
extern "C" Q_DECL_EXPORT
QGeoCoordinateForeign *ritual_ZN21QGeoCoordinateForeignC1ERKS_(
    const QGeoCoordinateForeign *other) {
  return new QGeoCoordinateForeign(*other);
}
