//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoShapeForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoShapeForeign20qt_qmlMarker_foreignEv(
    QGeoShapeForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoShapeForeign::~QGeoShapeForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QGeoShapeForeignD1Ev(QGeoShapeForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoShapeForeign::QGeoShapeForeign()
extern "C" Q_DECL_EXPORT
QGeoShapeForeign *ritual_ZN16QGeoShapeForeignC1Ev() {
  return new QGeoShapeForeign();
}

//  QGeoShapeForeign::QGeoShapeForeign(const QGeoShapeForeign &other)
extern "C" Q_DECL_EXPORT
QGeoShapeForeign *ritual_ZN16QGeoShapeForeignC1ERKS_(
    const QGeoShapeForeign *other) {
  return new QGeoShapeForeign(*other);
}
