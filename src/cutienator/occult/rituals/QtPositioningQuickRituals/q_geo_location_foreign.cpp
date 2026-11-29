//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoLocationForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoLocationForeign20qt_qmlMarker_foreignEv(
    QGeoLocationForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoLocationForeign::~QGeoLocationForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoLocationForeignD1Ev(QGeoLocationForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoLocationForeign::QGeoLocationForeign()
extern "C" Q_DECL_EXPORT
QGeoLocationForeign *ritual_ZN19QGeoLocationForeignC1Ev() {
  return new QGeoLocationForeign();
}

//  QGeoLocationForeign::QGeoLocationForeign(const QGeoLocationForeign
//      &other)
extern "C" Q_DECL_EXPORT
QGeoLocationForeign *ritual_ZN19QGeoLocationForeignC1ERKS_(
    const QGeoLocationForeign *other) {
  return new QGeoLocationForeign(*other);
}
