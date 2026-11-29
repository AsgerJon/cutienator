//  Written by dev_tooling.RitualGenerator from the records of QtPositioningQ
//  uick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickglobal_p.h>
#include <QtPositioningQuick/QtPositioningQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioningQuick/6.12.0/QtPositioningQuick/private/qpositioningquickmodule_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGeoAddressForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGeoAddressForeign20qt_qmlMarker_foreignEv(
    QGeoAddressForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGeoAddressForeign::~QGeoAddressForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGeoAddressForeignD1Ev(QGeoAddressForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoAddressForeign::QGeoAddressForeign()
extern "C" Q_DECL_EXPORT
QGeoAddressForeign *ritual_ZN18QGeoAddressForeignC1Ev() {
  return new QGeoAddressForeign();
}

//  QGeoAddressForeign::QGeoAddressForeign(const QGeoAddressForeign &other)
extern "C" Q_DECL_EXPORT
QGeoAddressForeign *ritual_ZN18QGeoAddressForeignC1ERKS_(
    const QGeoAddressForeign *other) {
  return new QGeoAddressForeign(*other);
}
