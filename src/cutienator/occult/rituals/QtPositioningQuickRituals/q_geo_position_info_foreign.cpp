//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoPositionInfoForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPositionInfoForeign20qt_qmlMarker_foreignEv(
    QGeoPositionInfoForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoPositionInfoForeign::~QGeoPositionInfoForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPositionInfoForeignD1Ev(QGeoPositionInfoForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoPositionInfoForeign::QGeoPositionInfoForeign()
extern "C" Q_DECL_EXPORT
QGeoPositionInfoForeign *ritual_ZN23QGeoPositionInfoForeignC1Ev() {
  return new QGeoPositionInfoForeign();
}

//  QGeoPositionInfoForeign::QGeoPositionInfoForeign(const
//      QGeoPositionInfoForeign &other)
extern "C" Q_DECL_EXPORT
QGeoPositionInfoForeign *ritual_ZN23QGeoPositionInfoForeignC1ERKS_(
    const QGeoPositionInfoForeign *other) {
  return new QGeoPositionInfoForeign(*other);
}
