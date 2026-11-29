//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoCircleForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoCircleForeign20qt_qmlMarker_foreignEv(
    QGeoCircleForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoCircleForeign::~QGeoCircleForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGeoCircleForeignD1Ev(QGeoCircleForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoCircleForeign::QGeoCircleForeign()
extern "C" Q_DECL_EXPORT
QGeoCircleForeign *ritual_ZN17QGeoCircleForeignC1Ev() {
  return new QGeoCircleForeign();
}

//  QGeoCircleForeign::QGeoCircleForeign(const QGeoCircleForeign &other)
extern "C" Q_DECL_EXPORT
QGeoCircleForeign *ritual_ZN17QGeoCircleForeignC1ERKS_(
    const QGeoCircleForeign *other) {
  return new QGeoCircleForeign(*other);
}
