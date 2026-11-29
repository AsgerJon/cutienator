//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquick_global_p.h>
#include <Qt3DQuick/Qt3DQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/6.12.0/Qt3DQuick/private/qt3dquickforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void Qt3DCore::Quick::QBoundingVolumeForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick22QBoundingVolumeForeign20qt_qmlMarker_foreignEv(
    Qt3DCore::Quick::QBoundingVolumeForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  Qt3DCore::Quick::QBoundingVolumeForeign::~QBoundingVolumeForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick22QBoundingVolumeForeignD1Ev(
    Qt3DCore::Quick::QBoundingVolumeForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DCore::Quick::QBoundingVolumeForeign::QBoundingVolumeForeign()
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QBoundingVolumeForeign *ritual_ZN8Qt3DCore5Quick22QBoundingVolumeForeignC1Ev() {
  return new Qt3DCore::Quick::QBoundingVolumeForeign();
}

//  Qt3DCore::Quick::QBoundingVolumeForeign::QBoundingVolumeForeign(const
//      Qt3DCore::Quick::QBoundingVolumeForeign &other)
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QBoundingVolumeForeign *ritual_ZN8Qt3DCore5Quick22QBoundingVolumeForeignC1ERKS1_(
    const Qt3DCore::Quick::QBoundingVolumeForeign *other) {
  return new Qt3DCore::Quick::QBoundingVolumeForeign(*other);
}
