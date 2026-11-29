//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoPolygonForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGeoPolygonForeign20qt_qmlMarker_foreignEv(
    QGeoPolygonForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoPolygonForeign::~QGeoPolygonForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGeoPolygonForeignD1Ev(QGeoPolygonForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoPolygonForeign::QGeoPolygonForeign()
extern "C" Q_DECL_EXPORT
QGeoPolygonForeign *ritual_ZN18QGeoPolygonForeignC1Ev() {
  return new QGeoPolygonForeign();
}

//  QGeoPolygonForeign::QGeoPolygonForeign(const QGeoPolygonForeign &other)
extern "C" Q_DECL_EXPORT
QGeoPolygonForeign *ritual_ZN18QGeoPolygonForeignC1ERKS_(
    const QGeoPolygonForeign *other) {
  return new QGeoPolygonForeign(*other);
}
