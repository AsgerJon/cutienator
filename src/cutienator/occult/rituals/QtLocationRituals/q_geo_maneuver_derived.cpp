//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeomaneuverderived_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qgeomaneuverderived_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoManeuverDerived::~QGeoManeuverDerived()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoManeuverDerivedD1Ev(QGeoManeuverDerived *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoManeuverDerived::QGeoManeuverDerived()
extern "C" Q_DECL_EXPORT
QGeoManeuverDerived *ritual_ZN19QGeoManeuverDerivedC1Ev() {
  return new QGeoManeuverDerived();
}

//  QGeoManeuverDerived::QGeoManeuverDerived(const QGeoManeuverDerived
//      &other)
extern "C" Q_DECL_EXPORT
QGeoManeuverDerived *ritual_ZN19QGeoManeuverDerivedC1ERKS_(
    const QGeoManeuverDerived *other) {
  return new QGeoManeuverDerived(*other);
}
