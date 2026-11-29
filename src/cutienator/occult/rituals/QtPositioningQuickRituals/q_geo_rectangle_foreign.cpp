//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoRectangleForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoRectangleForeign20qt_qmlMarker_foreignEv(
    QGeoRectangleForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoRectangleForeign::~QGeoRectangleForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoRectangleForeignD1Ev(QGeoRectangleForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoRectangleForeign::QGeoRectangleForeign()
extern "C" Q_DECL_EXPORT
QGeoRectangleForeign *ritual_ZN20QGeoRectangleForeignC1Ev() {
  return new QGeoRectangleForeign();
}

//  QGeoRectangleForeign::QGeoRectangleForeign(const QGeoRectangleForeign
//      &other)
extern "C" Q_DECL_EXPORT
QGeoRectangleForeign *ritual_ZN20QGeoRectangleForeignC1ERKS_(
    const QGeoRectangleForeign *other) {
  return new QGeoRectangleForeign(*other);
}
